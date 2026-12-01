"""Adapter for the real AI Digital Product Factory export layout (digital-product-factory/ebooks/EBxxx/v2/final).
Reads the factory's own files, verifies RELEASE_MANIFEST.sha256 hashes, and imports DRAFT listings through the v1 import contract.
Nothing is published; commercial terms come only from owner-recorded decisions (ebooks/COMMERCIAL_TERMS_*.md)."""
import hashlib
import re
from pathlib import Path

from sqlalchemy.orm import Session

from .. import models as m
from ..audit import audit
from . import factory as fs
from .products import PriceIn, set_prices

# Owner-decided terms (digital-product-factory/ebooks/COMMERCIAL_TERMS_2026-12-01.md, 1 Dec 2026). USD and imprint are NOT decided.
OWNER_AUTHOR = "Sharayu Gaigole"
BUNDLE_LIST_INR_MINOR = 200000   # ₹2,000 list
BUNDLE_SALE_INR_MINOR = 49900    # ₹499 after discount, for the set of 10
BUNDLE_FACTORY_ID = "EBSET-001-010"
VERSIONS = {"EB001": "2.1"}      # EB001 is V2.1 (QA report); EB002–EB010 are V2.0
DELIVERABLE_SUFFIXES = ("_Premium_Multicolour_Ebook.pdf", "_Premium_Ebook.pdf", "_Ebook.epub", "_Editable_Manuscript.docx", "_Prompt_Library.md",
                        "_AI_Prompt_Library.pdf", "_Workbook_Print.pdf", "_Business_Workbook.pdf", "_Editable_Business_Toolkit.xlsx",
                        "_90_Day_Implementation_Planner.pdf")
SPECIALIST_BLOCKERS = {"EB006": "accountant/finance specialist review (external)", "EB010": "lawyer and accountant review (external)"}


def _titles(portfolio: Path) -> dict[str, tuple[str, str]]:
    out = {}
    for line in portfolio.read_text(encoding="utf-8").splitlines():
        mt = re.match(r"\|\s*(EB0(?:0[1-9]|10))\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", line)
        if mt:
            out[mt.group(1)] = (mt.group(2), mt.group(3))
    return out


def _verify_release_manifest(final: Path) -> list[str]:
    problems = []
    mf = final / "RELEASE_MANIFEST.sha256"
    if not mf.is_file():
        return ["RELEASE_MANIFEST.sha256 missing"]
    for line in mf.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(None, 1)
        f = final / name.strip().lstrip("*")
        if not f.is_file():
            problems.append(f"{name.strip()} listed in manifest but missing")
        elif hashlib.sha256(f.read_bytes()).hexdigest() != digest:
            problems.append(f"{name.strip()} hash mismatch")
    return problems


def _description(manuscript: Path, fallback: str) -> str:
    """First real paragraph of the book's own front matter (not generated text); falls back to the owner portfolio scope line."""
    if manuscript.is_file():
        for para in re.split(r"\n\s*\n", manuscript.read_text(encoding="utf-8")):
            p = para.strip()
            if len(p) > 80 and not p.startswith(("#", ":::", "|", "-", "!")):
                return re.sub(r"\s+", " ", p)[:900]
    return fallback


def book_manifest(ebooks_dir: Path, bid: str, title: str, scope: str) -> tuple[dict, dict]:
    final = ebooks_dir / bid / "v2" / "final"
    problems = _verify_release_manifest(final)
    if problems:
        raise fs.ImportRejected([f"{bid}: {p}" for p in problems])
    files = sorted(f.name for f in final.iterdir() if f.name.endswith(DELIVERABLE_SUFFIXES))
    cover = next(f.name for f in final.iterdir() if f.name.endswith("_Front_Cover.png"))
    back = next((f.name for f in final.iterdir() if f.name.endswith("_Back_Cover.png")), None)
    sample = next((f.name for f in final.iterdir() if f.name.endswith("_Sample_Preview.pdf")), None)
    qa_file = next((p for p in (final / f"{bid}_V2_QA_Report.md", ebooks_dir / bid / "v2" / "qa" / "QA_V2_REPORT.md") if p.is_file()), None)
    blockers = ["human editorial review pending (QA report: not approved for sale)", "live AI-prompt tests not run (QA report)"]
    if bid in SPECIALIST_BLOCKERS:
        blockers.append(SPECIALIST_BLOCKERS[bid])
    mf = {
        "schema_version": "1", "factory_product_id": bid, "version": VERSIONS.get(bid, "2.0"), "title": title, "author": OWNER_AUTHOR,
        "description": _description(final / f"{bid}_V2_Manuscript.md", scope), "category_slug": "ebooks", "language": "en", "keywords": [],
        "cover": cover, "previews": [x for x in (back, sample) if x], "files": files,
        "changelog": f"Imported from factory release manifest ({len(files)} deliverables, hashes verified).",
        "qa_report": {"automated_checks_passed": True, "human_review_complete": False,
                      "source": str(qa_file.relative_to(ebooks_dir)) if qa_file else None,
                      "evidence": "RELEASE_MANIFEST.sha256 verified by the importer; EPUBCheck/ZIP/static checks as recorded in the factory QA report"},
        "declarations": {"copyright_original": None, "ai_assisted": True,
                         "ai_disclosure": "Produced with the AI Digital Product Factory; human editorial review pending."},
        "proposed_prices": {},   # owner decided a price for the SET only; no per-book or USD price exists
        "approval_status": fs.PENDING, "publication_blockers": blockers,
    }
    return mf, {n: (final / n).read_bytes() for n in [*files, cover, *mf["previews"]]}


def import_book_set(db: Session, ebooks_dir: str, actor_id: int | None = None) -> dict:
    base = Path(ebooks_dir)
    titles = _titles(base / "PORTFOLIO.md")
    report = {"books": {}, "bundle": None}
    ids = []
    for n in range(1, 11):
        bid = f"EB{n:03d}"
        if bid not in titles:
            report["books"][bid] = {"result": "missing", "detail": "not in PORTFOLIO.md"}
            continue
        try:
            mf, blobs = book_manifest(base, bid, *titles[bid])
            out = fs.import_package(db, mf, lambda name, b=blobs: b[name], actor_id)
            report["books"][bid] = out
            ids.append(out["product_id"])
        except (fs.ImportRejected, StopIteration, FileNotFoundError) as e:
            report["books"][bid] = {"result": "failed", "detail": getattr(e, "messages", str(e))}
    if len(ids) == 10:
        report["bundle"] = ensure_bundle(db, ids, actor_id)
    return report


def ensure_bundle(db: Session, item_ids: list[int], actor_id: int | None) -> dict:
    """Owner-decided sale unit: the set of 10. Draft only; INR price only; price locked."""
    cat = db.query(m.Category).filter_by(slug="digital-bundles").one()
    b = db.query(m.Product).filter_by(factory_product_id=BUNDLE_FACTORY_ID).first()
    created = b is None
    if created:
        from .catalog import unique_slug
        b = m.Product(factory_product_id=BUNDLE_FACTORY_ID, source="factory", kind="bundle", status="draft", category_id=cat.id,
                      slug=unique_slug(db, "Business E-book Set EB001-EB010"), title="Business E-book Set (EB001–EB010)", author=OWNER_AUTHOR,
                      language="en", description="Set of 10 business e-books: " + "; ".join(db.get(m.Product, i).title for i in item_ids) + ".",
                      price_locked=True, attributes={"publication_blockers": ["factory approval pending owner", "publication authorisation pending owner",
                                                                              "imprint not given by owner"]})
        set_prices(db, b, [PriceIn(currency="INR", amount_minor=BUNDLE_SALE_INR_MINOR, compare_at_minor=BUNDLE_LIST_INR_MINOR)])
        db.add(b)
        db.flush()
        for i in item_ids:
            db.add(m.BundleItem(bundle_id=b.id, item_id=i))
        audit(db, actor_id, "factory.bundle_created", "product", b.id, items=item_ids)
        db.commit()
    return {"product_id": b.id, "created": created, "status": b.status, "items": len(item_ids)}
