"""Razorpay adapter (Orders API + webhook verification). Not live-enabled: requires settings.live_payments_enabled
for live keys and the legal/provider gates in docs/PAYMENT_LEGAL_GATES.md. Verify against official docs before go-live."""
import hashlib
import hmac
import json

import httpx

from ..config import settings
from .base import InvalidSignature, ProviderEvent, ProviderUnavailable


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
        d = self._post("/orders", {"amount": amount_minor, "currency": currency, "receipt": order_number})
        return {"provider_order_id": d["id"], "client": self.client_payload(d["id"], amount_minor, currency)}

    def client_payload(self, provider_order_id: str, amount_minor: int, currency: str) -> dict:
        return {"key_id": settings.razorpay_key_id, "order_id": provider_order_id, "amount": amount_minor, "currency": currency}

    def _post(self, path: str, body: dict, headers: dict | None = None) -> dict:
        try:
            r = httpx.post(settings.razorpay_api_base + path, auth=self.auth, timeout=20, json=body, headers=headers or {})
            r.raise_for_status()
            return r.json()
        except (httpx.HTTPError, ValueError) as e:
            raise ProviderUnavailable(type(e).__name__) from e

    @staticmethod
    def verify_checkout_signature(order_id: str, payment_id: str, signature: str) -> bool:
        """Checkout success callback: hmac_sha256(order_id + "|" + payment_id, key_secret) (Razorpay docs; order_id must be OUR stored id)."""
        expected = hmac.new(settings.razorpay_key_secret.encode(), f"{order_id}|{payment_id}".encode(), hashlib.sha256).hexdigest()
        return hmac.compare_digest(expected.encode(), (signature or "").encode())

    def verify_webhook(self, raw: bytes, headers: dict) -> ProviderEvent:
        expected = hmac.new(settings.razorpay_webhook_secret.encode(), raw, hashlib.sha256).hexdigest()
        if not settings.razorpay_webhook_secret or not hmac.compare_digest(headers.get("x-razorpay-signature", "").encode(), expected.encode()):
            raise InvalidSignature("bad signature")
        d = json.loads(raw)
        # payment.captured / order.paid both mean "money captured for our order"; payment.failed = failure; others (e.g. payment.authorized) are ignored.
        etype = {"payment.captured": "payment.captured", "order.paid": "payment.captured", "payment.failed": "payment.failed"}.get(d["event"], "ignored." + d["event"])
        event_id = headers.get("x-razorpay-event-id") or "sha256:" + hashlib.sha256(raw).hexdigest()  # never empty: two events must not look like duplicates
        ent = ((d.get("payload") or {}).get("payment") or {}).get("entity")
        if ent is None:  # events that are not about a payment (settlements, refunds without a payment entity...): acknowledged, not processed
            return ProviderEvent(event_id=event_id, type="ignored." + d["event"], provider_order_id="", provider_payment_id=None, amount_minor=0, currency="", raw=d)
        return ProviderEvent(event_id=event_id, type=etype, provider_order_id=ent.get("order_id") or "",
                             provider_payment_id=ent["id"], amount_minor=int(ent["amount"]), currency=ent["currency"],
                             failure_reason=ent.get("error_description"), raw=d)

    def refund(self, *, provider_payment_id: str, amount_minor: int, idempotency_key: str) -> str:
        # X-Refund-Idempotency (Razorpay docs, "idempotent refunds"): repeating the request after a timeout returns the same refund instead of paying twice
        return self._post(f"/payments/{provider_payment_id}/refund", {"amount": amount_minor}, {"X-Refund-Idempotency": idempotency_key})["id"]
