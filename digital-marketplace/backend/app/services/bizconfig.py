"""Business configuration registry: every commercial knob lives in the `settings` table (key `cfg.<name>`) and is editable from the admin
dashboard by the owner role — no code or environment change. Unapproved features are registered as LOCKED (cannot be switched on)."""
import time

from ..db import SessionLocal
from ..money import CURRENCY_EXPONENT

LOCKED = "locked"


def _int(lo, hi):
    def v(x):
        if isinstance(x, bool) or not isinstance(x, int) or not lo <= x <= hi:
            raise ValueError(f"must be an integer between {lo} and {hi}")
        return x
    return v


def _opt_int(lo, hi):
    def v(x):
        return None if x is None else _int(lo, hi)(x)
    return v


def _text(maxlen):
    def v(x):
        if not isinstance(x, str) or len(x) > maxlen:
            raise ValueError(f"must be text up to {maxlen} characters")
        return x.strip()
    return v


def _bool(x):
    if not isinstance(x, bool):
        raise ValueError("must be true or false")
    return x


def _currencies(x):
    if not isinstance(x, list) or not x or any(c not in CURRENCY_EXPONENT for c in x):
        raise ValueError(f"must be a non-empty list of supported currency codes {sorted(CURRENCY_EXPONENT)}")
    return list(dict.fromkeys(x))


def _currency(x):
    if x not in CURRENCY_EXPONENT:
        raise ValueError("unknown currency")
    return x


def _fee_map(x):
    if not isinstance(x, dict) or any(k not in CURRENCY_EXPONENT or not isinstance(v, int) or v < 0 for k, v in x.items()):
        raise ValueError("must map currency codes to non-negative integer minor-unit amounts")
    return x


# key: (group, description, default, validator, locked_reason|None)
REGISTRY: dict[str, tuple] = {
    "download.max_per_file": ("Downloads", "Maximum downloads per file per purchase (applies to new purchases)", 5, _int(1, 100), None),
    "download.link_ttl_seconds": ("Downloads", "Lifetime of a signed download link, in seconds", 300, _int(30, 3600), None),
    "currency.supported": ("Currency", "Currencies customers can pay in (a product needs a price in a currency to be sold in it)", ["INR", "USD"], _currencies, None),
    "currency.default": ("Currency", "Default storefront currency", "INR", _currency, None),
    "refund.window_days": ("Refunds", "Days after payment within which support/finance staff may refund (empty = no limit). Owner can always override.", None, _opt_int(0, 3650), None),
    "refund.policy_summary": ("Refunds", "One-sentence refund summary shown on product pages and at checkout (must match the reviewed refund policy)", "", _text(300), None),
    "tax.enabled": ("Tax", "Add tax to order totals. Enable only after the tax treatment has been confirmed by a qualified professional.", False, _bool, None),
    "tax.rate_bps": ("Tax", "Tax rate in basis points (1800 = 18.00%), applied to the discounted item price (tax-exclusive pricing)", 0, _int(0, 10000), None),
    "tax.label": ("Tax", "Tax label printed on receipts (for example GST)", "Tax", _text(20), None),
    "payout.min_minor": ("Seller payouts", "Minimum seller balance (minor units) before a settlement is created", 0, _int(0, 10**9), None),
    "payout.hold_days": ("Seller payouts", "Only earnings older than this many days are included in a settlement", 0, _int(0, 365), None),
    "payout.live_enabled": ("Seller payouts", "Real-money seller payouts", False, _bool, "Live payouts are not available: provider onboarding and legal approval are required (docs/PAYMENT_LEGAL_GATES.md). Settlements are sandbox records only."),
    "featured.listing_fee_minor": ("Featured listings", "Fee per featured listing by currency (reference only)", {}, _fee_map, None),
    "featured.billing_enabled": ("Featured listings", "Charge sellers for featured listings", False, _bool, "Not available: no billing flow exists and prices are not approved. Admins can still feature products manually at no charge."),
    "subscriptions.paid_billing_enabled": ("Subscriptions", "Recurring paid subscriptions", False, _bool, "Not available: recurring billing needs an approved provider and legal terms. Free approved plans still work."),
    "international.settlements_enabled": ("Seller payouts", "Settlements to sellers outside India", False, _bool, "Not available until provider capabilities and legal requirements are verified."),
}
_cache: dict = {"t": 0.0, "v": {}}


def defaults() -> dict:
    return {k: spec[2] for k, spec in REGISTRY.items()}


def _load() -> dict:
    from ..models import Setting
    with SessionLocal() as db:
        return {s.key[4:]: s.value.get("value") for s in db.query(Setting).filter(Setting.key.like("cfg.%"))}


def invalidate() -> None:
    _cache["t"] = 0.0


def cfg(key: str):
    """Current value (DB override or default). Cached for a few seconds per process; edits invalidate the cache of the editing process."""
    if time.monotonic() - _cache["t"] > 5:
        try:
            _cache["v"], _cache["t"] = _load(), time.monotonic()
        except Exception:  # noqa: BLE001 - DB unavailable: fall back to defaults rather than failing requests
            _cache["v"], _cache["t"] = {}, time.monotonic()
    return _cache["v"].get(key, REGISTRY[key][2])


def validate(key: str, value):
    if key not in REGISTRY:
        raise KeyError(key)
    group, desc, default, validator, locked = REGISTRY[key]
    if locked and value is not False and value != default:
        raise PermissionError(locked)
    return validator(value)
