"""Helpers for the EB003 (copied from EB010) expansion generator. Every number in the new chapters is computed here (Decimal arithmetic)."""
from decimal import Decimal as D, ROUND_HALF_UP
def q2(x): return D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP)
def inr(x, dp=2):
    x = D(x); neg = x < 0; x = abs(x)
    s = f"{x:.{dp}f}"; ip, _, fp = s.partition(".")
    if len(ip) > 3:
        head, tail = ip[:-3], ip[-3:]; parts = []
        while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        ip = ",".join(parts + [tail])
    out = ip + ("." + fp if dp else "")
    return ("-" if neg else "") + out
def cu(x, dp=2): return f"{D(x):,.{dp}f} CU"
def tbl(header, rows, align=None):
    """Pipe table. Separator dash counts are set from content length so pandoc gives sensible relative column widths."""
    align = align or ["l"] * len(header)
    rows = [[str(c) for c in r] for r in rows]
    ws = []
    for j, hd in enumerate(header):
        cells = [len(r[j].replace("**", "")) for r in rows] + [len(hd)]
        w = 0.5 * (sum(cells) / len(cells)) + 0.5 * max(cells)
        floor = max([len(x) for x in hd.split()] or [1]) * 1.6 + 1
        if max(cells) <= 14: floor = max(floor, max(cells) * 1.3 + 2)  # short cells never wrap
        ws.append(min(max(w, 6, floor), 38))
    tot = sum(ws); dash = [max(4, round(70 * w / tot)) for w in ws]
    for j, hd in enumerate(header):
        tokens = [len(x) for x in hd.split()] + [len(r[j].replace("**", "")) for r in rows if len(r[j].replace("**", "")) <= 14]
        dash[j] = max(dash[j], max(tokens or [1]) + 5)
    def sep(a, n):
        return {"l": "-" * n, "r": "-" * (n - 1) + ":", "c": ":" + "-" * (n - 2) + ":"}[a]
    return "\n".join(["| " + " | ".join(header) + " |", "|" + "|".join(sep(a, n) for a, n in zip(align, dash)) + "|"]
                     + ["| " + " | ".join(r) + " |" for r in rows]) + "\n"
