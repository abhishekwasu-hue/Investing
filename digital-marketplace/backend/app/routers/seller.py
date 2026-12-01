from datetime import datetime

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from pydantic import BaseModel, Field
from sqlalchemy import func
from sqlalchemy.orm import Session

from .. import models as m
from ..audit import audit
from ..db import get_db
from ..deps import active_shop, current_user, require_seller
from ..serializers import product_out
from ..services import commerce, products as ps
from ..services.catalog import slugify

router = APIRouter(prefix="/api/seller", tags=["seller"])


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
    return {"id": s.id, "status": s.status, "kyc_status": s.kyc_status}


@router.get("/me")
def me(seller: m.Seller = Depends(require_seller)):
    return {"id": seller.id, "status": seller.status, "kyc_status": seller.kyc_status, "payout_account_ref": seller.payout_account_ref,
            "shop": {"slug": seller.shop.slug, "name": seller.shop.name} if seller.shop else None}


@router.post("/kyc")
def kyc(body: dict, seller: m.Seller = Depends(require_seller), db: Session = Depends(get_db)):
    allowed = {k: str(v)[:200] for k, v in body.items() if k in ("pan_last4", "gstin", "address", "id_document_ref")}
    seller.kyc_data, seller.kyc_status = allowed, "submitted"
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
    return [product_out(db, p) for p in db.query(m.Product).filter_by(shop_id=shop.id).order_by(m.Product.id.desc())]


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
async def upload(pid: int, version: str = Form("1.0"), changelog: str = Form(""), file: UploadFile = File(...),
                 shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    p = _own(db, shop, pid)
    data = await file.read()
    f = ps.add_file(db, p, file.filename or "", data, version, changelog)
    db.commit()
    return {"file_id": f.id, "sha256": f.sha256, "scan_status": f.scan_status, "version": version}


@router.post("/products/{pid}/cover")
async def cover(pid: int, file: UploadFile = File(...), shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    p = _own(db, shop, pid)
    ps.set_cover(db, p, file.filename or "", await file.read())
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
    rows = (db.query(m.OrderItem, m.Order).join(m.Order).filter(m.OrderItem.shop_id == shop.id, m.Order.status != "pending")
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
    return {"by_currency": out, "downloads": dl}


@router.get("/settlements")
def settlements(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    return [{"id": s.id, "currency": s.currency, "amount_minor": s.amount_minor, "status": s.status, "sandbox": s.is_sandbox, "created_at": s.created_at}
            for s in db.query(m.Settlement).filter_by(shop_id=shop.id).order_by(m.Settlement.id.desc())]


@router.get("/reviews")
def reviews(shop: m.Shop = Depends(active_shop), db: Session = Depends(get_db)):
    rows = db.query(m.Review).join(m.Product).filter(m.Product.shop_id == shop.id).all()
    return [{"id": r.id, "product_id": r.product_id, "rating": r.rating, "body": r.body, "seller_reply": r.seller_reply} for r in rows]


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
    starts_at: datetime
    ends_at: datetime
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
