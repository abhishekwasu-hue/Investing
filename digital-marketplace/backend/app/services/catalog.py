import re

from fastapi import HTTPException
from sqlalchemy import or_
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
    if not p.versions or not any(v.files for v in p.versions):
        problems.append("at least one product file is required")
    if not p.description.strip():
        problems.append("description is required")
    if p.category_id is None:
        problems.append("category is required")
    return problems


def search_products(db: Session, *, q=None, category=None, language=None, fmt=None, min_price=None, max_price=None,
                    currency="INR", sort="new", featured=None, free_sample=None, shop_id=None, kind=None, limit=24, offset=0):
    qs = db.query(m.Product).filter(m.Product.status == "published")
    if q:
        if db.bind.dialect.name == "postgresql":
            from sqlalchemy import func
            vec = func.to_tsvector("simple", m.Product.title + " " + m.Product.description + " " + m.Product.author)
            like = f"%{q}%"
            qs = qs.filter(or_(vec.op("@@")(func.plainto_tsquery("simple", q)), m.Product.title.ilike(like)))
        else:
            like = f"%{q}%"
            qs = qs.filter(or_(m.Product.title.ilike(like), m.Product.description.ilike(like)))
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
    if sort == "price_asc" or sort == "price_desc":
        sub = {pp.product_id: pp.amount_minor for pp in db.query(m.ProductPrice).filter_by(currency=currency, license_kind="personal")}
        rows = sorted(qs.all(), key=lambda p: sub.get(p.id, 10**15), reverse=(sort == "price_desc"))[offset:offset + limit]
        return rows, total
    qs = qs.order_by(m.Product.published_at.desc().nullslast(), m.Product.id.desc())
    return qs.offset(offset).limit(limit).all(), total
