"""Email workflows against the in-memory console backend (no real mail). SMTP delivery is tested against Mailpit in CI (test_smtp_mailpit)."""
import os
import smtplib

import pytest
from conftest import PDF, auth, buy, create_published, mk_user

from app import mailer, models as m


@pytest.fixture(autouse=True)
def clear_outbox():
    mailer.outbox.clear()
    yield


def kinds():
    return [x["kind"] for x in mailer.outbox]


def test_registration_sends_verification_and_link_verifies_once_bound_to_address(client, db):
    from app import emails
    client.post("/api/auth/register", json={"email": "newbie@example.com", "password": "a-long-password-1", "display_name": "Newbie"})
    assert kinds() == ["verify_email"]
    link = next(l for l in mailer.outbox[0]["body"].split() if "verify-email?token=" in l)
    token = link.split("token=")[1]
    h = {"Authorization": "Bearer " + client.post("/api/auth/login", json={"email": "newbie@example.com", "password": "a-long-password-1"}).json()["access_token"]}
    assert client.get("/api/auth/me", headers=h).json()["email_verified"] is False
    assert client.post("/api/auth/verify-email", json={"token": "garbage"}).status_code == 400
    assert client.post("/api/auth/verify-email", json={"token": token}).status_code == 200
    assert client.get("/api/auth/me", headers=h).json()["email_verified"] is True
    assert client.post("/api/auth/resend-verification", headers=h).json()["already_verified"] is True
    # a token issued for another address can never verify a user whose email changed
    u = db.query(m.User).filter_by(email="newbie@example.com").one()
    t2 = emails.make_verify_token(u)
    u.email = "changed@example.com"; db.commit()
    assert client.post("/api/auth/verify-email", json={"token": t2}).status_code == 400


def test_purchase_emails_confirmation_delivery_failure_and_refund(client, ah, ch, category, customer):
    pid = create_published(client, ah, category, inr=49900)
    mailer.outbox.clear()
    o = buy(client, ch, pid)
    assert kinds() == ["order_confirmation", "product_delivery"]
    body = mailer.outbox[0]["body"]
    assert o["number"] in body and "₹499.00" in body and "not a tax invoice" in body and mailer.outbox[0]["to"] == customer.email
    mailer.outbox.clear()
    client.post(f"/api/admin/orders/{o['number']}/refund", headers=ah, json={"amount_minor": 10000})
    assert kinds() == ["refund"] and "partial" in mailer.outbox[0]["body"] and "₹100.00" in mailer.outbox[0]["body"]
    pid2 = create_published(client, ah, category, "Second Mail Book", 1000, files=[("m.pdf", PDF + b"m")])
    mailer.outbox.clear()
    buy(client, ch, pid2, outcome="fail")
    assert kinds() == ["payment_failed"]


def test_seller_and_moderation_emails_and_admin_alerts(client, db, ah, category, monkeypatch):
    from app.config import settings
    from test_marketplace import approve_commission, make_seller, seller_product
    monkeypatch.setattr(settings, "admin_alert_email", "alerts@example.com")
    mailer.outbox.clear()
    u = mk_user(db, "sell@example.com"); h = auth(u)
    client.post("/api/seller/register", headers=h, json={"legal_name": "Mail LLP"})
    assert sorted(kinds()) == ["admin_alert", "seller_registration"]
    client.post("/api/seller/kyc", headers=h, json={"pan_last4": "1234"})
    sid = client.get("/api/admin/sellers", headers=ah).json()[-1]["id"]
    mailer.outbox.clear()
    client.post(f"/api/admin/sellers/{sid}/decision", headers=ah, json={"decision": "approve"})
    assert kinds() == ["seller_decision"]
    client.post("/api/seller/shop", headers=h, json={"name": "Mail Shop"})
    approve_commission(client, ah)
    pid = seller_product(client, h, category, "Mail product book")
    client.post(f"/api/seller/products/{pid}/submit", headers=h)
    mailer.outbox.clear()
    client.post(f"/api/admin/products/{pid}/approve", headers=ah)
    client.post(f"/api/admin/products/{pid}/publish", headers=ah)
    assert kinds() == ["product_decision", "product_decision"] and "approved" in mailer.outbox[0]["subject"] and "published" in mailer.outbox[1]["subject"]
    # copyright complaint + dispute -> admin alerts
    mailer.outbox.clear()
    slug = client.get("/api/products").json()["items"][0]["slug"]
    client.post("/api/copyright-complaints", json={"product_slug": slug, "name": "X", "email": "x@example.com", "details": "mine"})
    client.post("/api/support", json={"email": "z@example.com", "subject": "chargeback", "body": "b", "kind": "dispute"})
    assert kinds() == ["admin_alert", "admin_alert"] and all(x["to"] == "alerts@example.com" for x in mailer.outbox)


def test_email_failure_never_breaks_checkout_and_is_logged_without_full_address(client, ah, ch, category, db, monkeypatch):
    from app.config import settings
    monkeypatch.setattr(settings, "env", "staging")        # hardened env without SMTP -> not_configured, never an exception
    pid = create_published(client, ah, category)
    o = buy(client, ch, pid)
    assert client.get(f"/api/orders/{o['number']}", headers=ch).json()["status"] == "paid"
    mailer.flush()
    logs = db.query(m.EmailLog).filter_by(status="not_configured").all()
    assert logs and all("@" in l.to_masked and "***" in l.to_masked and "buyer@example.com" not in l.to_masked for l in logs)


def test_smtp_errors_are_recorded_not_raised(db, monkeypatch):
    from app.config import settings
    monkeypatch.setattr(settings, "smtp_host", "127.0.0.1"); monkeypatch.setattr(settings, "smtp_port", 1)  # nothing listens
    assert mailer.send_mail("a@example.com", "s", "b", kind="t") == "queued"
    mailer.flush()
    assert db.query(m.EmailLog).filter_by(kind="t", status="failed").count() == 1


@pytest.mark.skipif(not os.environ.get("AMW_TEST_SMTP_HOST"), reason="AMW_TEST_SMTP_HOST not set (Mailpit not available; runs in CI)")
def test_smtp_delivery_to_mailpit(monkeypatch):
    import httpx
    from app.config import settings
    host = os.environ["AMW_TEST_SMTP_HOST"]
    monkeypatch.setattr(settings, "smtp_host", host); monkeypatch.setattr(settings, "smtp_port", int(os.environ.get("AMW_TEST_SMTP_PORT", "1025")))
    monkeypatch.setattr(settings, "smtp_starttls", False)
    api = os.environ.get("AMW_TEST_MAILPIT_API", f"http://{host}:8025")
    httpx.delete(f"{api}/api/v1/messages")
    mailer.send_mail("customer@example.com", "SMTP test", "hello via smtp", kind="smtp_test")
    mailer.flush()
    msgs = httpx.get(f"{api}/api/v1/messages").json()
    assert msgs["total"] == 1 and msgs["messages"][0]["Subject"] == "SMTP test" and msgs["messages"][0]["To"][0]["Address"] == "customer@example.com"
