import json
import secrets

from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, Request, UploadFile
from sqlalchemy.orm import Session

from .. import models as m
from ..config import settings
from ..db import get_db
from ..deps import current_user, read_upload, require_perm, upload_slot
from ..services import factory as fs

router = APIRouter(prefix="/api/v1/factory", tags=["factory"])


def factory_actor(request: Request, x_factory_token: str | None = Header(default=None), db: Session = Depends(get_db)) -> int | None:
    if settings.factory_service_token and x_factory_token and secrets.compare_digest(x_factory_token.encode(), settings.factory_service_token.encode()):
        return None
    return require_perm("factory.import")(request, current_user(request, db), db).id


@router.post("/imports", status_code=201)
def import_upload(manifest: str = Form(...), files: list[UploadFile] = File(default=[]), actor: int | None = Depends(factory_actor),
                        db: Session = Depends(get_db), _slot=Depends(upload_slot)):
    try:
        mf = json.loads(manifest)
    except json.JSONDecodeError:
        raise HTTPException(400, "manifest is not valid JSON")
    blobs = {f.filename: read_upload(f) for f in files}

    def load(name: str) -> bytes:
        if name not in blobs:
            raise fs.ImportRejected([f"file '{name}' not uploaded"])
        return blobs[name]
    try:
        return fs.import_package(db, mf, load, actor)
    except fs.ImportRejected as e:
        raise HTTPException(422, {"errors": e.messages})


@router.get("/imports")
def history(user: m.User = Depends(require_perm("factory.import")), db: Session = Depends(get_db)):
    return [{"factory_product_id": i.factory_product_id, "version": i.version, "status": i.status, "product_id": i.product_id,
             "messages": i.messages, "created_at": i.created_at} for i in db.query(m.FactoryImport).order_by(m.FactoryImport.id.desc()).limit(200)]


@router.post("/products/{pid}/versions/{version}/promote")
def promote(pid: int, version: str, user: m.User = Depends(require_perm("product.publish")), db: Session = Depends(get_db)):
    p = db.get(m.Product, pid)
    if not p or not any(v.version == version for v in p.versions):
        raise HTTPException(404)
    p.current_version = version
    if p.live_version:
        p.live_version = version
    from ..audit import audit
    audit(db, user.id, "product.promote_version", "product", pid, version=version)
    db.commit()
    return {"current_version": version}
