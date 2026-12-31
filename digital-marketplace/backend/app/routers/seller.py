from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from pydantic import AwareDatetime, BaseModel, Field
from sqlalchemy import func
from sqlalchemy.orm import Session

from .. import models as m
from ..audit import audit
from ..db import get_db
from ..deps import active_shop, current_user, read_upload, require_seller, upload_slot
from ..serializers import product_out
from ..services import commerce, products as ps
from ..services.catalog import slugify

router = APIRouter(prefix="/api/seller", tags=["seller"])
IMAGE_LIMIT = 5 * 1024 * 1024


class SellerIn(BaseModel):
    legal_name: str = Field(min_length=2, max_length=200)
    country: str = "IN"


@router.post("/register", status_code=201)
def register(body: SellerIn, user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    if db.query(m.Seller).filter_by(user_id=user.id).first():
        raise HTTPException(409, "Already a seller")
    if user.role != "customer":
        raise HTTPException(403, "Staff accounts cannot be sellers")
    s = m.Seller(user_id=user.id, legal_name=body.legal_name, country=body.country.upper())
    db.add(s)
    user.role = "seller"
    audit(db, user.id, "seller.register", "seller", None)
    db.commit()
    from .. import emails
    emails.seller_registered(user, body.legal_name)
    return {"id": s.id, "status": s.status, "kyc_status": s.kyc_status}


@router.get("/me")
def me(seller: m.Seller = Depends(require_seller)):
    return {"id": seller.id, "status": seller.status, "kyc_status": seller.kyc_status, "payout_account_ref": seller.payout_account_ref,
            "shop": {"slug": seller.shop.slug, "name": seller.shop.name} if seller.shop else None}


@router.post("/kyc")
def kyc(body: dict, seller: m.Seller = Depends(require_seller), db: Session = Depends(get_db)):
    allowed = {k: str(v).strip()[:200] for k, v in body.items() if k in ("pan_last4", "gstin", "address", "id_document_ref") and str(v or "").strip()}
    if not allowed:
        raise HTTPException(422, "Enter at least one identity detail")
    seller.kyc_data, seller.kyc_status = allowed, "submitted"
    if seller.status == "rejected":  # corrected details put the application back in the admin queue
        seller.status = "pending"
    db.commit()
    return {"kyc_status": seller.kyc_status}


class ShopIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str = ""


@router.post("/shop", status_code=201)
def create_shop(body: ShopIn, seller: m.Seller = Depends(require_seller), db: Session = Depends(get_db)):
    if seller.shop:
        raise HTTPException(409, "Shop exists")
    slug, n = slugify(body.name), 1
    while db.query(m.Shop).filter_by(slug=slug).first():
        n += 1
        slug = f"{slugify(body.name)}-{n}"
    sh = m.Shop(seller_id=seller.id, slug=slug, name=body.name, description=body.description)
    db.add(sh)
    db.commit()
    return {"slug": sh.slug}


def _own(db: Session, shop: m.Shop, pid: int) -> m.Product:
    p = db.query(m.Product).filter_by(id=pid, shop_id=shop.id).first()
    if not p:
        raise HTTPException(404, "Product not found")  # same response for foreign and missing ids
    return p


@router.get("/products")
def my_products(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    return [{**product_out(db, p), "rejection_reason": p.rejection_reason if p.status == "rejected" else None} for p in db.query(m.Product).filter_by(shop_id=shop.id).order_by(m.Product.id.desc())]


@router.post("/products", status_code=201)
def create(body: ps.ProductIn, shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    p = ps.create_product(db, body, shop.id, "seller")
    db.commit()
    return product_out(db, p, detail=True)


@router.patch("/products/{pid}")
def edit(pid: int, body: ps.ProductPatch, shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    p = ps.patch_product(db, _own(db, shop, pid), body)
    db.commit()
    return product_out(db, p, detail=True)


@router.post("/products/{pid}/files", status_code=201)
def upload(pid: int, version: str = Form("1.0"), changelog: str = Form(""), file: UploadFile = File(...),
                 shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db), _slot=Depends(upload_slot)):
    p = _own(db, shop, pid)
    ps.seller_content_change(p, version)
    f = ps.add_file(db, p, file.filename or "", read_upload(file), version, changelog)
    db.commit()
    return {"file_id": f.id, "sha256": f.sha256, "scan_status": f.scan_status, "version": version, "status": p.status}


@router.post("/products/{pid}/cover")
def cover(pid: int, file: UploadFile = File(...), shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db), _slot=Depends(upload_slot)):
    p = _own(db, shop, pid)
    ps.seller_content_change(p)
    ps.set_cover(db, p, file.filename or "", read_upload(file, IMAGE_LIMIT))
    db.commit()
    return {"ok": True}


@router.post("/products/{pid}/submit")
def submit(pid: int, shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    p = _own(db, shop, pid)
    ps.submit(db, p)
    audit(db, shop.seller.user_id, "product.submit", "product", p.id)
    db.commit()
    return {"status": p.status}


class CouponIn(BaseModel):
    code: str = Field(min_length=3, max_length=40)
    kind: str
    value: int = Field(gt=0)
    currency: str | None = None
    max_uses: int | None = None


@router.post("/coupons", status_code=201)
def coupon(body: CouponIn, shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    if body.kind not in ("percent", "fixed") or (body.kind == "percent" and body.value > 10000) or (body.kind == "fixed" and not body.currency):
        raise HTTPException(400, "Invalid coupon")
    if db.query(m.Coupon).filter(func.lower(m.Coupon.code) == body.code.lower()).first():
        raise HTTPException(409, "Code taken")
    c = m.Coupon(code=body.code.upper(), shop_id=shop.id, kind=body.kind, value=body.value, currency=body.currency, max_uses=body.max_uses)
    db.add(c)
    db.commit()
    return {"id": c.id}


@router.get("/orders")
def orders(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    """Only this shop's line items; no buyer email/PII is exposed."""
    rows = (db.query(m.OrderItem, m.Order).join(m.Order).filter(m.OrderItem.shop_id == shop.id, m.Order.status.in_(["paid", "partially_refunded", "refunded"]))
            .order_by(m.Order.id.desc()))
    return [{"order_number": o.number, "status": o.status, "product": i.title_snapshot, "net_minor": i.net_minor,
             "commission_minor": i.commission_minor, "seller_net_minor": i.seller_net_minor, "refunded_minor": i.refunded_minor,
             "currency": o.currency, "created_at": o.created_at} for i, o in rows]


@router.get("/analytics")
def analytics(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    L = m.LedgerEntry
    out = {}
    for cur, in db.query(L.currency).filter(L.shop_id == shop.id).distinct():
        def s(acct, typ=None):
            q = db.query(func.coalesce(func.sum(L.amount_minor), 0)).filter(L.shop_id == shop.id, L.currency == cur, L.account == acct)
            if typ:
                q = q.filter(L.entry_type == typ)
            return int(q.scalar())
        gross = -(s("platform_commission", "sale") + s("seller_payable", "sale"))
        refunds = s("platform_commission", "refund") + s("seller_payable", "refund")
        out[cur] = {"gross_sales_minor": gross, "refunds_minor": refunds, "platform_commission_minor": -s("platform_commission"),
                    "net_earnings_minor": -(s("seller_payable", "sale") + s("seller_payable", "refund")),
                    "unsettled_minor": commerce.seller_balance(db, shop.id, cur)}
    dl = db.query(func.count(m.DownloadLog.id)).join(m.Entitlement, m.Entitlement.id == m.DownloadLog.entitlement_id).join(
        m.Product, m.Product.id == m.Entitlement.product_id).filter(m.Product.shop_id == shop.id, m.DownloadLog.result == "ok").scalar()
    per = (db.query(m.Product.id, m.Product.title, func.count(m.DownloadLog.id)).join(m.Entitlement, m.Entitlement.product_id == m.Product.id)
           .join(m.DownloadLog, m.DownloadLog.entitlement_id == m.Entitlement.id).filter(m.Product.shop_id == shop.id, m.DownloadLog.result == "ok")
           .group_by(m.Product.id, m.Product.title).all())
    return {"by_currency": out, "downloads": dl, "downloads_by_product": [{"product_id": i, "title": t, "downloads": c} for i, t, c in per]}


@router.get("/settlements")
def settlements(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    return [{"id": s.id, "currency": s.currency, "amount_minor": s.amount_minor, "status": s.status, "sandbox": s.is_sandbox, "created_at": s.created_at}
            for s in db.query(m.Settlement).filter_by(shop_id=shop.id).order_by(m.Settlement.id.desc())]


@router.get("/reviews")
def reviews(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    rows = db.query(m.Review).join(m.Product).filter(m.Product.shop_id == shop.id).all()
    return [{"id": r.id, "product_id": r.product_id, "product": db.get(m.Product, r.product_id).title, "rating": r.rating, "body": r.body, "seller_reply": r.seller_reply} for r in rows]


@router.post("/reviews/{rid}/reply")
def reply(rid: int, body: dict, shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    r = db.query(m.Review).join(m.Product).filter(m.Review.id == rid, m.Product.shop_id == shop.id).first()
    if not r:
        raise HTTPException(404)
    r.seller_reply = str(body.get("reply", ""))[:2000]
    db.commit()
    return {"ok": True}


@router.get("/notifications")
def notifications(user: m.User = Depends(current_user), db: Session = Depends(get_db)):
    return [{"kind": n.kind, "message": n.message, "created_at": n.created_at} for n in
            db.query(m.Notification).filter_by(user_id=user.id).order_by(m.Notification.id.desc()).limit(50)]


@router.get("/tickets")
def tickets(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    return [{"id": t.id, "subject": t.subject, "kind": t.kind, "status": t.status} for t in db.query(m.SupportTicket).filter_by(shop_id=shop.id)]


class CampaignIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    percent_bps: int = Field(ge=1, le=9500)
    starts_at: AwareDatetime
    ends_at: AwareDatetime
    product_ids: list[int] = []  # empty = all of this shop's products


@router.post("/campaigns", status_code=201)
def campaign(body: CampaignIn, shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    if body.ends_at <= body.starts_at:
        raise HTTPException(400, "ends_at must be after starts_at")
    for pid in body.product_ids:
        _own(db, shop, pid)
    c = m.Campaign(shop_id=shop.id, name=body.name, percent_bps=body.percent_bps, starts_at=body.starts_at, ends_at=body.ends_at)
    c.items = [m.CampaignProduct(product_id=i) for i in body.product_ids]
    db.add(c)
    db.commit()
    return {"id": c.id}


@router.get("/campaigns")
def campaigns(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    return [{"id": c.id, "name": c.name, "percent_bps": c.percent_bps, "starts_at": c.starts_at, "ends_at": c.ends_at, "is_active": c.is_active}
            for c in db.query(m.Campaign).filter_by(shop_id=shop.id)]


@router.post("/campaigns/{cid}/stop")
def campaign_stop(cid: int, shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    c = db.query(m.Campaign).filter_by(id=cid, shop_id=shop.id).first()
    if not c:
        raise HTTPException(404)
    c.is_active = False
    db.commit()
    return {"ok": True}


# ---------------- shop branding ----------------
def _brand(db: Session, shop: m.Shop, file: UploadFile, field: str):
    from ..services.products import scan_or_reject
    from ..storage import UploadError, get_storage, validate_upload
    data = read_upload(file, IMAGE_LIMIT)
    try:
        _, mime = validate_upload(file.filename or "", data)
    except UploadError as e:
        raise HTTPException(422, str(e))
    if not mime.startswith("image/"):
        raise HTTPException(422, "Image required (max 5 MB)")
    scan_or_reject(db, data, "shop image")
    old = getattr(shop, field)
    setattr(shop, field, get_storage().put(data))
    if old:
        get_storage().delete(old)
    db.commit()
    return {"ok": True}


@router.post("/shop/logo")
def shop_logo(file: UploadFile = File(...), _slot=Depends(upload_slot), shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    return _brand(db, shop, file, "logo_key")


@router.post("/shop/banner")
def shop_banner(file: UploadFile = File(...), _slot=Depends(upload_slot), shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    return _brand(db, shop, file, "banner_key")


# ---------------- bulk upload (zip with manifest.csv) ----------------
MAX_BULK_ENTRIES, MAX_BULK_ROWS = 200, 50


@router.post("/products/bulk")
def bulk_upload(file: UploadFile = File(...), _slot=Depends(upload_slot), version: str = Form("1.0"), shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    """ZIP containing manifest.csv (title,description,category_slug,price_inr,price_usd,filename) plus the referenced files.
    Every row becomes a DRAFT product; rows are independent and reported individually."""
    import csv
    import io
    import zipfile
    import zlib

    from ..config import settings
    raw = read_upload(file)
    try:
        zf = zipfile.ZipFile(io.BytesIO(raw))
    except zipfile.BadZipFile:
        raise HTTPException(422, "Not a valid ZIP file")
    infos = zf.infolist()
    if len(infos) > MAX_BULK_ENTRIES or sum(i.file_size for i in infos) > settings.max_upload_bytes * 2:
        raise HTTPException(422, "ZIP too large or too many entries")  # zip-bomb guard (declared sizes) + entry cap
    by_name = {i.filename: i for i in infos if not i.is_dir()}
    if any(i.file_size > settings.max_upload_bytes for i in infos):
        raise HTTPException(422, "A file in the ZIP exceeds the upload limit")
    if "manifest.csv" in by_name and by_name["manifest.csv"].file_size > 1024 * 1024:
        raise HTTPException(422, "manifest.csv is too large")
    names = set(by_name)
    if any(n.startswith("/") or ".." in n.split("/") or "\\" in n for n in names):
        raise HTTPException(422, "Unsafe path in ZIP")
    if "manifest.csv" not in names:
        raise HTTPException(422, "manifest.csv missing")
    rows = list(csv.DictReader(io.StringIO(zf.read("manifest.csv").decode("utf-8-sig"))))
    if not rows or len(rows) > MAX_BULK_ROWS:
        raise HTTPException(422, f"manifest must have 1-{MAX_BULK_ROWS} rows")
    results = []
    for n, row in enumerate(rows, start=2):
        try:
            cat = db.query(m.Category).filter_by(slug=(row.get("category_slug") or "").strip()).first()
            if not cat:
                raise HTTPException(422, "unknown category_slug")
            prices = []
            for cur, col in (("INR", "price_inr"), ("USD", "price_usd")):
                if (row.get(col) or "").strip():
                    from decimal import Decimal, InvalidOperation
                    try:
                        prices.append(ps.PriceIn(currency=cur, amount_minor=int(Decimal(row[col].strip()) * 100)))
                    except (InvalidOperation, ValueError):
                        raise HTTPException(422, f"bad {col}")
            fname = (row.get("filename") or "").strip()
            if fname not in names:
                raise HTTPException(422, f"file '{fname}' not in ZIP")
            with db.begin_nested():
                p = ps.create_product(db, ps.ProductIn(title=(row.get("title") or "").strip(), description=row.get("description") or "",
                                                       category_id=cat.id, prices=prices), shop.id, "seller")
                try:
                    data = zf.read(by_name[fname])  # size already bounded by the declared-size check above (CPython never reads past it)
                except (zipfile.BadZipFile, zlib.error):
                    raise HTTPException(422, "corrupt file in ZIP")
                ps.add_file(db, p, fname.rsplit("/", 1)[-1], data, version)
            results.append({"row": n, "product_id": p.id, "status": "created"})
        except HTTPException as e:
            results.append({"row": n, "status": "error", "error": e.detail if isinstance(e.detail, str) else str(e.detail)})
        except Exception as e:  # pydantic validation etc.
            results.append({"row": n, "status": "error", "error": type(e).__name__})
    db.commit()
    return {"results": results, "created": sum(r["status"] == "created" for r in results)}
