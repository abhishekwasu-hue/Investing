"""Helpers for the EB008 expansion generators. All figures in the new chapters are computed here with Decimal and asserted."""
from decimal import Decimal as Dm, ROUND_HALF_UP
def q(x, n=1):
    return Dm(str(x)).quantize(Dm(1).scaleb(-n), rounding=ROUND_HALF_UP)
def f(x, n=1):
    """format a Decimal/number to n decimals as plain text"""
    return f"{q(x, n):.{n}f}"
def tbl(head, rows, w=None):
    cols = len(head); w = w or [1] * cols
    tot = sum(w); dashes = [max(3, round(60 * x / tot)) for x in w]
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("-" * d for d in dashes) + "|"]
    for r in rows:
        assert len(r) == cols, r
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)
SAFE = "Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting."
