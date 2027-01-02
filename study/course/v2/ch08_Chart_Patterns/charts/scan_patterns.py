"""Chart-pattern detectors on real NIFTY / BANKNIFTY data (course chapter 08).
Every detector works on zigzag swing pivots (reversal >= k x ATR) and checks the outcome only with bars AFTER the trigger.
Output: candidates.pkl  (list of dicts: kind, ds, idx..., trigger, target, stop, outcome)."""
import sys, pickle
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch08_Chart_Patterns/charts')
from pa_common import *

DS = {'NIFTY_D': 2.2, 'BANKNIFTY_D': 2.2, 'NIFTY_W': 2.0, 'BANKNIFTY_W': 2.0, 'NIFTY_15M': 2.5, 'NIFTY_5M': 3.0,
      'BANKNIFTY_1H': 2.2, 'BANKNIFTY_15M': 2.5}

def outcome(df, start, target, stop, up, maxbars=60):
    c = df.close.values; h = df.high.values; l = df.low.values
    for k in range(start + 1, min(len(df), start + maxbars)):
        if up:
            if h[k] >= target: return 'held', k
            if c[k] < stop: return 'failed', k
        else:
            if l[k] <= target: return 'held', k
            if c[k] > stop: return 'failed', k
    return 'open', None

def first_close_beyond(df, s, e, lvl_fn, up):
    c = df.close.values
    for k in range(s, min(e, len(df))):
        L = lvl_fn(k)
        if (up and c[k] > L) or ((not up) and c[k] < L): return k
    return None

def scan(name, k):
    df = load(name); A = atr(df).bfill().values; P = zigzag(df, k)
    h = df.high.values; l = df.low.values; c = df.close.values
    out = []
    # ---------- flags + ABCD ----------
    for j in range(1, len(P) - 1):
        (i0, p0, t0), (i1, p1, t1), (i2, p2, t2) = P[j - 1], P[j], P[j + 1]
        up = t1 == 'H'
        pole = abs(p1 - p0); retr = abs(p1 - p2) / pole if pole else 9
        nxt = P[j + 2][0] if j + 2 < len(P) else len(df) - 1
        # breakout close beyond B within the leg after C
        bo = first_close_beyond(df, i2 + 1, nxt + 1, lambda kk: p1, up)
        if bo is None: continue
        if (up and min(l[i2:bo + 1]) < p2 - 1e-9) or ((not up) and max(h[i2:bo + 1]) > p2 + 1e-9): continue
        poleb = i1 - i0; flagb = bo - i1
        tgt = (p2 + pole) if up else (p2 - pole)
        stop = p2
        res, kres = outcome(df, bo, tgt, stop, up)
        base = dict(ds=name, i0=i0, i1=i1, i2=i2, bo=bo, p0=p0, p1=p1, p2=p2, target=tgt, stop=stop, outcome=res, kres=kres, up=up,
                    pole_atr=pole / A[i1], retr=retr, date=str(df.index[bo]))
        if pole >= 3.5 * A[i1] and poleb <= 8 and retr <= 0.5 and 2 <= flagb <= 14 and (i2 - i1) >= 2:
            out.append(dict(base, kind='bull_flag' if up else 'bear_flag'))
        if 0.38 <= retr <= 0.79 and pole >= 2.5 * A[i1] and (bo - i2) <= 3 * max(1, (i1 - i0)):
            out.append(dict(base, kind='abcd' if up else 'rev_abcd'))
    # ---------- double top / bottom ----------
    for j in range(2, len(P)):
        (a, pa, ta), (b, pb, tb), (cc, pc, tc) = P[j - 2], P[j - 1], P[j]
        top = ta == 'H'
        if abs(pa - pc) > 0.6 * A[cc] or cc - a < 6: continue
        depth = abs(pa - pb)
        if depth < 2.5 * A[cc]: continue
        nxt = P[j + 1][0] if j + 1 < len(P) else len(df) - 1
        bo = first_close_beyond(df, cc + 1, nxt + 25, lambda kk: pb, not top)
        if bo is None: continue
        ext = max(pa, pc) if top else min(pa, pc)
        if (top and max(h[cc + 1:bo + 1]) > ext) or ((not top) and min(l[cc + 1:bo + 1]) < ext): continue
        tgt = pb - depth if top else pb + depth
        res, kres = outcome(df, bo, tgt, ext, not top)
        out.append(dict(kind='double_top' if top else 'double_bottom', ds=name, a=a, b=b, c=cc, bo=bo, pa=pa, pb=pb, pc=pc,
                        target=tgt, stop=ext, outcome=res, kres=kres, up=not top, date=str(df.index[bo]), depth_atr=depth / A[cc]))
    # ---------- head & shoulders / inverse ----------
    for j in range(4, len(P)):
        (i1, s1, t1), (n1, v1, _), (i2, hd, _), (n2, v2, _), (i3, s2, _) = P[j - 4:j + 1]
        top = t1 == 'H'
        sg = 1 if top else -1
        if not (sg * (hd - s1) > 0.8 * A[i2] and sg * (hd - s2) > 0.8 * A[i2]): continue
        if abs(s1 - s2) > 0.45 * abs(hd - (v1 + v2) / 2): continue
        if sg * (s1 - max(v1, v2) if top else 1) < 0 and top: continue
        if top and min(s1, s2) - max(v1, v2) < 1.0 * A[i2]: continue
        if (not top) and min(v1, v2) - max(s1, s2) < 1.0 * A[i2]: continue
        if max(i2 - i1, i3 - i2) > 2.5 * min(i2 - i1, i3 - i2): continue
        slope = (v2 - v1) / (n2 - n1); neck = lambda kk: v1 + slope * (kk - n1)
        nxt = P[j + 1][0] if j + 1 < len(P) else len(df) - 1
        bo = first_close_beyond(df, i3 + 1, nxt + 25, neck, not top)
        if bo is None: continue
        if (top and max(h[i3 + 1:bo + 1]) > s2) or ((not top) and min(l[i3 + 1:bo + 1]) < s2): continue
        ht = abs(hd - neck(i2)); tgt = neck(bo) - sg * ht
        res, kres = outcome(df, bo, tgt, s2, not top)
        out.append(dict(kind='hs_top' if top else 'inv_hs', ds=name, i1=i1, n1=n1, i2=i2, n2=n2, i3=i3, s1=s1, v1=v1, hd=hd, v2=v2, s2=s2,
                        slope=slope, bo=bo, target=tgt, stop=s2, outcome=res, kres=kres, up=not top, date=str(df.index[bo]), ht_atr=ht / A[i2]))
    # ---------- contracting triangle (>= 4 pivots: two lower highs, two higher lows) ----------
    for j in range(3, len(P)):
        seq = P[j - 3:j + 1]
        Hs = [q for q in seq if q[2] == 'H']; Ls = [q for q in seq if q[2] == 'L']
        if len(Hs) != 2 or len(Ls) != 2: continue
        if not (Hs[1][1] < Hs[0][1] and Ls[1][1] > Ls[0][1]): continue
        (ha, hav), (hb, hbv) = (Hs[0][0], Hs[0][1]), (Hs[1][0], Hs[1][1]); (la, lav), (lb, lbv) = (Ls[0][0], Ls[0][1]), (Ls[1][0], Ls[1][1])
        sh = (hbv - hav) / (hb - ha); sl = (lbv - lav) / (lb - la)
        upper = lambda kk: hav + sh * (kk - ha); lower = lambda kk: lav + sl * (kk - la)
        x0 = seq[0][0]; width = upper(x0) - lower(x0)
        if width < 3 * A[x0]: continue
        if seq[-1][0] - x0 < 8: continue
        if sh - sl >= 0: continue
        apex = x0 + width / (sl - sh)
        last = seq[-1][0]
        bo = None; up = None
        for kk in range(last + 1, min(len(df), int(apex) + 1)):
            if c[kk] > upper(kk): bo, up = kk, True; break
            if c[kk] < lower(kk): bo, up = kk, False; break
        if bo is None: continue
        tgt = c[bo] + width if up else c[bo] - width
        stop = lower(bo) if up else upper(bo)
        res, kres = outcome(df, bo, tgt, stop, up)
        out.append(dict(kind='triangle', ds=name, piv=seq, ha=ha, hav=hav, hb=hb, hbv=hbv, la=la, lav=lav, lb=lb, lbv=lbv, x0=x0,
                        width=width, apex=apex, bo=bo, up=up, target=tgt, stop=stop, outcome=res, kres=kres, date=str(df.index[bo])))
    # ---------- cup and handle (bullish, D / W) ----------
    if name.endswith('_D') or name.endswith('_W'):
        for j in range(3, len(P)):
            (r0, R0, t0), (b0, B0, _), (r1, R1, _), (hl, HL, _) = P[j - 3:j + 1]
            if t0 != 'H': continue
            depth = R0 - B0
            if not (0.08 <= depth / R0 <= 0.35): continue
            if abs(R1 - R0) > 0.03 * R0 or r1 - r0 < 20: continue
            if (R1 - HL) > 0.5 * depth or hl - r1 > 0.6 * (r1 - r0): continue
            # rounded: cup bottom roughly in the middle third
            if not (0.25 <= (b0 - r0) / (r1 - r0) <= 0.75): continue
            rim = max(R0, R1)
            nxt = P[j + 1][0] if j + 1 < len(P) else len(df) - 1
            bo = first_close_beyond(df, hl + 1, nxt + 1, lambda kk: rim, True)
            if bo is None: continue
            tgt = rim + depth; res, kres = outcome(df, bo, tgt, HL, True, 120)
            out.append(dict(kind='cup_handle', ds=name, r0=r0, R0=R0, b0=b0, B0=B0, r1=r1, R1=R1, hl=hl, HL=HL, bo=bo, up=True,
                            target=tgt, stop=HL, outcome=res, kres=kres, date=str(df.index[bo])))
    # ---------- gaps (daily only) ----------
    if name.endswith('_D'):
        hh = pd.Series(h); ll = pd.Series(l)
        for i in range(25, len(df) - 1):
            gu = l[i] > h[i - 1]; gd = h[i] < l[i - 1]
            if not (gu or gd): continue
            size = (l[i] - h[i - 1]) if gu else (l[i - 1] - h[i])
            if size < 0.5 * A[i]: continue
            prev20 = df.iloc[i - 20:i]; rng = prev20.high.max() - prev20.low.min()
            run = (c[i - 1] - c[i - 20]) / A[i]
            # filled within the next 5 bars?
            fill = None
            for kk in range(i + 1, min(len(df), i + 11)):
                if (gu and l[kk] <= h[i - 1]) or (gd and h[kk] >= l[i - 1]): fill = kk; break
            brk = (gu and c[i] > prev20.high.max()) or (gd and c[i] < prev20.low.min())
            # island: opposite gap within 1..10 bars leaving bars isolated
            isl = None
            for kk in range(i + 1, min(len(df), i + 11)):
                if gu and h[kk] < min(l[i:kk]) and h[kk] < l[kk - 1]: isl = kk; break
                if gd and l[kk] > max(h[i:kk]) and l[kk] > h[kk - 1]: isl = kk; break
            fol = (c[min(len(df) - 1, i + 10)] - c[i]) / A[i] * (1 if gu else -1)
            out.append(dict(kind='gap', ds=name, i=i, up=gu, size_atr=size / A[i], range_atr=rng / A[i], run_atr=run * (1 if gu else -1),
                            fill=fill, breakout=brk, island=isl, follow10=fol, gap_lo=h[i - 1] if gu else h[i], gap_hi=l[i] if gu else l[i - 1],
                            date=str(df.index[i])))
    return out


def scan_flags(name):
    df = load(name); A = atr(df).bfill().values; h = df.high.values; l = df.low.values; c = df.close.values; o = df.open.values
    out = []; last_bo = -99
    for i1 in range(20, len(df) - 5):
        for up in (True, False):
            for n in range(2, 7):          # pole of n bars ending at i1
                i0 = i1 - n
                if up:
                    pole = h[i1] - l[i0]
                    if h[i1] < max(h[i0:i1 + 1]) or l[i0] > min(l[i0:i1 + 1]): continue
                else:
                    pole = h[i0] - l[i1]
                    if l[i1] > min(l[i0:i1 + 1]) or h[i0] < max(h[i0:i1 + 1]): continue
                if pole < 4.0 * A[i1]: continue
                dirc = sum((c[k] > o[k]) == up for k in range(i0 + 1, i1 + 1))
                if dirc < 0.7 * n: continue
                # flag: 3..12 bars, stays within 50% retrace, no new extreme; breakout close beyond flag extreme
                top = h[i1] if up else l[i1]; bo = None
                for k in range(i1 + 1, min(len(df), i1 + 14)):
                    seg_l = min(l[i1 + 1:k + 1]) if up else max(h[i1 + 1:k + 1])
                    retr = (top - seg_l) / pole if up else (seg_l - top) / pole
                    if retr > 0.5: break
                    fh = max(h[i1:k]) if up else min(l[i1:k])
                    if k - i1 >= 3 and ((up and c[k] > fh) or ((not up) and c[k] < fh)):
                        bo = k; break
                    if (up and h[k] > top) or ((not up) and l[k] < top): break
                if bo is None: continue
                if bo - last_bo < 10: continue
                fl = min(l[i1 + 1:bo]) if up else max(h[i1 + 1:bo]); fx = max(h[i1:bo]) if up else min(l[i1:bo])
                tgt = (fx + pole) if up else (fx - pole)
                res, kres = outcome(df, bo, tgt, fl, up)
                out.append(dict(kind='bull_flag' if up else 'bear_flag', ds=name, i0=i0, i1=i1, bo=bo, up=up, pole=pole, pole_atr=pole / A[i1],
                                flag_lo=min(l[i1 + 1:bo]), flag_hi=max(h[i1 + 1:bo]), fx=fx, target=tgt, stop=fl, outcome=res, kres=kres, date=str(df.index[bo])))
                last_bo = bo; break
    return out

if __name__ == '__main__':
    allc = []
    for nm, k in DS.items():
        r = [x for x in scan(nm, k) if x['kind'] not in ('bull_flag','bear_flag')] + scan_flags(nm); allc += r
        from collections import Counter
        print(nm, Counter((x['kind'], x.get('outcome')) for x in r if x['kind'] != 'gap'), sum(x['kind'] == 'gap' for x in r))
    pickle.dump(allc, open('/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/b2_B/ch08_cand.pkl', 'wb'))
