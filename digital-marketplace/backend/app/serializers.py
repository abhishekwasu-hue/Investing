from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload, selectinload

from . import models as m


def _bundle_items(db: Session, bundle: m.Product) -> list[dict]:
    out = []
    for b in db.query(m.BundleItem).filter_by(bundle_id=bundle.id).order_by(m.BundleItem.item_id):
        it = db.get(m.Product, b.item_id)
        cur = next((v for v in reversed(it.versions) if v.version == it.current_version), None)
        pages = max([f.page_count or 0 for f in (cur.files if cur else []) if f.filename.lower().endswith(".pdf")] or [0])
        formats = sorted({f.filename.rsplit(".", 1)[-1].upper() for f in (cur.files if cur else []) if "." in f.filename})
        size_mb = round(sum(f.size_bytes for f in (cur.files if cur else [])) / 1048576, 1)
        out.append({"id": it.id, "slug": it.slug, "title": it.title, "author": it.author, "has_cover": bool(it.cover_key), "pages": pages or None, "formats": formats, "size_mb": size_mb,
                    "sample_preview_id": next((pv.id for pv in it.previews if pv.kind == "pdf_sample"), None)})
    return out


def _prices(db: Session, p: m.Product, country: str | None = None) -> list[dict]:
    """Prices with any active campaign applied; the pre-campaign amount is exposed as compare_at_minor."""
    from .money import apply_bps
    from .services.commerce import campaign_bps
    bps = campaign_bps(db, p)
    out = []
    chosen = {}
    for x in p.prices:  # country-specific rows override the default for that (currency, licence)
        k = (x.currency, x.license_kind)
        if x.country is None and k not in chosen:
            chosen[k] = x
        elif country and x.country == country.upper():
            chosen[k] = x
    for x in chosen.values():
        amt, cmp_ = x.amount_minor, x.compare_at_minor
        if bps:
            cmp_, amt = x.amount_minor, x.amount_minor - apply_bps(x.amount_minor, bps)
        out.append({"currency": x.currency, "license_kind": x.license_kind, "amount_minor": amt, "compare_at_minor": cmp_})
    return out


def product_loads():
    """Eager loading for catalogue queries (avoids ~3 lazy queries per product)."""
    return (selectinload(m.Product.prices), joinedload(m.Product.category), joinedload(m.Product.shop))


INTERNAL_ATTRS = {"publication_blockers"}  # workflow data: never shown to shoppers


def product_out(db: Session, p: m.Product, detail: bool = False, country: str | None = None, internal: bool = False) -> dict:
    d = {
        "id": p.id, "slug": p.slug, "title": p.title, "author": p.author, "language": p.language, "kind": p.kind,
        "category": ({"slug": p.category.slug, "names": p.category.names} if p.category else None),
        "shop": ({"slug": p.shop.slug, "name": p.shop.name} if p.shop else None),
        "prices": _prices(db, p, country),
        "is_featured": p.is_featured, "is_free_sample": p.is_free_sample, "has_cover": bool(p.cover_key),
        "version": p.current_version, "status": p.status,
    }
    if p.kind == "bundle":  # covers of the first titles, for collage presentation (public once the bundle is published)
        d["cover_slugs"] = [it.slug for it in (db.get(m.Product, b.item_id) for b in db.query(m.BundleItem).filter_by(bundle_id=p.id).order_by(m.BundleItem.item_id).limit(10)) if it and it.cover_key][:6]
    if detail:
        cur = next((v for v in reversed(p.versions) if v.version == p.current_version), None)
        rv = db.query(func.count(m.Review.id), func.avg(m.Review.rating)).filter_by(product_id=p.id, status="visible").one()
        d.update({
            "description": p.description, "keywords": p.keywords,
            "attributes": p.attributes if internal else {k: v for k, v in (p.attributes or {}).items() if k not in INTERNAL_ATTRS}, "translations": p.translations,
            "ai_declaration": p.ai_declaration, "source": p.source,
            "files": [{"filename": f.filename, "size_bytes": f.size_bytes, "mime": f.mime, "page_count": f.page_count}
                      for f in (cur.files if cur else [])],
            "previews": [{"id": x.id, "kind": x.kind} for x in p.previews],
            "bundle_items": _bundle_items(db, p) if p.kind == "bundle" else [],
            "review_count": rv[0], "avg_rating": round(float(rv[1]), 2) if rv[1] is not None else None,
        })
    return d


def category_out(c: m.Category) -> dict:
    return {"id": c.id, "slug": c.slug, "parent_id": c.parent_id, "names": c.names, "supported_formats": c.supported_formats,
            "is_active": c.is_active, "attributes": [{"key": a.key, "labels": a.labels, "type": a.type, "options": a.options,
                                                      "required": a.required, "filterable": a.filterable} for a in c.attributes]}
