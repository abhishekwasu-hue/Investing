"""Full application flow on an S3-compatible backend (moto/s3mock/any S3 endpoint): private objects, presigned delivery, integrity, versioning,
access isolation, outage recovery, rescanning from the object store. Runs only when AMW_TEST_S3_ENDPOINT is set (CI container job)."""
import hashlib
import os

import httpx
import pytest
from conftest import PDF, auth, buy, create_published, mk_user

from app import models as m

pytestmark = pytest.mark.skipif(not os.environ.get("AMW_TEST_S3_ENDPOINT"), reason="AMW_TEST_S3_ENDPOINT not set (runs in the container CI job)")


@pytest.fixture
def s3(monkeypatch):
    import boto3
    from botocore.config import Config
    from app import storage
    from app.config import settings
    ep, bucket = os.environ["AMW_TEST_S3_ENDPOINT"], "amw-it"
    for k, v in (("storage_backend", "s3"), ("s3_endpoint_url", ep), ("s3_bucket", bucket)):
        monkeypatch.setattr(settings, k, v)
    c = boto3.client("s3", endpoint_url=ep, config=Config(request_checksum_calculation="when_required", response_checksum_validation="when_required"))
    try:
        c.create_bucket(Bucket=bucket)
    except Exception:
        pass
    storage.set_storage(None)
    yield c
    storage.set_storage(None)


def test_s3_backend_end_to_end(client, ah, ch, category, s3, db):
    big = PDF + os.urandom(300_000)
    pid = create_published(client, ah, category, "S3 Book", 100, files=[("s3.pdf", big)])
    f = db.query(m.ProductFile).one()
    # object exists in the bucket under a server-generated key; stored bytes equal what was uploaded (integrity)
    obj = s3.get_object(Bucket="amw-it", Key=f.storage_key)["Body"].read()
    assert hashlib.sha256(obj).hexdigest() == f.sha256 == hashlib.sha256(big).hexdigest()
    # cover/preview served through the API from the object store
    client.post(f"/api/admin/products/{pid}/cover", headers=ah, files={"file": ("c.png", b"\x89PNG\r\n\x1a\n" + b"1" * 50)})
    slug = client.get("/api/products").json()["items"][0]["slug"]
    assert client.get(f"/api/products/{slug}/cover").content.startswith(b"\x89PNG")
    # purchase -> link -> 302 to a short-lived presigned URL (never a public object URL) -> bytes equal
    buy(client, ch, pid)
    e = client.get("/api/library", headers=ch).json()[0]
    link = client.post(f"/api/library/{e['entitlement_id']}/files/{e['files'][0]['id']}/link", headers=ch).json()["url"]
    r = client.get(link, follow_redirects=False)
    assert r.status_code == 302 and "X-Amz-Signature" in r.headers["location"] or "Signature" in r.headers["location"]
    got = httpx.get(r.headers["location"])
    assert got.status_code == 200 and hashlib.sha256(got.content).hexdigest() == f.sha256
    assert "attachment" in got.headers.get("content-disposition", "")
    # unauthorised users cannot obtain a link
    assert client.post(f"/api/library/{e['entitlement_id']}/files/{e['files'][0]['id']}/link", headers=auth(mk_user(db, "nos3@example.com"))).status_code == 404
    # versioning: a new version is a separate object, the old one stays until purged
    client.post(f"/api/admin/products/{pid}/files", headers=ah, data={"version": "2.0"}, files={"file": ("s3.pdf", PDF + b"v2")})
    keys = {x.storage_key for x in db.query(m.ProductFile).all()}
    assert len(keys) == 2 and all(s3.head_object(Bucket="amw-it", Key=k) for k in keys)


def test_s3_outage_returns_503_and_leaves_no_rows_then_recovers(client, ah, category, s3, db, monkeypatch):
    from app import storage
    pid = client.post("/api/admin/products", headers=ah, json={"title": "S3 Outage Book", "category_id": category.id}).json()["id"]
    st = storage.get_storage()
    real_put = st.client.put_object
    monkeypatch.setattr(st.client, "put_object", lambda **k: (_ for _ in ()).throw(ConnectionError("s3 down")))
    r = client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("o.pdf", PDF)})
    assert r.status_code == 503 and db.query(m.ProductFile).count() == 0
    monkeypatch.setattr(st.client, "put_object", real_put)  # storage recovers
    assert client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("o.pdf", PDF)}).status_code == 201


def test_s3_rescan_reads_from_object_store(client, ah, category, s3, db):
    from app.services.scanner import EICAR
    pid = client.post("/api/admin/products", headers=ah, json={"title": "S3 Rescan Book", "category_id": category.id}).json()["id"]
    fid = client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("r.pdf", PDF)}).json()["file_id"]
    f = db.get(m.ProductFile, fid)
    s3.put_object(Bucket="amw-it", Key=f.storage_key, Body=PDF + EICAR)  # simulate an object that became known-bad later
    assert client.post(f"/api/admin/files/{fid}/rescan", headers=ah).json()["scan_status"] == "infected"
