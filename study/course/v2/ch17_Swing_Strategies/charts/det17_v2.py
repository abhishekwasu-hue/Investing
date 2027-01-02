"""Ch17 v2 swing detectors (agent C). Book setups only (S&D zone entry, Wyckoff spring, the book's C-wave entry), each with
the book's own entry, stop and target. Target = the next opposing area (S&D notes 6; MK notes 11); no R multiple, no bar cap.
No moving-average filters. Closed bars only, no look-ahead (every level used is known at the decision bar).

 - Zone: the course v2 zone (v2/lib/sd_v2.py; chapter 6): leg-in -> one contiguous base -> leg-out, legs and base judged by
   comparison with their neighbours (no ratios); distal = the base candles' wick extreme; proximal = their far body edge.
   No break-of-structure condition on the leg-out (owner correction). The zone exists from the leg-out close.
   The book's (MK) numeric tests are shown as the book's, not used here.
 - Spring (Wyckoff): a range by price structure (method_pack s.1: four new swings without a decision); price trades below the
   confirmed range low and closes back inside (same or next bar). Entry = that close; stop = the spring low; target = range high.
 - C-wave (VG notes 4): A-B-C against a larger prior leg (direction from the count, not from an average); entry = close beyond
   wave [iv] of C when it lies beyond A's end, else beyond B; stop = C extreme; target = the next opposing area.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from ckit import *
import c_swings as CS
import c_struct as CST


def tfof(name): return name.split('_')[-1]


def resolve_v2(d, i, side, entry, stop, tgt):
    """'held' if the target trades before the stop (after the entry bar), 'failed' if the stop first (or both on one bar), None if neither by the data end."""
    h, l = d.high.values, d.low.values
    for j in range(i + 1, len(d)):
        if (l[j] <= stop if side > 0 else h[j] >= stop): return 'failed', j
        if (h[j] >= tgt if side > 0 else l[j] <= tgt): return 'held', j
    return None, len(d) - 1


def zones_v2(d, tf):
    """Zones from v2/lib/sd_v2.py (structure-degree swings D1 only start the leg comparison). Each zone: dict(side, prox, dist,
    b0, b1 (base bars), lo (leg-out bar), known (bar at which the zone exists = leg-out close), broken bar or None)."""
    import pa_v2 as _PV2, sd_v2 as _SDV2
    c = d['close'].values; out = []
    for z in _SDV2.zones(d, _PV2.swings(d, 1), life=False):
        side = 1 if z['side'] == 'demand' else -1; dist = z['dist']; j = z['born']
        brk = next((x for x in range(j + 1, len(d)) if (c[x] < dist if side > 0 else c[x] > dist)), None)
        out.append(dict(side=side, kind=z['side'], prox=z['prox'], dist=dist, b0=z['b0'], b1=z['lo'] - 1, lo=z['lo'], known=j, broken=brk))
    return sorted(out, key=lambda z: z['known'])


def opposing_target(d, zs, i, side, entry):
    """Nearest opposing area beyond the entry known at bar i: the proximal of an opposing zone not yet broken at i;
    else the last confirmed opposing swing extreme beyond the entry. None if neither exists."""
    cand = [z['prox'] for z in zs if z['side'] == -side and z['known'] < i and (z['broken'] is None or z['broken'] > i)
            and ((z['prox'] > entry) if side > 0 else (z['prox'] < entry))]
    if cand: return (min(cand) if side > 0 else max(cand)), 'zone'
    ph, pl = CST.fractal_pivots(d); K = CST.PIVOT_K
    P = ph if side > 0 else pl; arr = d.high.values if side > 0 else d.low.values
    sw = [arr[q] for q in P if q + K < i and ((arr[q] > entry) if side > 0 else (arr[q] < entry))]
    if sw: return (min(sw) if side > 0 else max(sw)), 'swing'
    return None, None


def sd_entries_v2(name):
    """First return to an unbroken zone: entry at the proximal (MK touch entry), stop at the distal, target = next opposing area."""
    d = load(name); tf = tfof(name); zs = zones_v2(d, tf); out = []
    h, l, o = d.high.values, d.low.values, d.open.values
    for z in zs:
        side = z['side']
        for k in range(z['lo'] + 1, len(d)):
            if z['broken'] is not None and k >= z['broken']: break
            touched = (l[k] <= z['prox']) if side > 0 else (h[k] >= z['prox'])
            if not touched: continue
            gap_through = (o[k] < z['dist']) if side > 0 else (o[k] > z['dist'])
            if gap_through: break
            entry = min(z['prox'], o[k]) if side > 0 else max(z['prox'], o[k])
            tgt, tk = opposing_target(d, zs, k, side, entry)
            if tgt is None: break
            if (l[k] <= z['dist']) if side > 0 else (h[k] >= z['dist']): res, j = 'failed', k
            else: res, j = resolve_v2(d, k, side, entry, z['dist'], tgt)
            out.append(dict(kind='Supply / Demand', name=name, z=z, k=k, side=side, entry=entry, stop=z['dist'], tgt=tgt, tgt_kind=tk, res=res, j=j, t=d.index[k]))
            break
    return out


def ranges_springs_v2(name):
    d = load(name); tf = tfof(name); st = CST.market_state(d, tf); piv = [p for p in CS.swings(d, tf, 1) if p[3] is not None]
    h, l, c = d.high.values, d.low.values, d.close.values; out = []; last = -1
    for i in range(1, len(d) - 1):
        if st[i - 1] != 'RANGE' or i <= last: continue
        kn = [p for p in piv if p[3] <= i - 1]
        # swings since the last decision: the range is drawn from the last four confirmed swings
        sw = kn[-4:]
        if len(sw) < 4: continue
        lo = min(p[1] for p in sw if p[2] == 'L'); hi = max(p[1] for p in sw if p[2] == 'H'); start = sw[0][0]
        if l[i] < lo:
            for cc in (i, i + 1):
                if cc < len(d) and c[cc] > lo:
                    sl = min(l[i], l[cc]); res, j = resolve_v2(d, cc, 1, c[cc], sl, hi)
                    out.append(dict(kind='Spring', name=name, side=1, t=d.index[cc], c=cc, i=i, start=start, lo=lo, hi=hi, entry=c[cc], stop=sl, tgt=hi, res=res, j=j))
                    last = cc + 1; break
    return out


def cwave_v2(name, deg=1):
    """X -> P0 prior (larger) leg; A-B-C against it, C beyond A's end, B not beyond P0, correction smaller than the prior leg."""
    d = load(name); tf = tfof(name); pv = [p for p in CS.swings(d, tf, deg) if p[3] is not None]
    zs = zones_v2(d, tf); sub = [p for p in CS.swings(d, tf, max(0, deg - 1)) if p[3] is not None]
    h, l, c = d.high.values, d.low.values, d.close.values; out = []
    for X, P0, A, B, C in zip(pv, pv[1:], pv[2:], pv[3:], pv[4:]):
        side = 1 if P0[2] == 'H' else -1                      # prior leg up => correction down => trade long
        if (P0[1] - X[1]) * side <= 0: continue
        if not ((C[1] - A[1]) * side < 0 and (B[1] - P0[1]) * side < 0): continue      # C beyond A's end; B not beyond P0
        if abs(P0[1] - C[1]) >= abs(P0[1] - X[1]): continue                           # smaller than the prior leg
        ivs = [p for p in sub if B[0] < p[0] < C[0] and p[2] == ('H' if side > 0 else 'L')]
        iv = ivs[-1] if ivs else None
        iv_ok = iv is not None and ((iv[1] < A[1]) if side > 0 else (iv[1] > A[1]))
        trig = iv[1] if iv_ok else B[1]
        e = next((x for x in range(C[0] + 1, len(d)) if ((l[x] <= C[1]) if side > 0 else (h[x] >= C[1])) or ((c[x] > trig) if side > 0 else (c[x] < trig))), None)
        if e is None or ((l[e] <= C[1]) if side > 0 else (h[e] >= C[1])): continue
        tgt, tk = opposing_target(d, zs, e, side, c[e])
        if tgt is None: continue
        res, j = resolve_v2(d, e, side, c[e], C[1], tgt)
        out.append(dict(kind='C-wave', name=name, t=d.index[e], c=e, i0=P0[0], ia=A[0], ib=B[0], ic=C[0], p0=P0[1], pa=A[1], pb=B[1], pc=C[1], side=side,
                        ratio=abs(B[1] - C[1]) / abs(P0[1] - A[1]), trig=trig, trig_kind='iv' if iv_ok else 'B', entry=c[e], stop=C[1], tgt=tgt, tgt_kind=tk, res=res, j=j))
    return out
