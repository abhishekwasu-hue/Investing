"""Ch04 Market structure: all slide charts + gallery (run: python3 make_ch04.py)."""
from s4lib import *
import matplotlib.patheffects as pe

G = OUTD + 'gallery/'
_E = {}


def ev_of(sym, tf):
    if (sym, tf) not in _E: _E[(sym, tf)] = events(load(sym, tf), kfor(tf))
    return _E[(sym, tf)]


def find_ev(sym, tf, i):
    piv, ev = ev_of(sym, tf)
    return next(e for e in ev if e['i'] == i)


def T(sym, tf, i):
    df = load(sym, tf); return df.index[i].strftime('%Y-%m-%d' if tf in ('W', 'D') else '%Y-%m-%d %H:%M')


# ---------------------------------------------------------------- schematics
def poly(ax, pts, col=WHITE, lw=2.4):
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=col, lw=lw, zorder=4, solid_capstyle='round')


def sch_waves():
    fig, ax = sch_fig('Schematic · Price moves in waves: impulse and pullback')
    pts = [(0, 1), (2, 4), (3, 2.8), (5, 6), (6, 4.6), (8, 8), (9, 6.6), (10.5, 9.2)]
    for k in range(len(pts) - 1):
        up = pts[k + 1][1] > pts[k][1]
        poly(ax, [pts[k], pts[k + 1]], UP if up else DN, 3)
    labs = ['Swing low', 'Swing high', 'Swing low', 'Swing high', 'Swing low', 'Swing high', 'Swing low', '']
    for (x, y), lb, k in zip(pts, labs, range(8)):
        if lb:
            ax.scatter([x], [y], s=70, color=GOLD, zorder=6)
            txt(ax, x, y + (0.55 if 'high' in lb else -0.55), lb, GOLD, 11.5)
    txt(ax, 0.75, 2.9, 'Impulse\n(expansion)', UP, 12, ha='right')
    txt(ax, 3.05, 4.5, 'Pullback\n(contraction)', DN, 12, ha='left')
    txt(ax, 5.0, 7.3, 'Higher high (HH)', UP, 12)
    txt(ax, 6.0, 3.3, 'Higher low (HL)', UP, 12)
    txt(ax, 9.6, 2.2, 'Uptrend = every swing high and\nevery swing low is higher than the last', TXT, 12.5, box=True, ec=GRID)
    ax.set_xlim(-0.6, 11.4); ax.set_ylim(0, 10.2)
    save_to(fig, OUTD + 'chart_waves.png')


def sch_cycle():
    fig, ax = sch_fig('Schematic · Market cycle: range → trend → range → trend')
    rng = np.random.default_rng(3)
    xs, ys = [], []
    def zig(x0, x1, ylo, yhi, n):
        for k in range(n):
            xs.append(x0 + (x1 - x0) * k / n); ys.append(ylo if k % 2 == 0 else yhi)
    zig(0, 2.2, 2.0, 3.0, 7)                              # accumulation
    for k, (x, y) in enumerate([(2.4, 3.3), (2.9, 4.6), (3.15, 4.1), (3.7, 5.6), (3.95, 5.1), (4.5, 6.8)]): xs.append(x); ys.append(y)
    zig(4.7, 6.9, 6.6, 7.6, 7)                            # distribution
    for x, y in [(7.1, 6.3), (7.6, 5.0), (7.85, 5.5), (8.4, 4.0), (8.65, 4.5), (9.2, 3.0)]: xs.append(x); ys.append(y)
    zig(9.4, 11.2, 2.6, 3.4, 7)
    ax.plot(xs, ys, color=WHITE, lw=2.2, zorder=4)
    for x0, x1, y0, y1, c, t in [(-0.1, 2.3, 1.75, 3.25, UP, 'Accumulation\n(range)'), (4.6, 7.0, 6.35, 7.85, DN, 'Distribution\n(range)'),
                                  (9.3, 11.3, 2.35, 3.65, UP, 'Range again\n(new base?)')]:
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, color=c, alpha=0.14, zorder=1))
        txt(ax, (x0 + x1) / 2, y1 + 0.75, t, c, 12.5)
    txt(ax, 2.0, 5.4, 'Markup\n(uptrend: HH-HL)', UP, 12.5)
    txt(ax, 9.3, 5.6, 'Markdown\n(downtrend: LH-LL)', DN, 12.5)
    txt(ax, 5.6, 1.2, 'Price only does two things: it ranges (builds a cause) or it trends (the effect).', TXT, 12, box=True, ec=GRID)
    ax.set_xlim(-0.5, 11.7); ax.set_ylim(0.5, 9.4)
    save_to(fig, OUTD + 'chart_cycle.png')


def sch_wyckoff():
    fig, ax = sch_fig('Schematic · Accumulation range: phases A to E (intro)')
    pts = [(0, 9), (1.0, 6.2), (1.4, 3.0), (2.1, 6.4), (2.8, 3.6), (3.6, 6.0), (4.3, 3.8), (5.0, 6.3), (5.7, 3.4), (6.3, 2.4),
           (6.8, 4.4), (7.3, 3.5), (8.0, 6.6), (8.5, 5.8), (9.3, 8.2), (9.7, 7.4), (10.8, 9.6)]
    poly(ax, pts, WHITE, 2.4)
    ax.plot([1.2, 8.8], [6.4, 6.4], color=DN, lw=1.4, ls='--'); ax.plot([1.2, 8.8], [3.0, 3.0], color=UP, lw=1.4, ls='--')
    bounds = [(0, 2.45, 'A', 'Stop the fall'), (2.45, 5.35, 'B', 'Build the cause'), (5.35, 7.6, 'C', 'Test: shake-out'),
              (7.6, 9.45, 'D', 'Break out'), (9.45, 11.2, 'E', 'Trend')]
    for k, (x0, x1, p, t) in enumerate(bounds):
        ax.add_patch(Rectangle((x0, 0.2), x1 - x0, 0.9, color=[GOLD, BLUE, DN, UP, VIOLET][k], alpha=0.25, zorder=1))
        txt(ax, (x0 + x1) / 2, 0.85, f'Phase {p}', TXT, 11.5); txt(ax, (x0 + x1) / 2, 0.45, t, TXT, 10.5, bold=False)
        if k: ax.plot([x0, x0], [1.1, 9.8], color=GRID, lw=1, ls=':')
    for x, y, t, off in [(1.4, 3.0, 'Selling climax', -0.55), (2.1, 6.4, 'Automatic rally', 0.55), (6.3, 2.4, 'Spring (false break)', -0.55),
                         (8.0, 6.6, 'Break of range top', 0.55), (8.5, 5.8, 'Retest', -0.55)]:
        ax.scatter([x], [y], s=60, color=GOLD, zorder=6); txt(ax, x, y + off, t, GOLD, 11)
    ax.set_xlim(-0.3, 11.5); ax.set_ylim(0.1, 10.2)
    save_to(fig, OUTD + 'chart_wyckoff.png')


def sch_reach():
    fig, axs = plt.subplots(1, 3, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Pullback depth tells trend strength', color=TXT, fontsize=12, fontweight='bold', x=0.01, ha='left', y=0.97)
    cases = [('Fast (strong)', [(0, 1), (2, 6), (2.6, 5.0), (4.6, 9)], 'Shallow pullback:\nstays far above\nthe last swing high', UP),
             ('Normal', [(0, 1), (2, 6), (2.9, 4.1), (4.9, 9)], 'Pullback comes back\nto about the last\nbreak level', GOLD),
             ('Slow (weak)', [(0, 1), (2, 6), (3.4, 2.2), (5.4, 7.6)], 'Deep pullback:\ngives back most\nof the impulse', DN)]
    for ax, (t, pts, note, c) in zip(axs, cases):
        ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_color(GRID)
        poly(ax, pts, WHITE, 2.4); poly(ax, pts[1:3], c, 3.4)
        ax.plot([0, 5.6], [6, 6], color=GRID, lw=1.2, ls='--'); ax.plot([0, 5.6], [1, 1], color=GRID, lw=1.2, ls='--')
        ax.set_title(t, color=c, fontsize=13, fontweight='bold')
        txt(ax, 2.9, 0.0 if t != 'Slow (weak)' else 0.0, note, TXT, 11)
        ax.set_xlim(-0.4, 6); ax.set_ylim(-1.3, 10)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save_to(fig, OUTD + 'chart_reach.png')


# ---------------------------------------------------------------- real-chart slides
def sw_map(p):
    return 'Swing high' if p['t'] == 'H' else 'Swing low'


def main_charts():
    # swings
    struct_chart('BANKNIFTY', 'D', 2249, 2300, 'Swing highs and swing lows', 'chart_swings.png', labmap=sw_map)
    # uptrend / downtrend / range
    struct_chart('BANKNIFTY', 'D', 2249, 2320, 'Uptrend: higher highs (HH) and higher lows (HL)', 'chart_uptrend.png')
    struct_chart('NIFTY', 'D', 2449, 2512, 'Downtrend: lower highs (LH) and lower lows (LL)', 'chart_downtrend.png')
    piv, ev = ev_of('BANKNIFTY', 'D'); rg = [r for r in ranges(load('BANKNIFTY', 'D'), piv, 0.3, 6) if r['s'] == 1140][0]
    struct_chart('BANKNIFTY', 'D', 1128, 1196, 'Range: highs and lows stay inside a band', 'chart_range.png', marks=[('range', rg)])
    # Dow 1/3-2/3
    piv, ev = ev_of('NIFTY', 'W'); df = load('NIFTY', 'W')
    A = next(p for p in piv if p['i'] == 60); B = next(p for p in piv if p['i'] > 60 and p['t'] == 'H'); C = next(p for p in piv if p['i'] > B['i'] and p['t'] == 'L')
    L = B['p'] - A['p']; y33, y66 = B['p'] - L / 3, B['p'] - 2 * L / 3

    def dow_extra(fig, ax, pl, P, a=50):
        for p, t, up in [(A, 'Start of advance', False), (B, 'Primary high', True), (C, f"Correction low: {(B['p']-C['p'])/L*100:.0f}% retrace", False)]:
            circle(ax, p['i'] - a, p['p']); pl.add_box(p['i'] - a - 0.6, p['p'], 20, 20)
            pl.tag(t, (p['i'] - a, p['p']), 'up' if up else 'down', fs=FS, levels=(0.07, 0.1, 0.14, 0.18), dxs=(0, -3, 3, -6, 6, -9, 9))
    struct_chart('NIFTY', 'W', 50, 140, 'Secondary correction retraces 1/3 to 2/3', 'chart_dow_retrace.png', labels=False,
                 marks=[('bandy', y66, y33, GOLD, '1/3 to 2/3 zone'), ('level', 60, 140, A['p'], f"Advance start {fm(A['p'])}", UP),
                        ('level', B['i'], 140, B['p'], f"Primary high {fm(B['p'])}", DN)], extra=dow_extra)
    # BOS / CHoCH / failed
    struct_chart('BANKNIFTY', 'W', 174, 234, 'Break of structure (BOS): close above the last swing high', 'chart_bos.png',
                 marks=[('bos', find_ev('BANKNIFTY', 'W', 219), 'BOS: close above swing high')])
    struct_chart('BANKNIFTY', 'D', 866, 926, 'Change of character (CHoCH): first close below the last HL', 'chart_choch.png',
                 marks=[('choch', find_ev('BANKNIFTY', 'D', 911), 'CHoCH: last HL broken')])
    e = find_ev('BANKNIFTY', 'W', 103)
    struct_chart('BANKNIFTY', 'W', 63, e['opp'] + 12, 'Failed break: close below the low, then back inside', 'chart_false_break.png',
                 marks=[('fail', e, 'Close below swing low'), ('tag', e['back'], load('BANKNIFTY', 'W').close.values[e['back']], 'Back inside: trap', 'up', GOLD)])
    # trend change sequence
    piv, ev = ev_of('NIFTY', 'D'); e = find_ev('NIFTY', 'D', 909); a = 864
    hh = e['ref']; lh = None
    P = [p for p in piv if a <= p['i'] < 930]
    hs = [p for p in P if p['t'] == 'H']
    top = max(hs, key=lambda p: p['p']); lh = next((p for p in hs if p['i'] > top['i'] and p['p'] < top['p']), None)
    ll = next(p for p in P if p['t'] == 'L' and p['i'] > e['i'])
    marks = [('tag', top['i'], top['p'], '1. Last higher high', 'up', UP), ('tag', lh['i'], lh['p'], '2. Fails: lower high', 'up', DN),
             ('choch', e, '3. HL broken (CHoCH)'), ('tag', ll['i'], ll['p'], '4. Lower low: downtrend', 'down', DN)]
    struct_chart('NIFTY', 'D', a, 930, 'Trend change step by step', 'chart_trend_change.png', marks=marks)
    mtf_chart()


def mtf_chart():
    W = load('NIFTY', 'W'); D = load('NIFTY', 'D')
    w = W.loc['2022-12-01':'2024-01-20']; d = D.loc['2023-09-11':'2023-11-10']
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · Weekly vs Daily · Same market, two structures', color=TXT, fontsize=12, fontweight='bold', x=0.01, ha='left', y=0.975)
    for k, (dd, tf, ttl) in enumerate([(w, 'W', 'Weekly: primary uptrend (HH-HL)'), (d, 'D', 'Daily: the pullback is a small downtrend')]):
        ax = fig.add_axes([0.06 + k * 0.49, 0.1, 0.42, 0.78]); ax.set_facecolor(BG)
        candles(ax, dd, 0, w=0.62); style(ax); ax.yaxis.tick_left(); ax.tick_params(labelsize=8.5)
        ax.set_title(ttl, color=UP if k == 0 else DN, fontsize=12, fontweight='bold', loc='left')
        lo, hi = dd.low.min(), dd.high.max(); r = hi - lo; ax.set_ylim(lo - 0.12 * r, hi + 0.15 * r); ax.set_xlim(-1, len(dd))
        ticks = list(range(0, len(dd), max(1, len(dd) // 4))); ax.set_xticks(ticks); ax.set_xticklabels([dd.index[i].strftime('%b %y' if k == 0 else '%d %b') for i in ticks])
        piv = label_struct(zigzag(dd, 2.5 if k == 0 else 1.6))
        ax.plot([p['i'] for p in piv], [p['p'] for p in piv], color=WHITE, lw=1, alpha=0.55, zorder=5)
        for p in piv: plab(ax, p['i'], p['p'], p['lab'], p['t'] == 'H', LABCOL[p['lab']], fs=10)
        if k == 0:
            i0 = w.index.get_indexer([pd.Timestamp('2023-09-15')], method='nearest')[0]; i1 = w.index.get_indexer([pd.Timestamp('2023-11-03')], method='nearest')[0]
            ax.add_patch(Rectangle((i0 - 0.5, w.low.iloc[i0:i1 + 1].min() - 0.02 * r), i1 - i0 + 1, w.high.iloc[i0:i1 + 1].max() - w.low.iloc[i0:i1 + 1].min() + 0.04 * r,
                                   fill=False, ec=GOLD, lw=2, zorder=7))
            txt(ax, i1 + 1, w.low.iloc[i0:i1 + 1].min() - 0.09 * r, 'Zoomed on right →', GOLD, 11, ha='center')
    save_to(fig, OUTD + 'chart_mtf.png')


# ---------------------------------------------------------------- gallery
LBL = {'Uptrend': ('तेजीचा ट्रेंड (Uptrend)', 'held'), 'Downtrend': ('मंदीचा ट्रेंड (Downtrend)', 'held'), 'Range': ('रेंज (Range)', 'held'),
       'BOS': ('BOS: ट्रेंड पुढे', 'held'), 'CHoCH': ('CHoCH: बदलाची खूण', 'held'), 'Failed break': ('फसवा ब्रेक (Failed)', 'failed')}


def gallery():
    M = []
    def add(label, sym, tf, file, date, cap):
        b, oc = LBL[label]; M.append(dict(file=file, label=label, tf=TFN[tf], sym=sym, date=date, outcome=oc, badge_mr=b, caption_mr=cap))
    # trend runs
    for sym, tf, i0, side in [('BANKNIFTY', 'W', 389, 'up'), ('NIFTY', 'D', 1009, 'up'), ('BANKNIFTY', '15M', 1450, 'up'),
                              ('NIFTY', 'D', 1962, 'dn'), ('BANKNIFTY', 'W', 9, 'dn'), ('NIFTY', '1H', 380, 'dn')]:
        piv, ev = ev_of(sym, tf); df = load(sym, tf)
        r = next(rr for s_, rr in trend_runs(piv, 3) if rr[0]['i'] == i0)
        a = max(0, r[0]['i'] - 8); b = min(len(df), r[-1]['i'] + 8)
        nH = sum(1 for p in r if p['lab'] == ('HH' if side == 'up' else 'LL'))
        lab = 'Uptrend' if side == 'up' else 'Downtrend'
        f = f"{lab}_{sym}_{tf}_{df.index[r[0]['i']]:%Y%m%d}.png"
        mv = r[-1]['p'] - r[0]['p']
        struct_chart(sym, tf, a, b, ('Uptrend: HH-HL sequence' if side == 'up' else 'Downtrend: LH-LL sequence'), 'gallery/' + f)
        if side == 'up': cap = f"{sym} · {TFN[tf]} · सलग {nH} उच्च शिखरे (HH) आणि उच्च तळ (HL); पहिल्या ते शेवटच्या स्विंगपर्यंत {abs(mv):,.0f} पॉइंट्स"
        else: cap = f"{sym} · {TFN[tf]} · सलग {nH} नीच तळ (LL) आणि नीच शिखरे (LH); पहिल्या ते शेवटच्या स्विंगपर्यंत {abs(mv):,.0f} पॉइंट्स"
        add(lab, sym, tf, f, T(sym, tf, r[0]['i']), cap)
    # ranges
    for sym, tf, s0 in [('BANKNIFTY', 'D', 2001), ('NIFTY', '15M', 754), ('BANKNIFTY', 'W', 228)]:
        piv, ev = ev_of(sym, tf); df = load(sym, tf)
        r = next(rr for rr in ranges(df, piv, 0.3, 6) if rr['s'] == s0)
        f = f"Range_{sym}_{tf}_{df.index[s0]:%Y%m%d}.png"
        struct_chart(sym, tf, max(0, s0 - 12), min(len(df), r['e'] + 12), 'Range: price swings between two edges', 'gallery/' + f, marks=[('range', r)])
        after = df.close.values[min(len(df) - 1, r['e'] + 10)]
        dirn = 'वर' if after > r['top'] else ('खाली' if after < r['bot'] else 'आतच')
        cap = f"{sym} · {TFN[tf]} · वरची कड {r['top']:,.0f}, खालची कड {r['bot']:,.0f} (रुंदी {r['top']-r['bot']:,.0f}); शिखरे-तळ मिश्र, दिशा नाही; नंतर भाव रेंजच्या {dirn}"
        add('Range', sym, tf, f, T(sym, tf, s0), cap)
    # BOS / CHoCH / failed
    for label, sym, tf, i, kind in [('BOS', 'NIFTY', 'W', 333, 'bos'), ('BOS', 'BANKNIFTY', 'D', 252, 'bos'), ('BOS', 'NIFTY', '15M', 375, 'bos'),
                                    ('CHoCH', 'NIFTY', 'D', 1861, 'choch'), ('CHoCH', 'BANKNIFTY', 'W', 269, 'choch'), ('CHoCH', 'NIFTY', '15M', 980, 'choch'),
                                    ('CHoCH', 'BANKNIFTY', '1H', 49, 'choch'),
                                    ('Failed break', 'BANKNIFTY', '15M', 1346, 'fail'), ('Failed break', 'NIFTY', '15M', 1572, 'fail'),
                                    ('Failed break', 'NIFTY', 'W', 459, 'fail'), ('Failed break', 'NIFTY', 'D', 2854, 'fail')]:
        e = find_ev(sym, tf, i); df = load(sym, tf); up = e['kind'].endswith('_up')
        f = f"{label.replace(' ', '_')}_{sym}_{tf}_{df.index[i]:%Y%m%d}.png"
        a = max(0, i - 45)
        if kind == 'fail':
            b = min(len(df), e['opp'] + 8)
            ttl = 'Failed break: close beyond the swing, then back inside'
            marks = [('fail', e, 'Close ' + ('above swing high' if up else 'below swing low')),
                     ('tag', e['opp'], df.close.values[e['opp']], 'Other side broken', 'down' if up else 'up', DN if up else UP)]
        else:
            b = min(len(df), i + 15)
            ttl = ('BOS: trend continues' if kind == 'bos' else 'CHoCH: first break against the trend')
            marks = [(kind, e, (('BOS up' if up else 'BOS down') if kind == 'bos' else ('CHoCH up' if up else 'CHoCH down')))]
        struct_chart(sym, tf, a, b, ttl, 'gallery/' + f, marks=marks)
        lv = e['lvl']['p']; c = df.close.values[i]; a_ = atr(df)[i]
        seg = df.iloc[i + 1:i + 16]
        mv = (seg.high.max() - c) if up else (c - seg.low.min())
        if kind == 'bos':
            cap = f"{sym} · {TFN[tf]} · {'शेवटच्या शिखराच्या' if up else 'शेवटच्या तळाच्या'} ({lv:,.0f}) पलीकडे क्लोज: ट्रेंड पुढे चालू; पुढील 15 कँडल्समध्ये {mv:,.0f} पॉइंट्स"
        elif kind == 'choch':
            cap = f"{sym} · {TFN[tf]} · {'शेवटचे LH' if up else 'शेवटचा HL'} ({lv:,.0f}) {'वर' if up else 'खाली'} मोडले: स्वभाव बदलला; पुढील 15 कँडल्समध्ये {mv:,.0f} पॉइंट्स"
        else:
            cap = f"{sym} · {TFN[tf]} · {lv:,.0f} {'वर' if up else 'खाली'} क्लोज झाला, पण {e['back']-i} कँडलमध्ये परत आत; नंतर उलट बाजूचा स्विंग ({e['ref']['p']:,.0f}) मोडला"
        add(label, sym, tf, f, T(sym, tf, i), cap)
    json.dump(M, open(G + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
    print(len(M), 'gallery')


if __name__ == '__main__':
    import sys
    w = sys.argv[1:] or ['sch', 'main', 'gal']
    if 'sch' in w: sch_waves(); sch_cycle(); sch_wyckoff(); sch_reach()
    if 'main' in w: main_charts()
    if 'gal' in w: gallery()
