from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session

from .. import ai as aimod
from .. import models as m
from ..audit import audit
from ..db import get_db
from ..deps import require_perm

router = APIRouter(prefix="/api/admin/ai", tags=["ai"])
DAILY_JOB_LIMIT = 200  # usage limit; configurable via settings table 'ai_limits' in future


@router.post("/analyze/{pid}", status_code=201)
def analyze(pid: int, user: m.User = Depends(require_perm("ai.manage")), db: Session = Depends(get_db)):
    """Runs deterministic analysis (no external LLM, zero cost) and stores it as an AIJob awaiting human review."""
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    since = datetime.now(timezone.utc) - timedelta(days=1)
    if db.query(func.count(m.AIJob.id)).filter(m.AIJob.created_at >= since).scalar() >= DAILY_JOB_LIMIT:
        raise HTTPException(429, "Daily AI job limit reached")
    cats = [(c.slug, c.names, []) for c in db.query(m.Category)]
    others = [(x.id, x.title, x.description) for x in db.query(m.Product).filter(m.Product.id != p.id)]
    cur = next((v for v in p.versions if v.version == p.current_version), None)
    out = {"keywords": aimod.suggest_keywords(p.title, p.description), "category_suggestions": aimod.classify_category(p.title + " " + p.description, cats),
           "duplicates": aimod.duplicate_candidates(p.title, p.description, others), "copyright_risk_flags": aimod.copyright_risk_flags(p.title + " " + p.description),
           "quality_issues": aimod.quality_checks(p.title, p.description, bool(p.cover_key), len(cur.files) if cur else 0),
           "disclaimer": "Suggestions only. Not legal, copyright or financial advice; human approval required."}
    job = m.AIJob(kind="product_analysis", requested_by=user.id, product_id=pid, provider="builtin_rules", input={"product_id": pid},
                  output=out, status="needs_review", attempts=1, cost_micro_usd=0)
    db.add(job)
    db.commit()
    return {"job_id": job.id, "status": job.status, "output": out}


@router.get("/jobs")
def jobs(user: m.User = Depends(require_perm("ai.manage")), db: Session = Depends(get_db)):
    return [{"id": j.id, "kind": j.kind, "product_id": j.product_id, "status": j.status, "provider": j.provider, "cost_micro_usd": j.cost_micro_usd, "output": j.output}
            for j in db.query(m.AIJob).order_by(m.AIJob.id.desc()).limit(100)]


@router.post("/jobs/{jid}/decision")
def decide(jid: int, body: dict, user: m.User = Depends(require_perm("ai.manage")), db: Session = Depends(get_db)):
    j = db.get(m.AIJob, jid)
    if not j or j.status != "needs_review" or body.get("decision") not in ("approved", "rejected"):
        raise HTTPException(400)
    j.status = body["decision"]
    audit(db, user.id, "ai.decision", "ai_job", jid, decision=j.status)
    db.commit()
    return {"status": j.status}
