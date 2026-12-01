"""Transactional email templates and triggers (plain text). Each function is safe to call inside a request: it never raises."""
import logging
from datetime import datetime, timedelta, timezone

from itsdangerous import BadSignature, URLSafeTimedSerializer

from . import models as m
from .config import settings
from .mailer import send_mail
from .money import format_money

log = logging.getLogger("amw.mail")
FOOT = f"\n\n— {{brand}}\nQuestions? {{url}}/help\nThis is a transactional message about your account or order."


def _foot() -> str:
    return FOOT.format(brand=settings.brand_name, url=settings.public_url)


def _safe(kind: str, to: str | None, subject: str, body: str, user_id: int | None = None) -> None:
    if not to:
        return
    try:
        send_mail(to, f"[{settings.brand_name}] {subject}", body + _foot(), kind=kind, user_id=user_id)
    except Exception:  # noqa: BLE001
        log.exception("email %s could not be queued", kind)


# ---- verification token -------------------------------------------------------------------------------------------------------
def _ser() -> URLSafeTimedSerializer:
    return URLSafeTimedSerializer(settings.secret_key, salt="verify-email-v1")


def make_verify_token(user: m.User) -> str:
    return _ser().dumps({"u": user.id, "e": user.email})


def read_verify_token(token: str, max_age: int = 3 * 86400) -> dict | None:
    try:
        return _ser().loads(token, max_age=max_age)
    except BadSignature:
        return None


def verification(user: m.User) -> None:
    link = f"{settings.public_url}/verify-email?token={make_verify_token(user)}"
    _safe("verify_email", user.email, "Confirm your email address", f"Hello {user.display_name or ''},\n\nConfirm your email address by opening this link (valid 3 days):\n{link}\n\nIf you did not create an account, ignore this message.", user.id)


def password_reset(user: m.User, token: str, minutes: int) -> None:
    _safe("password_reset", user.email, "Reset your password", f"Use this code to reset your password (valid {minutes} minutes):\n\n{token}\n\nOr open {settings.public_url}/forgot and paste it. If you did not ask for this, ignore the message — your password is unchanged.", user.id)


def order_paid(db, order: m.Order) -> None:
    user = db.get(m.User, order.user_id)
    lines = "\n".join(f"  • {i.title_snapshot} ({i.license_kind} licence) — {format_money(i.net_minor, order.currency)}" for i in order.items)
    disc = f"\nDiscount: {format_money(order.discount_minor, order.currency)}" if order.discount_minor else ""
    _safe("order_confirmation", user.email, f"Order {order.number} confirmed — payment received",
          f"Thank you! Your payment was received.\n\nOrder {order.number}\n{lines}{disc}\nTotal paid: {format_money(order.total_minor, order.currency)}\n\n"
          f"Your receipt record: {settings.public_url}/orders/{order.number}\n(The invoice record is not a tax invoice until the tax format has been reviewed.)", user.id)
    _safe("product_delivery", user.email, "Your files are ready to download",
          f"Your purchase from order {order.number} is in your library:\n{settings.public_url}/library\n\nDownload links are private and expire after a few minutes; you can generate a new link any time.", user.id)


def payment_failed(db, order: m.Order) -> None:
    user = db.get(m.User, order.user_id)
    _safe("payment_failed", user.email, f"Payment for order {order.number} did not complete",
          f"Your payment for order {order.number} ({format_money(order.total_minor, order.currency)}) did not complete and no files were released. No charge is kept for a failed payment; if your bank shows a hold it is released by the bank. You can try again from your cart.", user.id)


def refund(db, order: m.Order, amount_minor: int, full: bool) -> None:
    user = db.get(m.User, order.user_id)
    _safe("refund", user.email, f"Refund for order {order.number}",
          f"A {'full' if full else 'partial'} refund of {format_money(amount_minor, order.currency)} was recorded for order {order.number}."
          f"{' Access to the files in this order was removed.' if full else ''}\nThe time for the money to reach your account depends on your bank or payment method.", user.id)


def seller_registered(user: m.User, legal_name: str) -> None:
    _safe("seller_registration", user.email, "We received your seller application",
          f"Thanks, {legal_name}. Your seller application is pending review. Complete your KYC details and shop profile in the seller dashboard; we will email you when your account is approved.", user.id)
    admin_alert("New seller application", f"Seller application from {legal_name} ({user.email}) is awaiting review.")


def seller_decision(db, seller: m.Seller, decision: str) -> None:
    user = db.get(m.User, seller.user_id)
    text = {"approve": "Your seller account has been approved. You can now list products (each listing is reviewed before it goes live).",
            "reject": "Your seller application was not approved. Reply to support if you want to know more.",
            "suspend": "Your seller account has been suspended. Contact support for details."}[decision]
    _safe("seller_decision", user.email, "Update on your seller account", text, user.id)


def product_decision(db, product: m.Product, decision: str, reason: str | None = None) -> None:
    if not product.shop_id:
        return
    shop = db.get(m.Shop, product.shop_id)
    user = db.get(m.User, shop.seller.user_id)
    text = {"approved": f"“{product.title}” was approved. It will go live when published.", "rejected": f"“{product.title}” was not approved. Reason: {reason or 'see the moderator note in your dashboard'}.",
            "published": f"“{product.title}” is now live in the marketplace."}[decision]
    _safe("product_decision", user.email, f"Listing {decision}: {product.title}", text, user.id)


def admin_alert(subject: str, body: str) -> None:
    _safe("admin_alert", settings.admin_alert_email, f"ALERT: {subject}", body)
