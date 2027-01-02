# Ch13 detectors (find candidates; every used example is checked by eye). Uses the shared Ch12 helpers.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/ch12_Elliott_Basics/charts')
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
