# Ch13 detectors (find candidates; every used example is checked by eye). Uses the shared Ch12 helpers.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch12_Elliott_Basics/charts')
from ewdetect import *

def triangle7(P):
    """P = T0, S, A, B, C, D, E. Trend leg T0->S, then contracting triangle A..E against/inside it."""
    s = 1 if P[1][1] > P[0][1] else -1          # trend direction
    p = [x[1] * s for x in P]
    T = p[1] - p[0]
    L = [abs(p[k + 1] - p[k]) for k in range(1, 6)]   # A,B,C,D,E lengths
    if T <= 0 or not (p[2] < p[1]): return None       # A goes against trend
    if not (T > 1.0 * L[0]): return None
    if not (L[2] < L[0] and L[3] < L[1] and L[4] < L[2] and L[1] <= 1.05 * L[0]): return None
    # contracting: C above A end, D below B end, E above C end (in trend-normalised space A is a low)
    if not (p[4] >= p[2] and p[5] <= p[3] and p[6] >= p[4]): return None
    if p[3] > p[1]: return None
    return dict(kind='triangle', s=s, L=L)

def tri_outcome(df, P, s, look=200):
    """After E: thrust = close beyond D in trend direction before close beyond E against it."""
    c = df.close.values; iE = P[6][0]
    for i in range(iE + 1, min(len(df), iE + look)):
        if (c[i] - P[5][1]) * s > 0: return 'held', i
        if (c[i] - P[6][1]) * s < 0: return 'failed', i
    return None, None

def tri_width(P):
    """Lines A-C and B-D extended back to the bar where wave A starts (S); vertical gap there."""
    (iA, pA), (iB, pB), (iC, pC), (iD, pD) = [(x[0], x[1]) for x in P[2:6]]
    iS = P[1][0]
    ac = pA + (pC - pA) / (iC - iA) * (iS - iA); bd = pB + (pD - pB) / (iD - iB) * (iS - iB)
    return abs(bd - ac), ac, bd

def diag_outcome(df, P, look=300):
    """Ending diagonal: 'held' if price reaches the diagonal origin P0 before trading beyond P5."""
    s = 1 if P[1][1] > P[0][1] else -1; h, l = df.high.values, df.low.values
    for i in range(P[5][0] + 1, min(len(df), P[5][0] + look)):
        if s > 0:
            if h[i] > P[5][1]: return 'failed', i
            if l[i] <= P[0][1]: return 'held', i
        else:
            if l[i] < P[5][1]: return 'failed', i
            if h[i] >= P[0][1]: return 'held', i
    return None, None

def dzz(P):
    """Double zigzag: P = 8 pivots X0, a, b, W(=c), X, a, b, Y(=c)."""
    w = zigzag_abc(P[0:4]); y = zigzag_abc(P[4:8])
    if not (w and y): return None
    s = sgn(P); p = [x[1] * s for x in P]
    Wl = p[3] - p[0]; Xl = p[3] - p[4]; Yl = p[7] - p[4]
    if not (0.2 <= Xl / Wl <= 0.8 and p[7] > p[3] and 0.6 <= Yl / Wl <= 1.7): return None
    return dict(kind='double zigzag', x=Xl / Wl, y=Yl / Wl)


# ---------------- v2 (book rules + book targets) ----------------
def zz_rules(P):
    """Zigzag by the stored rules only: B retraces 38-79% of A (our KB, zigzag family), B not beyond the start of A,
    C beyond the end of A (VG 1.4). No C-length filter (C = A etc. are guidelines, not rules)."""
    s = sgn(P); p = [x[1] * s for x in P]
    A = p[1] - p[0]; B = p[1] - p[2]; C = p[3] - p[2]
    if A <= 0 or B <= 0 or C <= 0: return None
    rb = B / A
    if 0.38 <= rb <= 0.79 and p[2] > p[0] and p[3] > p[1]:
        return dict(kind='zigzag', rb=rb, rc=C / A)
    return None


def tri_rules(P):
    """Contracting triangle (VG 1.6): every leg shorter than the one before; C not beyond A, D not beyond B, E not beyond C."""
    t = triangle7(P)
    if not t: return None
    L = t['L']
    return t if L[1] < L[0] else None


def dzz_rules(P):
    """Double zigzag: two zigzags (W, Y) joined by X; X does not retrace all of W; Y goes beyond the end of W."""
    w = zz_rules(P[0:4]); y = zz_rules(P[4:8])
    if not (w and y): return None
    s = sgn(P); p = [x[1] * s for x in P]
    Wl = p[3] - p[0]; Xl = p[3] - p[4]; Yl = p[7] - p[4]
    if not (0 < Xl < Wl and p[7] > p[3]): return None
    return dict(kind='double zigzag', x=Xl / Wl, y=Yl / Wl)


def book_trade(df, start, s, trig, stop, tgt):
    """The book's trade after a pattern: entry = first CLOSE beyond `trig` in direction s (closed bars only), as long as the
    stop level has not traded first; then 'held' if the target trades before the stop, 'failed' if the stop trades first.
    Same bar touching both counts as failed (conservative). Returns (result, entry_bar, result_bar)."""
    h, l, c = df.high.values, df.low.values, df.close.values
    ent = None
    for i in range(start + 1, len(df)):
        if (l[i] <= stop if s > 0 else h[i] >= stop): return 'noentry', None, i
        if (c[i] - trig) * s > 0: ent = i; break
    if ent is None: return None, None, None
    for i in range(ent + 1, len(df)):
        if (l[i] <= stop if s > 0 else h[i] >= stop): return 'failed', ent, i
        if (h[i] >= tgt if s > 0 else l[i] <= tgt): return 'held', ent, i
    return None, ent, None


def corr_trade(df, prev, P, deg):
    """Zigzag / flat end, the book's trade (VG notes 4): primary trigger = break of wave [iv] of C when that level lies beyond
    A's end, else the conservative break of B; stop = C extreme; target = next projected zone = 100% of the prior leg
    projected from the end of C (Sanden p.31 table, p.42 step 4)."""
    s = 1 if P[1][1] < P[0][1] else -1
    sub = [p for p in zigzag(df, degree=max(0, deg - 1)) if P[2][0] < p[0] < P[3][0] and p[2] == ('H' if s > 0 else 'L')]
    iv = sub[-1] if sub else None
    iv_ok = iv is not None and ((iv[1] < P[1][1]) if s > 0 else (iv[1] > P[1][1]))
    trig = iv[1] if iv_ok else P[2][1]
    tgt = P[3][1] + s * abs(P[0][1] - prev[1])
    if (tgt - trig) * s <= 0:          # projected zone not beyond the trigger (e.g. running flat): no book trade to measure
        return dict(result=None, ent=None, io=None, trig=trig, trig_kind='iv' if iv_ok else 'B', tgt=tgt, stop=P[3][1], s=s)
    r, ent, io = book_trade(df, P[3][0], s, trig, P[3][1], tgt)
    return dict(result=r, ent=ent, io=io, trig=trig, trig_kind='iv' if iv_ok else 'B', tgt=tgt, stop=P[3][1], s=s)


def tri_trade(df, P, s):
    """Triangle, the book's trade (VG notes 4 / 1.6): entry = close beyond D in the trend direction, stop = E extreme,
    target = thrust = widest width of the triangle measured from E."""
    w, _, _ = tri_width(P); tgt = P[6][1] + s * w
    r, ent, io = book_trade(df, P[6][0], s, P[5][1], P[6][1], tgt)
    return dict(result=r, ent=ent, io=io, trig=P[5][1], tgt=tgt, stop=P[6][1], s=s, width=w)
