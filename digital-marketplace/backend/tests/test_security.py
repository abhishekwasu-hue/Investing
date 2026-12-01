"""Abuse-case tests: injection, XSS storage, privilege escalation, mass assignment, header hardening."""
from conftest import PDF, auth, buy, create_published, mk_user

from app import models as m


def test_sql_injection_strings_are_inert(client, ah, category):
    create_published(client, ah, category, "Normal Title Here")
    for payload in ["' OR 1=1 --", "x'; DROP TABLE products; --", "%' UNION SELECT email FROM users --"]:
        r = client.get("/api/products", params={"q": payload, "category": payload, "language": payload, "fmt": payload})
        assert r.status_code == 200 and r.json()["total"] == 0
    assert client.get("/api/products").json()["total"] == 1  # table intact


def test_xss_payload_stored_verbatim_and_served_as_json_only(client, ah, category):
    xss = "<script>alert(1)</script>"
    pid = client.post("/api/admin/products", headers=ah, json={"title": "XSS Title " + xss, "description": xss * 3, "category_id": category.id,
                      "prices": [{"currency": "INR", "amount_minor": 1}]}).json()["id"]
    r = client.get(f"/api/admin/products/{pid}", headers=ah)
    assert r.headers["content-type"].startswith("application/json") and xss in r.json()["description"]  # React escapes on render; never HTML-served
    assert r.headers["x-content-type-options"] == "nosniff" and r.headers["x-frame-options"] == "DENY"


def test_no_privilege_escalation_paths(client, db, ch, customer):
    # role is not mass-assignable on register
    r = client.post("/api/auth/register", json={"email": "evil@example.com", "password": "a-long-password-1", "role": "super_admin"})
    assert r.json()["role"] == "customer"
    # becoming a seller does not grant staff access
    client.post("/api/seller/register", headers=ch, json={"legal_name": "Eve LLP"})
    h = auth(db.get(m.User, customer.id))
    assert client.get("/api/admin/overview", headers=h).status_code == 403
    assert client.post("/api/admin/users/1/role", headers=h, json={"role": "super_admin"}).status_code == 403
    assert client.get("/api/admin/users", headers=h).status_code == 403
    # staff accounts cannot become sellers
    adm = mk_user(db, "staff@example.com", "admin")
    assert client.post("/api/seller/register", headers=auth(adm), json={"legal_name": "Staff LLP"}).status_code == 403


def test_role_change_revokes_existing_sessions(client, db, ah, customer, ch):
    assert client.get("/api/auth/me", headers=ch).status_code == 200
    client.post(f"/api/admin/users/{customer.id}/role", headers=ah, json={"role": "support"})
    assert client.get("/api/auth/me", headers=ch).status_code == 401  # old token invalid after role change


def test_forged_and_expired_tokens_rejected(client, customer):
    import jwt, time
    from app.config import settings
    bad = jwt.encode({"sub": str(customer.id), "tv": 0, "mfa": True, "exp": time.time() + 60}, "wrong-secret-wrong-secret-wrong!!", algorithm="HS256")
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {bad}"}).status_code == 401
    old = jwt.encode({"sub": str(customer.id), "tv": 0, "mfa": True, "exp": time.time() - 10}, settings.secret_key, algorithm="HS256")
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {old}"}).status_code == 401
    none_alg = jwt.encode({"sub": str(customer.id), "tv": 0, "exp": time.time() + 60}, "", algorithm="none")
    assert client.get("/api/auth/me", headers={"Authorization": f"Bearer {none_alg}"}).status_code == 401


def test_order_and_invoice_idor(client, ah, ch, category, db):
    pid = create_published(client, ah, category)
    o = buy(client, ch, pid)
    other = auth(mk_user(db, "snoop@example.com"))
    assert client.get(f"/api/orders/{o['number']}", headers=other).status_code == 404
    assert client.get("/api/orders", headers=other).json() == []
    assert client.post(f"/api/payments/sandbox/{o['payment']['provider_order_id']}/success", headers=other).status_code == 404


def test_sandbox_endpoints_disabled_in_production(client, ch, monkeypatch):
    from app.config import settings
    monkeypatch.setattr(settings, "env", "production")
    assert client.post("/api/payments/sandbox/x/success", headers=ch).status_code == 404
    import pytest
    from app.payments import get_provider
    with pytest.raises(RuntimeError):
        get_provider("sandbox")


def test_live_razorpay_keys_blocked_without_gate(monkeypatch):
    import pytest
    from app.config import settings
    from app.payments.razorpay import RazorpayProvider
    monkeypatch.setattr(settings, "razorpay_key_id", "rzp_live_abc")
    monkeypatch.setattr(settings, "razorpay_key_secret", "s")
    monkeypatch.setattr(settings, "live_payments_enabled", False)
    with pytest.raises(RuntimeError, match="disabled by compliance gate"):
        RazorpayProvider()
    monkeypatch.setattr(settings, "razorpay_key_id", "rzp_test_abc")
    assert RazorpayProvider().is_sandbox is True


def test_razorpay_webhook_signature_and_event_parsing(monkeypatch):
    import hashlib, hmac, json
    import pytest
    from app.config import settings
    from app.payments.base import InvalidSignature
    from app.payments.razorpay import RazorpayProvider
    monkeypatch.setattr(settings, "razorpay_key_id", "rzp_test_abc")
    monkeypatch.setattr(settings, "razorpay_key_secret", "s")
    monkeypatch.setattr(settings, "razorpay_webhook_secret", "whsec")
    body = json.dumps({"event": "payment.captured", "payload": {"payment": {"entity": {"id": "pay_1", "order_id": "order_1", "amount": 49900, "currency": "INR"}}}}).encode()
    sig = hmac.new(b"whsec", body, hashlib.sha256).hexdigest()
    ev = RazorpayProvider().verify_webhook(body, {"x-razorpay-signature": sig, "x-razorpay-event-id": "evt_1"})
    assert (ev.event_id, ev.provider_order_id, ev.amount_minor, ev.type) == ("evt_1", "order_1", 49900, "payment.captured")
    with pytest.raises(InvalidSignature):
        RazorpayProvider().verify_webhook(body + b" ", {"x-razorpay-signature": sig, "x-razorpay-event-id": "evt_1"})


def test_upload_size_limit(client, ah, category, monkeypatch):
    from app.config import settings
    monkeypatch.setattr(settings, "max_upload_bytes", 100)
    pid = client.post("/api/admin/products", headers=ah, json={"title": "Size limit test", "category_id": category.id}).json()["id"]
    assert client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("a.pdf", PDF)}).status_code == 422


def test_password_reset_flow_single_use_and_no_enumeration(client, customer):
    from app import mailer
    mailer.outbox.clear()
    assert client.post("/api/auth/forgot", json={"email": "nobody@example.com"}).json() == {"ok": True}
    assert mailer.outbox == []  # unknown address: same response, no mail
    assert client.post("/api/auth/forgot", json={"email": customer.email}).json() == {"ok": True}
    token = mailer.outbox[-1]["body"].split("\n\n")[1].strip()
    old = {"Authorization": f"Bearer {__import__('conftest').auth(customer)['Authorization'][7:]}"}
    assert client.get("/api/auth/me", headers=old).status_code == 200
    assert client.post("/api/auth/reset", json={"token": token, "new_password": "short"}).status_code == 422
    assert client.post("/api/auth/reset", json={"token": "garbage", "new_password": "a-brand-new-password"}).status_code == 400
    assert client.post("/api/auth/reset", json={"token": token, "new_password": "a-brand-new-password"}).status_code == 200
    assert client.post("/api/auth/reset", json={"token": token, "new_password": "another-new-password"}).status_code == 400  # single use
    assert client.get("/api/auth/me", headers=old).status_code == 401  # old sessions revoked
    assert client.post("/api/auth/login", json={"email": customer.email, "password": "correct-horse-battery"}).status_code == 401
    assert client.post("/api/auth/login", json={"email": customer.email, "password": "a-brand-new-password"}).status_code == 200


def test_reset_token_expires(client, customer, monkeypatch):
    from app import mailer
    from app.config import settings
    import time
    mailer.outbox.clear()
    client.post("/api/auth/forgot", json={"email": customer.email})
    token = mailer.outbox[-1]["body"].split("\n\n")[1].strip()
    monkeypatch.setattr(settings, "reset_token_ttl_seconds", 0)
    time.sleep(1.1)
    assert client.post("/api/auth/reset", json={"token": token, "new_password": "a-brand-new-password"}).status_code == 400


def test_personalised_pdf_watermark(client, ah, ch, category):
    import io
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter()
    for _ in range(3):
        w.add_blank_page(300, 400)
    buf = io.BytesIO()
    w.write(buf)
    pid = client.post("/api/admin/products", headers=ah, json={"title": "Watermarked Guide", "category_id": category.id, "description": "d" * 30,
                      "attributes": {"watermark": True}, "prices": [{"currency": "INR", "amount_minor": 100}]}).json()["id"]
    client.post(f"/api/admin/products/{pid}/files", headers=ah, files={"file": ("g.pdf", buf.getvalue())})
    for s in ("submit", "approve", "publish"):
        client.post(f"/api/admin/products/{pid}/{s}", headers=ah)
    buy(client, ch, pid)
    e = client.get("/api/library", headers=ch).json()[0]
    r = client.get(client.post(f"/api/library/{e['entitlement_id']}/files/{e['files'][0]['id']}/link", headers=ch).json()["url"])
    assert r.status_code == 200 and r.headers["x-watermarked"] == "1"
    pdf = PdfReader(io.BytesIO(r.content))
    assert len(pdf.pages) == 3 and all("buyer@example.com" in pg.extract_text() for pg in pdf.pages)
    assert r.content != buf.getvalue()


def _razorpay_env(monkeypatch):
    import httpx
    from app.config import settings
    for k, v in (("payment_provider", "razorpay"), ("razorpay_key_id", "rzp_test_abc"), ("razorpay_key_secret", "secret_xyz"), ("razorpay_webhook_secret", "whsec")):
        monkeypatch.setattr(settings, k, v)
    sent = {}

    def fake_post(url, **kw):
        sent["url"], sent["json"], sent["auth"] = url, kw.get("json"), kw.get("auth")
        return httpx.Response(200, json={"id": "order_TEST123"}, request=httpx.Request("POST", url))
    monkeypatch.setattr(httpx, "post", fake_post)
    return sent


def test_razorpay_checkout_flow_with_mocked_api(client, ah, ch, category, monkeypatch, db):
    """Exercises create-order (paise amount, receipt <= 40 chars, basic auth), client-signature confirm, and webhook idempotency. API is mocked: NOT a live Razorpay test."""
    import hashlib, hmac, json
    from conftest import create_published
    pid = create_published(client, ah, category, inr=49900)
    sent = _razorpay_env(monkeypatch)
    client.post("/api/cart", headers=ch, json={"product_id": pid})
    o = client.post("/api/checkout", headers=ch, json={"currency": "INR"}).json()
    assert sent["url"].endswith("/v1/orders") and sent["json"]["amount"] == 49900 and sent["json"]["currency"] == "INR" and len(sent["json"]["receipt"]) <= 40
    assert sent["auth"] == ("rzp_test_abc", "secret_xyz")
    assert o["client"]["key_id"] == "rzp_test_abc" and o["client"]["order_id"] == "order_TEST123" and o["payment"]["sandbox"] is True
    good = hmac.new(b"secret_xyz", b"order_TEST123|pay_1", hashlib.sha256).hexdigest()
    assert client.post("/api/payments/razorpay/confirm", headers=ch, json={"razorpay_order_id": "order_TEST123", "razorpay_payment_id": "pay_1", "razorpay_signature": "bad"}).status_code == 400
    assert client.get("/api/library", headers=ch).json() == []  # forged signature grants nothing
    from conftest import auth, mk_user
    assert client.post("/api/payments/razorpay/confirm", headers=auth(mk_user(db, "thief@example.com")), json={"razorpay_order_id": "order_TEST123", "razorpay_payment_id": "pay_1", "razorpay_signature": good}).status_code == 404
    assert client.post("/api/payments/razorpay/confirm", headers=ch, json={"razorpay_order_id": "order_TEST123", "razorpay_payment_id": "pay_1", "razorpay_signature": good}).json() == {"order_status": "paid"}
    # the webhook for the same payment afterwards is a harmless no-op
    body = json.dumps({"event": "payment.captured", "payload": {"payment": {"entity": {"id": "pay_1", "order_id": "order_TEST123", "amount": 49900, "currency": "INR"}}}}).encode()
    sig = hmac.new(b"whsec", body, hashlib.sha256).hexdigest()
    r = client.post("/api/payments/webhooks/razorpay", content=body, headers={"x-razorpay-signature": sig, "x-razorpay-event-id": "evt_9"})
    assert r.status_code == 200
    assert len(client.get("/api/library", headers=ch).json()) == 1 and db.query(m.Invoice).count() == 1
    assert client.post("/api/payments/webhooks/razorpay", content=body, headers={"x-razorpay-signature": sig, "x-razorpay-event-id": "evt_9"}).json()["result"] == "duplicate"


def test_profile_update_and_change_password(client, customer, ch):
    r = client.patch("/api/auth/me", headers=ch, json={"display_name": "Asha", "country": "us", "role": "super_admin", "email": "x@example.com"})
    assert r.json()["country"] == "US" and r.json()["display_name"] == "Asha" and r.json()["role"] == "customer" and r.json()["email"] == customer.email
    assert client.patch("/api/auth/me", headers=ch, json={"country": "USA"}).status_code == 422
    assert client.post("/api/auth/change-password", headers=ch, json={"current_password": "wrong-wrong-wrong", "new_password": "a-brand-new-password"}).status_code == 400
    assert client.post("/api/auth/change-password", headers=ch, json={"current_password": "correct-horse-battery", "new_password": "a-brand-new-password"}).status_code == 200
    assert client.get("/api/auth/me", headers=ch).status_code == 401  # sessions revoked
    assert client.post("/api/auth/login", json={"email": customer.email, "password": "a-brand-new-password"}).status_code == 200


def test_razorpay_order_paid_and_authorized_events(monkeypatch):
    import hashlib, hmac, json
    from app.config import settings
    from app.payments.razorpay import RazorpayProvider
    for k, v in (("razorpay_key_id", "rzp_test_abc"), ("razorpay_key_secret", "s"), ("razorpay_webhook_secret", "whsec")):
        monkeypatch.setattr(settings, k, v)
    def ev(name):
        body = json.dumps({"event": name, "payload": {"payment": {"entity": {"id": "pay_1", "order_id": "order_1", "amount": 100, "currency": "INR"}}}}).encode()
        return RazorpayProvider().verify_webhook(body, {"x-razorpay-signature": hmac.new(b"whsec", body, hashlib.sha256).hexdigest(), "x-razorpay-event-id": "e1"}).type
    assert ev("order.paid") == "payment.captured" and ev("payment.failed") == "payment.failed" and ev("payment.authorized").startswith("ignored.")
