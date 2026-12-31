from fastapi import APIRouter, Depends, HTTPException, Query, Request
from fastapi.responses import FileResponse
from sqlalchemy import func
from sqlalchemy.orm import Session

from .. import models as m
from ..db import get_db
from ..serializers import category_out, product_loads, product_out
from ..services.catalog import is_on_sale, on_sale, search_products
from ..storage import get_storage, serve_file

router = APIRouter(prefix="/api", tags=["catalog"])


@router.get("/categories")
def categories(db: Session = Depends(get_db)):
    from sqlalchemy.orm import selectinload
    counts = dict(db.query(m.Product.category_id, func.count(m.Product.id)).filter(on_sale()).group_by(m.Product.category_id).all())
    return [{**category_out(c), "product_count": counts.get(c.id, 0)} for c in db.query(m.Category).options(selectinload(m.Category.attributes)).filter_by(is_active=True).order_by(m.Category.sort_order)]


@router.get("/products")
def products(q: str | None = None, category: str | None = None, language: str | None = None, fmt: str | None = None,
             min_price: int | None = None, max_price: int | None = None, currency: str = "INR", sort: str = "new",
             featured: bool | None = None, free_sample: bool | None = None, shop: str | None = None, kind: str | None = None,
             limit: int = Query(24, ge=1, le=100), offset: int = Query(0, ge=0, le=100_000), country: str | None = Query(None, min_length=2, max_length=2), db: Session = Depends(get_db)):
    shop_id = None
    if shop:
        s = db.query(m.Shop).filter_by(slug=shop).first()
        if not s:
            return {"items": [], "total": 0}
        shop_id = s.id
    if sort in ("bestsellers", "trending"):
        # ranking derived from real paid order items only; counts are never exposed
        rows, total = search_products(db, q=q, category=category, language=language, fmt=fmt, min_price=min_price, max_price=max_price,
                                      currency=currency, featured=featured, free_sample=free_sample, shop_id=shop_id, kind=kind, limit=1000)
        cnt = dict(db.query(m.OrderItem.product_id, func.count(m.OrderItem.id)).join(m.Order).filter(m.Order.status.in_(["paid", "partially_refunded"])).group_by(m.OrderItem.product_id))
        if sort == "trending":
            from datetime import datetime, timedelta, timezone
            since = datetime.now(timezone.utc) - timedelta(days=30)
            cnt = dict(db.query(m.OrderItem.product_id, func.count(m.OrderItem.id)).join(m.Order).filter(m.Order.status.in_(["paid", "partially_refunded"]), m.Order.paid_at >= since).group_by(m.OrderItem.product_id))
        rows = [p for p in sorted(rows, key=lambda p: cnt.get(p.id, 0), reverse=True) if cnt.get(p.id, 0) > 0]
        return {"items": [product_out(db, p, country=country) for p in rows[offset:offset + limit]], "total": len(rows)}
    rows, total = search_products(db, q=q, category=category, language=language, fmt=fmt, min_price=min_price, max_price=max_price,
                                  currency=currency, sort=sort, featured=featured, free_sample=free_sample, shop_id=shop_id, kind=kind,
                                  limit=limit, offset=offset)
    return {"items": [product_out(db, p, country=country) for p in rows], "total": total}


@router.get("/products/{slug}")
def product_detail(slug: str, country: str | None = Query(None, min_length=2, max_length=2), db: Session = Depends(get_db)):
    p = db.query(m.Product).options(*product_loads()).filter(m.Product.slug == slug, on_sale()).first()
    if not p:
        raise HTTPException(404, "Product not found")
    out = product_out(db, p, detail=True, country=country)
    rel = db.query(m.Product).options(*product_loads()).filter(on_sale(), m.Product.category_id == p.category_id, m.Product.id != p.id).limit(6).all()
    out["related"] = [product_out(db, r, country=country) for r in rel]
    out["bundles_containing"] = [product_out(db, b, country=country) for b in db.query(m.Product).join(m.BundleItem, m.BundleItem.bundle_id == m.Product.id)
                                 .filter(m.BundleItem.item_id == p.id, on_sale())]
    return out


@router.get("/products/{slug}/reviews")
def reviews(slug: str, db: Session = Depends(get_db)):
    p = db.query(m.Product).filter(m.Product.slug == slug, on_sale()).first()
    if not p:
        raise HTTPException(404, "Product not found")
    return [{"rating": r.rating, "body": r.body, "seller_reply": r.seller_reply, "created_at": r.created_at, "verified_purchase": True}
            for r in db.query(m.Review).filter_by(product_id=p.id, status="visible").order_by(m.Review.id.desc())]


def _publicly_visible(db: Session, p: m.Product | None) -> bool:
    """Published products, plus items of a PUBLISHED bundle (their covers/samples are shown on the bundle page)."""
    if not p:
        return False
    if is_on_sale(p):
        return True
    return db.query(m.BundleItem).join(m.Product, m.Product.id == m.BundleItem.bundle_id).filter(m.BundleItem.item_id == p.id, on_sale()).first() is not None


@router.get("/products/{slug}/cover")
def cover(slug: str, db: Session = Depends(get_db)):
    p = db.query(m.Product).filter_by(slug=slug).first()
    if not _publicly_visible(db, p) or not p.cover_key:
        raise HTTPException(404)
    return serve_file(p.cover_key, headers={"X-Content-Type-Options": "nosniff", "Cache-Control": "public, max-age=3600"})


@router.get("/previews/{preview_id}")
def preview(preview_id: int, db: Session = Depends(get_db)):
    pv = db.get(m.ProductPreview, preview_id)
    p = db.get(m.Product, pv.product_id) if pv else None
    if not pv or not _publicly_visible(db, p):
        raise HTTPException(404)
    return serve_file(pv.storage_key, media_type="application/pdf" if pv.kind == "pdf_sample" else "image/png", headers={"X-Content-Type-Options": "nosniff"})


@router.get("/shops/{slug}")
def shop(slug: str, db: Session = Depends(get_db)):
    s = db.query(m.Shop).filter_by(slug=slug).first()
    if not s or s.seller.status != "active":
        raise HTTPException(404)
    return {"slug": s.slug, "name": s.name, "description": s.description, "has_logo": bool(s.logo_key), "has_banner": bool(s.banner_key)}


@router.get("/public-config")
def public_config():
    """Storefront-safe commercial settings (no secrets): refund summary, currencies, tax display, download link lifetime."""
    from ..services.bizconfig import cfg
    return {"refund_summary": cfg("refund.policy_summary"), "currencies": cfg("currency.supported"), "default_currency": cfg("currency.default"),
            "tax": {"enabled": cfg("tax.enabled"), "label": cfg("tax.label"), "rate_bps": cfg("tax.rate_bps") if cfg("tax.enabled") else 0, "inclusive": False},
            "download_link_minutes": max(1, cfg("download.link_ttl_seconds") // 60)}


@router.get("/home-content")
def home_content(db: Session = Depends(get_db)):
    """Admin-managed homepage copy (settings key 'home'): {"hero": {"en": {"kicker","title","sub"}, "hi": {...}}}. Empty = built-in defaults."""
    row = db.get(m.Setting, "home")
    return row.value if row else {}


@router.get("/featured")
def featured(db: Session = Depends(get_db)):
    """Homepage data: only real, published, admin-flagged content. Empty lists when there is none."""
    base = lambda: db.query(m.Product).options(*product_loads()).filter(on_sale())  # noqa: E731
    f = base().filter_by(is_featured=True).limit(12).all()
    n = base().order_by(m.Product.published_at.desc().nullslast()).limit(12).all()
    b = base().filter_by(kind="bundle").limit(8).all()
    sh = db.query(m.Shop).filter_by(is_featured=True).limit(8).all()
    return {"featured": [product_out(db, p) for p in f], "new": [product_out(db, p) for p in n], "bundles": [product_out(db, p) for p in b],
            "creators": [{"slug": s.slug, "name": s.name} for s in sh if s.seller.status == "active"]}


@router.get("/recommendations/{slug}")
def recommendations(slug: str, db: Session = Depends(get_db)):
    """'Bought together' from real paid orders; falls back to same-category products."""
    p = db.query(m.Product).filter(m.Product.slug == slug, on_sale()).first()
    if not p:
        raise HTTPException(404)
    oi = m.OrderItem
    orders = [o for (o,) in db.query(oi.order_id).join(m.Order).filter(oi.product_id == p.id, m.Order.status.in_(["paid", "partially_refunded"]))]
    co = {}
    if orders:
        for pid, c in db.query(oi.product_id, func.count(oi.id)).filter(oi.order_id.in_(orders), oi.product_id != p.id).group_by(oi.product_id):
            co[pid] = c
    ids = sorted(co, key=co.get, reverse=True)[:6]
    items = [x for x in (db.get(m.Product, i) for i in ids) if is_on_sale(x)]
    basis = "co_purchase"
    if not items:
        items = db.query(m.Product).filter(on_sale(), m.Product.category_id == p.category_id, m.Product.id != p.id).limit(6).all()
        basis = "same_category"
    return {"basis": basis, "items": [product_out(db, x) for x in items]}


@router.get("/shops/{slug}/{asset}")
def shop_asset(slug: str, asset: str, db: Session = Depends(get_db)):
    s = db.query(m.Shop).filter_by(slug=slug).first()
    key = {"logo": s.logo_key if s else None, "banner": s.banner_key if s else None}.get(asset)
    if not s or s.seller.status != "active" or not key:
        raise HTTPException(404)
    return serve_file(key, headers={"X-Content-Type-Options": "nosniff", "Cache-Control": "public, max-age=300"})
