"""Product authoring logic shared by admin (first-party) and seller (shop) endpoints."""
import io
from datetime import datetime, timezone

from fastapi import HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from .. import models as m
from ..config import settings
from ..audit import audit
from ..storage import UploadError, get_storage, sha256_hex, validate_upload
from .scanner import scan_bytes
from .bizconfig import cfg
from .catalog import unique_slug, validate_attributes

TRANSITIONS = {
    "draft": {"pending_review", "archived"},
    "rejected": {"pending_review", "archived"},
    "pending_review": {"approved", "rejected", "draft"},
    "approved": {"published", "rejected", "draft"},
    "published": {"archived", "rejected"},
    "archived": {"draft"},
}


class PriceIn(BaseModel):
    currency: str = Field(min_length=3, max_length=3)
    amount_minor: int = Field(ge=0)
    license_kind: str = "personal"
    compare_at_minor: int | None = Field(default=None, ge=0)
    country: str | None = Field(default=None, min_length=2, max_length=2)  # ISO-3166 alpha-2; None = default price


class ProductIn(BaseModel):
    title: str = Field(min_length=2, max_length=255)
    author: str = ""
    description: str = ""
    category_id: int | None = None
    language: str = "en"
    keywords: list[str] = []
    attributes: dict = {}
    translations: dict = {}
    kind: str = "single"
    ai_declaration: dict = {}
    is_free_sample: bool = False
    prices: list[PriceIn] = []


class ProductPatch(BaseModel):
    title: str | None = None
    author: str | None = None
    description: str | None = None
    category_id: int | None = None
    language: str | None = None
    keywords: list[str] | None = None
    attributes: dict | None = None
    translations: dict | None = None
    ai_declaration: dict | None = None
    is_free_sample: bool | None = None
    prices: list[PriceIn] | None = None


def set_prices(db: Session, p: m.Product, prices: list[PriceIn]):
    for pr in prices:
        if pr.currency not in cfg("currency.supported"):
            raise HTTPException(400, f"Unsupported currency {pr.currency}")
        if pr.license_kind not in ("personal", "commercial"):
            raise HTTPException(400, "Unknown license kind")
    keys = [(x.currency, x.license_kind, (x.country or "").upper()) for x in prices]
    if len(keys) != len(set(keys)):
        raise HTTPException(400, "Duplicate price rows (currency, licence, country)")
    if p.prices:  # remove the old rows first, otherwise an unchanged country price violates its unique index
        p.prices = []
        db.flush()
    p.prices = [m.ProductPrice(currency=x.currency, amount_minor=x.amount_minor, license_kind=x.license_kind,
                               compare_at_minor=x.compare_at_minor, country=x.country.upper() if x.country else None) for x in prices]


def create_product(db: Session, body: ProductIn, shop_id: int | None, source: str) -> m.Product:
    if body.kind not in ("single", "bundle"):
        raise HTTPException(400, "Invalid kind")
    validate_attributes(db, body.category_id, body.attributes)
    p = m.Product(shop_id=shop_id, category_id=body.category_id, kind=body.kind, slug=unique_slug(db, body.title), title=body.title,
                  author=body.author, description=body.description, language=body.language, keywords=body.keywords,
                  attributes=body.attributes, translations=body.translations, ai_declaration=body.ai_declaration,
                  is_free_sample=body.is_free_sample, source=source, status="draft")
    set_prices(db, p, body.prices)
    db.add(p)
    db.flush()
    return p


def patch_product(db: Session, p: m.Product, body: ProductPatch) -> m.Product:
    if p.status in ("pending_review", "archived"):
        raise HTTPException(409, f"Cannot edit a product in status {p.status}")
    data = body.model_dump(exclude_unset=True)
    prices = data.pop("prices", None)
    if "attributes" in data or "category_id" in data:
        validate_attributes(db, data.get("category_id", p.category_id), data.get("attributes", p.attributes))
    if "attributes" in data:  # approval blockers are changed only by the owner's audited "clear blockers" action, never by an ordinary edit
        blockers = (p.attributes or {}).get("publication_blockers")
        data["attributes"] = {k: v for k, v in (data["attributes"] or {}).items() if k != "publication_blockers"} | ({"publication_blockers": blockers} if blockers is not None else {})
    for k, v in data.items():
        setattr(p, k, v)
    if prices is not None:
        if p.price_locked:
            raise HTTPException(409, "Prices are owner-approved and locked")
        set_prices(db, p, body.prices)
    if p.status in ("approved", "published"):  # material edits require re-review
        p.status = "pending_review"
    db.flush()
    return p


def _checked(filename: str, data: bytes) -> tuple[str, str]:
    try:
        return validate_upload(filename, data)
    except UploadError as e:
        raise HTTPException(422, str(e))


def add_file(db: Session, p: m.Product, filename: str, data: bytes, version: str, changelog: str = "", qa_report: dict | None = None) -> m.ProductFile:
    name, mime = _checked(filename, data)
    ver = next((v for v in p.versions if v.version == version), None)
    if not ver:
        ver = m.ProductVersion(product_id=p.id, version=version, changelog=changelog, qa_report=qa_report)
        p.versions.append(ver)
        db.flush()
    res = scan_bytes(data)
    sha = sha256_hex(data)
    if res.status == "infected":  # rejected before anything is stored
        audit(db, None, "file.scan", "file", sha[:16], result="infected", signature=res.detail, scanner=res.scanner, filename=name, step="rejected_at_upload")
        db.commit()
        raise HTTPException(422, "Upload rejected: malware signature detected")
    # scanner failure -> file is kept in QUARANTINE ('pending'); it cannot be delivered or published until a rescan says clean
    status = {"clean": "clean", "unscanned": "unscanned", "error": "pending"}[res.status]
    try:
        key = get_storage().put(data)
    except Exception:  # noqa: BLE001 - storage outage: no DB row, clear error for the uploader
        raise HTTPException(503, "Storage is temporarily unavailable; nothing was saved. Please retry.")
    pages = None
    if name.lower().endswith(".pdf"):
        try:
            from pypdf import PdfReader
            pages = len(PdfReader(io.BytesIO(data)).pages)
        except Exception:
            pages = None
    f = m.ProductFile(version_id=ver.id, storage_key=key, filename=name, mime=mime, size_bytes=len(data), sha256=sha256_hex(data),
                      scan_status=status, scan_detail=(res.detail or None), scanned_at=datetime.now(timezone.utc) if res.status != "unscanned" else None, page_count=pages)
    db.add(f)
    db.flush()
    audit(db, None, "file.scan", "file", f.id, result=res.status, signature=res.detail, scanner=res.scanner, ms=res.ms, sha256=sha[:16], quarantined=status == "pending")
    p.current_version = version
    return f


def seller_content_change(p: m.Product, version: str | None = None) -> None:
    """A seller changing files or the cover follows the same rule as every other edit: moderated content cannot be swapped without a new review.
    Buyers keep receiving `live_version` (the last published one) until the new version is approved and published."""
    if p.status in ("pending_review", "archived"):
        raise HTTPException(409, f"Cannot edit a product in status {p.status}")
    if version is not None and version == p.live_version:
        raise HTTPException(409, f"Version {version} is already with your buyers. Upload the new file under a new version number.")
    if p.status in ("approved", "published"):
        p.status = "pending_review"


def delivered_version(p: m.Product) -> m.ProductVersion | None:
    """The version buyers download: the last published one, or the current one for products that were never published on their own."""
    want = p.live_version or p.current_version
    return next((v for v in reversed(p.versions) if v.version == want), None)


def go_live(db: Session, p: m.Product) -> None:
    """Fix the reviewed version (and, for a bundle, its items' versions) as the one buyers receive."""
    p.live_version = p.current_version
    if p.kind == "bundle":
        for it in db.query(m.Product).join(m.BundleItem, m.BundleItem.item_id == m.Product.id).filter(m.BundleItem.bundle_id == p.id):
            it.live_version = it.live_version or it.current_version


def bundle_blockers(db: Session, p: m.Product) -> list[str]:
    """A set cannot be sold while one of its titles is still blocked or has files that are not scanned clean."""
    out = []
    for it in db.query(m.Product).join(m.BundleItem, m.BundleItem.item_id == m.Product.id).filter(m.BundleItem.bundle_id == p.id).order_by(m.Product.id):
        out += [f"{it.title}: {b}" for b in (it.attributes or {}).get("publication_blockers") or []]
        v = delivered_version(it)
        if not v or not v.files:
            out.append(f"{it.title}: no files")
        elif settings.require_clean_scan and any(f.scan_status != "clean" for f in v.files):
            out.append(f"{it.title}: files not scanned clean")
    return out


def scan_or_reject(db: Session, data: bytes, what: str) -> None:
    """Covers/previews have no quarantine state: infected -> rejected; scanner failure -> rejected when clean scans are required."""
    res = scan_bytes(data)
    if res.status == "infected":
        audit(db, None, "file.scan", "file", sha256_hex(data)[:16], result="infected", signature=res.detail, what=what, step="rejected_at_upload")
        db.commit()
        raise HTTPException(422, "Upload rejected: malware signature detected")
    if res.status in ("error", "unscanned") and settings.require_clean_scan:
        raise HTTPException(503, f"{what} could not be scanned; try again later")


def set_cover(db: Session, p: m.Product, filename: str, data: bytes):
    name, mime = _checked(filename, data)
    if not mime.startswith("image/"):
        raise HTTPException(422, "Cover must be an image")
    scan_or_reject(db, data, "cover")
    p.cover_key = get_storage().put(data)


def make_pdf_sample(db: Session, p: m.Product, pages: int = 3) -> m.ProductPreview:
    """Secure PDF preview: re-writes the first N pages into a new PDF (original file is never exposed)."""
    from pypdf import PdfReader, PdfWriter
    cur = next((v for v in reversed(p.versions) if v.version == p.current_version), None)
    pdf = next((f for f in (cur.files if cur else []) if f.filename.lower().endswith(".pdf")), None)
    if not pdf:
        raise HTTPException(409, "No PDF file to sample")
    rd = PdfReader(io.BytesIO(get_storage().read(pdf.storage_key)))
    w = PdfWriter()
    for pg in rd.pages[:pages]:
        w.add_page(pg)
    buf = io.BytesIO()
    w.write(buf)
    pv = m.ProductPreview(product_id=p.id, storage_key=get_storage().put(buf.getvalue()), kind="pdf_sample")  # generated by us from an already-scanned file
    db.add(pv)
    db.flush()
    return pv


def submit(db: Session, p: m.Product):
    from .catalog import ready_to_submit
    if p.status not in ("draft", "rejected"):
        raise HTTPException(409, f"Cannot submit from status {p.status}")
    probs = ready_to_submit(p)
    if probs:
        raise HTTPException(422, {"not_ready": probs})
    p.status = "pending_review"
    p.rejection_reason = None


def transition(p: m.Product, new: str):
    if new not in TRANSITIONS.get(p.status, set()):
        raise HTTPException(409, f"Illegal transition {p.status} -> {new}")
    p.status = new
