"""Razorpay adapter (Orders API + webhook verification). Not live-enabled: requires settings.live_payments_enabled
for live keys and the legal/provider gates in docs/PAYMENT_LEGAL_GATES.md. Verify against official docs before go-live."""
import hashlib
import hmac
import json

import httpx

from ..config import settings
from .base import InvalidSignature, ProviderEvent



class RazorpayProvider:
    name = "razorpay"

    def __init__(self):
        if not settings.razorpay_key_id or not settings.razorpay_key_secret:
            raise RuntimeError("Razorpay keys not configured")
        self.is_sandbox = settings.razorpay_key_id.startswith("rzp_test_")
        if not self.is_sandbox and not settings.live_payments_enabled:
            raise RuntimeError("Live payments are disabled by compliance gate (AMW_LIVE_PAYMENTS_ENABLED)")
        self.auth = (settings.razorpay_key_id, settings.razorpay_key_secret)

    def create_order(self, *, order_number: str, amount_minor: int, currency: str) -> dict:
        r = httpx.post(f"{settings.razorpay_api_base}/orders", auth=self.auth, timeout=20,
                       json={"amount": amount_minor, "currency": currency, "receipt": order_number})
        r.raise_for_status()
        d = r.json()
        return {"provider_order_id": d["id"], "client": {"key_id": settings.razorpay_key_id, "order_id": d["id"],
                                                          "amount": amount_minor, "currency": currency}}

    @staticmethod
    def verify_checkout_signature(order_id: str, payment_id: str, signature: str) -> bool:
        """Checkout success callback: hmac_sha256(order_id + "|" + payment_id, key_secret) (Razorpay docs; order_id must be OUR stored id)."""
        expected = hmac.new(settings.razorpay_key_secret.encode(), f"{order_id}|{payment_id}".encode(), hashlib.sha256).hexdigest()
        return hmac.compare_digest(expected, signature or "")

    def verify_webhook(self, raw: bytes, headers: dict) -> ProviderEvent:
        expected = hmac.new(settings.razorpay_webhook_secret.encode(), raw, hashlib.sha256).hexdigest()
        if not settings.razorpay_webhook_secret or not hmac.compare_digest(headers.get("x-razorpay-signature", ""), expected):
            raise InvalidSignature("bad signature")
        d = json.loads(raw)
        # payment.captured / order.paid both mean "money captured for our order"; payment.failed = failure; others (e.g. payment.authorized) are ignored.
        etype = {"payment.captured": "payment.captured", "order.paid": "payment.captured", "payment.failed": "payment.failed"}.get(d["event"], "ignored." + d["event"])
        ent = d["payload"]["payment"]["entity"]
        return ProviderEvent(event_id=headers.get("x-razorpay-event-id", ""), type=etype, provider_order_id=ent["order_id"],
                             provider_payment_id=ent["id"], amount_minor=int(ent["amount"]), currency=ent["currency"],
                             failure_reason=ent.get("error_description"), raw=d)

    def refund(self, *, provider_payment_id: str, amount_minor: int) -> str:
        r = httpx.post(f"{settings.razorpay_api_base}/payments/{provider_payment_id}/refund", auth=self.auth, json={"amount": amount_minor}, timeout=20)
        r.raise_for_status()
        return r.json()["id"]
