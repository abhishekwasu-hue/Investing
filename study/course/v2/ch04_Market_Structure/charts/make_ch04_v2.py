"""Ch04 v2 Market structure charts + gallery. Run: python3 make_ch04_v2.py [sch] [main] [gal]
v2 rules (SOURCE_AUDIT/v2/ch04_Market_Structure.md):
- swings = calibrated swings (pa_v2.swings, degree D1; significance against the market's own normal movement);
- BOS / CHoCH by CLOSE (KB K1 / MP 1 / T1S); CHoCH = a warning, not a reversal;
- a close beyond a swing is a SWEEP (failed break) if price closes back before a swing forms beyond, a REAL break if a
  swing forms beyond first (CRM 3) - no bar counts; a wick beyond with the close back inside = sweep, state unchanged;
- range from structure (T7): later swings fail to make a new extreme on both sides; ends by a swing beyond an edge with
  a close beyond in its leg. No counts, tolerances or ATR multiples. Closed bars only; every number from data."""
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'lib')))
import pa_v2 as P
from pa_v2 import *
import matplotlib.patheffects as pe
OUTD = os.path.dirname(os.path.abspath(__file__)) + '/'
G = OUTD + 'gallery/'
F = P.Facts(OUTD + 'facts_v2.json')
LABCOL = {'HH': UP, 'HL': UP, 'LH': DN, 'LL': DN, 'EH': GOLD, 'EL': GOLD, 'H': TXT, 'L': TXT}
DEG = 1
_S = {}


def S_(sym, tf):
    """(df, swings D1 labelled, swings D0, events)."""
    k = (sym, tf)
    if k not in _S:
        df = P.load(sym, tf)
        piv = P.label_struct(P.swings(df, DEG), df); piv0 = P.swings(df, 0)
        ev = P.trend_events(df, piv)
        for e in ev:
            e['out'], e['out_bar'] = P.break_outcome(df, piv0, e['lvl'], e['dir'], e['i'])
        _S[k] = (df, piv, piv0, ev)
    return _S[k]


def T(df, i, tf):
    return df.index[i].strftime('%Y-%m-%d' if tf in ('W', 'D') else '%Y-%m-%d %H:%M')


def struct_chart(sym, tf, a, b, title, fname, marks=(), path=True, labels=True, pad=0.16, right=0.82, labmap=None, extra=None):
    df, piv, piv0, ev = S_(sym, tf)
    a = max(0, a); b = min(len(df), b)
    d = df.iloc[a:b]; nb = len(d)
    fig, ax = P.base(d, f"{sym} · {TFN[tf]} · {title}", pad=pad, tf=tf, right=right)
    Pv = [p for p in piv if a <= p['i'] < b and p['c'] < b]          # only swings known inside the window
    pl = Placer(fig, ax, d, 0)
    if path and len(Pv) > 1:
        ax.plot([p['i'] - a for p in Pv], [p['p'] for p in Pv], color=WHITE, lw=1.0, alpha=0.55, zorder=5)
    if labels:
        for p in Pv:
            lb = labmap(p) if labmap else p['lab']
            if not lb or lb in ('H', 'L'): continue
            t = plab(ax, p['i'] - a, p['p'], lb, p['t'] == 'H', LABCOL.get(p['lab'], TXT) if not labmap else (UP if p['t'] == 'L' else DN))
            pl.reg(t)
    rx = []
    for m in marks:
        kind = m[0]
        if kind == 'ev':                      # ('ev', e, text, colour)
            e, s, col = m[1], m[2], m[3]
            x0 = e['ref']['i'] - a; xb = e['i'] - a
            hline(ax, max(x0, -1), xb + 0.4, e['lvl'], col, ls='--', lw=1.4)
            yb = df.close.values[e['i']]; circle(ax, xb, yb, col); pl.add_box(xb - 0.6, yb, 20, 20)
            pl.tag(s, (xb, yb), 'up' if e['dir'] > 0 else 'down', color=col, fs=FS,
                   levels=(0.08, 0.12, 0.16, 0.2, 0.25, 0.3), dxs=(0, -2, 2, -4, 4, -6, 6, -8, 8))
        elif kind == 'range':
            r = m[1]; x0 = r['a'] - a - 0.5; x1 = (first_close_beyond(df, r) if r['end'] is not None else b) - a + 0.5
            band(ax, x0, x1, r['bot'], r['top'], GOLD, 0.08)
            o, c = df.open.values, df.close.values
            for p, col in ((r['h'], DN), (r['l'], UP)):
                lo_, hi_ = P.band_of(df, p['i'], p['t'])
                band(ax, p['i'] - a - 0.5, x1, lo_, hi_, col, 0.30)
            hline(ax, x0, x1, r['top'], DN, lw=1.3); hline(ax, x0, x1, r['bot'], UP, lw=1.3)
            rx.append((r['top'], f"Upper edge {fm(r['top'])}", DN)); rx.append((r['bot'], f"Lower edge {fm(r['bot'])}", UP))
        elif kind == 'level':                 # ('level', x0, x1, y, label, col)
            _, x0, x1, y, lab, col = m
            hline(ax, x0 - a, x1 - a, y, col, ls='--'); rx.append((y, lab, col))
        elif kind == 'tag':                   # ('tag', i, y, text, prefer, col[, circle])
            _, i, y, s, pref, col = m[:6]
            if len(m) < 7 or m[6]: circle(ax, i - a, y, col)
            pl.add_box(i - a - 0.6, y, 20, 20)
            pl.tag(s, (i - a, y), pref, color=col, fs=FS, levels=(0.08, 0.12, 0.16, 0.2, 0.25, 0.3),
                   dxs=(0, -2, 2, -4, 4, -6, 6, -8, 8, -10, 10))
        elif kind == 'bandy':                 # ('bandy', y0, y1, col, label)
            _, y0, y1, col, lab = m
            band(ax, -1, nb + 0.5, y0, y1, col, 0.13)
            if lab: rx.append(((y0 + y1) / 2, lab, col))
    if extra: extra(fig, ax, pl, Pv, a)
    if rx: margin_labels(ax, nb - 0.2, nb + 1.2, rx, fs=FS, gapf=0.085, pl=pl)
    if pl.warn: print('WARN', fname, pl.warn)
    save_to(fig, OUTD + fname)
    return Pv


def first_close_beyond(df, rg):
    c = df.close.values
    return next(m for m in range(rg['known'], rg['end'] + 1) if c[m] > rg['top'] or c[m] < rg['bot'])


def clean_range(df, piv, maxlen, k=0):
    """Example picking only: ended ranges, shortest gap between the first close beyond and the swing that ends it."""
    R = [x for x in P.ranges_structure(df, piv) if x['end'] is not None and x['end'] - x['a'] <= maxlen]
    R.sort(key=lambda x: (x['end'] - first_close_beyond(df, x)) / max(1, x['end'] - x['a']))
    return R[min(k, len(R) - 1)]


def range_marks(df, rg):
    fb = first_close_beyond(df, rg); up = df.close.values[fb] > rg['top']
    q = [p for p in _S_piv0(df) if p['c'] == rg['end']]
    m = [('range', rg), ('tag', fb, df.close.values[fb], 'Close beyond an edge', 'up' if up else 'down', WHITE)]
    if q:
        p = q[0]; m.append(('tag', p['i'], p['p'], 'Swing formed beyond: range over', 'up' if p['t'] == 'H' else 'down', GOLD, False))
    return m


def _S_piv0(df):
    for k, v in _S.items():
        if v[0] is df: return v[1]
    return P.swings(df, 0)


def sw_map(p): return 'Swing high' if p['t'] == 'H' else 'Swing low'


def best_trend(sym, tf, side, after=None, before=None, k=0):
    df, piv, piv0, ev = S_(sym, tf)
    allr = [r for s, r in P.trend_segments(piv) if s == side]
    runs = [r for r in allr if len(r) >= 4] or [r for r in allr if len(r) >= 3] or allr
    if after: runs = [r for r in runs if df.index[r[0]['i']] >= pd.Timestamp(after)]
    if before: runs = [r for r in runs if df.index[r[-1]['i']] <= pd.Timestamp(before)]
    runs.sort(key=lambda r: -len(r))
    return runs[k] if len(runs) > k else None


# ---------------------------------------------------------------- real-chart slides
def main_charts():
    # swings + uptrend + downtrend
    r = best_trend('BANKNIFTY', 'D', 'up', after='2023-01-01')
    df, piv, piv0, ev = S_('BANKNIFTY', 'D')
    a, b = r[0]['i'] - 10, r[-1]['i'] + 10
    struct_chart('BANKNIFTY', 'D', a, b, 'Swing highs and swing lows (calibrated swings)', 'chart_swings.png', labmap=sw_map)
    struct_chart('BANKNIFTY', 'D', a, b, 'Uptrend: higher highs (HH) and higher lows (HL)', 'chart_uptrend.png')
    F.put('uptrend', dict(sym='BANKNIFTY', tf='D', start=T(df, r[0]['i'], 'D'), end=T(df, r[-1]['i'], 'D'), swings=len(r), move=round(r[-1]['p'] - r[0]['p'])))
    r = best_trend('NIFTY', 'D', 'dn', after='2019-01-01')
    dn, pn, _, _ = S_('NIFTY', 'D')
    struct_chart('NIFTY', 'D', r[0]['i'] - 10, r[-1]['i'] + 10, 'Downtrend: lower highs (LH) and lower lows (LL)', 'chart_downtrend.png')
    F.put('downtrend', dict(sym='NIFTY', tf='D', start=T(dn, r[0]['i'], 'D'), end=T(dn, r[-1]['i'], 'D'), swings=len(r), move=round(r[-1]['p'] - r[0]['p'])))
    # range from structure (T7)
    rg = clean_range(df, piv, 140)
    struct_chart('BANKNIFTY', 'D', rg['a'] - 10, rg['end'] + 10, 'Range from structure: later swings fail to make a new extreme on both sides', 'chart_range.png',
                 marks=range_marks(df, rg))
    F.put('range', dict(sym='BANKNIFTY', tf='D', start=T(df, rg['a'], 'D'), known=T(df, rg['known'], 'D'), end=T(df, rg['end'], 'D'),
                        top=round(rg['top']), bot=round(rg['bot']), exit='up' if rg['dir'] > 0 else 'down',
                        n_ranges_D=len(P.ranges_structure(df, piv))))
    dow_chart()
    # BOS / CHoCH
    dw, pw, p0w, evw = S_('BANKNIFTY', 'W')
    e = [x for x in evw if x['kind'] == 'BOS' and x['dir'] > 0 and x['out'] == 'real' and dw.index[x['i']].year >= 2017][0]
    struct_chart('BANKNIFTY', 'W', e['i'] - 45, e['i'] + 12, 'Break of structure (BOS): close above the last swing high', 'chart_bos.png',
                 marks=[('ev', e, 'BOS: close above swing high', GOLD)])
    F.put('bos', dict(date=T(dw, e['i'], 'W'), lvl=round(e['lvl'])))
    e = [x for x in ev if x['kind'] == 'CHoCH' and x['dir'] < 0 and df.index[x['i']].year >= 2019][0]
    struct_chart('BANKNIFTY', 'D', e['i'] - 45, e['i'] + 15, 'Change of character (CHoCH): close below the protected swing low = a warning', 'chart_choch.png',
                 marks=[('ev', e, 'CHoCH: protected low closed through (warning)', VIOLET)])
    F.put('choch', dict(date=T(df, e['i'], 'D'), lvl=round(e['lvl']), outcome=e['out']))
    # failed break = sweep; real break
    e = [x for x in evw if x['out'] == 'sweep' and dw.index[x['i']].year >= 2016][0]
    struct_chart('BANKNIFTY', 'W', e['i'] - 40, e['out_bar'] + 15, 'Failed break: close beyond, back inside before a swing forms beyond (sweep)', 'chart_false_break.png',
                 marks=[('ev', e, 'Close beyond the swing', WHITE), ('tag', e['out_bar'], dw.close.values[e['out_bar']], 'Back inside: no swing beyond - level keeps its role', 'up' if e['dir'] < 0 else 'down', GOLD)])
    F.put('failed_break', dict(date=T(dw, e['i'], 'W'), lvl=round(e['lvl']), back=T(dw, e['out_bar'], 'W')))
    e = [x for x in ev if x['out'] == 'real' and x['kind'] == 'BOS' and df.index[x['i']].year >= 2021][2]
    q = next(p for p in piv0 if p['c'] == e['out_bar'] and p['i'] >= e['i'])
    struct_chart('BANKNIFTY', 'D', e['i'] - 35, e['out_bar'] + 12, 'Real break: close beyond AND a swing formed beyond', 'chart_real_break.png',
                 marks=[('ev', e, 'Close beyond the swing', GOLD), ('tag', q['i'], q['p'], 'Swing formed beyond: break is real', 'up' if e['dir'] > 0 else 'down', GOLD)])
    F.put('real_break', dict(date=T(df, e['i'], 'D'), lvl=round(e['lvl']), swing=round(q['p'])))
    # wick sweep (trend state unchanged)
    sw = [s for s in P.wick_sweeps(dn, pn, 600, len(dn)) if dn.index[s['i']].year >= 2023]
    s0 = sw[0]
    struct_chart('NIFTY', 'D', s0['i'] - 35, s0['i'] + 15, 'Sweep: the wick goes beyond the swing, the close comes back - structure unchanged', 'chart_sweep.png',
                 marks=[('tag', s0['i'], dn.high.values[s0['i']] if s0['d'] > 0 else dn.low.values[s0['i']], 'Wick beyond, close back inside: SWEEP', 'up' if s0['d'] > 0 else 'down', GOLD),
                        ('level', s0['lvl']['i'], s0['i'] + 3, s0['lvl']['p'], f"Swing {fm(s0['lvl']['p'])}", GOLD)])
    F.put('sweep', dict(date=T(dn, s0['i'], 'D'), lvl=round(s0['lvl']['p'])))
    trend_change(); mtf_chart(); ext_int()


def dow_chart():
    dfw, pw, _, _ = S_('NIFTY', 'W')
    # an advance (L -> H) followed by a correction (H -> L) that held above the advance start, then a new high
    best = None
    for k in range(len(pw) - 3):
        A, B, C, D = pw[k:k + 4]
        if A['t'] == 'L' and B['t'] == 'H' and C['t'] == 'L' and D['t'] == 'H' and C['p'] > A['p'] and D['p'] > B['p'] and dfw.index[A['i']].year >= 2016:
            best = (A, B, C); break
    A, B, C = best
    L = B['p'] - A['p']; y33, y66 = B['p'] - L / 3, B['p'] - 2 * L / 3
    y382, y80 = B['p'] - 0.382 * L, B['p'] - 0.80 * L
    ret = (B['p'] - C['p']) / L * 100
    a = A['i'] - 10

    def extra(fig, ax, pl, Pv, a0):
        for p, t, up in [(A, 'Start of advance', False), (B, 'Primary high', True), (C, f"Correction low: {ret:.0f}% retrace", False)]:
            circle(ax, p['i'] - a0, p['p']); pl.add_box(p['i'] - a0 - 0.6, p['p'], 20, 20)
            pl.tag(t, (p['i'] - a0, p['p']), 'up' if up else 'down', fs=FS, levels=(0.07, 0.1, 0.14, 0.18, 0.22), dxs=(0, -3, 3, -6, 6, -9, 9))
    struct_chart('NIFTY', 'W', a, C['i'] + 25, 'Correction depth: Dow 1/3-2/3 band and our method 38.2-80% band', 'chart_dow_retrace.png', labels=False,
                 marks=[('bandy', y66, y33, GOLD, 'Dow: 1/3 to 2/3'), ('bandy', y80, y382, BLUE, 'Our method: 38.2% to 80%'),
                        ('level', A['i'], C['i'] + 25, A['p'], f"Advance start {fm(A['p'])}", UP)], extra=extra)
    F.put('dow', dict(start=T(dfw, A['i'], 'W'), start_p=round(A['p']), high=T(dfw, B['i'], 'W'), high_p=round(B['p']), low=T(dfw, C['i'], 'W'), low_p=round(C['p']), retrace_pct=round(ret)))


def trend_change():
    """KB K1 order: CHoCH (close below the protected HL) = warning -> a failed rally (LH) -> a close below the post-CHoCH low = reversal confirmed."""
    df, piv, piv0, ev = S_('NIFTY', 'D'); c = df.close.values
    for e in ev:
        if e['kind'] != 'CHoCH' or e['dir'] > 0 or df.index[e['i']].year < 2018: continue
        after = [p for p in piv if p['c'] > e['i']]
        lows = [p for p in after if p['t'] == 'L']; highs = [p for p in after if p['t'] == 'H']
        if not lows or not highs: continue
        pl_ = lows[0]
        lh = next((h for h in highs if h['i'] > pl_['i']), None)
        if lh is None: continue
        top = [p for p in piv if p['t'] == 'H' and p['i'] < e['i']][-1]
        if lh['p'] >= top['p']: continue
        conf = next((m for m in range(lh['c'], len(df)) if c[m] < pl_['p']), None)
        if conf is None or conf - e['i'] > 80: continue
        a = top['i'] - 25
        marks = [('tag', top['i'], top['p'], '1. Last higher high', 'up', UP),
                 ('ev', e, '2. CHoCH: warning only', VIOLET),
                 ('tag', lh['i'], lh['p'], '3. Failed rally: lower high', 'up', DN),
                 ('level', pl_['i'], conf + 1, pl_['p'], f"Post-CHoCH low {fm(pl_['p'])}", GOLD),
                 ('tag', conf, c[conf], '4. Close below it: reversal confirmed', 'down', DN)]
        struct_chart('NIFTY', 'D', a, conf + 12, 'Trend change in our method\'s order', 'chart_trend_change.png', marks=marks)
        F.put('trend_change', dict(top=T(df, top['i'], 'D'), choch=T(df, e['i'], 'D'), lh=T(df, lh['i'], 'D'), post_low=round(pl_['p']), confirm=T(df, conf, 'D')))
        return


def mtf_chart():
    W = P.load('NIFTY', 'W'); D = P.load('NIFTY', 'D')
    pw = P.label_struct(P.swings(W, DEG), W); pdd = P.label_struct(P.swings(D, DEG), D)
    w0, w1 = pd.Timestamp('2022-12-01'), pd.Timestamp('2024-01-20')
    # Daily pullback inside the Weekly uptrend: last Daily LH-LL run inside the window
    runs = [r for s, r in P.trend_segments(pdd) if s == 'dn' and w0 <= D.index[r[0]['i']] <= w1]
    r = max(runs, key=len); d0, d1 = D.index[max(0, r[0]['i'] - 8)], D.index[min(len(D) - 1, r[-1]['i'] + 12)]
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · Weekly vs Daily · same market, two structures (calibrated swings)', color=TXT, fontsize=12, fontweight='bold', x=0.01, ha='left', y=0.975)
    for k, (full, pv, s0, s1, ttl, col) in enumerate([(W, pw, w0, w1, 'Weekly: primary uptrend (HH-HL)', UP), (D, pdd, d0, d1, 'Daily: the pullback is a small downtrend', DN)]):
        i0 = full.index.get_indexer([s0], method='bfill')[0]; i1 = full.index.get_indexer([s1], method='ffill')[0] + 1
        dd = full.iloc[i0:i1]
        ax = fig.add_axes([0.06 + k * 0.49, 0.1, 0.42, 0.78]); ax.set_facecolor(BG)
        candles(ax, dd, 0, w=0.62); style(ax); ax.yaxis.tick_left(); ax.tick_params(labelsize=8.5)
        ax.set_title(ttl, color=col, fontsize=12, fontweight='bold', loc='left')
        lo, hi = dd.low.min(), dd.high.max(); rr = hi - lo; ax.set_ylim(lo - 0.12 * rr, hi + 0.15 * rr); ax.set_xlim(-1, len(dd))
        ticks = list(range(0, len(dd), max(1, len(dd) // 4))); ax.set_xticks(ticks); ax.set_xticklabels([dd.index[i].strftime('%b %y' if k == 0 else '%d %b') for i in ticks])
        q = [p for p in pv if i0 <= p['i'] < i1 and p['c'] < i1]
        ax.plot([p['i'] - i0 for p in q], [p['p'] for p in q], color=WHITE, lw=1, alpha=0.55, zorder=5)
        for p in q:
            if p['lab'] in ('H', 'L'): continue
            plab(ax, p['i'] - i0, p['p'], p['lab'], p['t'] == 'H', LABCOL[p['lab']], fs=10)
        if k == 0:
            j0 = W.index.get_indexer([d0], method='nearest')[0] - i0; j1 = W.index.get_indexer([d1], method='nearest')[0] - i0
            seg = dd.iloc[j0:j1 + 1]
            ax.add_patch(Rectangle((j0 - 0.5, seg.low.min() - 0.02 * rr), j1 - j0 + 1, seg.high.max() - seg.low.min() + 0.04 * rr, fill=False, ec=GOLD, lw=2, zorder=7))
            txt(ax, j1 + 1, seg.low.min() - 0.09 * rr, 'Zoomed on right →', GOLD, 11, ha='center')
    save_to(fig, OUTD + 'chart_mtf.png')
    F.put('mtf', dict(daily_from=str(d0.date()), daily_to=str(d1.date())))


def ext_int():
    """External = the timeframe's own (higher-degree) swings; internal = the next lower degree inside the current external leg (T1S)."""
    df = P.load('NIFTY', '15M'); pe_ = P.label_struct(P.swings(df, 2), df); pi_ = P.label_struct(P.swings(df, 1), df)
    leg = [(x, y) for x, y in zip(pe_, pe_[1:]) if y['i'] - x['i'] >= 40][-2]
    a, b = leg[0]['i'] - 20, leg[1]['i'] + 20
    d = df.iloc[a:b]
    fig, ax = P.base(d, 'NIFTY · 15 Min · external structure (bigger swings) and internal structure (smaller swings inside the leg)', tf='15M', right=0.95)
    qe = [p for p in pe_ if a <= p['i'] < b and p['c'] < b]; qi = [p for p in pi_ if leg[0]['i'] <= p['i'] <= leg[1]['i'] and p['c'] < b]
    ax.plot([p['i'] - a for p in qe], [p['p'] for p in qe], color=GOLD, lw=2.2, alpha=0.9, zorder=5, label='External (higher degree)')
    ax.plot([p['i'] - a for p in qi], [p['p'] for p in qi], color=WHITE, lw=1.0, alpha=0.75, zorder=6, ls='--', label='Internal (next lower degree)')
    for p in qe:
        if p['lab'] not in ('H', 'L'): plab(ax, p['i'] - a, p['p'], p['lab'], p['t'] == 'H', GOLD, fs=11)
    leg_ = ax.legend(loc='upper right', facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10)
    save_to(fig, OUTD + 'chart_ext_int.png')
    F.put('ext_int', dict(leg_from=T(df, leg[0]['i'], '15M'), leg_to=T(df, leg[1]['i'], '15M'), internal_swings=len(qi)))


# ---------------------------------------------------------------- gallery
LBL = {'Uptrend': ('तेजीचा ट्रेंड (Uptrend)', 'held'), 'Downtrend': ('मंदीचा ट्रेंड (Downtrend)', 'held'), 'Range': ('रेंज (Range)', 'held'),
       'BOS': ('BOS: ट्रेंड पुढे', 'held'), 'CHoCH': ('CHoCH: इशारा', 'held'), 'Failed break': ('फसवा ब्रेक (Sweep)', 'failed')}


def gallery():
    os.makedirs(G, exist_ok=True)
    M = []
    def add(label, sym, tf, file, date, cap):
        bdg, oc = LBL[label]; M.append(dict(file=file, label=label, tf=TFN[tf], sym=sym, date=date, outcome=oc, badge_mr=bdg, caption_mr=cap))
    for sym, tf, side, k in [('BANKNIFTY', 'W', 'up', 0), ('NIFTY', 'D', 'up', 1), ('BANKNIFTY', '15M', 'up', 0),
                             ('NIFTY', 'D', 'dn', 1), ('BANKNIFTY', 'D', 'dn', 0), ('NIFTY', '1H', 'dn', 0)]:
        df, piv, piv0, ev = S_(sym, tf)
        r = best_trend(sym, tf, side, k=k)
        if r is None: r = best_trend(sym, tf, side)
        lab = 'Uptrend' if side == 'up' else 'Downtrend'
        f = f"{lab}_{sym}_{tf}_{df.index[r[0]['i']]:%Y%m%d}.png"
        struct_chart(sym, tf, r[0]['i'] - 8, r[-1]['i'] + 8, ('Uptrend: HH-HL sequence' if side == 'up' else 'Downtrend: LH-LL sequence'), 'gallery/' + f)
        nH = sum(1 for p in r if p['lab'] == ('HH' if side == 'up' else 'LL'))
        mv = abs(r[-1]['p'] - r[0]['p'])
        cap = (f"{sym} · {TFN[tf]} · सलग {nH} उच्च शिखरे (HH) आणि उच्च तळ (HL); पहिल्या ते शेवटच्या स्विंगपर्यंत {mv:,.0f} पॉइंट्स" if side == 'up' else
               f"{sym} · {TFN[tf]} · सलग {nH} नीच तळ (LL) आणि नीच शिखरे (LH); पहिल्या ते शेवटच्या स्विंगपर्यंत {mv:,.0f} पॉइंट्स")
        add(lab, sym, tf, f, T(df, r[0]['i'], tf), cap)
    for sym, tf in [('BANKNIFTY', 'D'), ('NIFTY', '15M'), ('BANKNIFTY', '1H')]:
        df, piv, piv0, ev = S_(sym, tf)
        rg = clean_range(df, piv, 160, k=1 if (sym, tf) == ('BANKNIFTY', 'D') else 0)
        f = f"Range_{sym}_{tf}_{df.index[rg['a']]:%Y%m%d}.png"
        struct_chart(sym, tf, rg['a'] - 10, rg['end'] + 10, 'Range from structure: no new extreme on either side', 'gallery/' + f, marks=range_marks(df, rg))
        cap = f"{sym} · {TFN[tf]} · कडा {rg['bot']:,.0f}–{rg['top']:,.0f}; दोन्ही बाजूला नवे टोक नाही; शेवटी {'वर' if rg['dir'] > 0 else 'खाली'} क्लोज + स्विंग: रेंज संपली"
        add('Range', sym, tf, f, T(df, rg['a'], tf), cap)
    picks = [('BOS', 'NIFTY', 'W', 'real'), ('BOS', 'BANKNIFTY', 'D', 'real'), ('BOS', 'NIFTY', '15M', 'real'),
             ('CHoCH', 'NIFTY', 'D', None), ('CHoCH', 'BANKNIFTY', 'W', None), ('CHoCH', 'NIFTY', '15M', None), ('CHoCH', 'BANKNIFTY', '1H', None),
             ('Failed break', 'BANKNIFTY', '15M', 'sweep'), ('Failed break', 'NIFTY', '15M', 'sweep'), ('Failed break', 'NIFTY', 'W', 'sweep'), ('Failed break', 'NIFTY', 'D', 'sweep')]
    used = set()
    for label, sym, tf, oc in picks:
        df, piv, piv0, ev = S_(sym, tf)
        cand = [e for e in ev if (label == 'Failed break' or e['kind'] == label) and (oc is None or e['out'] == oc) and e['i'] > 40 and e['out_bar'] is not None]
        cand = [e for e in cand if (sym, tf, e['i']) not in used]
        e = cand[-1] if tf in ('W', 'D') and len(cand) > 1 and label != 'CHoCH' else cand[len(cand) // 2]
        used.add((sym, tf, e['i']))
        up = e['dir'] > 0
        f = f"{label.replace(' ', '_')}_{sym}_{tf}_{df.index[e['i']]:%Y%m%d}.png"
        if label == 'Failed break':
            ttl = 'Failed break: close beyond the swing, back inside before a swing forms beyond'
            marks = [('ev', e, 'Close ' + ('above swing high' if up else 'below swing low'), WHITE),
                     ('tag', e['out_bar'], df.close.values[e['out_bar']], 'Back inside: sweep', 'down' if up else 'up', GOLD)]
        else:
            ttl = 'BOS: trend continues' if label == 'BOS' else 'CHoCH: protected swing closed through (a warning)'
            col = GOLD if label == 'BOS' else VIOLET
            marks = [('ev', e, (('BOS up' if up else 'BOS down') if label == 'BOS' else ('CHoCH up' if up else 'CHoCH down')), col)]
        struct_chart(sym, tf, e['i'] - 45, max(e['i'] + 12, e['out_bar'] + 8), ttl, 'gallery/' + f, marks=marks)
        lv = e['lvl']
        res = 'नंतर पलीकडे स्विंग तयार: खरा ब्रेक' if e['out'] == 'real' else 'नंतर स्विंग तयार होण्याआधी परत आत: स्वीप'
        if label == 'BOS':
            cap = f"{sym} · {TFN[tf]} · {'शेवटच्या शिखराच्या' if up else 'शेवटच्या तळाच्या'} ({lv:,.0f}) पलीकडे क्लोज: ट्रेंड पुढे; {res}"
        elif label == 'CHoCH':
            cap = f"{sym} · {TFN[tf]} · संरक्षक {'शिखर' if up else 'तळ'} ({lv:,.0f}) क्लोजने मोडले: इशारा, उलटफेर नाही; {res}"
        else:
            cap = f"{sym} · {TFN[tf]} · {lv:,.0f} {'वर' if up else 'खाली'} क्लोज झाला, पण पलीकडे स्विंग तयार होण्याआधी क्लोज परत आत: फसवा ब्रेक; पातळीची भूमिका कायम"
        add(label, sym, tf, f, T(df, e['i'], tf), cap)
    json.dump(M, open(G + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
    F.put('gallery', dict(n=len(M), failed=sum(1 for m in M if m['outcome'] == 'failed')))
    # data finding: how often a close beyond a swing turned out a sweep vs a real break (structure only)
    st = {}
    for sym in ('NIFTY', 'BANKNIFTY'):
        for tf in ('W', 'D', '15M'):
            df, piv, piv0, ev = S_(sym, tf)
            st[f'{sym}_{tf}'] = dict(breaks=len([e for e in ev if e['out']]), sweep=sum(1 for e in ev if e['out'] == 'sweep'), real=sum(1 for e in ev if e['out'] == 'real'))
    F.put('break_stats', st)


def kb_facts():
    a, b, depth, c = P.kb_pick(r'impulse इतकेच किंवा जास्त वेगवान\*\* असतात \((\d+)%\).*?\((\d+)%\).*?([\d.]+) पेक्षा खोल असतात \((\d+)%\)')
    F.put('kb_nifty_15m_pullbacks', dict(as_fast_pct=int(a), displacement_pct=int(b), deeper_than=depth, deeper_pct=int(c), src='KB K2 / I1 P4 [Abhi] - our test figures'))
    F.put('owner_depth_band', dict(lo=38.2, hi=80, weak_beyond=80, not_pullback_beyond=100, src='KB Part G [Abhi]; MP 1'))
    F.put('dow_band', dict(lo='1/3', hi='2/3', src='FTA deck (book)'))


if __name__ == '__main__':
    w = sys.argv[1:] or ['sch', 'main', 'gal', 'kb']
    if 'main' in w: main_charts()
    if 'gal' in w: gallery()
    if 'kb' in w: kb_facts()
    F.dump()
