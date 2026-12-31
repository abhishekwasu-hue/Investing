from ..config import settings as settings_obj
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, Request, UploadFile
from pydantic import AwareDatetime, BaseModel, Field
from sqlalchemy import func, text
from sqlalchemy.orm import Session, selectinload

from .. import models as m
from ..audit import audit
from ..db import get_db
from ..deps import read_upload, require_perm, upload_slot
from ..serializers import category_out, product_out
from ..services import commerce, products as ps
from ..services.bizconfig import REGISTRY, cfg, invalidate, validate

router = APIRouter(prefix="/api/admin", tags=["admin"])
Cat = Depends(require_perm("catalog.manage"))


# ---------- overview: every number derived from orders / ledger rows ----------
@router.get("/overview")
def overview(user: m.User = Depends(require_perm("finance.view")), db: Session = Depends(get_db)):
    L, res = m.LedgerEntry, {}
    for (cur,) in db.query(L.currency).distinct():
        def s(acct, typ=None):
            q = db.query(func.coalesce(func.sum(L.amount_minor), 0)).filter(L.currency == cur, L.account == acct)
            if typ:
                q = q.filter(L.entry_type == typ)
            return int(q.scalar())
        gmv = int(db.query(func.coalesce(func.sum(m.OrderItem.net_minor), 0)).join(m.Order).filter(
            m.Order.currency == cur, m.Order.status.in_(["paid", "partially_refunded", "refunded"])).scalar())
        res[cur] = {"gmv_minor": gmv, "platform_commission_minor": -s("platform_commission"), "direct_revenue_minor": -s("direct_revenue"),
                    "refunds_minor": int(db.query(func.coalesce(func.sum(m.Refund.amount_minor), 0)).join(m.Order, m.Order.id == m.Refund.order_id)
                                         .filter(m.Order.currency == cur).scalar()),
                    "seller_payable_unsettled_minor": -s("seller_payable")}
    counts = {st: n for st, n in db.query(m.Order.status, func.count(m.Order.id)).group_by(m.Order.status)}
    n = lambda model, *f: db.query(func.count(model.id)).filter(*f).scalar()
    attention = {"to_review": n(m.Product, m.Product.status == "pending_review"), "to_publish": n(m.Product, m.Product.status == "approved"),
                 "sellers": n(m.Seller, m.Seller.kyc_status == "submitted"), "tickets": n(m.SupportTicket, m.SupportTicket.status == "open"),
                 "complaints": n(m.CopyrightComplaint, m.CopyrightComplaint.status == "open"), "infected_files": n(m.ProductFile, m.ProductFile.scan_status == "infected")}
    return {"by_currency": res, "attention": attention, "orders_by_status": counts, "customers": db.query(m.User).filter_by(role="customer").count(),
            "sellers": db.query(m.Seller).count(), "products_by_status": {st: n for st, n in db.query(m.Product.status, func.count(m.Product.id)).group_by(m.Product.status)}}


@router.get("/ledger/reconciliation")
def reconcile(user: m.User = Depends(require_perm("finance.view")), db: Session = Depends(get_db)):
    """Every ledger txn must net to zero; every paid order must equal the sum of its sale entries."""
    unbalanced = [t for t, s in db.query(m.LedgerEntry.txn_id, func.sum(m.LedgerEntry.amount_minor)).group_by(m.LedgerEntry.txn_id) if s != 0]
    mismatched = []
    for o in db.query(m.Order).filter(m.Order.status.in_(["paid", "partially_refunded", "refunded"])):
        net = int(db.query(func.coalesce(func.sum(m.LedgerEntry.amount_minor), 0)).filter_by(order_id=o.id, account="gateway_clearing").scalar())
        refunded = sum(i.refunded_minor for i in o.items)
        if net != o.total_minor - refunded:
            mismatched.append(o.number)
    return {"unbalanced_txns": unbalanced, "mismatched_orders": mismatched, "ok": not unbalanced and not mismatched}


@router.get("/ledger/entries")
def ledger_entries(limit: int = Query(50, ge=1, le=200), offset: int = Query(0, ge=0), order: str | None = None, user: m.User = Depends(require_perm("finance.view")), db: Session = Depends(get_db)):
    q = db.query(m.LedgerEntry, m.Order.number).outerjoin(m.Order, m.Order.id == m.LedgerEntry.order_id)
    if order:
        q = q.filter(m.Order.number == order.strip().upper())
    total = q.count()
    return {"total": total, "items": [{"id": e.id, "created_at": e.created_at, "txn_id": e.txn_id, "type": e.entry_type, "account": e.account, "order": n, "shop_id": e.shop_id,
                                       "currency": e.currency, "amount_minor": e.amount_minor} for e, n in q.order_by(m.LedgerEntry.id.desc()).offset(offset).limit(limit)]}


# ---------- categories (no code changes needed) ----------
class CatIn(BaseModel):
    slug: str
    names: dict
    parent_id: int | None = None
    supported_formats: list[str] = []
    sort_order: int = 0
    is_active: bool = True
    attributes: list[dict] = []


@router.get("/categories")
def cat_list(user: m.User = Depends(require_perm("category.manage")), db: Session = Depends(get_db)):
    return [category_out(c) for c in db.query(m.Category).order_by(m.Category.sort_order, m.Category.id)]


@router.post("/categories", status_code=201)
def cat_create(body: CatIn, user: m.User = Depends(require_perm("category.manage")), db: Session = Depends(get_db)):
    if db.query(m.Category).filter_by(slug=body.slug).first():
        raise HTTPException(409, "Slug exists")
    c = m.Category(slug=body.slug, names=body.names, parent_id=body.parent_id, supported_formats=body.supported_formats,
                   sort_order=body.sort_order, is_active=body.is_active)
    c.attributes = [m.CategoryAttribute(**{k: v for k, v in a.items() if k in ("key", "labels", "type", "options", "required", "filterable")}) for a in body.attributes]
    db.add(c)
    audit(db, user.id, "category.create", "category", body.slug)
    db.commit()
    return category_out(c)


@router.put("/categories/{cid}")
def cat_update(cid: int, body: CatIn, user: m.User = Depends(require_perm("category.manage")), db: Session = Depends(get_db)):
    c = db.get(m.Category, cid)
    if not c:
        raise HTTPException(404)
    if db.query(m.Category).filter(m.Category.slug == body.slug, m.Category.id != cid).first():
        raise HTTPException(409, "Slug exists")
    up, seen = body.parent_id, {cid}
    while up is not None:  # a category cannot sit inside itself or its own sub-category
        if up in seen:
            raise HTTPException(400, "Invalid parent category")
        seen.add(up)
        parent = db.get(m.Category, up)
        if not parent:
            raise HTTPException(400, "Unknown parent category")
        up = parent.parent_id
    c.attributes = []
    db.flush()  # delete the old attribute rows before inserting the new ones (unique per category and key)
    c.slug, c.names, c.parent_id, c.supported_formats, c.sort_order, c.is_active = body.slug, body.names, body.parent_id, body.supported_formats, body.sort_order, body.is_active
    c.attributes = [m.CategoryAttribute(**{k: v for k, v in a.items() if k in ("key", "labels", "type", "options", "required", "filterable")}) for a in body.attributes]
    audit(db, user.id, "category.update", "category", cid)
    db.commit()
    return category_out(c)


# ---------- first-party products & moderation ----------
@router.post("/products", status_code=201)
def create_product(body: ps.ProductIn, user: m.User = Cat, db: Session = Depends(get_db)):
    p = ps.create_product(db, body, None, "manual")
    audit(db, user.id, "product.create", "product", p.id)
    db.commit()
    return product_out(db, p, detail=True, internal=True)


@router.patch("/products/{pid}")
def patch_product(pid: int, body: ps.ProductPatch, user: m.User = Cat, db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    ps.patch_product(db, p, body)
    audit(db, user.id, "product.edit", "product", pid)
    db.commit()
    return product_out(db, p, detail=True, internal=True)


@router.post("/products/{pid}/files", status_code=201)
def upload(pid: int, version: str = Form("1.0"), changelog: str = Form(""), file: UploadFile = File(...),
                 user: m.User = Cat, db: Session = Depends(get_db), _slot=Depends(upload_slot)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    f = ps.add_file(db, p, file.filename or "", read_upload(file), version, changelog)
    if p.status == "published" and p.shop_id is None:  # first-party file added by staff goes to buyers at once
        p.live_version = p.current_version
    audit(db, user.id, "product.file_upload", "product", pid, sha256=f.sha256)
    db.commit()
    return {"file_id": f.id, "sha256": f.sha256, "scan_status": f.scan_status}


@router.post("/products/{pid}/cover")
def cover(pid: int, file: UploadFile = File(...), user: m.User = Cat, db: Session = Depends(get_db), _slot=Depends(upload_slot)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    ps.set_cover(db, p, file.filename or "", read_upload(file))
    db.commit()
    return {"ok": True}


@router.post("/products/{pid}/pdf-sample")
def pdf_sample(pid: int, user: m.User = Cat, db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    pv = ps.make_pdf_sample(db, p)
    db.commit()
    return {"preview_id": pv.id}


@router.post("/products/{pid}/bundle-items")
def bundle_items(pid: int, body: dict, user: m.User = Cat, db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p or p.kind != "bundle":
        raise HTTPException(400, "Not a bundle")
    try:
        ids = list(dict.fromkeys(int(i) for i in body.get("item_ids", [])))
    except (TypeError, ValueError):
        raise HTTPException(422, "item_ids must be a list of product ids")
    if db.query(m.Product).filter(m.Product.id.in_(ids)).count() != len(ids):
        raise HTTPException(400, "Unknown product in the bundle")
    if pid in ids or db.query(m.Product).filter(m.Product.id.in_(ids), m.Product.kind == "bundle").count():
        raise HTTPException(400, "Invalid bundle contents")
    db.query(m.BundleItem).filter_by(bundle_id=pid).delete()
    for i in ids:
        db.add(m.BundleItem(bundle_id=pid, item_id=i))
    db.commit()
    return {"ok": True}


@router.get("/products")
def list_products(status: str | None = None, user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    q = db.query(m.Product)
    if status:
        q = q.filter_by(status=status)
    return [product_out(db, p) for p in q.order_by(m.Product.id.desc()).limit(200)]


@router.get("/products/{pid}")
def get_product(pid: int, user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    d = product_out(db, p, detail=True, internal=True)
    d["versions"] = [{"version": v.version, "qa_report": v.qa_report, "files": [{"filename": f.filename, "sha256": f.sha256, "scan_status": f.scan_status} for f in v.files]} for v in p.versions]
    return d


@router.post("/products/{pid}/submit")
def admin_submit(pid: int, user: m.User = Cat, db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    ps.submit(db, p)
    db.commit()
    return {"status": p.status}


class DecisionIn(BaseModel):
    reason: str = ""


@router.post("/products/{pid}/approve")
def approve(pid: int, user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    ps.transition(p, "approved")
    audit(db, user.id, "product.approve", "product", pid)
    db.commit()
    from .. import emails
    emails.product_decision(db, p, "approved")
    return {"status": p.status}


@router.post("/products/{pid}/reject")
def reject(pid: int, body: DecisionIn, user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    ps.transition(p, "rejected")
    p.rejection_reason = body.reason
    audit(db, user.id, "product.reject", "product", pid, reason=body.reason)
    db.commit()
    from .. import emails
    emails.product_decision(db, p, "rejected", body.reason)
    return {"status": p.status}


@router.post("/products/{pid}/publish")
def publish(pid: int, user: m.User = Depends(require_perm("product.publish")), db: Session = Depends(get_db)):
    """Explicit publication approval. Only approved products can be published; nothing auto-publishes."""
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    if p.status != "approved":
        raise HTTPException(409, "Product must be approved before publication")
    blockers = (p.attributes or {}).get("publication_blockers") or []
    if blockers:
        raise HTTPException(409, {"publication_blocked": blockers})
    from ..services.catalog import ready_to_submit
    unclean = [x for x in ready_to_submit(p) if x.startswith("files not scanned clean")]
    if p.kind == "bundle":
        unclean += ps.bundle_blockers(db, p)
    if unclean:
        raise HTTPException(409, {"publication_blocked": unclean})
    if p.shop_id:
        sh = db.get(m.Shop, p.shop_id)
        if sh.seller.status != "active":
            raise HTTPException(409, "Seller is not active")
    ps.transition(p, "published")
    ps.go_live(db, p)
    p.published_at = datetime.now(timezone.utc)
    audit(db, user.id, "product.publish", "product", pid)
    db.commit()
    from .. import emails
    emails.product_decision(db, p, "published")
    return {"status": p.status}


@router.post("/products/{pid}/archive")
def archive(pid: int, user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    ps.transition(p, "archived")
    audit(db, user.id, "product.archive", "product", pid)
    db.commit()
    return {"status": p.status}


@router.post("/products/{pid}/featured")
def feature(pid: int, body: dict, user: m.User = Cat, db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    p.is_featured = bool(body.get("featured"))
    db.commit()
    return {"featured": p.is_featured}


# ---------- sellers ----------
@router.get("/sellers")
def sellers(user: m.User = Depends(require_perm("seller.verify")), db: Session = Depends(get_db)):
    return [{"id": s.id, "legal_name": s.legal_name, "status": s.status, "kyc_status": s.kyc_status, "kyc_data": s.kyc_data} for s in db.query(m.Seller)]


@router.post("/sellers/{sid}/decision")
def seller_decision(sid: int, body: dict, user: m.User = Depends(require_perm("seller.verify")), db: Session = Depends(get_db)):
    s = db.get(m.Seller, sid)
    if not s:
        raise HTTPException(404)
    d = body.get("decision")
    if d == "approve":
        if s.kyc_status != "submitted" and s.kyc_status != "verified":
            raise HTTPException(409, "KYC not submitted")
        s.kyc_status, s.status = "verified", "active"
    elif d == "reject":
        s.kyc_status, s.status = "rejected", "rejected"
    elif d == "suspend":
        s.status = "suspended"
    else:
        raise HTTPException(400, "decision must be approve|reject|suspend")
    audit(db, user.id, f"seller.{d}", "seller", sid)
    db.commit()
    from .. import emails
    emails.seller_decision(db, s, d)
    return {"status": s.status}


# ---------- orders / refunds / settlements ----------
@router.get("/orders")
def orders(user: m.User = Depends(require_perm("finance.view")), db: Session = Depends(get_db)):
    return [{"number": o.number, "user_id": o.user_id, "status": o.status, "currency": o.currency, "total_minor": o.total_minor,
             "created_at": o.created_at, "customer": email, "items": [i.title_snapshot for i in o.items], "refunded_minor": sum(i.refunded_minor for i in o.items)}
            for o, email in db.query(m.Order, m.User.email).join(m.User, m.User.id == m.Order.user_id).options(selectinload(m.Order.items)).order_by(m.Order.id.desc()).limit(200)]


@router.post("/orders/{number}/refund")
def refund(number: str, body: dict, request: Request, user: m.User = Depends(require_perm("order.refund")), db: Session = Depends(get_db)):
    o = db.query(m.Order).filter_by(number=number).with_for_update().first()
    if not o:
        raise HTTPException(404)
    amount = body.get("amount_minor")
    if amount is not None and (isinstance(amount, bool) or not isinstance(amount, int)):
        raise HTTPException(422, "amount_minor must be a whole number in minor units")
    window = cfg("refund.window_days")
    if window is not None and o.paid_at and (datetime.now(timezone.utc) - o.paid_at).days > window:
        if not (body.get("override_window") and db.get(m.RolePermission, (user.role, "settings.manage"))):
            raise HTTPException(409, f"Refund window of {window} days has passed; only the owner role can override")
    r = commerce.refund_order(db, o, amount, str(body.get("reason", "")), user)
    db.commit()
    return {"refund_id": r.id, "order_status": o.status, "amount_minor": r.amount_minor}


@router.post("/settlements/run")
def run_settlements(body: dict, user: m.User = Depends(require_perm("finance.settle")), db: Session = Depends(get_db)):
    """SANDBOX ONLY. Live settlement is blocked by compliance gate (see docs/PAYMENT_LEGAL_GATES.md)."""
    cur = body.get("currency", "INR")
    out = []
    for sh in db.query(m.Shop):
        st = commerce.settle_shop(db, sh.id, cur, user)
        if st:
            out.append({"shop_id": sh.id, "amount_minor": st.amount_minor, "status": st.status})
    db.commit()
    return out


# ---------- commission / coupons / plans / settings ----------
class RuleIn(BaseModel):
    scope: str
    rate_bps: int = Field(ge=0, le=10000)
    category_id: int | None = None
    shop_id: int | None = None


@router.post("/commission-rules", status_code=201)
def rule_create(body: RuleIn, user: m.User = Depends(require_perm("commission.manage")), db: Session = Depends(get_db)):
    if body.scope not in ("global", "category", "shop", "affiliate"):
        raise HTTPException(400, "Unknown scope")
    if (body.scope == "category" and not db.get(m.Category, body.category_id or 0)) or (body.scope == "shop" and not db.get(m.Shop, body.shop_id or 0)):
        raise HTTPException(400, f"A {body.scope} rule needs an existing {body.scope}_id")
    r = m.CommissionRule(scope=body.scope, rate_bps=body.rate_bps, category_id=body.category_id, shop_id=body.shop_id, approved=False)
    db.add(r)
    audit(db, user.id, "commission.propose", "rule", None, rate_bps=body.rate_bps)
    db.commit()
    return {"id": r.id, "approved": False}


@router.post("/commission-rules/{rid}/approve")
def rule_approve(rid: int, user: m.User = Depends(require_perm("settings.manage")), db: Session = Depends(get_db)):
    """Only the owner-level role (settings.manage) can activate commercial terms."""
    r = db.get(m.CommissionRule, rid)
    if not r:
        raise HTTPException(404)
    r.approved, r.approved_by = True, user.id
    audit(db, user.id, "commission.approve", "rule", rid, rate_bps=r.rate_bps)
    db.commit()
    return {"approved": True}


@router.get("/commission-rules")
def rules(user: m.User = Depends(require_perm("commission.manage")), db: Session = Depends(get_db)):
    return [{"id": r.id, "scope": r.scope, "rate_bps": r.rate_bps, "approved": r.approved, "shop_id": r.shop_id, "category_id": r.category_id} for r in db.query(m.CommissionRule)]


class CouponIn(BaseModel):
    code: str = Field(min_length=3, max_length=40)
    kind: str
    value: int = Field(gt=0)
    currency: str | None = None
    max_uses: int | None = Field(default=None, ge=1)


@router.get("/coupons")
def coupon_list(user: m.User = Depends(require_perm("coupon.manage")), db: Session = Depends(get_db)):
    return [{"id": c.id, "code": c.code, "kind": c.kind, "value": c.value, "currency": c.currency, "used": c.used_count, "max_uses": c.max_uses,
             "active": c.is_active, "shop_id": c.shop_id} for c in db.query(m.Coupon).order_by(m.Coupon.id.desc()).limit(200)]


@router.post("/coupons/{cid}/toggle")
def coupon_toggle(cid: int, user: m.User = Depends(require_perm("coupon.manage")), db: Session = Depends(get_db)):
    c = db.get(m.Coupon, cid)
    if not c:
        raise HTTPException(404)
    c.is_active = not c.is_active
    audit(db, user.id, "coupon.toggle", "coupon", cid, active=c.is_active)
    db.commit()
    return {"active": c.is_active}


@router.post("/tickets/{tid}/status")
def ticket_status(tid: int, body: dict, user: m.User = Depends(require_perm("support.manage")), db: Session = Depends(get_db)):
    t = db.get(m.SupportTicket, tid)
    if not t or body.get("status") not in ("open", "in_progress", "resolved"):
        raise HTTPException(400)
    t.status = body["status"]
    db.commit()
    return {"status": t.status}


@router.post("/coupons", status_code=201)
def coupon(body: CouponIn, user: m.User = Depends(require_perm("coupon.manage")), db: Session = Depends(get_db)):
    if body.kind not in ("percent", "fixed") or (body.kind == "percent" and body.value > 10000) or (body.kind == "fixed" and not body.currency):
        raise HTTPException(400, "Invalid coupon")
    if db.query(m.Coupon).filter(func.lower(m.Coupon.code) == body.code.strip().lower()).first():
        raise HTTPException(409, "Code taken")
    c = m.Coupon(code=body.code.strip().upper(), kind=body.kind, value=body.value, currency=body.currency, max_uses=body.max_uses)
    db.add(c)
    db.commit()
    return {"id": c.id}


@router.put("/settings/{key}")
def set_setting(key: str, body: dict, user: m.User = Depends(require_perm("settings.manage")), db: Session = Depends(get_db)):
    if key.startswith("cfg."):  # business settings have validation, locks and before/after auditing in their own endpoint
        raise HTTPException(409, "Use /api/admin/business-config for this setting")
    row = db.get(m.Setting, key) or m.Setting(key=key, value={})
    row.value = body
    db.add(row)
    audit(db, user.id, "setting.update", "setting", key)
    db.commit()
    return {"ok": True}


@router.get("/settings")
def get_settings(user: m.User = Depends(require_perm("catalog.manage")), db: Session = Depends(get_db)):
    return {s.key: s.value for s in db.query(m.Setting)}


# ---------- complaints, tickets, audit, users, health ----------
@router.get("/copyright-complaints")
def complaints(user: m.User = Depends(require_perm("copyright.manage")), db: Session = Depends(get_db)):
    return [{"id": c.id, "product_id": c.product_id, "product": title, "name": c.complainant_name, "email": c.complainant_email, "details": c.details, "status": c.status, "created_at": c.created_at}
            for c, title in db.query(m.CopyrightComplaint, m.Product.title).join(m.Product, m.Product.id == m.CopyrightComplaint.product_id).order_by(m.CopyrightComplaint.id.desc())]


@router.post("/copyright-complaints/{cid}/resolve")
def resolve(cid: int, body: dict, user: m.User = Depends(require_perm("copyright.manage")), db: Session = Depends(get_db)):
    c = db.get(m.CopyrightComplaint, cid)
    if not c or body.get("outcome") not in ("upheld", "dismissed"):
        raise HTTPException(400)
    c.status, c.resolved_by = body["outcome"], user.id
    if c.status == "upheld":
        p = db.get(m.Product, c.product_id)
        p.status = "archived"  # also when it is waiting for (re-)publication
    audit(db, user.id, "copyright.resolve", "complaint", cid, outcome=c.status)
    db.commit()
    return {"status": c.status}


@router.get("/tickets")
def tickets(user: m.User = Depends(require_perm("support.manage")), db: Session = Depends(get_db)):
    return [{"id": t.id, "subject": t.subject, "body": t.body, "kind": t.kind, "status": t.status, "email": t.email, "order_id": t.order_id, "created_at": t.created_at} for t in db.query(m.SupportTicket).order_by(m.SupportTicket.id.desc()).limit(200)]


@router.get("/audit-logs")
def audit_logs(action: str | None = None, user: m.User = Depends(require_perm("audit.view")), db: Session = Depends(get_db)):
    q = db.query(m.AuditLog, m.User.email).outerjoin(m.User, m.User.id == m.AuditLog.actor_id)
    if action:
        q = q.filter(m.AuditLog.action == action)
    return [{"id": a.id, "actor_id": a.actor_id, "actor": email, "action": a.action, "target": f"{a.target_type}:{a.target_id}", "detail": a.detail, "created_at": a.created_at} for a, email in q.order_by(m.AuditLog.id.desc()).limit(300)]


@router.get("/users")
def users(user: m.User = Depends(require_perm("user.manage")), db: Session = Depends(get_db)):
    return [{"id": u.id, "email": u.email, "role": u.role, "is_active": u.is_active, "mfa_enabled": u.mfa_enabled} for u in db.query(m.User).order_by(m.User.id).limit(500)]


@router.post("/users/{uid}/role")
def set_role(uid: int, body: dict, user: m.User = Depends(require_perm("user.manage")), db: Session = Depends(get_db)):
    u = db.get(m.User, uid)
    if not u or not db.get(m.Role, str(body.get("role", ""))):
        raise HTTPException(400, "Unknown account or role")
    if u.id == user.id:
        raise HTTPException(409, "You cannot change your own role")  # prevents locking the last owner out
    u.role = body["role"]
    u.token_version += 1
    audit(db, user.id, "user.role_change", "user", uid, role=u.role)
    db.commit()
    return {"role": u.role}


@router.post("/users/{uid}/active")
def set_active(uid: int, body: dict, user: m.User = Depends(require_perm("user.manage")), db: Session = Depends(get_db)):
    """Suspend or restore an account (fraud, abuse, request by the account holder). Suspension signs the account out everywhere."""
    u = db.get(m.User, uid)
    if not u or not isinstance(body.get("active"), bool):
        raise HTTPException(400, "Unknown account or missing true/false")
    if u.id == user.id:
        raise HTTPException(409, "You cannot deactivate your own account")
    u.is_active = body["active"]
    u.token_version += 1
    audit(db, user.id, "user.active_change", "user", uid, active=u.is_active)
    db.commit()
    return {"is_active": u.is_active}


@router.get("/reviews")
def review_list(user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    rows = db.query(m.Review, m.Product.title).join(m.Product, m.Product.id == m.Review.product_id).order_by(m.Review.id.desc()).limit(200)
    return [{"id": r.id, "product": t, "rating": r.rating, "body": r.body, "status": r.status, "seller_reply": r.seller_reply, "created_at": r.created_at} for r, t in rows]


@router.post("/reviews/{rid}/status")
def review_status(rid: int, body: dict, user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    """Hide an abusive or unlawful review, or show it again. The review itself is kept and the reason is audited."""
    r, st, reason = db.get(m.Review, rid), body.get("status"), str(body.get("reason", "")).strip()
    if not r or st not in ("visible", "hidden"):
        raise HTTPException(400, "Unknown review or status")
    if st == "hidden" and len(reason) < 5:
        raise HTTPException(422, "A reason is required to hide a review")
    r.status = st
    audit(db, user.id, "review." + st, "review", rid, reason=reason)
    db.commit()
    return {"status": r.status}


@router.get("/health")
def health(user: m.User = Depends(require_perm("catalog.manage")), db: Session = Depends(get_db)):
    db.execute(text("select 1"))
    stor = db.query(func.coalesce(func.sum(m.ProductFile.size_bytes), 0), func.count(m.ProductFile.id)).one()
    return {"database": "ok", "storage_bytes": int(stor[0]), "storage_files": stor[1],
            "unscanned_files": db.query(m.ProductFile).filter(m.ProductFile.scan_status.in_(["unscanned", "pending", "infected"])).count(), "quarantined_files": db.query(m.ProductFile).filter(m.ProductFile.scan_status != "clean").count()}


class CampaignIn(BaseModel):
    name: str
    percent_bps: int = Field(ge=1, le=9500)
    starts_at: AwareDatetime
    ends_at: AwareDatetime
    product_ids: list[int] = []


@router.post("/campaigns", status_code=201)
def campaign_create(body: CampaignIn, user: m.User = Depends(require_perm("coupon.manage")), db: Session = Depends(get_db)):
    """Platform-funded campaign. Seller campaigns: POST /api/seller/campaigns."""
    if body.ends_at <= body.starts_at:
        raise HTTPException(400, "ends_at must be after starts_at")
    if not body.product_ids:
        raise HTTPException(400, "Platform campaigns must list product_ids")
    c = m.Campaign(name=body.name, percent_bps=body.percent_bps, starts_at=body.starts_at, ends_at=body.ends_at)
    c.items = [m.CampaignProduct(product_id=i) for i in body.product_ids]
    db.add(c)
    audit(db, user.id, "campaign.create", "campaign", None, percent_bps=body.percent_bps)
    db.commit()
    return {"id": c.id}


@router.post("/subscription-plans", status_code=201)
def plan_create(body: dict, user: m.User = Depends(require_perm("commission.manage")), db: Session = Depends(get_db)):
    code = str(body.get("code", "")).strip().lower()
    if not code or db.get(m.SubscriptionPlan, code) or body.get("audience") not in ("seller", "customer"):
        raise HTTPException(400, "code (unique) and audience seller|customer required")
    prices = {k: int(v) for k, v in (body.get("prices") or {}).items() if int(v) >= 0}
    db.add(m.SubscriptionPlan(code=code, audience=body["audience"], prices=prices, approved=False, is_active=False))
    audit(db, user.id, "plan.propose", "plan", code)
    db.commit()
    return {"code": code, "approved": False}


@router.post("/subscription-plans/{code}/approve")
def plan_approve(code: str, user: m.User = Depends(require_perm("settings.manage")), db: Session = Depends(get_db)):
    p = db.get(m.SubscriptionPlan, code)
    if not p:
        raise HTTPException(404)
    p.approved = p.is_active = True
    audit(db, user.id, "plan.approve", "plan", code)
    db.commit()
    return {"approved": True}


@router.post("/products/{pid}/blockers/clear")
def clear_blockers(pid: int, body: dict, user: m.User = Depends(require_perm("settings.manage")), db: Session = Depends(get_db)):
    """Owner-level: explicitly clear named publication blockers (e.g. after approving the book). Each clearance is audited."""
    p = db.get(m.Product, pid)
    if not p:
        raise HTTPException(404)
    cur = list((p.attributes or {}).get("publication_blockers") or [])
    to_clear = [b for b in body.get("clear", []) if b in cur]
    if not to_clear:
        raise HTTPException(400, {"current_blockers": cur})
    p.attributes = {**p.attributes, "publication_blockers": [b for b in cur if b not in to_clear]}
    audit(db, user.id, "product.blockers_cleared", "product", pid, cleared=to_clear)
    db.commit()
    return {"remaining": p.attributes["publication_blockers"]}


# ---------- malware-scan quarantine & review ----------
def _file_out(f: m.ProductFile, db: Session) -> dict:
    v = db.get(m.ProductVersion, f.version_id)
    p = db.get(m.Product, v.product_id)
    return {"id": f.id, "filename": f.filename, "product_id": p.id, "product": p.title, "version": v.version, "size_bytes": f.size_bytes, "sha256": f.sha256,
            "scan_status": f.scan_status, "scan_detail": f.scan_detail, "scanned_at": f.scanned_at}


@router.get("/quarantine")
def quarantine(user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    """Every stored file that is not scanned clean (pending quarantine, scanner error, unscanned, infected)."""
    rows = db.query(m.ProductFile).filter(m.ProductFile.scan_status != "clean").order_by(m.ProductFile.id.desc()).limit(500).all()
    return [_file_out(f, db) for f in rows]


@router.get("/scanner/status")
def scanner_status_ep(user: m.User = Depends(require_perm("catalog.manage"))):
    from ..services.scanner import scanner_status
    return scanner_status()


def _rescan(db: Session, f: m.ProductFile, actor_id: int | None) -> m.ProductFile:
    from datetime import datetime, timezone
    from ..services.scanner import scan_bytes
    from ..storage import get_storage
    res = scan_bytes(get_storage().read(f.storage_key))
    f.scan_status = {"clean": "clean", "infected": "infected", "error": "pending", "unscanned": "unscanned"}[res.status]
    f.scan_detail, f.scanned_at = (res.detail or None), datetime.now(timezone.utc)
    audit(db, actor_id, "file.scan", "file", f.id, result=res.status, signature=res.detail, scanner=res.scanner, ms=res.ms, step="rescan")
    return f


@router.post("/files/{fid}/rescan")
def file_rescan(fid: int, user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    f = db.get(m.ProductFile, fid)
    if not f:
        raise HTTPException(404)
    _rescan(db, f, user.id)
    db.commit()
    return _file_out(f, db)


@router.post("/files/{fid}/release")
def file_release(fid: int, body: dict, user: m.User = Depends(require_perm("settings.manage")), db: Session = Depends(get_db)):
    """Owner-level manual release of a quarantined file whose scan could not complete (never for infected files). Reason is mandatory and audited."""
    from datetime import datetime, timezone
    f = db.get(m.ProductFile, fid)
    reason = str(body.get("reason", "")).strip()
    if not f or f.scan_status == "infected" or f.scan_status == "clean" or len(reason) < 10:
        raise HTTPException(400, "File must be quarantined/unscanned (not infected) and a reason of at least 10 characters is required")
    f.scan_status, f.scan_detail, f.scanned_at = "clean", f"manual release by user {user.id}: {reason}"[:255], datetime.now(timezone.utc)
    audit(db, user.id, "file.manual_release", "file", fid, reason=reason)
    db.commit()
    return _file_out(f, db)


@router.post("/files/{fid}/purge")
def file_purge(fid: int, user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    """Delete an infected file from storage and the catalogue (audited)."""
    from ..storage import get_storage
    f = db.get(m.ProductFile, fid)
    if not f or f.scan_status != "infected":
        raise HTTPException(400, "Only infected files can be purged")
    get_storage().delete(f.storage_key)
    audit(db, user.id, "file.purged", "file", fid, sha256=f.sha256[:16], signature=f.scan_detail)
    db.query(m.DownloadLog).filter_by(file_id=fid).update({"file_id": None})  # keep the access history, drop the dangling reference
    db.delete(f)
    db.commit()
    return {"purged": True}


# ---------- business configuration (owner-managed, no code changes) ----------
@router.get("/business-config")
def business_config(user: m.User = Depends(require_perm("finance.view")), db: Session = Depends(get_db)):
    rows = {s.key[4:]: s for s in db.query(m.Setting).filter(m.Setting.key.like("cfg.%"))}
    owner = bool(db.get(m.RolePermission, (user.role, "settings.manage")))
    out = []
    for k, (group, desc, default, _v, locked) in REGISTRY.items():
        out.append({"key": k, "group": group, "description": desc, "default": default, "value": rows[k].value["value"] if k in rows else default,
                    "is_default": k not in rows, "locked_reason": locked, "editable": owner and not locked})
    commission = [{"scope": r.scope, "rate_bps": r.rate_bps, "approved": r.approved} for r in db.query(m.CommissionRule).order_by(m.CommissionRule.id.desc()).limit(20)]
    plans = [{"code": p.code, "audience": p.audience, "prices": p.prices, "approved": p.approved} for p in db.query(m.SubscriptionPlan)]
    return {"settings": out, "commission_rules": commission, "subscription_plans": plans,
            "gates": {"live_payments_enabled": settings_obj.live_payments_enabled, "live_settlements_enabled": settings_obj.live_settlements_enabled, "ai_provider": settings_obj.ai_provider,
                      "note": "Live payments/settlements and the AI provider are deployment gates (environment), deliberately not switchable from the dashboard."}}


@router.put("/business-config/{key}")
def business_config_set(key: str, body: dict, user: m.User = Depends(require_perm("settings.manage")), db: Session = Depends(get_db)):
    if key not in REGISTRY:
        raise HTTPException(404, "Unknown setting")
    try:
        value = validate(key, body.get("value"))
    except PermissionError as e:
        raise HTTPException(409, str(e))
    except (ValueError, KeyError) as e:
        raise HTTPException(422, str(e))
    if key == "tax.enabled" and value and not cfg("tax.rate_bps") and not body.get("confirm_rate_set"):
        raise HTTPException(422, "Set tax.rate_bps first, then enable tax")
    row = db.get(m.Setting, f"cfg.{key}")
    before = row.value["value"] if row else REGISTRY[key][2]
    if row:
        row.value = {"value": value}
    else:
        db.add(m.Setting(key=f"cfg.{key}", value={"value": value}))
    audit(db, user.id, "config.update", "setting", key, before=before, after=value)
    db.commit()
    invalidate()
    return {"key": key, "value": value}


@router.get("/subscription-plans")
def plan_list(user: m.User = Depends(require_perm("commission.manage")), db: Session = Depends(get_db)):
    return [{"code": p.code, "audience": p.audience, "prices": p.prices, "approved": p.approved, "active": p.is_active} for p in db.query(m.SubscriptionPlan)]


@router.get("/products-governance")
def governance(user: m.User = Depends(require_perm("product.moderate")), db: Session = Depends(get_db)):
    """Publication readiness per product: workflow status, outstanding blockers, unscanned files, price lock, factory provenance."""
    out = []
    for p in db.query(m.Product).order_by(m.Product.id):
        cur = next((v for v in reversed(p.versions) if v.version == p.current_version), None)
        files = cur.files if cur else []
        out.append({"id": p.id, "title": p.title, "kind": p.kind, "status": p.status, "source": p.source, "factory_product_id": p.factory_product_id, "author": p.author,
                    "version": p.current_version, "live_version": p.live_version, "is_featured": p.is_featured, "price_locked": p.price_locked, "blockers": (p.attributes or {}).get("publication_blockers") or [],
                    "files": len(files), "files_not_clean": sum(1 for f in files if f.scan_status != "clean"),
                    "prices": [{"currency": x.currency, "amount_minor": x.amount_minor, "compare_at_minor": x.compare_at_minor, "country": x.country, "license_kind": x.license_kind} for x in p.prices]})
    return out
