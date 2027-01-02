"""Ch05 detectors: horizontal levels (touches, break, role reversal), round numbers, trend lines, channels."""
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course'); sys.path.insert(0, '/home/claude/trade-data/research/course/ch04_Market_Structure/charts')
from pa import *
from detect4 import ranges, events


def levels(df, k=1.5, tolk=0.5, horizon=120):
    """Each swing pivot proposes a level; later swings within tol of it count as touches.
    Broken = first close beyond level + tol. After a break, a swing on the other side within tol = role-reversal retest."""
    piv = zigzag(df, k); a = atr(df); c = df.close.values; h = df.high.values; l = df.low.values
    out = []
    for n, p in enumerate(piv):
        tol = tolk * a[p['i']]; L = p['p']; res = p['t'] == 'H'
        touches = [p]; brk = None; flip = None
        # bar-by-bar break detection
        end = min(len(df), p['i'] + horizon)
        for i in range(p['c'], end):
            if (res and c[i] > L + tol) or ((not res) and c[i] < L - tol): brk = i; break
        lim = brk if brk is not None else end
        touches += [q for q in piv[n + 1:] if q['i'] < lim and q['t'] == p['t'] and abs(q['p'] - L) <= tol]
        if brk is not None:
            for q in piv:
                if q['i'] <= brk or q['i'] > brk + 60: continue
                if q['t'] != p['t'] and abs(q['p'] - L) <= 1.5 * tol:
                    # retest from the other side must hold: no close back through by > tol within 5 bars
                    ok = all((c[m] > L - tol) if res else (c[m] < L + tol) for m in range(q['i'], min(len(df), q['i'] + 6)))
                    if ok: flip = q
                    break
        out.append(dict(p=p, L=L, tol=tol, res=res, touches=touches, brk=brk, flip=flip, piv=piv))
    return out


def round_hits(df, step, k=1.5, tolk=0.4, win=80):
    piv = zigzag(df, k); a = atr(df); out = []
    for n, p in enumerate(piv):
        R = round(p['p'] / step) * step; tol = tolk * a[p['i']]
        if abs(p['p'] - R) > tol: continue
        hits = [q for q in piv[n:] if q['i'] - p['i'] <= win and abs(q['p'] - R) <= tol * 1.3]
        if len(hits) >= 3: out.append(dict(R=R, hits=hits, s=p['i'], e=hits[-1]['i'], tol=tol))
    return out


def trendlines(df, k=1.5, side='L', tolk=0.35, maxspan=150):
    """Line through two same-side swings; third touch later; no close beyond the line (by tol) in between."""
    piv = zigzag(df, k); a = atr(df); c = df.close.values
    P = [p for p in piv if p['t'] == side]; out = []
    for x in range(len(P)):
        for y in range(x + 1, len(P)):
            p1, p2 = P[x], P[y]
            if p2['i'] - p1['i'] < 5 or p2['i'] - p1['i'] > maxspan: continue
            if side == 'L' and p2['p'] <= p1['p']: continue
            if side == 'H' and p2['p'] >= p1['p']: continue
            m = (p2['p'] - p1['p']) / (p2['i'] - p1['i']); f = (lambda i, y0=p1['p'], i0=p1['i'], m=m: y0 + m * (i - i0))
            tch = [p1, p2]; brk = None
            for i in range(p1['i'] + 1, min(len(df), p1['i'] + maxspan + 60)):
                tol = tolk * a[i]
                if (side == 'L' and c[i] < f(i) - tol) or (side == 'H' and c[i] > f(i) + tol):
                    brk = i; break
            if brk is not None and brk < p2['i']: continue
            lim = brk if brk is not None else len(df)
            for q in P[y + 1:]:
                if q['i'] >= lim: break
                if abs(q['p'] - f(q['i'])) <= tolk * a[q['i']] * 1.6: tch.append(q)
            if len(tch) >= 3:
                out.append(dict(p1=p1, p2=p2, m=m, f=f, touches=tch, brk=brk, side=side))
    return out
