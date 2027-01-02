# Ch14 helpers: Fibonacci price levels from several prior swings, price clusters, Fibonacci time counts.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/ch12_Elliott_Basics/charts')
from ewlib import *
RET = (0.382, 0.5, 0.618, 0.786)
PROJ = (0.618, 1.0, 1.618)
FIBN = (13, 21, 34, 55, 89)
TRAT = (0.618, 1.0, 1.618)

def levels_for_turn(pv, j, nsw=3):
    """Levels for the end of the leg that starts at pivot pv[j-1] (known when pv[j-1] is confirmed).
    Returns list of (price, label, source_id). Leg direction = opposite of pv[j-1] type."""
    st = pv[j - 1]; out = []; down = st[2] == 'H'
    # retracements of the last nsw swings that END at the start pivot
    opp = [p for p in pv[:j - 1] if p[2] != st[2]][-nsw:]
    for q, o in enumerate(reversed(opp)):      # swing 1 = the most recent swing
        rng = st[1] - o[1]
        for r in RET: out.append((st[1] - rng * r, f'{r*100:.1f}% of swing {q+1}', f'R{q}'))
    # projections: previous legs in the same direction as the new leg, laid off from the start pivot
    legs = []
    for k in range(j - 1, 0, -1):
        a_, b_ = pv[k - 1], pv[k]
        if (b_[1] < a_[1]) == down: legs.append(abs(b_[1] - a_[1]))
        if len(legs) >= 2: break
    for q, L in enumerate(legs):
        for r in PROJ: out.append((st[1] - L * r if down else st[1] + L * r, f'{r} x leg {q+1}', f'P{q}'))
    return out

def best_cluster(levels, band, need=3, srcs=2, start=None):
    """Densest window of width 2*band; returns (lo, hi, members) or None.
    Levels within 3 bands of the leg start are ignored (price is already there, so they say nothing)."""
    if start is not None: levels = [L for L in levels if abs(L[0] - start) > 3 * band]
    ls = sorted(levels, key=lambda t: t[0]); best = None
    for i, L in enumerate(ls):
        mem = [m for m in ls if L[0] <= m[0] <= L[0] + 2 * band]
        if len(mem) >= need and len({m[2] for m in mem}) >= srcs:
            if best is None or len(mem) > len(best[2]): best = (mem[0][0], mem[-1][0], mem)
    return best

def time_marks(pv, j, nprev=2):
    """Candidate bar indices for the end of the leg starting at pv[j-1]: Fibonacci counts from the last nprev pivots,
    and ratios of the previous leg's duration laid from pv[j-1]."""
    out = []
    for q in range(1, nprev + 1):
        if j - q < 0: break
        p = pv[j - q]
        for n in FIBN: out.append((p[0] + n, f'{n} bars from pivot -{q}', f'F{q}'))
    if j >= 2:
        d = pv[j - 1][0] - pv[j - 2][0]
        for r in TRAT: out.append((pv[j - 1][0] + int(round(d * r)), f'{r} x previous leg time', 'T'))
    return out
