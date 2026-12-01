from dataclasses import dataclass
from typing import Protocol


class InvalidSignature(Exception):
    pass


@dataclass
class ProviderEvent:
    event_id: str
    type: str  # payment.captured | payment.failed
    provider_order_id: str
    provider_payment_id: str | None
    amount_minor: int
    currency: str
    failure_reason: str | None = None
    raw: dict | None = None


class PaymentProvider(Protocol):
    name: str
    is_sandbox: bool

    def create_order(self, *, order_number: str, amount_minor: int, currency: str) -> dict: ...
    def verify_webhook(self, raw: bytes, headers: dict) -> ProviderEvent: ...
    def refund(self, *, provider_payment_id: str, amount_minor: int) -> str: ...
