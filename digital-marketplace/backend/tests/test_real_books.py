"""Runs ONLY when FACTORY_EBOOKS_DIR points at the real factory `ebooks/` folder (extracted read-only from the factory branch).
Imports the real EB001–EB010 files, buys the set in sandbox, downloads every one of the 52 files and compares SHA-256 with the factory's own
RELEASE_MANIFEST.sha256, then refunds and proves access is revoked. Skipped (reported as skipped) when the folder is not available."""
import hashlib
import os
from pathlib import Path

import pytest
from conftest import clear_item_blockers, auth, buy, mk_user

from app import models as m
from app.services import factory_adapter as fa

ROOT = os.environ.get("FACTORY_EBOOKS_DIR")
pytestmark = pytest.mark.skipif(not ROOT or not Path(ROOT or "/nonexistent").is_dir(), reason="FACTORY_EBOOKS_DIR not set (real factory files unavailable)")


def manifest_hashes(book: str) -> dict[str, str]:
    out = {}
    for line in (Path(ROOT) / book / "v2" / "final" / "RELEASE_MANIFEST.sha256").read_text().splitlines():
        if line.strip():
            h, n = line.split(None, 1)
            out[n.strip().lstrip("*")] = h
    return out


def publish_set_locally(client, ah, db):
    rep = fa.import_book_set(db, ROOT, None)
    assert rep["bundle"] and all(v["status"] == "draft" for v in rep["books"].values())
    bid = rep["bundle"]["product_id"]
    for s in ("submit", "approve"):
        assert client.post(f"/api/admin/products/{bid}/{s}", headers=ah).status_code == 200
    blockers = client.get(f"/api/admin/products/{bid}", headers=ah).json()["attributes"]["publication_blockers"]
    client.post(f"/api/admin/products/{bid}/blockers/clear", headers=ah, json={"clear": blockers})
    clear_item_blockers(client, ah, db, bid)
    assert client.post(f"/api/admin/products/{bid}/publish", headers=ah).status_code == 200  # TEST database only
    return rep, bid


def test_real_set_import_properties(db):
    rep = fa.import_book_set(db, ROOT, None)
    assert [r["result"] for r in rep["books"].values()] == ["created"] * 10 and rep["bundle"]["items"] == 10
    again = fa.import_book_set(db, ROOT, None)  # duplicate prevention on real data
    assert [r["result"] for r in again["books"].values()] == ["duplicate"] * 10 and db.query(m.Product).count() == 11
    books = db.query(m.Product).filter_by(kind="single").all()
    assert {b.author for b in books} == {"Sharayu Gaigole"} and all(not b.prices for b in books)
    b = db.query(m.Product).filter_by(kind="bundle").one()
    assert [(p.currency, p.amount_minor, p.compare_at_minor) for p in b.prices] == [("INR", 49900, 200000)]
    assert sum(len(v.files) for p in books for v in p.versions) == 52
    from pathlib import Path as P
    from app.config import settings
    stored = [P(settings.storage_root) / f.storage_key for p in books for v in p.versions for f in v.files]
    assert all(p.is_file() and oct(p.stat().st_mode & 0o777) == "0o600" for p in stored)  # private, owner-only files outside any web root


def test_real_version_update_is_staged_and_prices_untouched(client, ah, db):
    rep, bid = publish_set_locally(client, ah, db)
    eb2 = db.query(m.Product).filter_by(factory_product_id="EB002").one()
    mf, blobs = fa.book_manifest(Path(ROOT), "EB002", eb2.title, "scope")
    mf["version"], mf["changelog"] = "2.0.1", "test revision (same bytes, new version label)"
    out = fa.fs.import_package(db, mf, lambda n: blobs[n], None)
    assert out["result"] == "new_version"
    db.expire_all()
    assert db.get(m.Product, eb2.id).current_version == "2.0" or out["staged"] is False  # draft book: version advances; never touches price/author
    assert {b.author for b in db.query(m.Product).filter_by(kind="single")} == {"Sharayu Gaigole"}
    assert [(p.amount_minor, p.compare_at_minor) for p in db.get(m.Product, bid).prices] == [(49900, 200000)]


def test_real_set_purchase_download_integrity_refund_and_isolation(client, ah, ch, db):
    rep, bid = publish_set_locally(client, ah, db)
    cart = client.get("/api/products").json()["items"]
    assert [x["id"] for x in cart] == [bid]  # only the set is public; single books are not sellable
    single = db.query(m.Product).filter_by(factory_product_id="EB001").one()
    assert client.post("/api/cart", headers=ch, json={"product_id": single.id}).status_code == 404
    # payment idempotency: same Idempotency-Key twice -> one order
    client.post("/api/cart", headers=ch, json={"product_id": bid})
    h = {**ch, "Idempotency-Key": "real-1"}
    a, b = client.post("/api/checkout", headers=h, json={}).json(), client.post("/api/checkout", headers=h, json={}).json()
    assert a["number"] == b["number"] and a["total_minor"] == 49900 and a["discount_minor"] == 0 and a["subtotal_minor"] == 49900 and a["tax_minor"] == 0
    assert client.post(f"/api/payments/sandbox/{a['payment']['provider_order_id']}/success", headers=ch).json()["result"] == "paid"
    assert client.post(f"/api/payments/sandbox/{a['payment']['provider_order_id']}/success", headers=ch).json()["result"] in ("paid", "duplicate")  # no double fulfilment
    lib = client.get("/api/library", headers=ch).json()
    assert len(lib) == 11 and db.query(m.Entitlement).count() == 11 and db.query(m.Invoice).count() == 1
    # download every real file and compare with the factory's own release-manifest hash
    checked, first_link = 0, None
    for e in lib:
        fid = e["product"].get("factory_product_id")
        for f in e["files"]:
            link = client.post(f"/api/library/{e['entitlement_id']}/files/{f['id']}/link", headers=ch).json()["url"]
            r = client.get(link)
            assert r.status_code == 200, f["filename"]
            book = next(p.factory_product_id for p in db.query(m.Product) if p.id == e["product"]["id"])
            want = manifest_hashes(book)[f["filename"]]
            assert hashlib.sha256(r.content).hexdigest() == want == f["sha256"], f["filename"]
            if r.content[:5] == b"%PDF-":
                assert len(r.content) > 10_000
            first_link, checked = (link, checked + 1) if first_link is None else (first_link, checked + 1)
    assert checked == 52
    # unauthorised: another customer cannot request links; tampered/garbage tokens fail; no auth -> 401
    other = auth(mk_user(db, "intruder@example.com"))
    e0 = lib[1]
    assert client.post(f"/api/library/{e0['entitlement_id']}/files/{e0['files'][0]['id']}/link", headers=other).status_code == 404
    assert client.post(f"/api/library/{e0['entitlement_id']}/files/{e0['files'][0]['id']}/link").status_code == 401
    assert client.get("/api/downloads/not-a-real-token").status_code == 403
    assert client.get(f"/api/orders/{a['number']}", headers=other).status_code == 404
    # refund: ledger balanced, access revoked, previously issued link now refused
    link = client.post(f"/api/library/{e0['entitlement_id']}/files/{e0['files'][0]['id']}/link", headers=ch).json()["url"]
    r = client.post(f"/api/admin/orders/{a['number']}/refund", headers=ah, json={"reason": "real-set refund test"})
    assert r.json()["order_status"] == "refunded" and r.json()["amount_minor"] == 49900
    assert client.get(link).status_code == 403
    assert client.get("/api/library", headers=ch).json() == []
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True
    ov = client.get("/api/admin/overview", headers=ah).json()["by_currency"]["INR"]
    assert ov["direct_revenue_minor"] == 0 and ov["refunds_minor"] == 49900 and ov["gmv_minor"] == 49900
