import hashlib
import json

from conftest import PDF, auth, buy, create_published, mk_user

from app import models as m
from app.payments.sandbox import sign
from app.security import totp_code


def test_register_login_and_me(client):
    r = client.post("/api/auth/register", json={"email": "New@Example.com", "password": "a-long-password-1"})
    assert r.status_code == 201 and r.json()["role"] == "customer"
    assert client.post("/api/auth/register", json={"email": "new@example.com", "password": "a-long-password-1"}).status_code == 409
    assert client.post("/api/auth/register", json={"email": "x@example.com", "password": "short"}).status_code == 422
    assert client.post("/api/auth/login", json={"email": "new@example.com", "password": "wrong-password!"}).status_code == 401
    r = client.post("/api/auth/login", json={"email": "new@example.com", "password": "a-long-password-1"})
    tok = r.json()["access_token"]
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {tok}"}).json()["email"] == "new@example.com"
    client.cookies.clear()
    assert client.get("/api/auth/me").status_code == 401


def test_privileged_requires_mfa(client, db, admin):
    # token without MFA claim is rejected for admin endpoints
    assert client.get("/api/admin/overview", headers=auth(admin, mfa=False)).status_code == 403
    r = client.post("/api/auth/login", json={"email": admin.email, "password": "correct-horse-battery"})
    assert r.json()["mfa_enrollment_required"] is True
    h = {"Authorization": f"Bearer {r.json()['access_token']}"}
    assert client.get("/api/admin/overview", headers=h).status_code == 403
    secret = client.post("/api/auth/mfa/setup", headers=h).json()["secret"]
    client.cookies.clear()
    assert client.post("/api/auth/mfa/confirm", headers=h, json={"otp": "000000"}).status_code == 400
    r = client.post("/api/auth/mfa/confirm", headers=h, json={"otp": totp_code(secret)})
    assert r.status_code == 200
    assert client.post("/api/auth/login", json={"email": admin.email, "password": "correct-horse-battery"}).status_code == 401  # otp needed
    r = client.post("/api/auth/login", json={"email": admin.email, "password": "correct-horse-battery", "otp": totp_code(secret)})
    h2 = {"Authorization": f"Bearer {r.json()['access_token']}"}
    assert client.get("/api/admin/overview", headers=h2).status_code == 200


def test_csrf_enforced_for_cookie_sessions(client, customer):
    r = client.post("/api/auth/login", json={"email": customer.email, "password": "correct-horse-battery"})
    csrf = r.json()["csrf_token"]
    assert client.get("/api/cart").status_code == 200  # cookie auth works for reads
    assert client.post("/api/cart", json={"product_id": 1}).status_code == 403  # no CSRF header
    assert client.post("/api/cart", json={"product_id": 1}, headers={"X-CSRF-Token": csrf}).status_code == 404  # passes CSRF, product missing


def test_customers_cannot_use_admin(client, ch):
    assert client.get("/api/admin/overview", headers=ch).status_code == 403
    assert client.post("/api/admin/products", headers=ch, json={"title": "Hack product"}).status_code == 403


def test_admin_category_management_without_code(client, ah):
    cats = client.get("/api/categories").json()
    assert len(cats) == 25
    r = client.post("/api/admin/categories", headers=ah, json={"slug": "new-cat", "names": {"en": "New"}, "supported_formats": ["pdf"],
                    "attributes": [{"key": "grade", "labels": {"en": "Grade"}, "type": "select", "options": ["1", "2"], "required": True, "filterable": True}]})
    assert r.status_code == 201
    r = client.post("/api/admin/products", headers=ah, json={"title": "Needs grade", "category_id": r.json()["id"], "attributes": {"grade": "9"}})
    assert r.status_code == 422  # attribute rules come from the DB-defined schema


def test_product_workflow_and_publication_gate(client, ah, category):
    r = client.post("/api/admin/products", headers=ah, json={"title": "Draft ebook", "category_id": category.id, "description": "d",
                    "prices": [{"currency": "INR", "amount_minor": 100}]})
    pid = r.json()["id"]
    assert client.post(f"/api/admin/products/{pid}/submit", headers=ah).status_code == 422  # no file yet
    client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("a.pdf", PDF)})
    assert client.post(f"/api/admin/products/{pid}/publish", headers=ah).status_code == 409  # cannot skip approval
    client.post(f"/api/admin/products/{pid}/submit", headers=ah)
    assert client.post(f"/api/admin/products/{pid}/publish", headers=ah).status_code == 409
    assert client.get("/api/products").json()["total"] == 0  # drafts are not public
    client.post(f"/api/admin/products/{pid}/approve", headers=ah)
    assert client.get("/api/products").json()["total"] == 0  # approved is still not published
    assert client.post(f"/api/admin/products/{pid}/publish", headers=ah).status_code == 200
    assert client.get("/api/products").json()["total"] == 1


def test_upload_validation(client, ah, category):
    pid = client.post("/api/admin/products", headers=ah, json={"title": "Upload test", "category_id": category.id}).json()["id"]
    f = lambda n, d: client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": (n, d)}).status_code  # noqa: E731
    assert f("evil.exe", b"MZ....") == 422
    assert f("fake.pdf", b"not a pdf") == 422  # magic mismatch
    assert f("../../etc/x.pdf", PDF) == 201  # path components stripped, stored under server-generated key
    eicar = b"X5O!P%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
    assert f("t.txt", eicar) == 422  # malware signature rejected


def test_search_filter_sort(client, ah, category, db):
    a = create_published(client, ah, category, "Alpha Trading Guide", 10000, 100)
    b = create_published(client, ah, category, "Beta Farming Guide", 30000, 300, files=[("b.epub", b"PK\x03\x04zzzz")])
    q = lambda **p: [x["title"] for x in client.get("/api/products", params=p).json()["items"]]  # noqa: E731
    assert q(q="trading") == ["Alpha Trading Guide"]
    assert q(fmt="epub") == ["Beta Farming Guide"]
    assert q(min_price=20000) == ["Beta Farming Guide"]
    assert q(sort="price_desc")[0] == "Beta Farming Guide" and q(sort="price_asc")[0] == "Alpha Trading Guide"
    assert q(category="ebooks") and q(category="fonts-typography") == []
    assert client.get("/api/products", params={"sort": "bestsellers"}).json()["items"] == []  # no sales -> no fabricated ranking


def test_full_purchase_to_authorized_download(client, ah, ch, category, customer):
    pid = create_published(client, ah, category)
    slug = client.get("/api/products").json()["items"][0]["slug"]
    assert client.get(f"/api/products/{slug}").json()["review_count"] == 0
    # unpaid user: no entitlement -> library empty, no link possible
    assert client.get("/api/library", headers=ch).json() == []
    o = buy(client, ch, pid)
    lib = client.get("/api/library", headers=ch).json()
    assert len(lib) == 1 and lib[0]["downloads_remaining"] == 5
    ent, fid = lib[0]["entitlement_id"], lib[0]["files"][0]["id"]
    link = client.post(f"/api/library/{ent}/files/{fid}/link", headers=ch).json()["url"]
    r = client.get(link)
    assert r.status_code == 200 and r.content == PDF
    assert hashlib.sha256(r.content).hexdigest() == lib[0]["files"][0]["sha256"]
    order = client.get(f"/api/orders/{o['number']}", headers=ch).json()
    assert order["status"] == "paid" and order["invoice"]["legal_review_status"] == "not_reviewed"
    assert client.get("/api/cart", headers=ch).json()["items"] == []  # cart cleared
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True


def test_unauthorized_downloads_rejected(client, ah, ch, category, db):
    pid = create_published(client, ah, category)
    buy(client, ch, pid)
    ent = client.get("/api/library", headers=ch).json()[0]
    other = mk_user(db, "other@example.com")
    oh = auth(other)
    assert client.post(f"/api/library/{ent['entitlement_id']}/files/{ent['files'][0]['id']}/link", headers=oh).status_code == 404  # IDOR
    assert client.post(f"/api/library/{ent['entitlement_id']}/files/{ent['files'][0]['id']}/link").status_code == 401
    assert client.get("/api/downloads/garbage").status_code == 403
    link = client.post(f"/api/library/{ent['entitlement_id']}/files/{ent['files'][0]['id']}/link", headers=ch).json()["url"]
    assert client.get(link[:-3] + "xyz").status_code == 403  # tampered signature


def test_download_limit_and_expiry(client, ah, ch, category, monkeypatch):
    from app.config import settings
    pid = create_published(client, ah, category)
    buy(client, ch, pid)
    e = client.get("/api/library", headers=ch).json()[0]
    path = f"/api/library/{e['entitlement_id']}/files/{e['files'][0]['id']}/link"
    for _ in range(5):
        assert client.get(client.post(path, headers=ch).json()["url"]).status_code == 200
    assert client.post(path, headers=ch).status_code == 403  # limit reached
    # expiry
    from app.services import bizconfig
    orig = bizconfig.cfg
    monkeypatch.setattr(bizconfig, "cfg", lambda k: 0 if k == "download.link_ttl_seconds" else orig(k))
    from app.services.downloads import make_download_token, read_download_token
    import time
    t = make_download_token(1, 1, 1)
    time.sleep(1.1)
    assert read_download_token(t) is None


def test_failed_payment_gives_no_access(client, ah, ch, category):
    pid = create_published(client, ah, category)
    o = buy(client, ch, pid, outcome="fail")
    assert client.get(f"/api/orders/{o['number']}", headers=ch).json()["status"] == "failed"
    assert client.get("/api/library", headers=ch).json() == []


def test_webhook_signature_replay_and_amount_checks(client, ah, ch, category, db):
    pid = create_published(client, ah, category)
    client.post("/api/cart", headers=ch, json={"product_id": pid})
    o = client.post("/api/checkout", headers=ch, json={"currency": "INR"}).json()
    poid, amt = o["payment"]["provider_order_id"], o["total_minor"]
    body = lambda eid, a=amt: json.dumps({"event_id": eid, "type": "payment.captured", "order_id": poid, "payment_id": "p1", "amount": a, "currency": "INR"}).encode()  # noqa: E731
    wh = lambda b, sig=None: client.post("/api/payments/webhooks/sandbox", content=b, headers={"x-sandbox-signature": sig or sign(b)})  # noqa: E731
    assert wh(body("e1"), "deadbeef").status_code == 401  # bad signature
    assert wh(body("e0", amt - 1)).json()["result"] == "amount_mismatch"  # tampered amount does not pay
    assert client.get("/api/library", headers=ch).json() == []
    assert wh(body("e1")).json()["result"] == "paid"
    assert wh(body("e1")).json()["result"] == "duplicate"  # replay of same event id
    assert wh(body("e2")).json()["result"] == "paid"  # different event id for already-paid order: no double fulfilment
    assert db.query(m.Entitlement).count() == 1 and db.query(m.Invoice).count() == 1
    assert db.query(m.LedgerEntry).filter_by(account="direct_revenue").count() == 1


def test_checkout_idempotency_key(client, ah, ch, category):
    pid = create_published(client, ah, category)
    client.post("/api/cart", headers=ch, json={"product_id": pid})
    h = {**ch, "Idempotency-Key": "abc-1"}
    a = client.post("/api/checkout", headers=h, json={}).json()
    b = client.post("/api/checkout", headers=h, json={}).json()
    assert a["number"] == b["number"]


def test_refund_full_partial_and_entitlement_revocation(client, ah, ch, category, db):
    pid = create_published(client, ah, category, inr=100000)
    o = buy(client, ch, pid)
    assert client.post(f"/api/admin/orders/{o['number']}/refund", headers=ch, json={}).status_code == 403
    r = client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={"amount_minor": 25000, "reason": "partial"})
    assert r.json()["order_status"] == "partially_refunded"
    assert client.get("/api/library", headers=ch).json() != []  # still entitled after partial
    assert client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={"amount_minor": 99999999}).status_code == 400
    r = client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={})
    assert r.json()["amount_minor"] == 75000 and r.json()["order_status"] == "refunded"
    assert client.get("/api/library", headers=ch).json() == []  # access revoked
    assert client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={}).status_code == 409
    assert client.get("/api/admin/ledger/reconciliation", headers=ah).json()["ok"] is True
    ov = client.get("/api/admin/overview", headers=ah).json()["by_currency"]["INR"]
    assert ov["direct_revenue_minor"] == 0 and ov["refunds_minor"] == 100000


def test_coupon_percent_and_fixed_and_limits(client, ah, ch, category):
    pid = create_published(client, ah, category, inr=50000)
    assert client.post("/api/admin/coupons", headers=ah, json={"code": "save10", "kind": "percent", "value": 1000, "max_uses": 1}).status_code == 201
    o = buy(client, ch, pid, coupon="SAVE10")
    assert o["discount_minor"] == 5000 and o["total_minor"] == 45000
    pid2 = create_published(client, ah, category, "Second Book", 50000)
    client.post("/api/cart", headers=ch, json={"product_id": pid2})
    assert client.post("/api/checkout", headers=ch, json={"coupon_code": "SAVE10"}).status_code == 400  # exhausted
    assert client.post("/api/checkout", headers=ch, json={"coupon_code": "NOPE"}).status_code == 400


def test_currency_pricing_and_repurchase_block(client, ah, ch, category):
    pid = create_published(client, ah, category, inr=49900, usd=599)
    o = buy(client, ch, pid, currency="USD")
    assert o["currency"] == "USD" and o["total_minor"] == 599
    client.post("/api/cart", headers=ch, json={"product_id": pid})
    assert client.post("/api/checkout", headers=ch, json={}).status_code == 400  # already owned


def test_free_product_needs_no_payment(client, ah, ch, category):
    pid = create_published(client, ah, category, "Free Sample", 0, 0)
    o = buy(client, ch, pid)
    assert o["status"] == "paid" and o["payment"]["provider"] == "free"
    assert len(client.get("/api/library", headers=ch).json()) == 1


def test_reviews_verified_only(client, ah, ch, category, db):
    pid = create_published(client, ah, category)
    slug = client.get("/api/products").json()["items"][0]["slug"]
    assert client.post(f"/api/products/{pid}/reviews", headers=ch, json={"rating": 5}).status_code == 403
    buy(client, ch, pid)
    assert client.post(f"/api/products/{pid}/reviews", headers=ch, json={"rating": 4, "body": "good"}).status_code == 201
    assert client.post(f"/api/products/{pid}/reviews", headers=ch, json={"rating": 4}).status_code == 409
    d = client.get(f"/api/products/{slug}").json()
    assert d["review_count"] == 1 and d["avg_rating"] == 4.0


def test_bundle_grants_all_items(client, ah, ch, category):
    a = create_published(client, ah, category, "Book One Title", 10000)
    b = create_published(client, ah, category, "Book Two Title", 10000, files=[("b.pdf", PDF + b"2")])
    r = client.post("/api/admin/products", headers=ah, json={"title": "Bundle of both", "kind": "bundle", "category_id": category.id, "description": "x",
                    "prices": [{"currency": "INR", "amount_minor": 15000}]})
    bid = r.json()["id"]
    client.post(f"/api/admin/products/{bid}/bundle-items", headers=ah, json={"item_ids": [a, b]})
    client.post(f"/api/admin/products/{bid}/files", headers=ah, files={"file": ("readme.txt", b"bundle readme")})
    for s in ("submit", "approve", "publish"):
        assert client.post(f"/api/admin/products/{bid}/{s}", headers=ah).status_code == 200
    buy(client, ch, bid)
    assert len(client.get("/api/library", headers=ch).json()) == 3


def test_pdf_sample_preview(client, ah, category):
    from pypdf import PdfWriter
    import io
    w = PdfWriter()
    for _ in range(6):
        w.add_blank_page(200, 200)
    buf = io.BytesIO()
    w.write(buf)
    pid = create_published(client, ah, category, files=[("book.pdf", buf.getvalue())])
    pv = client.post(f"/api/admin/products/{pid}/pdf-sample", headers=ah).json()["preview_id"]
    r = client.get(f"/api/previews/{pv}")
    from pypdf import PdfReader
    assert r.status_code == 200 and len(PdfReader(io.BytesIO(r.content)).pages) == 3


def test_rate_limit_login(client, monkeypatch):
    from app.config import settings
    from app.security import reset_rate_limits
    monkeypatch.setattr(settings, "login_rate_limit_per_minute", 10)  # independent of the environment (CI/E2E raise it)
    reset_rate_limits()
    codes = [client.post("/api/auth/login", json={"email": "a@example.com", "password": "x" * 12}).status_code for _ in range(12)]
    assert 429 in codes


def test_rate_limit_uses_redis_when_configured(client, monkeypatch):
    import shutil, subprocess, time
    if not shutil.which("redis-server"):
        import pytest
        pytest.skip("redis-server not installed")
    from app import security
    from app.config import settings
    monkeypatch.setattr(settings, "login_rate_limit_per_minute", 10)
    proc = subprocess.Popen(["redis-server", "--port", "6390", "--save", ""], stdout=subprocess.DEVNULL)
    try:
        time.sleep(0.8)
        monkeypatch.setattr(settings, "redis_url", "redis://localhost:6390/0")
        monkeypatch.setattr(security, "_redis", None)
        security.reset_rate_limits()
        codes = [client.post("/api/auth/login", json={"email": "a@example.com", "password": "x" * 12}).status_code for _ in range(12)]
        assert 429 in codes
        assert security._get_redis().keys("amw:rl:*")  # counters live in Redis, not process memory
    finally:
        monkeypatch.setattr(security, "_redis", None)
        proc.terminate()


def test_missing_storage_object_returns_503_without_burning_the_download_quota(client, ah, ch, category, db):
    from conftest import buy, create_published
    from app import models as m
    from app.storage import get_storage
    pid = create_published(client, ah, category)
    buy(client, ch, pid)
    e = client.get("/api/library", headers=ch).json()[0]
    f = db.query(m.ProductFile).one()
    link = client.post(f"/api/library/{e['entitlement_id']}/files/{e['files'][0]['id']}/link", headers=ch).json()["url"]
    get_storage().delete(f.storage_key)  # simulate lost/unreachable object
    r = client.get(link)
    assert r.status_code == 503 and "not counted" in r.text
    db.expire_all()
    assert db.query(m.Entitlement).one().downloads_used == 0
    assert any(a["action"] == "file.storage_unavailable" for a in client.get("/api/admin/audit-logs", headers=ah).json())
