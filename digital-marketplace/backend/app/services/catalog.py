import re

from fastapi import HTTPException
from sqlalchemy import and_, func, literal_column, or_
from sqlalchemy.orm import Session

from .. import models as m


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:120] or "item"


def unique_slug(db: Session, title: str) -> str:
    base = slugify(title)
    slug, n = base, 1
    while db.query(m.Product).filter_by(slug=slug).first():
        n += 1
        slug = f"{base}-{n}"
    return slug


def validate_attributes(db: Session, category_id: int | None, attrs: dict) -> None:
    if category_id is None:
        return
    cat = db.get(m.Category, category_id)
    if not cat:
        raise HTTPException(400, "Unknown category")
    defs = {a.key: a for a in cat.attributes}
    for k, a in defs.items():
        if a.required and k not in attrs:
            raise HTTPException(422, f"Attribute '{k}' is required for this category")
    for k, v in attrs.items():
        a = defs.get(k)
        if not a:
            continue
        if a.type == "number" and not isinstance(v, (int, float)):
            raise HTTPException(422, f"Attribute '{k}' must be a number")
        if a.type == "select" and v not in a.options:
            raise HTTPException(422, f"Attribute '{k}' must be one of {a.options}")


def ready_to_submit(p: m.Product) -> list[str]:
    problems = []
    if not p.prices:
        problems.append("at least one price is required")
    if p.kind == "bundle":
        from sqlalchemy.orm import object_session
        if not object_session(p).query(m.BundleItem).filter_by(bundle_id=p.id).count():
            problems.append("a bundle needs at least one item")
    elif not p.versions or not any(v.files for v in p.versions):
        problems.append("at least one product file is required")
    from ..config import settings
    if settings.require_clean_scan:
        cur = next((v for v in reversed(p.versions) if v.version == p.current_version), None)
        bad = [f"{f.filename} ({f.scan_status})" for f in (cur.files if cur else []) if f.scan_status != "clean"]
        if bad:
            problems.append("files not scanned clean: " + ", ".join(bad))
    if not p.description.strip():
        problems.append("description is required")
    if p.category_id is None:
        problems.append("category is required")
    return problems


def on_sale():
    """SQL condition for everything shoppers can see: published, and (for seller products) the seller's account is active."""
    return and_(m.Product.status == "published", or_(m.Product.shop_id.is_(None), m.Product.shop.has(m.Shop.seller.has(m.Seller.status == "active"))))


def is_on_sale(p: m.Product | None) -> bool:
    return bool(p and p.status == "published" and (p.shop_id is None or p.shop.seller.status == "active"))


FTS = func.to_tsvector(literal_column("'simple'"), func.coalesce(m.Product.title, "") + " " + func.coalesce(m.Product.description, "") + " " + func.coalesce(m.Product.author, ""))


def search_products(db: Session, *, q=None, category=None, language=None, fmt=None, min_price=None, max_price=None,
                    currency="INR", sort="new", featured=None, free_sample=None, shop_id=None, kind=None, limit=24, offset=0):
    from ..serializers import product_loads
    qs = db.query(m.Product).options(*product_loads()).filter(on_sale())
    if q:
        toks = re.findall(r"\w+", q, flags=re.UNICODE)[:8]
        if not toks:
            return [], 0
        # prefix match on every token; expression matches the GIN index created in migration 0003
        tsq = " & ".join(f"{t}:*" for t in toks)
        qs = qs.filter(FTS.op("@@")(func.to_tsquery("simple", tsq)))
    if category:
        cat = db.query(m.Category).filter_by(slug=category).first()
        if not cat:
            return [], 0
        ids = [cat.id] + [c.id for c in db.query(m.Category).filter_by(parent_id=cat.id)]
        qs = qs.filter(m.Product.category_id.in_(ids))
    if language:
        qs = qs.filter(m.Product.language == language)
    if featured is not None:
        qs = qs.filter(m.Product.is_featured == featured)
    if free_sample:
        qs = qs.filter(m.Product.is_free_sample.is_(True))
    if shop_id:
        qs = qs.filter(m.Product.shop_id == shop_id)
    if kind:
        qs = qs.filter(m.Product.kind == kind)
    if min_price is not None or max_price is not None:
        sub = db.query(m.ProductPrice.product_id).filter(m.ProductPrice.currency == currency, m.ProductPrice.license_kind == "personal")
        if min_price is not None:
            sub = sub.filter(m.ProductPrice.amount_minor >= min_price)
        if max_price is not None:
            sub = sub.filter(m.ProductPrice.amount_minor <= max_price)
        qs = qs.filter(m.Product.id.in_(sub))
    if fmt:
        sub = (db.query(m.ProductVersion.product_id).join(m.ProductFile, m.ProductFile.version_id == m.ProductVersion.id)
               .filter(m.ProductFile.filename.ilike(f"%.{fmt}")))
        qs = qs.filter(m.Product.id.in_(sub))
    total = qs.count()
    if sort in ("price_asc", "price_desc"):
        pp = (db.query(m.ProductPrice.product_id.label("pid"), m.ProductPrice.amount_minor.label("amt"))
              .filter(m.ProductPrice.currency == currency, m.ProductPrice.license_kind == "personal").subquery())
        qs = qs.outerjoin(pp, pp.c.pid == m.Product.id)
        col = pp.c.amt.asc().nullslast() if sort == "price_asc" else pp.c.amt.desc().nullslast()
        return qs.order_by(col, m.Product.id).offset(offset).limit(limit).all(), total
    if sort == "rating":  # highest average of visible, verified-purchase reviews first; unrated products last
        rv = (db.query(m.Review.product_id.label("pid"), func.avg(m.Review.rating).label("avg"), func.count(m.Review.id).label("n"))
              .filter(m.Review.status == "visible").group_by(m.Review.product_id).subquery())
        qs = qs.outerjoin(rv, rv.c.pid == m.Product.id)
        return qs.order_by(rv.c.avg.desc().nullslast(), rv.c.n.desc().nullslast(), m.Product.id).offset(offset).limit(limit).all(), total
    qs = qs.order_by(m.Product.published_at.desc().nullslast(), m.Product.id.desc())
    return qs.offset(offset).limit(limit).all(), total
