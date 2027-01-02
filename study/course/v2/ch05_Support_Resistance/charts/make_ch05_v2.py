"""Ch05 v2 support / resistance charts + gallery. Run: python3 make_ch05_v2.py [main] [gal]
v2 rules (SOURCE_AUDIT/v2/ch05_Support_Resistance.md):
- a level = ONE reaction: the swing candle's wick-to-body band (KB K4 Z-1x [Abhi]); never widened by later touches;
- swings = calibrated swings (pa_v2, D1); tests counted by reactions (a swing formed away between visits);
- lifecycle (pa_v2.lifecycle): sweep / broken (close + swing beyond) / flipped (beyond the far-side swing) / dead;
- trend line: anchors on two separate swing reactions (wicks); touch = the wick reaches the line while the body stays on
  its side; broken = a close beyond + a swing formed beyond; no tolerances, no span limits;
- no score: an evidence list per level (the reaction after each test);
- round numbers only as confluence with another level. Closed bars only; every number from data."""
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'lib')))
import pa_v2 as P
from pa_v2 import *
OUTD = os.path.dirname(os.path.abspath(__file__)) + '/'
G = OUTD + 'gallery/'
F = P.Facts(OUTD + 'facts_v2.json')
LV = (0.07, 0.11, 0.15, 0.19, 0.24, 0.29)
DX = (0, -2, 2, -4, 4, -6, 6, -8, 8, -11, 11)
_S = {}


def S_(sym, tf):
    if (sym, tf) not in _S:
        df = P.load(sym, tf); piv = P.swings(df, 1); piv0 = P.swings(df, 0)
        _S[(sym, tf)] = (df, piv, piv0)
    return _S[(sym, tf)]


def T(df, i, tf): return df.index[i].strftime('%Y-%m-%d' if tf in ('W', 'D') else '%Y-%m-%d %H:%M')


def reactions(df, piv0, lo, hi, role, visits, stop):
    """For each test (visit): the first swing formed away from the band afterwards and its distance (evidence only)."""
    out = []
    for v in visits:
        q = next((p for p in piv0 if p['i'] >= v and p['c'] < stop and ((p['t'] == 'H' and p['p'] > hi) if role == 'support' else (p['t'] == 'L' and p['p'] < lo))), None)
        out.append((v, q, (q['p'] - hi) if (q and role == 'support') else ((lo - q['p']) if q else None)))
    return out


def levels(sym, tf):
    """Every D1 swing proposes a level band (its own candle, wick to body), alive from the bar the swing is known."""
    df, piv, piv0 = S_(sym, tf)
    out = []
    for p in piv:
        lo, hi = P.band_of(df, p['i'], p['t'])
        role = 'resistance' if p['t'] == 'H' else 'support'
        L = P.lifecycle(df, piv0, lo, hi, role, p['c'] + 1)
        stop = L['broken'] if L['broken'] is not None else len(df)
        R = reactions(df, piv0, lo, hi, role, L['visits'], stop)
        out.append(dict(p=p, lo=lo, hi=hi, role=role, life=L, react=R, held=[r for r in R if r[1] is not None]))
    return out


def lvl_chart(sym, tf, x, a, b, title, fname, extra=(), show_tests=True, label=None):
    df, piv, piv0 = S_(sym, tf); a = max(0, a); b = min(len(df), b); d = df.iloc[a:b]; nb = len(d)
    col = UP if x['role'] == 'support' else DN
    fig, ax = P.base(d, f"{sym} · {TFN[tf]} · {title}", tf=tf, right=0.80, pad=0.16)
    pl = Placer(fig, ax, d, 0)
    x0 = x['p']['i'] - a - 0.5
    band(ax, x0, nb, x['lo'], x['hi'], col, 0.22)
    hline(ax, x0, nb, x['lo'], col, lw=1.0); hline(ax, x0, nb, x['hi'], col, lw=1.0)
    pi = x['p']['i'] - a
    circle(ax, pi, x['p']['p'], GOLD); pl.add_box(pi - 0.6, x['p']['p'], 20, 20)
    pl.tag('Reaction candle: wick to body = the band', (pi, x['p']['p']), 'up' if x['role'] == 'resistance' else 'down', fs=10, levels=LV, dxs=DX)
    rx = [(x['hi'], f"{fm(x['hi'])}", col), (x['lo'], f"{fm(x['lo'])}", col)]
    if show_tests:
        for k, (v, q, pts) in enumerate(x['react']):
            if not (a <= v < b): continue
            y = df.low.values[v] if x['role'] == 'support' else df.high.values[v]
            circle(ax, v - a, y, WHITE, s=180); pl.add_box(v - a - 0.6, y, 18, 18)
            if q is not None and a <= q['i'] < b:
                pl.tag(f"Test {k+1}: {'+' if x['role']=='support' else '-'}{fm(pts)}", (q['i'] - a, q['p']), 'up' if x['role'] == 'support' else 'down', color=col, fs=9.5, levels=LV, dxs=DX)
    for e in extra: e(fig, ax, pl, a, b, rx)
    margin_labels(ax, nb - 0.2, nb + 1.2, rx, fs=FS, gapf=0.085, pl=pl)
    if pl.warn: print('WARN', fname, pl.warn)
    save_to(fig, OUTD + fname)


def pick_levels(sym, tf, role, min_tests=3, after=None, before=None, maxspan=110, broken=False):
    df, _, _ = S_(sym, tf)
    X = []
    for x in levels(sym, tf):
        if x['role'] != role: continue
        if after and df.index[x['p']['i']] < pd.Timestamp(after): continue
        if before and df.index[x['p']['i']] > pd.Timestamp(before): continue
        held = [r for r in x['react'] if r[1] is not None]
        if len(held) + 1 < min_tests: continue
        end = (x['life']['broken'] if broken else held[-1][1]['c']) if (held or broken) else None
        if broken and x['life']['broken'] is None: continue
        if end is None or end - x['p']['i'] > maxspan: continue
        x['end'] = end; X.append(x)
    X.sort(key=lambda x: (-len([r for r in x['react'] if r[1] is not None]), x['end'] - x['p']['i']))
    return X


def tl_detect(sym, tf, side='L'):
    """Lines through two separate swing reactions (wick anchors) of the structure swings (D1)."""
    df, piv, piv0 = S_(sym, tf); o, h, l, c = [df[k].values for k in ('open', 'high', 'low', 'close')]
    Pp = [p for p in piv if p['t'] == side]; out = []
    for x in range(len(Pp) - 1):
        p1, p2 = Pp[x], Pp[x + 1]
        if (side == 'L' and p2['p'] <= p1['p']) or (side == 'H' and p2['p'] >= p1['p']): continue
        m = (p2['p'] - p1['p']) / (p2['i'] - p1['i']); f = (lambda i, y0=p1['p'], i0=p1['i'], m=m: y0 + m * (i - i0))
        # no close through the line between the anchors (price left it between them)
        if any((c[i] < f(i)) if side == 'L' else (c[i] > f(i)) for i in range(p1['i'] + 1, p2['i'])): continue
        touches = [p1, p2]; brk = None; pend = None
        for i in range(p2['c'], len(df)):
            if pend is None and ((c[i] < f(i)) if side == 'L' else (c[i] > f(i))): pend = i
            if pend is not None:
                beyond = [q for q in piv0 if q['c'] == i and q['i'] >= pend and ((q['p'] < f(q['i'])) if side == 'L' else (q['p'] > f(q['i'])))]
                if beyond: brk = i; break
                if (c[i] >= f(i)) if side == 'L' else (c[i] <= f(i)): pend = None
        lim = brk if brk is not None else len(df)
        for q in Pp[x + 2:]:
            if q['i'] >= lim: break
            body = min(o[q['i']], c[q['i']]) if side == 'L' else max(o[q['i']], c[q['i']])
            reach = (l[q['i']] <= f(q['i']) <= body) if side == 'L' else (body <= f(q['i']) <= h[q['i']])
            if reach: touches.append(q)
        out.append(dict(p1=p1, p2=p2, f=f, touches=touches, brk=brk, side=side))
    return out


def tl_chart(sym, tf, t, fname, title, show_break=False):
    df, piv, piv0 = S_(sym, tf)
    a = t['p1']['i'] - 10; e = t['brk'] if (show_break and t['brk']) else t['touches'][-1]['i']
    b = min(len(df), e + 12); d = df.iloc[a:b]; nb = len(d)
    col = UP if t['side'] == 'L' else DN
    fig, ax = P.base(d, f"{sym} · {TFN[tf]} · {title}", tf=tf, right=0.80, pad=0.16)
    pl = Placer(fig, ax, d, 0)
    xs = [t['p1']['i'] - a, b - 1 - a]; ax.plot(xs, [t['f'](t['p1']['i']), t['f'](b - 1)], color=col, lw=1.7, zorder=6)
    for k, q in enumerate(t['touches']):
        circle(ax, q['i'] - a, q['p'], GOLD if k >= 2 else WHITE, s=200); pl.add_box(q['i'] - a - 0.6, q['p'], 18, 18)
    if len(t['touches']) >= 3:
        q = t['touches'][2]; pl.tag('3rd touch: wick reaches the line, body stays above' if t['side'] == 'L' else '3rd touch: wick reaches, body stays below',
                                    (q['i'] - a, q['p']), 'down' if t['side'] == 'L' else 'up', fs=10, levels=LV, dxs=DX)
    if show_break and t['brk']:
        bx = t['brk'] - a; pl.tag('Close below + swing below: line broken' if t['side'] == 'L' else 'Close above + swing above: line broken',
                                  (bx, df.close.values[t['brk']]), 'down' if t['side'] == 'L' else 'up', color=WHITE, fs=10, levels=LV, dxs=DX)
    margin_labels(ax, nb - 0.2, nb + 1.2, [(t['f'](b - 1), 'Up trend line' if t['side'] == 'L' else 'Down trend line', col)], fs=FS, gapf=0.085, pl=pl)
    if pl.warn: print('WARN', fname, pl.warn)
    save_to(fig, OUTD + fname)


def main_charts():
    # C5_04 support (NIFTY D) / C5_05 resistance (NIFTY 15M)
    x = pick_levels('NIFTY', 'D', 'support', after='2021-01-01')[0]; df = S_('NIFTY', 'D')[0]
    lvl_chart('NIFTY', 'D', x, x['p']['i'] - 15, x['end'] + 10, 'Support: one reaction band, buyers return on each test', 'chart_support.png')
    F.put('support', dict(date=T(df, x['p']['i'], 'D'), lo=round(x['lo']), hi=round(x['hi']), tests=len(x['life']['visits']), tests_with_swing_away=len(x['held'])))
    x = pick_levels('NIFTY', '15M', 'resistance', min_tests=2)[0]; df = S_('NIFTY', '15M')[0]
    lvl_chart('NIFTY', '15M', x, x['p']['i'] - 15, x['end'] + 10, 'Resistance: sellers defend the same band', 'chart_resistance.png')
    F.put('resistance', dict(date=T(df, x['p']['i'], '15M'), lo=round(x['lo']), hi=round(x['hi']), tests=len(x['life']['visits']), tests_with_swing_away=len(x['held'])))
    # C5_08 prior swing high (BANKNIFTY D) returning months later
    df, piv, piv0 = S_('BANKNIFTY', 'D')
    cand = [x for x in levels('BANKNIFTY', 'D') if x['role'] == 'resistance' and x['held'] and df.index[x['p']['i']].year >= 2023
            and 40 <= x['held'][0][0] - x['p']['i'] <= 120]
    x = cand[0]; v, q, pts = x['held'][0]
    lvl_chart('BANKNIFTY', 'D', x, x['p']['i'] - 10, q['c'] + 8, 'Prior swing high: price returns months later and turns there', 'chart_prior_swing.png')
    F.put('prior_swing', dict(date=T(df, x['p']['i'], 'D'), lo=round(x['lo']), hi=round(x['hi']), back=T(df, v, 'D'), reaction=round(pts)))
    # C5_09 wick level (NIFTY D): the reacting swing candle has a long lower wick; later tests
    df, piv, piv0 = S_('NIFTY', 'D')
    o, c = df.open.values, df.close.values
    cand = [x for x in pick_levels('NIFTY', 'D', 'support', min_tests=2, before='2022-12-31') if (min(o[x['p']['i']], c[x['p']['i']]) - x['lo']) > abs(c[x['p']['i']] - o[x['p']['i']])]
    x = cand[0]
    lvl_chart('NIFTY', 'D', x, x['p']['i'] - 15, x['end'] + 10, 'Wick level: the band runs from the wick tip to the body', 'chart_wicks.png')
    F.put('wicks', dict(date=T(df, x['p']['i'], 'D'), lo=round(x['lo']), hi=round(x['hi'])))
    # C5_12 zone: the band = one reaction candle, never widened by later touches (BANKNIFTY 15M)
    x = pick_levels('BANKNIFTY', '15M', 'support', min_tests=2)[0]; df = S_('BANKNIFTY', '15M')[0]
    def note_zone(fig, ax, pl, a, b, rx, x=x):
        P.txt(ax, 0.02, 0.95, 'Later touches are listed as tests; they never widen the band', GOLD, 10.5, ha='left', box=True).set_transform(ax.transAxes)
    lvl_chart('BANKNIFTY', '15M', x, x['p']['i'] - 15, x['end'] + 10, 'A level is a band from ONE reaction (wick to body)', 'chart_zone.png', extra=[note_zone])
    F.put('zone', dict(date=T(df, x['p']['i'], '15M'), lo=round(x['lo']), hi=round(x['hi']), tests=len(x['life']['visits'])))
    evidence_chart(); flip_chart(); round_chart(); ma_chart(); prev_day_chart(); trendline_charts(); confluence_chart()


def evidence_chart():
    """C5_14: no score - each test with the reaction it produced (listed evidence)."""
    x = pick_levels('NIFTY', 'D', 'support', min_tests=3, after='2018-01-01')[1]; df = S_('NIFTY', 'D')[0]
    lvl_chart('NIFTY', 'D', x, x['p']['i'] - 15, x['end'] + 10, 'Evidence list, not a score: the reaction after each test', 'chart_grade.png')
    F.put('evidence', dict(date=T(df, x['p']['i'], 'D'), lo=round(x['lo']), hi=round(x['hi']),
                           tests=[dict(test=T(df, v, 'D'), reaction=round(pts) if pts is not None else None) for v, q, pts in x['react']]))


def flip_chart():
    df, piv, piv0 = S_('NIFTY', 'D')
    cand = [x for x in levels('NIFTY', 'D') if x['role'] == 'resistance' and x['life']['flipped'] is not None and x['life']['visits_flip']
            and x['life']['visits_flip'][0] - x['p']['i'] <= 110 and len(x['life']['visits']) >= 2]
    x = cand[len(cand) // 2]; L = x['life']; vf = L['visits_flip'][0]
    def ext(fig, ax, pl, a, b, rx, x=x, L=L):
        bx = L['out'] - a; circle(ax, bx, df.close.values[L['out']], WHITE, s=200); pl.add_box(bx - 0.6, df.close.values[L['out']], 18, 18)
        pl.tag('Close above the band', (bx, df.high.values[L['out']]), 'up', color=WHITE, fs=10, levels=LV, dxs=DX)
        f = L['far']; fx = f['i'] - a
        if 0 <= fx < b - a:
            hline(ax, fx, b - a, f['p'], GOLD, ':', 1.2); rx.append((f['p'], f"Far-side swing {fm(f['p'])}", GOLD))
        fl = L['flipped'] - a; pl.tag('Beyond the far-side swing: flipped', (fl, df.high.values[L['flipped']]), 'up', color=GOLD, fs=10, levels=LV, dxs=DX)
        vx = vf - a; circle(ax, vx, df.low.values[vf], UP); pl.add_box(vx - 0.6, df.low.values[vf], 18, 18)
        pl.tag('Pullback into the flipped band: now support', (vx, df.low.values[vf]), 'down', color=UP, fs=10, levels=LV, dxs=DX)
    lvl_chart('NIFTY', 'D', x, x['p']['i'] - 10, vf + 15, 'Role reversal: flipped only beyond the far-side swing', 'chart_flip.png', extra=[ext], show_tests=False)
    F.put('flip', dict(date=T(df, x['p']['i'], 'D'), lo=round(x['lo']), hi=round(x['hi']), tests_before=len(L['visits']), close_above=T(df, L['out'], 'D'),
                       far=round(L['far']['p']), flipped=T(df, L['flipped'], 'D'), retest=T(df, vf, 'D')))


def round_chart():
    """C5_10: a round number counted only as confluence with another level (a swing band containing it)."""
    df, piv, piv0 = S_('BANKNIFTY', 'W')
    cand = []
    for x in levels('BANKNIFTY', 'W'):
        for R in range(int(x['lo'] // 1000) * 1000, int(x['hi']) + 1, 1000):
            if x['lo'] <= R <= x['hi'] and len(x['life']['visits']) >= 2:
                cand.append((x, R))
    x, R = cand[-1]
    end = (x['held'][-1][1]['c'] if x['held'] else x['p']['i'] + 40)
    def ext(fig, ax, pl, a, b, rx, R=R):
        hline(ax, -1, b - a, R, GOLD, '--', 1.2); rx.append((R, f'Round number {R:,}', GOLD))
    lvl_chart('BANKNIFTY', 'W', x, x['p']['i'] - 25, end + 12, 'Round number inside a swing band = confluence, not a level on its own', 'chart_round.png', extra=[ext])
    F.put('round', dict(R=R, date=T(df, x['p']['i'], 'W'), lo=round(x['lo']), hi=round(x['hi']), tests=len(x['life']['visits'])))


def ma_chart():
    """C5_11 book's view only: moving averages drawn as moving levels (no touch rule of ours)."""
    df, _, _ = S_('NIFTY', 'D'); a = df.index.get_loc(pd.Timestamp('2018-11-01')); b = df.index.get_loc(pd.Timestamp('2019-03-08')) + 1
    d = df.iloc[a:b]; nb = len(d)
    fig, ax = P.base(d, 'NIFTY · Daily · The book: a moving average as a moving level (our method uses none)', tf='D', right=0.80)
    rx = []
    for n_, col, lab in ((200, GOLD, '200-day average'), (50, BLUE, '50-day average')):
        s = df.close.rolling(n_).mean().iloc[a:b].values; ax.plot(range(nb), s, color=col, lw=1.8, zorder=5); rx.append((s[-1], lab, col))
    margin_labels(ax, nb - 0.2, nb + 1.2, rx, fs=FS, gapf=0.085)
    save_to(fig, OUTD + 'chart_ma.png')


def prev_day_chart():
    """C5_07 book's previous-DAY levels on 15M, drawn as bands (the extreme candle's wick to body; the close candle's body)."""
    df, _, _ = S_('NIFTY', '15M'); days = sorted(set(df.index.date))
    d0, d1, d2 = days[20], days[21], days[22]
    seg = df[(df.index.date >= d0) & (df.index.date <= d2)]; nb = len(seg)
    fig, ax = P.base(seg, "NIFTY · 15 Min · The book's previous-day high / low / close, drawn as bands", tf='15M', right=0.80)
    rx = []
    for day, nxt in ((d0, d1), (d1, d2)):
        g = seg[seg.index.date == day]; xs = seg.index.get_indexer([seg[seg.index.date == nxt].index[0]])[0]; xe = seg.index.get_indexer([seg[seg.index.date == nxt].index[-1]])[0] + 0.5
        ih = g.high.values.argmax(); il = g.low.values.argmin(); last = g.iloc[-1]
        hb = (max(g.open.values[ih], g.close.values[ih]), g.high.values[ih]); lb = (g.low.values[il], min(g.open.values[il], g.close.values[il]))
        cb = sorted([last.open, last.close])
        band(ax, xs - 0.5, xe, hb[0], hb[1], DN, 0.25); band(ax, xs - 0.5, xe, lb[0], lb[1], UP, 0.25); band(ax, xs - 0.5, xe, cb[0], cb[1], GOLD, 0.35)
        if day == d1:
            rx += [(hb[1], f'Prev. high band {fm(hb[0])}-{fm(hb[1])}', DN), (sum(cb) / 2, f'Prev. close {fm(last.close)}', GOLD), (lb[0], f'Prev. low band {fm(lb[0])}-{fm(lb[1])}', UP)]
    margin_labels(ax, nb - 0.2, nb + 1.2, rx, fs=10, gapf=0.085)
    save_to(fig, OUTD + 'chart_prev_candle.png')
    F.put('prev_day', dict(days=[str(d0), str(d1), str(d2)]))


def trendline_charts():
    df, piv, piv0 = S_('BANKNIFTY', 'D')
    T_ = [t for t in tl_detect('BANKNIFTY', 'D', 'L') if len(t['touches']) >= 3 and df.index[t['p1']['i']].year >= 2016 and t['touches'][-1]['i'] - t['p1']['i'] <= 140]
    T_.sort(key=lambda t: -len(t['touches'])); t = T_[0]
    tl_chart('BANKNIFTY', 'D', t, 'chart_trendline.png', 'Trend line: two separate reactions draw it; the third touch is the location')
    F.put('trendline', dict(start=T(df, t['p1']['i'], 'D'), touches=len(t['touches']), broken=T(df, t['brk'], 'D') if t['brk'] else None))
    st = {}
    for sym in ('NIFTY', 'BANKNIFTY'):
        for tf in ('D', 'W'):
            L_ = [t for t in tl_detect(sym, tf, 'L') + tl_detect(sym, tf, 'H')]
            st[f'{sym}_{tf}'] = dict(lines=len(L_), with_3rd_touch=sum(1 for t in L_ if len(t['touches']) >= 3))
    F.put('trendline_counts', st)


def confluence_chart():
    """C5_19: a trend-line touch inside a horizontal band of a different swing = two kinds of tools at one place."""
    best = None
    for sym in ('BANKNIFTY', 'NIFTY'):
        df, piv, piv0 = S_(sym, 'D'); LV_ = levels(sym, 'D')
        for side in ('L', 'H'):
            for t in tl_detect(sym, 'D', side):
                for q in t['touches'][1:]:
                    for x in LV_:
                        if x['p']['c'] < q['i'] and x['lo'] <= t['f'](q['i']) <= x['hi'] and x['p']['i'] not in [p['i'] for p in t['touches']] \
                                and (x['life']['broken'] is None or x['life']['broken'] > q['i']) and q['i'] - t['p1']['i'] <= 140:
                            best = (sym, t, q, x); break
                    if best: break
                if best: break
            if best: break
        if best: break
    F.put('confluence_found', best is not None)
    sym, t, q, x = best; df = S_(sym, 'D')[0]
    a = t['p1']['i'] - 10; b = min(len(df), q['i'] + 20); d = df.iloc[a:b]; nb = len(d)
    fig, ax = P.base(d, f'{sym} · Daily · Confluence: a trend-line touch inside a horizontal band', tf='D', right=0.80, pad=0.16)
    pl = Placer(fig, ax, d, 0)
    col = UP if x['role'] == 'support' else DN
    band(ax, x['p']['i'] - a - 0.5, nb, x['lo'], x['hi'], GOLD, 0.25)
    lc = UP if t['side'] == 'L' else DN
    ax.plot([t['p1']['i'] - a, b - 1 - a], [t['f'](t['p1']['i']), t['f'](b - 1)], color=lc, lw=1.7, zorder=6)
    for p in t['touches']:
        if p['i'] < b: circle(ax, p['i'] - a, p['p'], WHITE, s=180); pl.add_box(p['i'] - a - 0.6, p['p'], 18, 18)
    circle(ax, q['i'] - a, q['p'], GOLD); pl.tag('Line touch inside the band: confluence', (q['i'] - a, q['p']), 'down' if t['side'] == 'L' else 'up', fs=10.5, levels=LV, dxs=DX)
    margin_labels(ax, nb - 0.2, nb + 1.2, [(x['hi'], f"Band {fm(x['lo'])}-{fm(x['hi'])}", GOLD), (t['f'](b - 1), 'Trend line', lc)], fs=FS, gapf=0.085, pl=pl)
    if pl.warn: print('WARN conf', pl.warn)
    save_to(fig, OUTD + 'chart_confluence.png')
    F.put('confluence', dict(sym=sym, touch=T(df, q['i'], 'D'), lo=round(x['lo']), hi=round(x['hi'])))


LBL = {'Support': ('आधार (Support)', 'held'), 'Resistance': ('अडथळा (Resistance)', 'held'), 'Flip': ('भूमिका बदल (Flipped)', 'held'),
       'Round': ('गोल आकडा + पातळी', 'held'), 'Trendline': ('ट्रेंड लाइन', 'held'), 'Failed': ('मोडली (Broken)', 'failed')}


def gallery():
    os.makedirs(G, exist_ok=True); M = []
    def add(label, sym, tf, f, date, cap):
        b, oc = LBL[label]; M.append(dict(file=f, label=label, tf=TFN[tf], sym=sym, date=date, outcome=oc, badge_mr=b, caption_mr=cap))
    gal_label = {'Support': 'Support', 'Resistance': 'Resistance'}
    for label, sym, tf, role, k in [('Support', 'NIFTY', 'W', 'support', 0), ('Support', 'BANKNIFTY', '15M', 'support', 0), ('Support', 'NIFTY', '15M', 'support', 1),
                                    ('Resistance', 'NIFTY', '15M', 'resistance', 1), ('Resistance', 'BANKNIFTY', '1H', 'resistance', 0), ('Resistance', 'BANKNIFTY', 'D', 'resistance', 0),
                                    ('Support', 'BANKNIFTY', 'D', 'support', 0), ('Resistance', 'NIFTY', 'W', 'resistance', 0)]:
        df = S_(sym, tf)[0]
        X = pick_levels(sym, tf, role, min_tests=2, maxspan=140) or pick_levels(sym, tf, role, min_tests=1, maxspan=200)
        x = X[min(k, len(X) - 1)]
        f = f"{label}_{sym}_{tf}_{df.index[x['p']['i']]:%Y%m%d%H%M}.png"
        lvl_chart(sym, tf, x, x['p']['i'] - 15, x['end'] + 10, f"{'Support' if role == 'support' else 'Resistance'}: tests of one reaction band", 'gallery/' + f)
        nt = len(x['life']['visits']); nh = len(x['held'])
        add(label, sym, tf, f, T(df, x['p']['i'], tf), f"{sym} · {TFN[tf]} · पट्टा {fm(x['lo'])}–{fm(x['hi'])}; {nt} चाचण्या, त्यापैकी {nh} नंतर पट्ट्यापासून दूर नवा स्विंग")
    for sym, tf in [('NIFTY', 'D'), ('BANKNIFTY', 'D'), ('BANKNIFTY', 'W'), ('NIFTY', '15M')]:
        df, piv, piv0 = S_(sym, tf)
        cand = [x for x in levels(sym, tf) if x['life']['flipped'] is not None and x['life']['visits_flip'] and x['life']['visits_flip'][0] - x['p']['i'] <= 120]
        if not cand: continue
        x = cand[-1]; L = x['life']; vf = L['visits_flip'][0]
        f = f"Flip_{sym}_{tf}_{df.index[x['p']['i']]:%Y%m%d%H%M}.png"
        def ext(fig, ax, pl, a, b, rx, x=x, L=L, vf=vf, df=df):
            fl = L['flipped'] - a; pl.tag('Beyond far-side swing: flipped', (fl, df.close.values[L['flipped']]), 'up' if x['role'] == 'resistance' else 'down', color=GOLD, fs=10, levels=LV, dxs=DX)
            yy = df.low.values[vf] if x['role'] == 'resistance' else df.high.values[vf]
            circle(ax, vf - a, yy, GOLD); pl.tag('Pullback into the flipped band', (vf - a, yy), 'down' if x['role'] == 'resistance' else 'up', fs=10, levels=LV, dxs=DX)
        lvl_chart(sym, tf, x, x['p']['i'] - 10, vf + 12, 'Role reversal after the far-side swing', 'gallery/' + f, extra=[ext], show_tests=False)
        add('Flip', sym, tf, f, T(df, x['p']['i'], tf), f"{sym} · {TFN[tf]} · {'अडथळा' if x['role'] == 'resistance' else 'आधार'} पट्टा {fm(x['lo'])}–{fm(x['hi'])} पलीकडच्या स्विंगपलीकडे मोडला: भूमिका उलट; पुलबॅक {T(df, vf, tf)[:10]}")
    for sym, tf, step in [('BANKNIFTY', 'W', 5000), ('NIFTY', 'W', 1000), ('NIFTY', 'D', 500), ('BANKNIFTY', 'D', 1000)]:
        df, piv, piv0 = S_(sym, tf)
        cand = [(x, R) for x in levels(sym, tf) for R in range(int(x['lo'] // step) * step, int(x['hi']) + 1, step) if x['lo'] <= R <= x['hi'] and x['life']['visits'] and df.index[x['p']['i']].year >= 2017]
        if not cand: continue
        x, R = cand[-1]; end = x['held'][-1][1]['c'] if x['held'] else x['p']['i'] + 30
        f = f"Round_{sym}_{tf}_{df.index[x['p']['i']]:%Y%m%d}.png"
        def ext(fig, ax, pl, a, b, rx, R=R):
            hline(ax, -1, b - a, R, GOLD, '--', 1.2); rx.append((R, f'Round number {R:,}', GOLD))
        lvl_chart(sym, tf, x, x['p']['i'] - 20, end + 10, 'Round number inside a swing band: confluence', 'gallery/' + f, extra=[ext])
        add('Round', sym, tf, f, T(df, x['p']['i'], tf), f"{sym} · {TFN[tf]} · गोल आकडा {R:,} स्विंग पट्ट्यात ({fm(x['lo'])}–{fm(x['hi'])}): फक्त एकत्रीकरणाचा पुरावा")
    ntl = 0
    for sym, tf, side, k in [('NIFTY', 'D', 'L', -1), ('BANKNIFTY', 'D', 'L', -1), ('BANKNIFTY', 'D', 'H', -1), ('NIFTY', 'D', 'H', -1), ('BANKNIFTY', 'D', 'L', 0), ('BANKNIFTY', 'W', 'L', -1), ('NIFTY', '15M', 'H', -1)]:
        if ntl >= 4: break
        df = S_(sym, tf)[0]
        TT = [t for t in tl_detect(sym, tf, side) if len(t['touches']) >= 3 and t['touches'][-1]['i'] - t['p1']['i'] <= 140]
        if not TT or (k == 0 and len(TT) < 2): continue
        t = TT[k]; ntl += 1; f = f"Trendline_{sym}_{tf}_{df.index[t['p1']['i']]:%Y%m%d%H%M}.png"
        tl_chart(sym, tf, t, 'gallery/' + f, 'Trend line from two separate reactions; touches by wick')
        add('Trendline', sym, tf, f, T(df, t['p1']['i'], tf), f"{sym} · {TFN[tf]} · दोन वेगळ्या प्रतिक्रियांतून रेषा; {len(t['touches'])} स्पर्श (विक रेषेपर्यंत, बॉडी त्याच बाजूला)")
    for sym, tf, role in [('NIFTY', 'D', 'support'), ('BANKNIFTY', 'W', 'resistance'), ('BANKNIFTY', '15M', 'support')]:
        df = S_(sym, tf)[0]
        X = pick_levels(sym, tf, role, min_tests=2, broken=True, maxspan=140)
        if not X: continue
        x = X[0]; L = x['life']
        f = f"Failed_{sym}_{tf}_{df.index[x['p']['i']]:%Y%m%d%H%M}.png"
        def ext(fig, ax, pl, a, b, rx, L=L, df=df, x=x):
            bx = L['broken'] - a; yy = df.close.values[L['broken']]
            circle(ax, bx, yy, WHITE, s=200); pl.tag('Close beyond + swing beyond: broken', (bx, yy), 'down' if x['role'] == 'support' else 'up', color=WHITE, fs=10, levels=LV, dxs=DX)
        lvl_chart(sym, tf, x, x['p']['i'] - 10, L['broken'] + 12, 'A tested level breaks', 'gallery/' + f, extra=[ext])
        add('Failed', sym, tf, f, T(df, x['p']['i'], tf), f"{sym} · {TFN[tf]} · {len(L['visits'])} चाचण्यांनंतर पट्टा {fm(x['lo'])}–{fm(x['hi'])} मोडला: क्लोज पलीकडे आणि पलीकडे स्विंग")
    json.dump(M, open(G + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
    F.put('gallery', dict(n=len(M), failed=sum(1 for m in M if m['outcome'] == 'failed')))


def kb_facts():
    a, b = P.kb_pick(r'bounce (\d+\.\d)%, random levels वर (\d+\.\d)%')
    F.put('kb_osler', dict(published=float(a), random=float(b), src='KB K4 [evidence +] FX S/R'))
    n, pct = P.kb_pick(r'([\d,]+) uptrend lines: 3rd touch वर bounce trade ⇒ फक्त (\d+)% win')
    better = P.kb_pick(r'\*\*(\d)\+ touches')[0]
    F.put('kb_tl', dict(lines=n, third_touch_win=int(pct), better_touches=f'{better}+', src='KB K6 [practitioner dataset]'))
    F.put('display_limit', dict(bands_each_side=3, src='KB K4 chart display [Abhi]; MP 2'))


if __name__ == '__main__':
    w = sys.argv[1:] or ['main', 'gal', 'kb']
    if 'kb' in w: kb_facts()
    if 'main' in w: main_charts()
    if 'gal' in w: gallery()
    F.dump()
