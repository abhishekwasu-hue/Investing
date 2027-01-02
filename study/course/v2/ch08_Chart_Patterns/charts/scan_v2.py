"""Ch08 v2 pattern scanner on real NIFTY / BANKNIFTY data. Shapes from confirmed swings (zigzag pivots with their confirmation
bar; swing scale = chart setting per data set), comparison wording only (KB K11 / T4, CRM §3), the books' own triggers:
- Flag (AZ Strategy 3 + KB K11.1 [Abhi]): pole = an impulse that broke structure (K2: >= 4 MR and beyond the last known swing),
  flag 2-11 bars, depth 23.6-38.2 % of the pole; AZ trigger = close beyond the flag extreme; AZ volume check = the break candle's
  futures volume above the flag candles' per-bar average (only where futures volume exists).
- ABCD (AZ Strategy 2): A-B leg that broke structure, C holds beyond A (comparison); the book's entry = near C once it holds
  (C confirmed as a swing); D = a new extreme beyond B (no formula). Reverse ABCD = mirror (owner default 1: the stated rule).
- Double top / bottom (T4, K11.8): H2 equal H1 (C-13 wick-to-body band, not beyond); N short of L0; named on a close beyond N.
- Head & shoulders (TS §1.7, T4, K11.10): head beyond LS, RS short of the head, each shoulder beyond the opposite trough,
  L0 short of N1; neckline N1-N2; TS trigger = close beyond the neckline; TS target = head-to-neckline from the break
  (owner default 3).
- Triangle (VG §1.6, K11.4/5, T4): origin + A..E, every leg smaller than the one before, C inside A, D inside B, E inside C,
  leg A does not break structure; VG entry = beyond the wave-D extreme, stop = the wave-E extreme; width = leg A (minimum).
- Cup & handle (TS §1.7): rim, cup low, recovery to the rim (C-13 equal), handle, then a close above the rim; TS volume words read
  by comparison where futures volume exists.
- Gaps (TS §1.7, K13, K11.14): accepted = the gap candle does not fill the gap; island = an opposite gap that leaves the island
  before the first gap was filled.
Outcome (T4 states, no bar window): 'held' = the trigger boundary is broken (close + swing formed beyond, no close back first);
'failed' = fakeout (close back inside first) or the book's stop closed first. For H&S and triangle the book's target is also checked
within 60 bars (our measurement setting, stated on the slide)."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch08_Chart_Patterns/charts')
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from pa_common import load, atr
import pa as _pa
import b_pa  # noqa: F401  (sets the v2 data path)
from b_rules import compare_extreme, break_state, MR, known, rel, last_swing
import numpy as np, pandas as pd

DS = {'NIFTY_D': 2.2, 'BANKNIFTY_D': 2.2, 'NIFTY_W': 2.0, 'BANKNIFTY_W': 2.0, 'NIFTY_15M': 2.5, 'NIFTY_5M': 3.0,
      'BANKNIFTY_1H': 2.2, 'BANKNIFTY_15M': 2.5}
TARGET_BARS = 60          # our measurement setting for the book targets (H&S, triangle)
_V = {}


def fut_volume(name, df):
    """Near-month futures volume aligned to the spot bars (K10.3). NaN where no futures bar exists."""
    sym, tf = name.split('_')[0], name.split('_')[-1]
    if (name) in _V: return _V[name]
    if sym == 'BANKNIFTY' and tf in ('D', 'W'):
        out = np.full(len(df), np.nan)
    elif sym == 'NIFTY' and tf in ('D', 'W'):
        f = load('NIFTY_FUT_D')
        v = f.volume if tf == 'D' else f.volume.resample('W-FRI').sum()
        out = v.reindex(df.index if tf == 'D' else df.index).values.astype(float)
        if tf == 'W':
            fw = f.volume.resample('W-FRI').sum(); fw = fw[fw > 0]
            out = pd.Series(fw.values, index=fw.index).reindex(df.index, method='nearest', tolerance=pd.Timedelta('3D')).values.astype(float)
    else:
        src = {'NIFTY': 'NIFTY_FUT_5M_v', 'BANKNIFTY': 'BANKNIFTY_FUT_5M_v'}[sym]
        f = load(src)
        if tf == '5M': v = f.volume
        else:
            rule = {'15M': '15min', '1H': '60min'}[tf]
            v = f.volume.resample(rule, origin='start_day', offset='15min').sum(min_count=1)
        out = v.reindex(df.index).values.astype(float)
    _V[name] = out
    return out


def piv(df, k):
    return _pa.zigzag(df, k)


def t4_outcome(df, P, lvl, up, start, stop_lvl=None):
    """T4 state of the trigger boundary from bar `start`: held = broken (close + swing beyond), failed = fakeout or the stop closed."""
    c = df.close.values
    bs = break_state(df, P, lvl, up, start)
    stop_bar = None
    if stop_lvl is not None:
        stop_bar = next((m for m in range(start, len(df)) if ((c[m] < stop_lvl) if up else (c[m] > stop_lvl))), None)
    if bs['state'] == 'broken' and (stop_bar is None or bs['known'] < stop_bar): return 'held', bs['known'], bs
    cand = [x for x in ((bs.get('back') if bs['state'] == 'fakeout' else None), stop_bar) if x is not None]
    if cand: return 'failed', min(cand), bs
    return 'open', None, bs


def target_hit(df, start, target, stop, up, maxbars=TARGET_BARS):
    c, h, l = df.close.values, df.high.values, df.low.values
    for k in range(start + 1, min(len(df), start + maxbars)):
        if (h[k] >= target) if up else (l[k] <= target): return 'reached', k
        if (c[k] < stop) if up else (c[k] > stop): return 'stopped', k
    return 'neither', None


def scan_flags(name, df, P):
    o, h, l, c = df.open.values, df.high.values, df.low.values, df.close.values
    vol = fut_volume(name, df); out = []; used = set()
    for up in (True, False):
        for q in [p for p in P if p['t'] == ('L' if up else 'H')]:
            i0 = q['i']
            nxt = next((p for p in P if p['i'] > i0), None)
            end = nxt['i'] if nxt and nxt['t'] == ('H' if up else 'L') else len(df) - 1
            # walk the leg: each new extreme is a pole candidate; the flag follows it
            for i1 in range(i0 + 1, min(len(df) - 3, end + 1)):
                if (h[i1] < h[i0:i1 + 1].max()) if up else (l[i1] > l[i0:i1 + 1].min()): continue
                pole = (h[i1] - l[i0]) if up else (h[i0] - l[i1])
                if pole < 4 * MR(df, i1): continue
                prev = last_swing(P, i1, 'H' if up else 'L')
                if prev is None or ((h[i1] <= prev['p']) if up else (l[i1] >= prev['p'])): continue
                top = h[i1] if up else l[i1]; bo = None; ext = None
                for k in range(i1 + 1, min(len(df), i1 + 13)):
                    ext = l[i1 + 1:k + 1].min() if up else h[i1 + 1:k + 1].max()
                    depth = ((top - ext) if up else (ext - top)) / pole
                    if depth > 0.382: break
                    if (h[k] > top) if up else (l[k] < top):
                        if (c[k] > top) if up else (c[k] < top):
                            nb = k - i1 - 1
                            if 2 <= nb <= 11 and depth >= 0.236: bo = k
                        break
                if bo is None or (up, bo) in used: continue
                used.add((up, bo))
                fl = l[i1 + 1:bo].min() if up else h[i1 + 1:bo].max()
                fh = h[i1 + 1:bo].max() if up else l[i1 + 1:bo].min()
                depth = ((top - fl) if up else (fl - top)) / pole
                fv = vol[i1 + 1:bo]; vb = vol[bo]
                vcheck = None if (not np.isfinite(vb) or not np.isfinite(fv).all()) else bool(vb > np.nanmean(fv))
                res, kres, bs = t4_outcome(df, P, top, up, bo, fl)
                out.append(dict(kind='bull_flag' if up else 'bear_flag', ds=name, i0=i0, i1=i1, bo=bo, up=up, pole=pole, depth=depth,
                                flag_bars=bo - i1 - 1, flag_lo=min(fl, fh), flag_hi=max(fl, fh), top=top, stop=fl, vol_ok=vcheck,
                                outcome=res, kres=kres, date=str(df.index[bo]), entry=c[bo]))
                break
    return out


def scan_abcd(name, df, P):
    c = df.close.values; h, l = df.high.values, df.low.values; out = []
    for j in range(1, len(P) - 2):
        A, B, C = P[j], P[j + 1], P[j + 2]
        up = A['t'] == 'L'
        prev = last_swing(P, B['i'], 'H' if up else 'L')
        if prev is None or prev['i'] >= B['i'] or ((B['p'] <= prev['p']) if up else (B['p'] >= prev['p'])): continue   # A-B broke structure
        if (C['p'] <= A['p']) if up else (C['p'] >= A['p']): continue                                               # C holds beyond A
        e = C['c']                                                     # the book's entry: near C once it holds (swing confirmed)
        if e >= len(df): continue
        if (c[e] < C['p']) if up else (c[e] > C['p']): continue
        res, kres = 'open', None
        for m in range(e + 1, len(df)):
            if (c[m] < C['p']) if up else (c[m] > C['p']): res, kres = 'failed', m; break
            if (h[m] > B['p']) if up else (l[m] < B['p']): res, kres = 'held', m; break
        out.append(dict(kind='abcd' if up else 'rev_abcd', ds=name, i0=A['i'], i1=B['i'], i2=C['i'], p0=A['p'], p1=B['p'], p2=C['p'],
                        bo=e, entry=c[e], stop=C['p'], up=up, outcome=res, kres=kres, date=str(df.index[e]),
                        retr=abs(B['p'] - C['p']) / abs(B['p'] - A['p'])))
    return out


def scan_double(name, df, P):
    c = df.close.values; out = []
    for j in range(3, len(P)):
        L0, H1, N, H2 = P[j - 3], P[j - 2], P[j - 1], P[j]
        top = H2['t'] == 'H'
        if compare_extreme(df, H1['i'], H2['p'], 'H' if top else 'L') != 'equal': continue
        if compare_extreme(df, L0['i'], N['p'], 'L' if top else 'H') != 'short': continue
        nb = next((m for m in range(H2['i'] + 1, len(df)) if ((c[m] < N['p']) if top else (c[m] > N['p']))), None)
        if nb is None: continue
        ext = max(H1['p'], H2['p']) if top else min(H1['p'], H2['p'])
        hh = df.high.values if top else df.low.values
        if any(((hh[m] > ext) if top else (hh[m] < ext)) for m in range(H2['i'] + 1, nb)):
            continue    # went beyond the tops before the neckline close: not this shape
        res, kres, bs = t4_outcome(df, P, N['p'], not top, nb)
        out.append(dict(kind='double_top' if top else 'double_bottom', ds=name, a=H1['i'], b=N['i'], c=H2['i'], l0=L0['i'], bo=nb,
                        pa=H1['p'], pb=N['p'], pc=H2['p'], up=not top, stop=ext, outcome=res, kres=kres, date=str(df.index[nb]),
                        entry=c[nb], state=bs['state']))
    return out


def scan_hs(name, df, P):
    c = df.close.values; out = []
    for j in range(5, len(P)):
        L0, LS, N1, HD, N2, RS = P[j - 5:j + 1]
        top = LS['t'] == 'H'; sg = 1 if top else -1
        if not (sg * (HD['p'] - LS['p']) > 0): continue
        if compare_extreme(df, HD['i'], RS['p'], 'H' if top else 'L') != 'short': continue
        if not (sg * (LS['p'] - N2['p']) > 0 and sg * (RS['p'] - N1['p']) > 0): continue
        if compare_extreme(df, L0['i'], N1['p'], 'L' if top else 'H') != 'short': continue
        slope = (N2['p'] - N1['p']) / (N2['i'] - N1['i']); neck = (lambda kk, v1=N1['p'], n1=N1['i'], s=slope: v1 + s * (kk - n1))
        bo = next((m for m in range(RS['i'] + 1, len(df)) if ((c[m] < neck(m)) if top else (c[m] > neck(m)))), None)
        if bo is None: continue
        hh = df.high.values if top else df.low.values
        if any(((hh[m] > HD['p']) if top else (hh[m] < HD['p'])) for m in range(RS['i'] + 1, bo)): continue
        ht = abs(HD['p'] - neck(HD['i'])); tgt = neck(bo) - sg * ht
        res, kres, bs = t4_outcome(df, P, neck, not top, bo)
        tr, tk = target_hit(df, bo, tgt, HD['p'], not top)
        out.append(dict(kind='hs_top' if top else 'inv_hs', ds=name, i1=LS['i'], n1=N1['i'], i2=HD['i'], n2=N2['i'], i3=RS['i'], s1=LS['p'],
                        v1=N1['p'], hd=HD['p'], v2=N2['p'], s2=RS['p'], slope=slope, bo=bo, target=tgt, height=ht, up=not top,
                        outcome=res, kres=kres, tgt_res=tr, tgt_bar=tk, date=str(df.index[bo]), entry=c[bo], state=bs['state']))
    return out


def scan_triangle(name, df, P):
    c = df.close.values; h, l = df.high.values, df.low.values; out = []
    for j in range(5, len(P)):
        O, A, B, C, D, E = P[j - 5:j + 1]
        legs = [abs(A['p'] - O['p']), abs(B['p'] - A['p']), abs(C['p'] - B['p']), abs(D['p'] - C['p']), abs(E['p'] - D['p'])]
        if not all(legs[k + 1] < legs[k] for k in range(4)): continue
        def inside(x, y):   # x's end does not go beyond y's end (same side)
            return (x['p'] > y['p']) if x['t'] == 'L' else (x['p'] < y['p'])
        if not (inside(C, A) and inside(D, B) and inside(E, C)): continue
        prevA = [p for p in known(P, A['i']) if p['t'] == A['t'] and p['i'] < O['i']]
        if prevA and ((A['p'] < prevA[-1]['p']) if A['t'] == 'L' else (A['p'] > prevA[-1]['p'])): continue   # leg A broke structure
        up = D['t'] == 'H'                     # the thrust goes through the D side
        start = E['c']
        if start >= len(df): continue
        if any(((l[m] < E['p']) if up else (h[m] > E['p'])) for m in range(E['i'] + 1, start + 1)): continue
        bo = None
        for m in range(start, len(df)):
            if (c[m] < E['p']) if up else (c[m] > E['p']): break
            if (c[m] > D['p']) if up else (c[m] < D['p']): bo = m; break
        if bo is None: continue
        width = legs[0]; tgt = E['p'] + width if up else E['p'] - width
        res, kres, bs = t4_outcome(df, P, D['p'], up, bo, E['p'])
        tr, tk = target_hit(df, bo, tgt, E['p'], up)
        out.append(dict(kind='triangle', ds=name, piv=[(q['i'], q['p'], q['t']) for q in (O, A, B, C, D, E)], x0=O['i'], bo=bo, up=up,
                        width=width, target=tgt, stop=E['p'], dlev=D['p'], outcome=res, kres=kres, tgt_res=tr, tgt_bar=tk,
                        date=str(df.index[bo]), entry=c[bo]))
    return out


def scan_cup(name, df, P):
    if not (name.endswith('_D') or name.endswith('_W')): return []
    c = df.close.values; h = df.high.values; vol = fut_volume(name, df); out = []
    for j in range(3, len(P)):
        R0, B0, R1, HL = P[j - 3:j + 1]
        if R0['t'] != 'H': continue
        if compare_extreme(df, R0['i'], R1['p'], 'H') != 'equal': continue
        rim = max(R0['p'], R1['p'])
        bo = None
        for m in range(HL['i'] + 1, len(df)):
            if c[m] < HL['p']: break
            if c[m] > rim: bo = m; break
        if bo is None: continue
        res, kres, bs = t4_outcome(df, P, rim, True, bo, HL['p'])
        seg = lambda a, b: np.nanmean(vol[a:b]) if np.isfinite(vol[a:b]).any() else np.nan
        vd = dict(selloff=seg(R0['i'] + 1, B0['i'] + 1), before=seg(max(0, R0['i'] - (B0['i'] - R0['i'])), R0['i'] + 1),
                  recovery=seg(B0['i'] + 1, R1['i'] + 1), handle=seg(R1['i'] + 1, bo), brk=vol[bo])
        out.append(dict(kind='cup_handle', ds=name, r0=R0['i'], R0=R0['p'], b0=B0['i'], B0=B0['p'], r1=R1['i'], R1=R1['p'], hl=HL['i'],
                        HL=HL['p'], bo=bo, up=True, stop=HL['p'], outcome=res, kres=kres, date=str(df.index[bo]), entry=c[bo], vol=vd))
    return out


def scan_gaps(name, df, P):
    if not name.endswith('_D'): return []
    A = atr(df).bfill().values; h, l, c = df.high.values, df.low.values, df.close.values; out = []
    for i in range(25, len(df) - 1):
        gu = l[i] > h[i - 1]; gd = h[i] < l[i - 1]
        if not (gu or gd): continue
        size = (l[i] - h[i - 1]) if gu else (l[i - 1] - h[i])
        if size < 0.5 * A[i]: continue
        lo_, hi_ = (h[i - 1], l[i]) if gu else (h[i], l[i - 1])
        fill = next((k for k in range(i + 1, len(df)) if ((l[k] <= h[i - 1]) if gu else (h[k] >= l[i - 1]))), None)
        isl = None
        for k in range(i + 1, (fill or len(df))):
            if (gu and h[k] < l[k - 1] and h[k] < h[i - 1]) or (gd and l[k] > h[k - 1] and l[k] > l[i - 1]): isl = k; break   # opposite gap back to the pre-gap side
        out.append(dict(kind='gap', ds=name, i=i, up=gu, size_atr=size / A[i], fill=fill, island=isl, gap_lo=lo_, gap_hi=hi_,
                        date=str(df.index[i])))
    return out


def scan(name, k=None):
    df = load(name); P = piv(df, k or DS[name])
    return scan_flags(name, df, P) + scan_abcd(name, df, P) + scan_double(name, df, P) + scan_hs(name, df, P) + \
        scan_triangle(name, df, P) + scan_cup(name, df, P) + scan_gaps(name, df, P)


if __name__ == '__main__':
    from collections import Counter
    for nm in DS:
        r = scan(nm)
        print(nm, sorted(Counter((x['kind'], x.get('outcome')) for x in r if x['kind'] != 'gap').items()), sum(x['kind'] == 'gap' for x in r))
