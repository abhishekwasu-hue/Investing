"""Helpers for the EB005 expansion: tables with relative column widths, working-time arithmetic. All data fictional."""
import datetime as dt, re
from decimal import Decimal as D, ROUND_HALF_UP

V = {}   # placeholder name -> text

def money(x, dp=2):
    q = D(str(x)).quantize(D("0.01") if dp == 2 else D(1), rounding=ROUND_HALF_UP)
    return f"{q:,.{dp}f}"

def r2(x):
    return D(str(x)).quantize(D("0.01"), rounding=ROUND_HALF_UP)

def pct(a, b, dp=1):
    q = (D(a) * 100 / D(b)).quantize(D(1) if dp == 0 else D("0.1"), rounding=ROUND_HALF_UP)
    return f"{q}%"

def table(head, rows, widths=None, right=()):
    """Pipe table. The number of dashes in each separator cell sets pandoc's relative column widths.
    Each column gets at least enough width for the longest word of its header, so headers do not break mid-word."""
    n = len(head)
    widths = widths or [1] * n
    tot = sum(widths)
    share = [w / tot for w in widths]
    mins = [(max(len(wd) for wd in re.sub(r"[*]", "", h).split()) * 1.6 + 4) / 100 for h in head]
    assert sum(mins) < 1, head
    fixed = set()
    for _ in range(n):
        low = [i for i in range(n) if i not in fixed and share[i] < mins[i]]
        if not low: break
        for i in low: share[i] = mins[i]; fixed.add(i)
        rest = [i for i in range(n) if i not in fixed]
        rem = 1 - sum(share[i] for i in fixed)
        base = sum(widths[i] for i in rest)
        for i in rest: share[i] = rem * widths[i] / base
    cells = []
    for i, sh in enumerate(share):
        d = max(3, round(sh * 90))
        cells.append(("-" * (d - 1) + ":") if i in right else "-" * d)
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(cells) + "|"]
    for r in rows:
        assert len(r) == n, r
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)

# ---- working time: Monday-Friday, 09:00-17:00 (fictional policy), no holidays
OPEN, CLOSE = 9, 17
def is_wd(d): return d.weekday() < 5
def next_wd(d):
    d += dt.timedelta(days=1)
    while not is_wd(d): d += dt.timedelta(days=1)
    return d
def add_wd(d, n):
    for _ in range(n): d = next_wd(d)
    return d
def work_hours(a, b):
    """Working hours (float) between datetimes a<=b, counting only Mon-Fri 09:00-17:00."""
    assert a <= b
    tot = 0.0
    day = a.date()
    while day <= b.date():
        if is_wd(day):
            s = max(a, dt.datetime.combine(day, dt.time(OPEN)))
            e = min(b, dt.datetime.combine(day, dt.time(CLOSE)))
            if e > s: tot += (e - s).total_seconds() / 3600
        day += dt.timedelta(days=1)
    return round(tot, 2)
def add_work_hours(a, h):
    """Datetime reached after h working hours from a."""
    cur = a
    rem = h
    while True:
        day = cur.date()
        if not is_wd(day) or cur >= dt.datetime.combine(day, dt.time(CLOSE)):
            cur = dt.datetime.combine(next_wd(day), dt.time(OPEN)); continue
        if cur < dt.datetime.combine(day, dt.time(OPEN)):
            cur = dt.datetime.combine(day, dt.time(OPEN))
        avail = (dt.datetime.combine(day, dt.time(CLOSE)) - cur).total_seconds() / 3600
        if rem <= avail:
            return cur + dt.timedelta(hours=rem)
        rem -= avail
        cur = dt.datetime.combine(next_wd(day), dt.time(OPEN))
def median(xs):
    s = sorted(xs); n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2
def nearest_rank(xs, p):
    import math
    s = sorted(xs); k = math.ceil(p / 100 * len(s))
    return s[k - 1]
def fd(d): return d.strftime("%a %d %b %Y")
def ft(t): return t.strftime("%a %H:%M")
