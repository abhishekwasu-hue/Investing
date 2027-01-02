"""Chapter 11 concept charts: schematics + real NIFTY / BANKNIFTY examples (swings found by scan_swings.py / searches noted below)."""
from fibchart import *
import json

OUT = HERE


def sch_ax(title):
    fig, ax = figax(title); ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
    return fig, ax


def ratios():
    F = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Where the ratios come from: the Fibonacci sequence', color=TXT, fontsize=12, x=0.01, ha='left', fontweight='bold')
    ax = fig.add_axes([0.03, 0.62, 0.94, 0.26]); ax.set_facecolor(BG); ax.axis('off'); ax.set_xlim(0, 13); ax.set_ylim(0, 1)
    for i, f in enumerate(F):
        ax.add_patch(Rectangle((i + 0.08, 0.25), 0.84, 0.55, color='#1B2A44', ec=GRID))
        ax.text(i + 0.5, 0.52, str(f), color=GOLD if f in (21, 34, 55) else TXT, fontsize=14, fontweight='bold', ha='center', va='center')
        if i >= 2: ax.text(i + 0.5, 0.08, f'{F[i-2]}+{F[i-1]}', color=SLATE, fontsize=8, ha='center')
    ax.text(0, 0.95, 'Each number = sum of the two before it', color=TXT, fontsize=10.5, va='top')
    a2 = fig.add_axes([0.06, 0.1, 0.42, 0.42]); a2.set_facecolor(BG); style(a2); a2.yaxis.tick_left()
    n = np.arange(2, 13)
    a2.plot(n, [F[i] / F[i - 1] for i in n], 'o-', color=GOLD, ms=4, label='next / this  → 1.618')
    a2.plot(n, [F[i - 1] / F[i] for i in n], 'o-', color=UP, ms=4, label='this / next  → 0.618')
    a2.plot(n, [F[i - 2] / F[i] for i in n], 'o-', color='#5BC0EB', ms=4, label='2 back / this  → 0.382')
    for y in (1.618, 0.618, 0.382): a2.axhline(y, color=GRID, lw=1, ls='--')
    a2.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=8.5, loc='center right'); a2.set_xlabel('position in the sequence', color=TXT, fontsize=9)
    a2.set_title('Ratios settle quickly', color=TXT, fontsize=10.5, loc='left')
    a3 = fig.add_axes([0.53, 0.08, 0.44, 0.46]); a3.set_facecolor(BG); a3.axis('off'); a3.set_xlim(0, 10); a3.set_ylim(0, 10)
    rows = [('0.618', '34 / 55', 'golden ratio (inverse)'), ('0.382', '21 / 55 = 0.618 x 0.618', 'retracement'), ('0.500', 'not Fibonacci', 'half-way, widely watched'),
            ('0.786', 'square root of 0.618', 'deep retracement'), ('1.272', 'square root of 1.618', 'extension'), ('1.618', '55 / 34', 'golden ratio'),
            ('2.618', '1.618 x 1.618', 'extension')]
    a3.text(0, 9.6, 'Ratio', color=SLATE, fontsize=9.5, fontweight='bold'); a3.text(2.0, 9.6, 'How it is made', color=SLATE, fontsize=9.5, fontweight='bold'); a3.text(6.6, 9.6, 'Used for', color=SLATE, fontsize=9.5, fontweight='bold')
    for k, (r, h, u) in enumerate(rows):
        y = 8.4 - k * 1.2
        a3.text(0, y, r, color=GOLD, fontsize=12, fontweight='bold', va='center'); a3.text(2.0, y, h, color=TXT, fontsize=10, va='center'); a3.text(6.6, y, u, color=TXT, fontsize=10, va='center')
    save(fig, OUT + 'chart_ratios.png')


def golden():
    fig, ax = sch_ax('Golden section: one line, split so that whole : big part = big part : small part')
    ax.set_xlim(0, 100); ax.set_ylim(0, 60)
    x0, x1 = 8, 92; xg = x0 + 0.618 * (x1 - x0)
    ax.plot([x0, x1], [44, 44], color=TXT, lw=3)
    ax.plot([x0, xg], [40, 40], color=GOLD, lw=6); ax.plot([xg, x1], [40, 40], color='#5BC0EB', lw=6)
    for x in (x0, xg, x1): ax.plot([x, x], [37, 47], color=TXT, lw=1.2)
    ax.text((x0 + x1) / 2, 50, 'whole = 1.000', color=TXT, fontsize=12, ha='center', fontweight='bold')
    ax.text((x0 + xg) / 2, 34, 'big part = 0.618', color=GOLD, fontsize=12, ha='center', fontweight='bold')
    ax.text((xg + x1) / 2, 34, 'small = 0.382', color='#5BC0EB', fontsize=12, ha='center', fontweight='bold')
    ax.text(50, 25, '1 / 0.618 = 1.618        0.618 / 0.382 = 1.618        0.618 + 0.382 = 1', color=TXT, fontsize=12, ha='center')
    ax.text(50, 15, 'On a chart: a pullback low (or a wave end) often splits a whole move near 0.382 / 0.618 or half-half.', color=SLATE, fontsize=10.5, ha='center')
    ax.text(50, 8, 'If the first part is known, the whole is estimated: whole = first part / 0.618  (or / 0.382, or x 2 for half-half).', color=SLATE, fontsize=10.5, ha='center')
    save(fig, OUT + 'chart_golden.png')


def retr_schematic():
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Retracement levels measured on the last completed swing (A to B)', color=TXT, fontsize=12, x=0.01, ha='left', fontweight='bold')
    for k, up in enumerate((True, False)):
        ax = fig.add_axes([0.01 + k * 0.5, 0.04, 0.48, 0.86]); ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
        a, b = (10, 90) if up else (90, 10)
        xs = [2, 14, 18, 24, 30, 36, 42, 48]; ys = [a, a + (b - a) * 0.35, a + (b - a) * 0.28, a + (b - a) * 0.7, a + (b - a) * 0.62, b, b - (b - a) * 0.6, b + (b - a) * 0.03]
        for r in (0, 0.382, 0.5, 0.618, 0.786, 1):
            y = b - (b - a) * r; c = LCOL.get(r, TXT)
            ax.plot([2, 62], [y, y], color=c, lw=1.2 if r not in (0, 1) else 0.8, ls='-' if r not in (0, 1) else ':')
            ax.text(63, y, f'{r*100:.1f}%', color=c, fontsize=10, va='center', fontweight='bold')
        ax.plot(xs, ys, color=UP if up else DN, lw=2.2)
        ax.text(2, a - (4 if up else -4), 'A (swing start)', color=BLUE, fontsize=10, fontweight='bold', va='center')
        ax.text(36, b + (4 if up else -4), 'B (swing end)', color=BLUE, fontsize=10, fontweight='bold', ha='center', va='center')
        ax.add_patch(Rectangle((40, b - (b - a) * 0.618), 6, (b - a) * 0.236 if up else (b - a) * 0.236, color=GOLD, alpha=0.18))
        ax.text(43, b - (b - a) * 0.5 + (2 if up else -2), 'zone', color=GOLD, fontsize=9, ha='center', fontweight='bold')
        ax.text(31, 101 if up else -2, 'Uptrend: levels below B are support' if up else 'Downtrend: levels above B are resistance', color=TXT, fontsize=10.5, ha='center', fontweight='bold')
        ax.set_xlim(0, 72); ax.set_ylim(-6, 106)
    save(fig, OUT + 'chart_retr_schematic.png')


def ext_schematic():
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Two ways to set targets beyond B', color=TXT, fontsize=12, x=0.01, ha='left', fontweight='bold')
    for k in range(2):
        ax = fig.add_axes([0.01 + k * 0.5, 0.04, 0.48, 0.86]); ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
        a, b, c = 10, 50, 28
        ax.plot([4, 20, 30], [a, b, c], color=UP, lw=2.2); ax.plot([30, 52], [c, 95], color=UP, lw=2.2, ls='--')
        ax.text(4, a - 4, 'A', color=BLUE, fontsize=11, fontweight='bold'); ax.text(20, b + 3, 'B', color=BLUE, fontsize=11, fontweight='bold', ha='center'); ax.text(30, c - 5, 'C', color=GOLD, fontsize=11, fontweight='bold', ha='center')
        if k == 0:
            ax.set_title('1  Extension of A-B (measured from A)', color=GOLD, fontsize=11, loc='left')
            for r in (1.0, 1.272, 1.618):
                y = a + r * (b - a); col = LCOL.get(r, TXT)
                ax.plot([18, 62], [y, y], color=col, lw=1.2, ls='--' if r > 1 else ':'); ax.text(63, y, f'{r*100:.1f}%', color=col, fontsize=10, va='center', fontweight='bold')
            ax.annotate('', (12, b), (12, a), arrowprops=dict(arrowstyle='<->', color=SLATE)); ax.text(11, 30, 'A-B = 1.0', color=SLATE, fontsize=9, ha='right', rotation=90, va='center')
            ax.text(36, 3, 'level = A + ratio x (B - A)', color=TXT, fontsize=10.5, ha='center')
        else:
            ax.set_title('2  Projection of A-B from C (the next leg)', color=GOLD, fontsize=11, loc='left')
            for r in (0.618, 1.0, 1.618):
                y = c + r * (b - a); col = {0.618: '#5BC0EB', 1.0: TXT, 1.618: GOLD}[r]
                ax.plot([28, 62], [y, y], color=col, lw=1.2, ls='--'); ax.text(63, y, f'C + {r:g} x AB', color=col, fontsize=10, va='center', fontweight='bold')
            ax.annotate('', (12, b), (12, a), arrowprops=dict(arrowstyle='<->', color=SLATE)); ax.annotate('', (34, c + (b - a)), (34, c), arrowprops=dict(arrowstyle='<->', color=SLATE))
            ax.text(36, 3, 'level = C + ratio x (B - A)', color=TXT, fontsize=10.5, ha='center')
        ax.set_xlim(0, 80); ax.set_ylim(-2, 106)
    save(fig, OUT + 'chart_ext_schematic.png')


def cluster_schematic():
    fig, ax = sch_ax('Schematic · A price cluster: levels from different swings land in the same small zone')
    p0, a, b = 10, 46, 90
    ax.plot([4, 22, 34, 50, 62], [p0, 52, a, b, 63], color=UP, lw=2.2)
    for r in (0.382, 0.5, 0.618):
        y = b - (b - p0) * r; ax.plot([20, 86], [y, y], color='#8FB0FF', lw=1.1); ax.text(19, y, f'big swing {r*100:.1f}%', color='#8FB0FF', fontsize=9.5, va='center', ha='right')
    for r in (0.5, 0.618, 0.786):
        y = b - (b - a) * r; ax.plot([36, 86], [y, y], color=GOLD, lw=1.1, ls='--'); ax.text(87, y, f'small swing {r*100:.1f}%', color=GOLD, fontsize=9.5, va='center')
    yz1, yz2 = b - (b - a) * 0.618, b - (b - p0) * 0.382
    ax.add_patch(Rectangle((40, min(yz1, yz2) - 1.5), 46, abs(yz1 - yz2) + 3, color=GOLD, alpha=0.22))
    ax.annotate('cluster zone: two independent reasons', (70, min(yz1, yz2)), (72, 22), color=GOLD, fontsize=10.5, fontweight='bold', ha='center', arrowprops=dict(arrowstyle='->', color=GOLD))
    ax.text(6, p0 - 5, 'big swing start', color='#8FB0FF', fontsize=10, fontweight='bold'); ax.text(34, a - 5, 'small swing start', color=GOLD, fontsize=10, fontweight='bold', ha='center')
    ax.text(50, b + 4, 'B (common end)', color=BLUE, fontsize=10, fontweight='bold', ha='center')
    ax.set_xlim(0, 104); ax.set_ylim(0, 100)
    save(fig, OUT + 'chart_cluster_schematic.png')


def depth_stats():
    from scan_swings import SETS, scan
    dep = []
    for s in SETS:
        d = load_csv(s[2]); z = zigzag(d, 3.0); r = scan(*s, k=3.0)
        for j, x in enumerate(r):
            if j < 2: continue
            prevB = z[j - 1][1]
            if (x['up'] and x['b'] > prevB) or ((not x['up']) and x['b'] < prevB): dep.append(x['depth'])
    dep = np.array(dep); inside = dep[dep < 1]
    near = np.mean([any(abs(v - l) <= 0.03 for l in RET) for v in inside])
    rng = np.random.default_rng(0); sims = []
    while len(sims) < 2000:
        L = np.sort(rng.uniform(0.3, 0.95, 4))
        if np.min(np.diff(L)) < 0.06: continue
        sims.append(np.mean([any(abs(v - l) <= 0.03 for l in L) for v in inside]))
    fig, ax = figax(f'NIFTY + BANKNIFTY (W, D, 1H, 15M, 5M) · Where did {len(dep)} real pullbacks end?')
    bins = np.arange(0, 1.55, 0.05)
    ax.hist(np.clip(dep, 0, 1.5), bins=bins, color='#3D7BFD', alpha=0.85, ec=BG)
    for r in RET + [1.0]:
        ax.axvline(r, color=LCOL[r] if r != 1.0 else DN, lw=1.6, ls='--'); ax.text(r, ax.get_ylim()[1] * 0.97, f'{r*100:.1f}%' if r < 1 else '100% = swing broken', color=LCOL[r] if r != 1.0 else DN, fontsize=9.5, fontweight='bold', ha='center', va='top', bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec='none'))
    style(ax); ax.yaxis.tick_left(); ax.set_xlim(0, 1.52)
    ax.set_xticks(np.arange(0, 1.6, 0.1)); ax.set_xticklabels([f'{v*100:.0f}%' for v in np.arange(0, 1.6, 0.1)])
    ax.set_xlabel('pullback depth as % of the swing (last bar = 150% or more)', color=TXT, fontsize=9.5); ax.set_ylabel('number of pullbacks', color=TXT, fontsize=9.5)
    sh = np.histogram(dep, [0, 0.382, 0.786, 1.0, 99])[0] / len(dep) * 100
    txt = (f'shallower than 38.2%: {sh[0]:.0f}%\n38.2% to 78.6%: {sh[1]:.0f}%\n78.6% to 100%: {sh[2]:.0f}%\nbeyond 100% (swing broken): {sh[3]:.0f}%\n\n'
           f'Ended within 3% (of the swing) of a Fib level: {near*100:.0f}%\nSame test with random levels: {np.mean(sims)*100:.0f}% on average')
    ax.text(0.985, 0.62, txt, transform=ax.transAxes, color=TXT, fontsize=10, ha='right', va='top', bbox=dict(boxstyle='round,pad=0.5', fc='#16243A', ec=GOLD))
    fig.subplots_adjust(left=0.07, right=0.98, top=0.93, bottom=0.1)
    save(fig, OUT + 'chart_depth_stats.png')
    print('depth stats', len(dep), sh.round(1), round(near, 3), round(float(np.mean(sims)), 3))
    return dict(n=len(dep), bins=sh.round(1).tolist(), near=round(near * 100), rand=round(float(np.mean(sims)) * 100))


def retr_real():
    sw = find('BANKNIFTY', 'D', '2018-12-11')
    d = data('BANKNIFTY', 'D'); ic = sw['ic']
    # first close above the previous bar high after C = commitment candle
    k = next(m for m in range(ic, ic + 10) if d.close.iloc[m] > d.high.iloc[m - 1] and d.close.iloc[m] > d.open.iloc[m])

    def extra(fig, ax, x, s0, pl):
        ax.add_patch(matplotlib.patches.Ellipse((k - s0, d.close.iloc[k]), 2.0, (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.035, fill=False, ec=UP, lw=1.6, zorder=8))
        pl.tag('Commitment candle', (k - s0, d.high.iloc[k]), prefer='up', color=UP, fs=9)
    fibchart(OUT + 'chart_retr_real.png', sw, 'BANKNIFTY · Daily · Pullback to the 61.8% zone, then a commitment candle (2019)', ext=False, extra=extra,
             end_pos=ic + 22)
    print('retr real', sw['depth'], d.index[k].date())


def wick_close():
    d = data('NIFTY', 'D'); sw = find('NIFTY', 'D', '2020-05-18'); ia, ib = sw['ia'], sw['ib']
    aw, bw = sw['a'], sw['b']; ac, bc = d.close.iloc[ia - 2:ia + 3].min(), d.close.iloc[ib - 2:ib + 3].max()
    s0, s1 = ia - 6, sw['ic'] + 10; x = d.iloc[s0:s1]
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170, sharey=True); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · Daily · Same swing, two anchors: wick-to-wick vs close-to-close (2020)', color=TXT, fontsize=12, x=0.01, ha='left', fontweight='bold')
    for ax, (a, b, t) in zip(axs, [(aw, bw, 'Wick to wick (high / low)'), (ac, bc, 'Close to close')]):
        ax.set_facecolor(BG); candles(ax, x, 0, w=0.6); style(ax)
        ax.set_title(t, color=GOLD, fontsize=11, loc='left')
        for r in (0, 0.382, 0.5, 0.618, 0.786, 1):
            y = b - (b - a) * r; c = LCOL.get(r, TXT)
            ax.plot([ia - s0 - 0.5, len(x) + 4], [y, y], color=c, lw=1.0 if r not in (0, 1) else 0.8, ls='-' if r not in (0, 1) else ':')
            ax.text(len(x) + 4.3, y, f'{r*100:.1f}%  {y:,.0f}', color=c, fontsize=8.5, va='center', fontweight='bold')
        ax.set_xlim(-1, len(x) + 13); xticks(ax, x, '%d %b', 4)
    axs[0].yaxis.tick_left()
    l1, l2 = bw - (bw - aw) * 0.618, bc - (bc - ac) * 0.618
    fig.text(0.5, 0.02, f'61.8% level: {l1:,.0f} (wicks) vs {l2:,.0f} (closes) = {abs(l1-l2):,.0f} points apart. Pick one method and use it every time.',
             color=TXT, fontsize=10, ha='center')
    fig.subplots_adjust(left=0.05, right=0.99, top=0.88, bottom=0.1, wspace=0.05)
    save(fig, OUT + 'chart_wick_close.png'); print('wick/close', round(l1), round(l2))


def wrong_swing():
    d = data('NIFTY', 'D'); sw = find('NIFTY', 'D', '2020-05-18')
    ia, ib, ic = sw['ia'], sw['ib'], sw['ic']; a, b = sw['a'], sw['b']
    # wrong anchor: a minor low inside the swing (lowest low between ia+3 and ib-3 that is a 3-bar pivot)
    seg = d.iloc[ia + 4:ib - 2]; jm = ia + 4 + int(np.argmin(seg.low.values)); am = float(d.low.iloc[jm])
    s0, s1 = ia - 8, ic + 14; x = d.iloc[s0:s1]
    fig, ax = figax('NIFTY · Daily · Anchor on the whole swing, not on a piece of it (2020)')
    candles(ax, x, 0, w=0.6); style(ax)
    items = []
    for (A, col, tag, x0) in [(a, GOLD, 'right swing', ia), (am, DN, 'wrong anchor', jm)]:
        for r in (0.382, 0.5, 0.618):
            y = b - (b - A) * r
            ax.plot([x0 - s0, len(x) - 0.5], [y, y], color=col, lw=1.1, ls='-' if col == GOLD else '--')
            items.append((y, f'{tag} {r*100:.1f}%  {y:,.0f}', col))
    ax.plot([ia - s0, ib - s0], [a, b], color=GOLD, lw=1.2, alpha=0.7); ax.plot([jm - s0, ib - s0], [am, b], color=DN, lw=1.2, alpha=0.7, ls='--')
    ax.set_xlim(-1, len(x) + 16); ax.set_ylim(x.low.min() - 300, x.high.max() + 250)
    pl = Placer(fig, ax, x, 0)
    margin_labels(ax, len(x) - 0.5, len(x) + 0.4, items, fs=8.5, gapf=0.055, pl=pl)
    pl.tag('A: start of the whole swing', (ia - s0, a), prefer='down', color=GOLD)
    pl.tag('minor low inside the swing', (jm - s0, am), prefer='down', color=DN)
    pl.tag(f'C: pullback ended at {sw["depth"]*100:.0f}% of the whole swing', (ic - s0, sw['c']), prefer='down', color=GOLD)
    xticks(ax, x, '%d %b', 6)
    fig.subplots_adjust(left=0.02, right=0.9, top=0.94, bottom=0.06)
    save(fig, OUT + 'chart_wrong_swing.png')


def ext_real():
    sw = find('NIFTY', 'W', '2016-03-04'); d = data('NIFTY', 'W')
    t = sw['a'] + 2.618 * (sw['b'] - sw['a'])
    k = next(m for m in range(sw['ic'], len(d)) if d.high.iloc[m] >= t * 0.997)
    fibchart(OUT + 'chart_ext_real.png', sw, 'NIFTY · Weekly · Extensions of the 2016 swing as targets', ret=(0.0, 0.5, 0.618, 1.0), exts=(1.272, 1.618, 2.618),
             outcome_text=(k, f'Reached about 261.8% ({d.high.iloc[k]:,.0f})', 'H'), end_pos=k + 6)
    print('ext real hit', d.index[k].date(), d.high.iloc[k], round(t))


def proj_real():
    d = data('BANKNIFTY', 'D'); A, B, C, D_ = '2016-09-07', '2016-10-13', '2016-10-25', '2016-11-09'
    pa, pb, pc, pd_ = [d.index.get_indexer([pd.Timestamp(t)])[0] for t in (A, B, C, D_)]
    a, b, c, dd = d.high.iloc[pa], d.low.iloc[pb], d.high.iloc[pc], d.low.iloc[pd_]
    s0 = pa - 8; x = d.iloc[s0:pd_ + 12]
    fig, ax = figax('BANKNIFTY · Daily · Projection: second leg equal to the first (C - D = A - B), 2016')
    candles(ax, x, 0, w=0.6); style(ax)
    for r, col in ((0.618, '#5BC0EB'), (1.0, GOLD), (1.618, '#FF9F43')):
        y = c - r * (a - b); ax.plot([pc - s0, len(x) + 2], [y, y], color=col, lw=1.2, ls='--')
        ax.text(len(x) + 2.3, y, f'C - {r:g} x AB  {y:,.0f}', color=col, fontsize=8.5, va='center', fontweight='bold')
    ax.plot([pa - s0, pb - s0, pc - s0, pd_ - s0], [a, b, c, dd], color=BLUE, lw=1.3, alpha=0.8)
    ax.set_xlim(-1, len(x) + 13); ax.set_ylim(min(x.low.min(), c - 1.618 * (a - b)) - 200, x.high.max() + 300)
    pl = Placer(fig, ax, x, 0)
    for (p, y, t_, pr) in [(pa, a, f'A {a:,.0f}', 'up'), (pb, b, f'B {b:,.0f}', 'down'), (pc, c, f'C {c:,.0f}', 'up'), (pd_, dd, f'D {dd:,.0f}: leg 2 = {(c-dd)/(a-b)*100:.0f}% of leg 1', 'down')]:
        pl.tag(t_, (p - s0, y), prefer=pr, color=BLUE if t_[0] != 'D' else GOLD)
    xticks(ax, x, '%d %b %y', 6)
    fig.subplots_adjust(left=0.02, right=0.9, top=0.94, bottom=0.06)
    save(fig, OUT + 'chart_proj_real.png'); print('proj', a, b, c, dd, (c - dd) / (a - b))


def cluster_real():
    # Audit #14: the big swing must end at its true extreme. From the 9,952 low the highest high before the pullback
    # is 15 May 2018 (10,929), so the big swing is 9,952 -> 10,929; the small swing is 10,418 -> 10,893 (13 Jun).
    d = data('NIFTY', 'D'); T = ['2018-03-23', '2018-05-15', '2018-05-23', '2018-06-13', '2018-06-28']
    p0i, bbi, ai, bi, ci = [d.index.get_indexer([pd.Timestamp(t)])[0] for t in T]
    p0, bb, a, b, c = d.low.iloc[p0i], d.high.iloc[bbi], d.low.iloc[ai], d.high.iloc[bi], d.low.iloc[ci]
    assert d.high.iloc[p0i:ai + 1].max() == bb and d.low.iloc[p0i:ci + 1].min() == p0
    assert d.high.iloc[ai:ci + 1].max() == b and d.low.iloc[ai:bi + 1].min() == a and d.low.iloc[bi:ci + 1].min() == c
    s0 = p0i - 6; x = d.iloc[s0:ci + 30]
    fig, ax = figax('NIFTY · Daily · Price cluster: two swings point to the same zone (2018)')
    candles(ax, x, 0, w=0.6); style(ax)
    items = []
    for r in (0.382, 0.5, 0.618):
        y = bb - (bb - p0) * r; ax.plot([p0i - s0, len(x) - 0.5], [y, y], color='#8FB0FF', lw=1.1); items.append((y, f'big swing {r*100:.1f}%  {y:,.0f}', '#8FB0FF'))
    for r in (0.618, 0.786):
        y = b - (b - a) * r; ax.plot([ai - s0, len(x) - 0.5], [y, y], color=GOLD, lw=1.1, ls='--'); items.append((y, f'small swing {r*100:.1f}%  {y:,.0f}', GOLD))
    z1, z2 = b - (b - a) * 0.786, bb - (bb - p0) * 0.382
    ax.add_patch(Rectangle((ai - s0, min(z1, z2) - 8), len(x) - (ai - s0), abs(z1 - z2) + 16, color=GOLD, alpha=0.2, zorder=1))
    ax.set_xlim(-1, len(x) + 24); ax.set_ylim(x.low.min() - 150, x.high.max() + 120)   # wider right margin: labels stay inside the axes (audit #29)
    pl = Placer(fig, ax, x, 0)
    margin_labels(ax, len(x) - 0.5, len(x) + 0.4, items, fs=8.5, gapf=0.06, pl=pl)
    pl.tag(f'big swing start {p0:,.0f}', (p0i - s0, p0), prefer='down', color='#8FB0FF'); pl.tag(f'big swing high {bb:,.0f}', (bbi - s0, bb), prefer='up', color='#8FB0FF')
    pl.tag(f'small swing start {a:,.0f}', (ai - s0, a), prefer='down', color=GOLD)
    pl.tag(f'small swing high {b:,.0f}', (bi - s0, b), prefer='up', color=GOLD); pl.tag(f'C {c:,.0f}: held in the cluster', (ci - s0, c), prefer='down', color=GOLD)
    ax.add_patch(matplotlib.patches.Ellipse((ci - s0, c), 2, 40, fill=False, ec=GOLD, lw=1.6, zorder=8))
    xticks(ax, x, '%d %b %y', 6)
    fig.subplots_adjust(left=0.02, right=0.93, top=0.94, bottom=0.06)
    save(fig, OUT + 'chart_cluster_real.png'); print('cluster', round(z1), round(z2), c, 'big', bb, [round(bb - (bb - p0) * r) for r in (0.382, 0.5, 0.618)], 'after', x.high.max())


def fib_sr():
    d = data('BANKNIFTY', 'D'); T = ['2023-05-30', '2023-06-20', '2023-07-04', '2023-07-14']
    pi, ai, bi, ci = [d.index.get_indexer([pd.Timestamp(t)])[0] for t in T]
    pr, a, b, c = d.high.iloc[pi], d.low.iloc[ai], d.high.iloc[bi], d.low.iloc[ci]
    s0 = pi - 12; x = d.iloc[s0:ci + 14]
    fig, ax = figax('BANKNIFTY · Daily · 50% retracement + old resistance = one support zone (2023)')
    candles(ax, x, 0, w=0.6); style(ax)
    ax.plot([pi - s0 - 2, len(x) - 0.5], [pr, pr], color=DN, lw=1.6)
    items = [(pr, f'old high (resistance) {pr:,.0f}', DN)]
    for r in (0.382, 0.5, 0.618):
        y = b - (b - a) * r; ax.plot([ai - s0, len(x) - 0.5], [y, y], color=LCOL[r], lw=1.0); items.append((y, f'{r*100:.1f}%  {y:,.0f}', LCOL[r]))
    ax.add_patch(Rectangle((bi - s0, min(pr, b - (b - a) * 0.5) - 40), len(x) - (bi - s0), abs(pr - (b - (b - a) * 0.5)) + 80, color=GOLD, alpha=0.18, zorder=1))
    ax.set_xlim(-1, len(x) + 14); ax.set_ylim(x.low.min() - 300, x.high.max() + 250)
    pl = Placer(fig, ax, x, 0)
    margin_labels(ax, len(x) - 0.5, len(x) + 0.4, items, fs=8.5, gapf=0.06, pl=pl)
    pl.tag('resistance', (pi - s0, pr), prefer='up', color=DN); pl.tag(f'A {a:,.0f}', (ai - s0, a), prefer='down', color=BLUE)
    pl.tag(f'B {b:,.0f}', (bi - s0, b), prefer='up', color=BLUE); pl.tag('C: old resistance now support', (ci - s0, c), prefer='down', color=GOLD)
    xticks(ax, x, '%d %b %y', 6)
    fig.subplots_adjust(left=0.02, right=0.93, top=0.94, bottom=0.06)
    save(fig, OUT + 'chart_fib_sr.png'); print('fib sr', pr, a, b, c, b - (b - a) * 0.5)


def invalid():
    sw = find('BANKNIFTY', 'D', '2024-09-09'); d = data('BANKNIFTY', 'D')
    a, b = sw['a'], sw['b']; stop = a - 0.02 * (b - a)
    ie = next(m for m in range(sw['ib'] + 1, len(d)) if d.low.iloc[m] < a)

    def extra(fig, ax, x, s0, pl):
        ax.plot([sw['ib'] - s0, len(x) - 0.5], [stop, stop], color=DN, lw=1.8)
        ax.text(sw['ib'] - s0 + 1, stop - (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.03, f'stop just beyond A: {stop:,.0f}', color=DN, fontsize=9, fontweight='bold', va='top')
    fibchart(OUT + 'chart_invalid.png', sw, 'BANKNIFTY · Daily · When the swing origin breaks, the Fib map is cancelled (2024)', ext=False, show_c=False, extra=extra,
             outcome_text=(ie, 'Beyond A: swing invalid, exit', 'L', DN), end_pos=ie + 8)
    print('invalid', sw['A'], sw['end'], round(stop))


def mtf():
    w = data('NIFTY', 'W'); d = data('NIFTY', 'D')
    ai = w['2023-03':'2023-04'].low.idxmin(); bi = w['2024-09':'2024-10'].high.idxmax()
    a, b = w.low.loc[ai], w.high.loc[bi]
    x = d['2024-12-20':'2025-06-30']
    fig, ax = figax('NIFTY · Daily chart with WEEKLY swing levels (weekly swing Mar 2023 - Sep 2024)')
    candles(ax, x, 0, w=0.6); style(ax)
    items = []
    for r in (0.382, 0.5, 0.618):
        y = b - (b - a) * r; ax.plot([0, len(x) - 0.5], [y, y], color=LCOL[r], lw=1.4); items.append((y, f'Weekly {r*100:.1f}%  {y:,.0f}', LCOL[r]))
    ax.add_patch(Rectangle((-0.5, b - (b - a) * 0.5), len(x), (b - a) * 0.118, color=GOLD, alpha=0.12, zorder=1))
    k = x.low.values.argmin()
    ax.set_xlim(-1, len(x) + 22); ax.set_ylim(min(x.low.min(), b - (b - a) * 0.618) - 250, x.high.max() + 200)
    pl = Placer(fig, ax, x, 0)
    margin_labels(ax, len(x) - 0.5, len(x) + 0.4, items, fs=8.5, gapf=0.06, pl=pl)
    pl.tag(f'Daily low {x.low.iloc[k]:,.0f}: inside the weekly 38.2-50% zone', (k, x.low.iloc[k]), prefer='down', color=GOLD)
    xticks(ax, x, '%d %b %y', 6)
    fig.subplots_adjust(left=0.02, right=0.92, top=0.94, bottom=0.06)
    save(fig, OUT + 'chart_mtf_fib.png'); print('mtf', a, b, x.low.iloc[k], x.index[k].date())


def trade():
    sw = find('BANKNIFTY', 'D', '2023-10-26'); d = data('BANKNIFTY', 'D')
    a, b, c, ic = sw['a'], sw['b'], sw['c'], sw['ic']
    k = next(m for m in range(ic, ic + 10) if d.close.iloc[m] > d.high.iloc[m - 1] and d.close.iloc[m] > d.open.iloc[m])
    entry = float(d.close.iloc[k]); stop = b - (b - a) * 0.786 - 0.02 * (b - a)
    t1, t2 = a + 1.272 * (b - a), a + 1.618 * (b - a)
    h1 = next((m for m in range(k + 1, len(d)) if d.high.iloc[m] >= t1), None); h2 = next((m for m in range(k + 1, len(d)) if d.high.iloc[m] >= t2), None)
    stopped = next((m for m in range(k + 1, len(d)) if d.low.iloc[m] <= stop), None)

    def extra(fig, ax, x, s0, pl):
        for y, t_, col in ((entry, f'Entry {entry:,.0f}', GOLD), (stop, f'Stop {stop:,.0f}', DN)):
            ax.plot([k - s0, len(x) - 0.5], [y, y], color=col, lw=1.6)
            ax.text(k - s0 + 0.5, y + (ax.get_ylim()[1] - ax.get_ylim()[0]) * (0.015 if col == GOLD else -0.015), t_, color=col, fontsize=9, fontweight='bold', va='bottom' if col == GOLD else 'top')
        ax.add_patch(matplotlib.patches.Ellipse((k - s0, d.close.iloc[k]), 1.8, (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.035, fill=False, ec=UP, lw=1.6, zorder=8))
    end = (h2 or h1 or k + 20) + 4
    fibchart(OUT + 'chart_trade_fib.png', sw, 'BANKNIFTY · Daily · Trade plan: 50% zone + commitment candle, stop beyond 78.6%, targets 127.2 / 161.8% (2023)',
             extra=extra, outcome_text=((h2 or h1), 'Target 161.8% reached' if h2 else 'Target 127.2% reached', 'H'), end_pos=end)
    print('trade', d.index[k].date(), round(entry), round(stop), round(t1), round(t2), d.index[h1].date() if h1 else None, d.index[h2].date() if h2 else None,
          'stopped before?', d.index[stopped].date() if stopped else None, 'risk', round(entry - stop), 'r1', round(t1 - entry), 'r2', round(t2 - entry))


if __name__ == '__main__':
    ratios(); golden(); retr_schematic(); ext_schematic(); cluster_schematic()
    st = depth_stats(); json.dump(st, open(OUT + 'depth_stats.json', 'w'))
    retr_real(); wick_close(); wrong_swing(); ext_real(); proj_real(); cluster_real(); fib_sr(); invalid(); mtf(); trade()
