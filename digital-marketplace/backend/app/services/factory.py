"""AI Digital Product Factory import adapter (contract v1). Imports create DRAFT listings only; never publishes."""
import hashlib
import json
from pathlib import Path
from typing import Callable

from sqlalchemy.orm import Session

from .. import models as m
from ..audit import audit
from . import products as ps
from .catalog import unique_slug

REQUIRED = ["schema_version", "factory_product_id", "version", "title", "author", "description", "category_slug", "language",
            "files", "qa_report", "declarations", "approval_status"]
Loader = Callable[[str], bytes]


class ImportRejected(Exception):
    def __init__(self, messages: list[str]):
        self.messages = messages


def manifest_hash(manifest: dict) -> str:
    return hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()


def dir_loader(root: str) -> Loader:
    base = Path(root).resolve()

    def load(name: str) -> bytes:
        p = (base / name).resolve()
        if base not in p.parents or not p.is_file():  # path-traversal safe
            raise ImportRejected([f"file '{name}' missing or outside export directory"])
        return p.read_bytes()
    return load


def validate_manifest(db: Session, mf: dict) -> list[str]:
    errs = [f"missing field: {k}" for k in REQUIRED if k not in mf or mf[k] in (None, "", [])]
    if errs:
        return errs
    if str(mf["schema_version"]) != "1":
        errs.append("unsupported schema_version")
    if mf["approval_status"] != "approved":
        errs.append("factory approval_status must be 'approved' (owner approval required before import)")
    if not (mf["qa_report"] or {}).get("passed") is True:
        errs.append("quality assurance report must have passed=true")
    d = mf["declarations"] or {}
    if d.get("copyright_original") is not True:
        errs.append("declarations.copyright_original must be true")
    if "ai_assisted" not in d:
        errs.append("declarations.ai_assisted must be stated")
    if not db.query(m.Category).filter_by(slug=mf["category_slug"]).first():
        errs.append(f"unknown category_slug {mf['category_slug']}")
    for cur, amt in (mf.get("proposed_prices") or {}).items():
        if not isinstance(amt, int) or amt < 0:
            errs.append(f"proposed price for {cur} must be a non-negative integer in minor units")
    return errs


def import_package(db: Session, mf: dict, load: Loader, actor_id: int | None) -> dict:
    fid, ver = str(mf.get("factory_product_id", "")), str(mf.get("version", ""))
    h = manifest_hash(mf)
    prev = db.query(m.FactoryImport).filter_by(factory_product_id=fid, version=ver).first()
    if prev:
        if prev.manifest_sha256 == h and prev.status == "imported":
            return {"result": "duplicate", "product_id": prev.product_id}
        if prev.status == "imported":
            raise ImportRejected(["this version was already imported with different content; bump the version"])
        db.delete(prev)  # a previously rejected attempt can be retried
        db.flush()
    errs = validate_manifest(db, mf)
    if errs:
        db.add(m.FactoryImport(factory_product_id=fid or "?", version=ver or "?", manifest_sha256=h, status="rejected", messages=errs))
        audit(db, actor_id, "factory.import_rejected", "factory_product", fid, errors=errs)
        db.commit()
        raise ImportRejected(errs)
    blobs = {n: load(n) for n in [*mf["files"], *([mf["cover"]] if mf.get("cover") else []), *mf.get("previews", [])]}
    p = db.query(m.Product).filter_by(factory_product_id=fid).first()
    created = p is None
    if created:
        cat = db.query(m.Category).filter_by(slug=mf["category_slug"]).first()
        p = m.Product(factory_product_id=fid, source="factory", status="draft", category_id=cat.id, slug=unique_slug(db, mf["title"]),
                      title=mf["title"], author=mf["author"], description=mf["description"], language=mf["language"],
                      keywords=mf.get("keywords", []), attributes=mf.get("attributes", {}))
        ps.set_prices(db, p, [ps.PriceIn(currency=c, amount_minor=a) for c, a in (mf.get("proposed_prices") or {}).items()])
        db.add(p)
        db.flush()
    # existing product: title/author/prices are owner-controlled and are NOT overwritten by later imports
    p.ai_declaration = mf["declarations"]
    published = p.status == "published"
    keep = p.current_version
    for name in mf["files"]:
        ps.add_file(db, p, Path(name).name, blobs[name], ver, mf.get("changelog", ""), mf["qa_report"])
    if published:  # staged: live buyers keep the approved version until an admin promotes the new one
        p.current_version = keep
    if created or not published:
        if mf.get("cover"):
            ps.set_cover(db, p, Path(mf["cover"]).name, blobs[mf["cover"]])
        for n in mf.get("previews", []):
            db.add(m.ProductPreview(product_id=p.id, storage_key=ps.get_storage().put(blobs[n]), kind="image"))
    if not created and p.status in ("approved", "pending_review"):
        p.status = "draft"  # new content needs a fresh review cycle
    db.add(m.FactoryImport(factory_product_id=fid, version=ver, manifest_sha256=h, product_id=p.id, status="imported",
                           messages=["created draft" if created else ("staged new version" if published else "added version")]))
    audit(db, actor_id, "factory.import", "product", p.id, factory_product_id=fid, version=ver, created=created)
    db.commit()
    return {"result": "created" if created else "new_version", "product_id": p.id, "status": p.status, "staged": published and not created}
