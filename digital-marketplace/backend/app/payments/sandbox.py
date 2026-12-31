"""Sandbox provider. Nothing here moves real money; payments are only 'captured' via a signed sandbox webhook."""
import hashlib
import hmac
import json
import uuid

from ..config import settings
from .base import InvalidSignature, ProviderEvent


def sign(raw: bytes, secret: str | None = None) -> str:
    return hmac.new((secret or settings.sandbox_secret).encode(), raw, hashlib.sha256).hexdigest()


class SandboxProvider:
    name = "sandbox"
    is_sandbox = True

    def create_order(self, *, order_number: str, amount_minor: int, currency: str) -> dict:
        return {"provider_order_id": f"sbx_order_{uuid.uuid4().hex[:16]}", "client": self.client_payload("", amount_minor, currency)}

    def client_payload(self, provider_order_id: str, amount_minor: int, currency: str) -> dict:
        return {"sandbox": True, "amount": amount_minor, "currency": currency}

    def verify_webhook(self, raw: bytes, headers: dict) -> ProviderEvent:
        sig = headers.get("x-sandbox-signature", "")
        if not hmac.compare_digest(sig.encode(), sign(raw).encode()):
            raise InvalidSignature("bad signature")
        d = json.loads(raw)
        return ProviderEvent(event_id=d["event_id"], type=d["type"], provider_order_id=d["order_id"],
                             provider_payment_id=d.get("payment_id"), amount_minor=int(d["amount"]), currency=d["currency"],
                             failure_reason=d.get("reason"), raw=d)

    def refund(self, *, provider_payment_id: str, amount_minor: int, idempotency_key: str) -> str:
        return f"sbx_rfnd_{uuid.uuid4().hex[:12]}"
