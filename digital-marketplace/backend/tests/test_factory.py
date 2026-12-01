import copy
import json

import pytest
from conftest import PDF, buy

from app import models as m
from app.services import factory as fs

PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 50
# TEST FIXTURE ONLY: no approved factory ebook exists in the repository yet (research stage). This is not a real product.
MF = {"schema_version": "1", "factory_product_id": "TEST-FX-001", "version": "1.0.0", "title": "Fixture Ebook For Import Tests",
      "author": "Fixture Author", "description": "fixture " * 30, "category_slug": "ebooks", "language": "en", "keywords": ["fixture"],
      "cover": "cover.png", "previews": ["p1.png"], "files": ["book.pdf"], "qa_report": {"passed": True, "checks": ["spelling", "links"]},
      "declarations": {"copyright_original": True, "ai_assisted": True, "ai_disclosure": "AI-assisted drafting, human edited"},
      "proposed_prices": {"INR": 49900, "USD": 599}, "approval_status": "approved"}
FILES = {"book.pdf": PDF + b"v1", "cover.png": PNG, "p1.png": PNG}


def loader(files):
    return lambda n: files[n]


def imp(client, ah, mf, files=None):
    files = files or FILES
    return client.post("/api/v1/factory/imports", headers=ah, data={"manifest": json.dumps(mf)},
                       files=[("files", (n, d)) for n, d in files.items()])


def test_import_creates_draft_never_published(client, ah, db):
    r = imp(client, ah, MF)
    assert r.status_code == 201 and r.json()["result"] == "created" and r.json()["status"] == "draft"
    p = db.query(m.Product).one()
    assert p.status == "draft" and p.source == "factory" and p.ai_declaration["ai_assisted"] is True
    assert {x.currency: x.amount_minor for x in p.prices} == {"INR": 49900, "USD": 599}
    assert client.get("/api/products").json()["total"] == 0  # not public until explicit approval + publication
    assert client.post(f"/api/admin/products/{p.id}/publish", headers=ah).status_code == 409


def test_duplicate_import_prevented(client, ah, db):
    imp(client, ah, MF)
    r = imp(client, ah, MF)
    assert r.json()["result"] == "duplicate"
    assert db.query(m.Product).count() == 1 and db.query(m.ProductFile).count() == 1 and db.query(m.FactoryImport).count() == 1
    changed = copy.deepcopy(MF)
    changed["description"] = "changed " * 30
    assert imp(client, ah, changed).status_code == 422  # same version, different content


def test_rejections_are_logged(client, ah, db):
    for mutate in (lambda d: d.update(approval_status="pending"), lambda d: d["qa_report"].update(passed=False),
                   lambda d: d["declarations"].update(copyright_original=False), lambda d: d.update(category_slug="nope"),
                   lambda d: d.pop("author")):
        bad = copy.deepcopy(MF)
        mutate(bad)
        assert imp(client, ah, bad).status_code == 422
    assert db.query(m.Product).count() == 0
    assert db.query(m.FactoryImport).filter_by(status="rejected").count() >= 1


def test_requires_permission_or_token(client, ch):
    assert imp(client, ch, MF).status_code == 403
    assert client.post("/api/v1/factory/imports", data={"manifest": "{}"}).status_code == 401


def test_new_version_stages_for_published_and_preserves_owner_fields(client, ah, ch, db):
    imp(client, ah, MF)
    pid = db.query(m.Product).one().id
    client.patch(f"/api/admin/products/{pid}", headers=ah, json={"author": "Owner Approved Author"})
    for s in ("submit", "approve", "publish"):
        assert client.post(f"/api/admin/products/{pid}/{s}", headers=ah).status_code == 200
    v2 = copy.deepcopy(MF)
    v2.update(version="1.1.0", title="Retitled by factory", author="Someone Else", proposed_prices={"INR": 1})
    r = imp(client, ah, v2, {**FILES, "book.pdf": PDF + b"v2"})
    assert r.json() == {"result": "new_version", "product_id": pid, "status": "published", "staged": True}
    db.expire_all()
    p = db.get(m.Product, pid)
    assert (p.title, p.author, p.current_version) == ("Fixture Ebook For Import Tests", "Owner Approved Author", "1.0.0")
    assert {x.currency: x.amount_minor for x in p.prices}["INR"] == 49900  # owner-approved price untouched
    # buyer downloads still serve the approved v1 until promotion
    buy(client, ch, pid)
    lib = client.get("/api/library", headers=ch).json()[0]
    assert len(client.get(client.post(f"/api/library/{lib['entitlement_id']}/files/{lib['files'][0]['id']}/link", headers=ch).json()["url"]).content) == len(PDF + b"v1")
    assert client.post(f"/api/v1/factory/products/{pid}/versions/1.1.0/promote", headers=ah).status_code == 200
    lib = client.get("/api/library", headers=ch).json()[0]
    r = client.get(client.post(f"/api/library/{lib['entitlement_id']}/files/{lib['files'][0]['id']}/link", headers=ch).json()["url"])
    assert r.content == PDF + b"v2"  # buyers get the updated version after promotion


def test_directory_loader_blocks_path_traversal(tmp_path):
    (tmp_path / "exports").mkdir()
    (tmp_path / "secret.txt").write_text("s")
    (tmp_path / "exports" / "ok.pdf").write_bytes(PDF)
    load = fs.dir_loader(str(tmp_path / "exports"))
    assert load("ok.pdf") == PDF
    with pytest.raises(fs.ImportRejected):
        load("../secret.txt")


def test_cli_style_import_from_directory(tmp_path, db):
    for n, d in FILES.items():
        (tmp_path / n).write_bytes(d)
    out = fs.import_package(db, MF, fs.dir_loader(str(tmp_path)), None)
    assert out["result"] == "created"
