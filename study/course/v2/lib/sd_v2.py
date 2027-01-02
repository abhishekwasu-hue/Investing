"""sd_v2.py - course v2 supply / demand zones (owner: agent b2_A). Other agents: import, do not edit.

Changes against v1 sd.py (SOURCE_AUDIT/v2/ch_supply_demand.md, Data impact):
- no ratios, multipliers or base-count cap (CRM 1 P1, 3; T2A; KB K4 Z-1x [Abhi]):
  * leg candle  = directional (body larger than its two wicks together) and its body larger than the average body of
                  the current leg's earlier candles (since the last known swing) - the T5C "momentum" comparison;
  * base candle = smaller than BOTH leg candles (range and body), touching the previous base candle (one base,
                  contiguous; separate bases are never joined); any number of candles;
- proximal on the BODY: demand = the base candles' highest body top, supply = lowest body bottom; distal = the base
  candles' wick extreme only (leg-in / leg-out extremes are not part of it) (CRM 3, owner order 28 Oct B1-B3);
- no break-of-structure condition on the leg-out (owner correction: it is not part of the method); the zone exists from the
  close of its leg-out candle (`born` = the leg-out bar) - no look-ahead;
- lifecycle (fresh / tested / sweep / broken / flipped / dead) from pa_v2.lifecycle (CRM 3), replacing "violated".
Swings: the leg comparison starts at the last known swing of the structure degree (default D1); lifecycle on the finest degree D0.
Each zone: dict(li, b0, lo (leg-out bar), born, form, side, prox, dist, nbase, life, state, t).
"""
import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import numpy as np, pandas as pd
import pa_v2 as P


def _parts(o, h, l, c):
    body = abs(c - o); up = h - max(o, c); dn = min(o, c) - l
    return body, up, dn


def directional(o, h, l, c, i):
    b, u, d = _parts(o[i], h[i], l[i], c[i])
    return b > u + d


def zones(df, piv=None, deg=1, side=None, start=0, stop=None, life=True, life_piv=None):
    """All zones whose leg-out bar is in [start, stop). piv = calibrated swings of the structure degree (pa_v2.swings(df, deg))
    used only to start the current leg for the leg-out comparison; life_piv = the finest swings (D0) used for the lifecycle's
    'swing formed beyond' (T2A: the finest degree)."""
    o, h, l, c = [df[x].values.astype(float) for x in ('open', 'high', 'low', 'close')]
    rng = h - l; body = abs(c - o)
    if piv is None: piv = P.swings(df, deg)
    if life and life_piv is None: life_piv = P.swings(df, 0)
    n = len(df); stop = n if stop is None else min(n, stop)
    piv_c = sorted(piv, key=lambda p: p['c'])
    out = []
    for j in range(max(start, 3), stop):
        if not directional(o, h, l, c, j): continue
        kp = [p for p in piv_c if p['c'] < j]
        if len(kp) < 2: continue
        last = kp[-1]
        leg = range(last['i'] + 1, j)
        if len(leg) and body[j] <= body[list(leg)].mean(): continue
        up_out = c[j] > o[j]
        if side is not None and (side == 'demand') != up_out: continue
        # base: walk back while candles are smaller than the leg-out (range and body) and touch the previous one
        k = j - 1; base = []
        while k > 0:
            if rng[k] < rng[j] and body[k] < body[j] and (not base or (l[k] <= h[base[-1]] and h[k] >= l[base[-1]])):
                base.append(k); k -= 1
            else:
                break
        if not base: continue
        li = k
        # leg-in must be a leg candle bigger than every base candle
        if not directional(o, h, l, c, li): continue
        if any(rng[b] >= rng[li] or body[b] >= body[li] for b in base): continue
        # the leg-in may not be part of the base logic in reverse (it ends the base)
        base = sorted(base); b0 = base[0]
        up_in = c[li] > o[li]
        form = ('R' if up_in else 'D') + 'B' + ('R' if up_out else 'D')
        sd = 'demand' if up_out else 'supply'
        if sd == 'demand':
            prox = max(max(o[b], c[b]) for b in base); dist = min(l[b] for b in base)
        else:
            prox = min(min(o[b], c[b]) for b in base); dist = max(h[b] for b in base)
        born = j        # the zone exists from the close of its leg-out candle
        z = dict(li=li, b0=b0, lo=j, born=born, form=form, side=sd, prox=float(prox), dist=float(dist),
                 t=df.index[j], nbase=len(base))
        if life:
            lo_, hi_ = sorted([prox, dist])
            z['life'] = P.lifecycle(df, life_piv, lo_, hi_, 'support' if sd == 'demand' else 'resistance', born + 1)
            z['state'] = z['life']['state']
        out.append(z)
    return out


def find(df, t, piv=None, deg=1, **kw):
    """Zone whose leg-out candle is at timestamp t (date match for D / W)."""
    t = pd.Timestamp(t)
    i = df.index.get_indexer([t], method='nearest')[0]
    zs = zones(df, piv=piv, deg=deg, start=i, stop=i + 1, **kw)
    return zs[0] if zs else None
