"""Adapter tests on a SYNTHETIC factory layout (same file naming as digital-product-factory/ebooks/EBxxx/v2/final).
The real-files import is documented in docs/FACTORY_INTEGRATION_REPORT.md (run locally against the factory branch)."""
import hashlib
import pytest
from conftest import clear_item_blockers, PDF, auth, buy, mk_user

from app import models as m
from app.services import factory_adapter as fa
from app.services import factory as fs

PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 40


def make_layout(root, n_books=10, tamper=None):
    rows = ["| ID | Working title | Proposed scope | Status |", "|---|---|---|---|"]
    for i in range(1, n_books + 1):
        bid = f"EB{i:03d}"
        rows.append(f"| {bid} | Synthetic Book {i} | scope line {i} | built |")
        f = root / bid / "v2" / "final"
        f.mkdir(parents=True)
        (f / f"{bid}_V2_Manuscript.md").write_text("# About\n\nThis is the first real paragraph of the synthetic manuscript used by the adapter tests, long enough to count as a description.\n")
        files = {f"{bid}_V2_Premium_Ebook.pdf": PDF + bytes([i]), f"{bid}_V2_Ebook.epub": b"PK\x03\x04" + bytes([i]) * 20,
                 f"{bid}_V2_Front_Cover.png": PNG, f"{bid}_V2_Back_Cover.png": PNG + b"b", f"{bid}_V2_Sample_Preview.pdf": PDF + b"s" + bytes([i]),
                 f"{bid}_V2_Complete_Product_Package.zip": b"PK\x03\x04all"}
        for name, data in files.items():
            (f / name).write_bytes(data)
        (f / "RELEASE_MANIFEST.sha256").write_text("".join(f"{hashlib.sha256(d).hexdigest()}  {n}\n" for n, d in files.items()))
        if tamper == bid:
            (f / f"{bid}_V2_Ebook.epub").write_bytes(b"PK\x03\x04TAMPERED")
    (root / "PORTFOLIO.md").write_text("\n".join(rows) + "\n")
    return root


def test_real_layout_import_creates_drafts_and_set_bundle(db, tmp_path):
    out = fa.import_book_set(db, str(make_layout(tmp_path)), None)
    assert all(v["result"] == "created" and v["status"] == "draft" for v in out["books"].values()) and out["bundle"]["items"] == 10
    books = db.query(m.Product).filter(m.Product.kind == "single").all()
    assert len(books) == 10 and {b.author for b in books} == {"Sharayu Gaigole"}
    assert all(not b.prices for b in books)  # owner decided a price for the SET only: no invented per-book / USD prices
    b = db.query(m.Product).filter_by(kind="bundle").one()
    assert [(p.currency, p.amount_minor, p.compare_at_minor) for p in b.prices] == [("INR", 49900, 200000)] and b.price_locked and b.status == "draft"
    assert not any(f.filename.endswith(".zip") for p in books for v in p.versions for f in v.files)  # aggregate zip not duplicated as a deliverable
    assert all(any(pv.kind == "pdf_sample" for pv in p.previews) for p in books) and all(p.cover_key for p in books)


def test_import_is_idempotent_and_tampered_files_rejected(db, tmp_path):
    root = make_layout(tmp_path)
    fa.import_book_set(db, str(root), None)
    again = fa.import_book_set(db, str(root), None)
    assert all(v["result"] == "duplicate" for v in again["books"].values()) and again["bundle"]["created"] is False
    assert db.query(m.Product).count() == 11 and db.query(m.BundleItem).count() == 10


def test_tampered_release_file_blocks_that_book(db, tmp_path):
    out = fa.import_book_set(db, str(make_layout(tmp_path, tamper="EB003")), None)
    assert out["books"]["EB003"]["result"] == "failed" and "hash mismatch" in str(out["books"]["EB003"]["detail"])
    assert out["bundle"] is None  # no partial set bundle when a book failed
    assert db.query(m.Product).filter_by(factory_product_id="EB003").count() == 0


def test_pending_books_cannot_be_published_until_owner_clears_blockers(client, db, ah, tmp_path):
    fa.import_book_set(db, str(make_layout(tmp_path)), None)
    bundle = db.query(m.Product).filter_by(kind="bundle").one()
    assert client.post(f"/api/admin/products/{bundle.id}/submit", headers=ah).status_code == 200  # bundle needs no own file
    assert client.post(f"/api/admin/products/{bundle.id}/approve", headers=ah).status_code == 200
    r = client.post(f"/api/admin/products/{bundle.id}/publish", headers=ah)
    assert r.status_code == 409 and "publication_blocked" in str(r.json())
    assert client.get("/api/products").json()["total"] == 0  # nothing public
    adm = mk_user(db, "staff2@example.com", "admin")
    assert client.post(f"/api/admin/products/{bundle.id}/blockers/clear", headers=auth(adm), json={"clear": ["x"]}).status_code == 403  # not owner-level
    assert client.post(f"/api/admin/products/{bundle.id}/blockers/clear", headers=ah, json={"clear": ["unknown blocker"]}).status_code == 400
    blockers = client.get(f"/api/admin/products/{bundle.id}", headers=ah).json()["attributes"]["publication_blockers"]
    assert client.post(f"/api/admin/products/{bundle.id}/blockers/clear", headers=ah, json={"clear": blockers}).json()["remaining"] == []
    assert any(a["action"] == "product.blockers_cleared" for a in client.get("/api/admin/audit-logs", headers=ah).json())


def test_specialist_books_carry_extra_blockers(db, tmp_path):
    fa.import_book_set(db, str(make_layout(tmp_path)), None)
    b6 = db.query(m.Product).filter_by(factory_product_id="EB006").one()
    assert any("accountant" in x for x in b6.attributes["publication_blockers"])
    b10 = db.query(m.Product).filter_by(factory_product_id="EB010").one()
    assert any("lawyer" in x for x in b10.attributes["publication_blockers"])


def test_sale_unit_is_the_set_end_to_end(client, db, ah, ch, tmp_path):
    """Set published in a TEST database only (owner clears blockers) → customer buys ₹499 set → gets all 10 books; individual books are not purchasable."""
    fa.import_book_set(db, str(make_layout(tmp_path)), None)
    bundle = db.query(m.Product).filter_by(kind="bundle").one()
    for s in ("submit", "approve"):
        client.post(f"/api/admin/products/{bundle.id}/{s}", headers=ah)
    bl = client.get(f"/api/admin/products/{bundle.id}", headers=ah).json()["attributes"]["publication_blockers"]
    client.post(f"/api/admin/products/{bundle.id}/blockers/clear", headers=ah, json={"clear": bl})
    clear_item_blockers(client, ah, db, bundle.id)
    assert client.post(f"/api/admin/products/{bundle.id}/publish", headers=ah).status_code == 200
    first = db.query(m.Product).filter_by(factory_product_id="EB001").one()
    assert client.post("/api/cart", headers=ch, json={"product_id": first.id}).status_code == 404  # unpublished single book can't be bought
    pub = client.get("/api/products").json()["items"]
    assert [x["slug"] for x in pub] == [bundle.slug] and pub[0]["prices"][0] == {"currency": "INR", "license_kind": "personal", "amount_minor": 49900, "compare_at_minor": 200000}
    o = buy(client, ch, bundle.id)
    assert o["total_minor"] == 49900 and o["discount_minor"] == 0
    lib = client.get("/api/library", headers=ch).json()
    assert len(lib) == 11 and sum(len(e["files"]) for e in lib) >= 10  # bundle entitlement + 10 books
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True


def test_public_product_page_hides_workflow_data_and_shows_bundle_contents(client, db, ah, tmp_path):
    fa.import_book_set(db, str(make_layout(tmp_path)), None)
    bundle = db.query(m.Product).filter_by(kind="bundle").one()
    first = db.query(m.Product).filter_by(factory_product_id="EB001").one()
    assert client.get(f"/api/products/{first.slug}/cover").status_code == 404  # draft book cover not public while the set is a draft
    for s in ("submit", "approve"):
        client.post(f"/api/admin/products/{bundle.id}/{s}", headers=ah)
    bl = client.get(f"/api/admin/products/{bundle.id}", headers=ah).json()["attributes"]["publication_blockers"]
    assert bl  # staff still see the blockers
    client.post(f"/api/admin/products/{bundle.id}/blockers/clear", headers=ah, json={"clear": bl})
    clear_item_blockers(client, ah, db, bundle.id)
    client.post(f"/api/admin/products/{bundle.id}/publish", headers=ah)
    d = client.get(f"/api/products/{bundle.slug}").json()
    assert "publication_blockers" not in d["attributes"]
    assert [i["title"] for i in d["bundle_items"]][:2] == ["Synthetic Book 1", "Synthetic Book 2"] and len(d["bundle_items"]) == 10
    assert d["bundle_items"][0]["pages"] is None or d["bundle_items"][0]["pages"] >= 0
    assert client.get(f"/api/products/{first.slug}/cover").status_code == 200  # visible via the published set
    assert client.get(f"/api/previews/{d['bundle_items'][0]['sample_preview_id']}").status_code == 200
    assert client.get(f"/api/products/{first.slug}").status_code == 404  # but the single draft book itself is still not a public product
