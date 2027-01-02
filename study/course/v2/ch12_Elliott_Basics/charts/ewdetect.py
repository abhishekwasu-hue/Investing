# Pattern detectors on zigzag pivots (used to FIND candidate examples; every chosen example is then checked by eye).
from ewlib import *

def sgn(P): return 1 if P[1][1] > P[0][1] else -1   # direction of the first leg

def zigzag_abc(P):
    """P = 4 pivots X0,A,B,C. Zigzag: B retraces 38-79% of A, B not beyond X0, C beyond A end, C = 0.618-1.618 A."""
    s = sgn(P); p = [x[1] * s for x in P]
    A = p[1] - p[0]; B = p[1] - p[2]; C = p[3] - p[2]
    if A <= 0 or B <= 0 or C <= 0: return None
    rb = B / A; rc = C / A
    if 0.38 <= rb <= 0.79 and p[3] > p[1] and 0.618 * 0.93 <= rc <= 1.618 * 1.07:
        return dict(kind='zigzag', rb=rb, rc=rc)
    return None

def flat_abc(P):
    """Flat: B retraces >= 90% of A. regular: B 0.9-1.05 and C ends within/just beyond A; expanded: B > 1.05, C beyond A; running: B>1.0, C short of A."""
    s = sgn(P); p = [x[1] * s for x in P]
    A = p[1] - p[0]; B = p[1] - p[2]; C = p[3] - p[2]
    if A <= 0 or B <= 0 or C <= 0: return None
    rb = B / A; rc = C / A
    if rb < 0.9 or rb > 1.6: return None
    if rb <= 1.05 and 0.9 <= rc <= 1.35: kind = 'regular'
    elif rb > 1.05 and p[3] > p[1] and 1.2 <= rc <= 2.2: kind = 'expanded'
    elif rb > 1.0 and p[3] < p[1] and rc >= 0.6: kind = 'running'
    else: return None
    return dict(kind=kind, rb=rb, rc=rc)

def triangle(P):
    """P = 6 pivots S,A,B,C,D,E (S = start of A). Contracting: each leg shorter than the previous,
    C not beyond A end, D not beyond B end, E not beyond C end."""
    s = sgn(P); p = [x[1] * s for x in P]  # leg A direction positive
    L = [abs(p[k + 1] - p[k]) for k in range(5)]
    if not all(L[k + 1] < L[k] for k in range(1, 4)): return None
    # A end p1 (high side), B end p2, C end p3 must be <= p1, D p4 >= p2, E p5 <= p3
    if not (p[3] <= p[1] and p[4] >= p[2] and p[5] <= p[3]): return None
    if L[1] > 1.15 * L[0]: return None  # B much longer than A -> not a triangle start
    return dict(kind='contracting', L=L)

def diagonal(P):
    """6 pivots 0..5: rule1 + rule2, wave 4 overlaps wave 1, contracting: w3<w1, w5<w3, w4<w2."""
    s = sgn(P); p = [x[1] * s for x in P]
    w1, w2, w3, w4, w5 = p[1] - p[0], p[1] - p[2], p[3] - p[2], p[3] - p[4], p[5] - p[4]
    if min(w1, w2, w3, w4, w5) <= 0: return None
    if not (p[2] > p[0] and p[3] > p[1] and p[5] > p[3]): return None
    if not (p[4] < p[1]): return None
    if not (w3 < w1 and w5 < w3 and w4 < w2): return None
    return dict(kind='diagonal', w=(w1, w2, w3, w4, w5))

def scan(fn, n, syms=('NIFTY', 'BANKNIFTY'), tfs=(('W', (2.0, 2.5, 3.0)), ('D', (2.0, 2.5, 3.0, 4.0)), ('1H', (2.0, 2.5, 3.0)), ('15M', (2.5, 3.0, 4.0)))):
    out = []
    for sym in syms:
        for tf, ks in tfs:
            df = load(sym, tf)
            for k in ks:
                pv = zigzag(df, k=k)
                for j in range(len(pv) - n):
                    P = pv[j:j + n]; r = fn(P)
                    if r:
                        r.update(sym=sym, tf=tf, k=k, P=P, j=j, prev=pv[max(0, j - 3):j], nxt=pv[j + n:j + n + 3],
                                 t0=str(df.index[P[0][0]])[:16])
                        out.append(r)
    return out
