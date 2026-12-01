"""Phase 8 security regression tests (real behaviour, not mocks)."""
import pytest
from conftest import auth, mk_user

from app import models as m
from app.config import Settings


def test_hardened_environments_refuse_insecure_defaults():
    bad = Settings(_env_file=None, env="production")
    with pytest.raises(RuntimeError) as e:
        bad.validate_for_runtime()
    msg = str(e.value)
    assert "AMW_SECRET_KEY" in msg and "development password" in msg and "COOKIE_SECURE" in msg and "sandbox" in msg and "REQUIRE_CLEAN_SCAN" in msg
    good = Settings(_env_file=None, env="production", secret_key="x" * 40, database_url="postgresql+psycopg://amw:S3cure-pw@db:5432/amw", cookie_secure=True, payment_provider="razorpay", require_clean_scan=True)
    good.validate_for_runtime()  # no exception
    Settings(_env_file=None, env="development").validate_for_runtime()  # dev unaffected
    staging = Settings(_env_file=None, env="staging", secret_key="y" * 40, database_url="postgresql+psycopg://amw:S3cure-pw@db:5432/amw", cookie_secure=True)
    staging.validate_for_runtime()  # sandbox allowed in staging


def test_validation_errors_never_echo_submitted_secrets(client):
    r = client.post("/api/auth/register", json={"email": "a@example.com", "password": "short"})
    assert r.status_code == 422 and "short" not in r.text.replace("too_short","").replace("String should have at least 10 characters","") and "input" not in r.text


def test_api_responses_are_not_cacheable_but_public_assets_keep_their_policy(client, ah, ch, category):
    from conftest import create_published
    pid = create_published(client, ah, category)
    assert client.get("/api/library", headers=ch).headers["cache-control"] == "no-store"
    assert client.get("/api/products").headers["cache-control"] == "no-store"
    slug = client.get("/api/products").json()["items"][0]["slug"]
    client.post(f"/api/admin/products/{pid}/cover", headers=ah, files={"file": ("c.png", b"\x89PNG\r\n\x1a\n" + b"0" * 30)})
    assert "max-age" in client.get(f"/api/products/{slug}/cover").headers["cache-control"]


def test_account_lockout_blocks_even_the_correct_password_then_reset_recovers(client, customer, monkeypatch):
    from app.config import settings
    from app.security import reset_rate_limits
    monkeypatch.setattr(settings, "lockout_threshold", 5)
    monkeypatch.setattr(settings, "login_rate_limit_per_minute", 1000)
    for _ in range(5):
        assert client.post("/api/auth/login", json={"email": customer.email, "password": "wrong-password-1"}).status_code == 401
    reset_rate_limits()
    assert client.post("/api/auth/login", json={"email": customer.email, "password": "correct-horse-battery"}).status_code == 429  # locked
    # another account is unaffected (lock is per account)
    other = mk_user(client.app and __import__("app.db", fromlist=["SessionLocal"]).SessionLocal(), "free@example.com")
    assert client.post("/api/auth/login", json={"email": other.email, "password": "correct-horse-battery"}).status_code == 200


def test_every_admin_and_seller_route_rejects_anonymous_and_unprivileged_callers(client, db):
    """Generic matrix over ALL registered admin/seller routes: anonymous -> 401, customer -> 403 (seller routes: 403 'Seller account required')."""
    from app.main import app
    customer = auth(mk_user(db, "matrix@example.com"))
    checked = 0
    for path, ops in app.openapi()["paths"].items():
        if not (path.startswith("/api/admin") or path.startswith("/api/v1/factory/imports") or path.startswith("/api/seller")):
            continue
        if path in ("/api/seller/register", "/api/seller/notifications"):
            continue  # register: any signed-in customer may apply; notifications: strictly the caller's own rows (covered by isolation tests)
        for method in (k.upper() for k in ops if k in ("get", "post", "put", "patch", "delete")):
            url = path
            for tok in ("{pid}", "{cid}", "{sid}", "{rid}", "{jid}", "{uid}", "{tid}", "{key}", "{code}"):
                url = url.replace(tok, "1")
            url = url.replace("{number}", "AMW-X").replace("{version}", "1.0")
            anon = client.request(method, url)
            assert anon.status_code in (401, 403, 422), (method, path, anon.status_code)
            cust = client.request(method, url, headers=customer)
            assert cust.status_code in (403, 422), (method, path, cust.status_code)  # never 200/404 leaking resource existence
            checked += 1
    assert checked > 60


def test_no_email_addresses_leak_through_public_endpoints(client, ah, ch, category, db):
    from conftest import buy, create_published
    pid = create_published(client, ah, category)
    buy(client, ch, pid)
    client.post(f"/api/products/{pid}/reviews", headers=ch, json={"rating": 5, "body": "good"})
    slug = client.get("/api/products").json()["items"][0]["slug"]
    for url in ("/api/products", f"/api/products/{slug}", f"/api/products/{slug}/reviews", "/api/featured", "/api/categories", f"/api/recommendations/{slug}", "/api/home-content", "/api/subscription-plans"):
        body = client.get(url).text
        assert "buyer@example.com" not in body and "root@example.com" not in body, url


def test_seller_cannot_read_buyer_pii_or_foreign_tickets(client, db, ah, category, ch):
    from test_marketplace import approve_commission, make_seller, publish_seller_product, seller_product
    approve_commission(client, ah)
    u, h = make_seller(client, db, ah, "pii@example.com", "Pii Shop")
    pid = seller_product(client, h, category, "PII Product book")
    publish_seller_product(client, h, ah, pid)
    from conftest import buy
    o = buy(client, ch, pid)
    client.post("/api/support", headers=ch, json={"email": "buyer@example.com", "subject": "refund please", "body": "text", "order_number": o["number"]})
    blob = client.get("/api/seller/orders", headers=h).text + client.get("/api/seller/tickets", headers=h).text + client.get("/api/seller/analytics", headers=h).text
    assert "buyer@example.com" not in blob and "buyer" not in blob.lower().replace("buyers", "")
