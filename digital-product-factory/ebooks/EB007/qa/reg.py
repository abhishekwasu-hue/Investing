"""Shared registry for the EB007 expansion: tables (T), scalar facts (N) and helpers. Every number in the new text comes from here."""
import importlib.util, math
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING
from pathlib import Path
_spec = importlib.util.spec_from_file_location("tt", str(Path(__file__).resolve().parent / "eb007_table_tune.py"))
_tt = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_tt)
T = {}; N = {}
def r(x, dp=0):
    q = D(str(x)).quantize(D(1) if dp == 0 else D(1).scaleb(-dp), rounding=ROUND_HALF_UP)
    return q
def f(x, dp=0):
    """format with thousands separators, minus sign as '-'"""
    q = r(x, dp); s = f"{abs(q):,.{dp}f}"
    return ("-" + s) if q < 0 else s
def ceil(x): return int(D(str(x)).to_integral_value(rounding=ROUND_CEILING))
def table(head, rows, align=None):
    align = align or ["---"] * len(head)
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(a for a in align) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return _tt.process("\n".join(out)) + "\n"
