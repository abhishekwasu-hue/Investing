"""Integer minor-unit money helpers. Floats are never used for money."""
from decimal import ROUND_HALF_EVEN, Decimal

CURRENCY_EXPONENT = {"INR": 2, "USD": 2, "EUR": 2, "GBP": 2, "JPY": 0}


def exponent(currency: str) -> int:
    try:
        return CURRENCY_EXPONENT[currency]
    except KeyError as e:
        raise ValueError(f"unsupported currency {currency}") from e


def apply_bps(amount_minor: int, bps: int) -> int:
    """amount * bps / 10000 using banker's rounding on Decimal, returned as int minor units."""
    if amount_minor < 0 or not 0 <= bps <= 10000:
        raise ValueError("invalid amount or bps")
    return int((Decimal(amount_minor) * Decimal(bps) / Decimal(10000)).quantize(Decimal(1), rounding=ROUND_HALF_EVEN))


def format_money(amount_minor: int, currency: str, locale: str = "en") -> str:
    e = exponent(currency)
    sign = "-" if amount_minor < 0 else ""
    q = Decimal(abs(amount_minor)).scaleb(-e).quantize(Decimal(1).scaleb(-e))
    symbols = {"INR": "₹", "USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥"}
    return f"{sign}{symbols.get(currency, currency + ' ')}{q:,}"
