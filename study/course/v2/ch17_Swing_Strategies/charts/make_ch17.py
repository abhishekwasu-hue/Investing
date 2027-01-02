"""Ch17 Swing / positional strategies - concept charts + gallery. python3 make_ch17.py [names]"""
import sys, os, collections; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from det17 import *
HERE = os.path.dirname(os.path.abspath(__file__)); GAL = os.path.join(HERE, 'gallery')
SYM = lambda n: n.split('_')[0]
TF = lambda n: 'Weekly' if n.endswith('_W') else 'Daily'
FMT = lambda n: '%b %y' if n.endswith('_W') else '%d %b %y'
def pick(lst, t): return [x for x in lst if str(x['t'].date()) == t][0]

def setup_fig(name, a, b, title, vol=False):
    D = load(name); a = max(0, a); b = min(len(D), b); d = D.iloc[a:b]
    if vol:
        fig, ax, (av,) = newfig(title, ['Volume (near-month futures)'], ratios=[3.4, 0.9])
        F = load('NIFTY_FUT_D').reindex(d.index)
        av.bar(range(len(d)), F.volume.values, color=[UP if c >= o else DN for o, c in zip(d.open, d.close)], width=0.7, alpha=0.8); av.set_yticks([]); xt(av, d, FMT(name))
    else:
        fig, ax, _ = newfig(title); xt(ax, d, FMT(name))
    candles(ax, d); return D, d, a, fig, ax

TGT = 'Target 2R' if 'ch17' in __file__ else 'Target 1.5R'
def trade_box(ax, i, j, entry, stop, tgt):
    j = max(j, i + 4)
    ax.add_patch(Rectangle((i, min(entry, stop)), j - i, abs(entry - stop), color=DN, alpha=0.15, zorder=1))
    ax.add_patch(Rectangle((i, min(entry, tgt)), j - i, abs(tgt - entry), color=UP, alpha=0.12, zorder=1))
    hline(ax, entry, i, j, GOLD, '-', 1.3); hline(ax, stop, i, j, DN, '--', 1.2); hline(ax, tgt, i, j, UP, '--', 1.2)
    x0, x1 = ax.get_xlim(); ax.set_xlim(x0, x1 + 0.2 * (x1 - x0)); ax._ext = x1
    y0, y1 = ax.get_ylim(); gap = 0.045 * (y1 - y0)
    labs = sorted([(entry, 'Entry', GOLD), (stop, 'SL', DN), (tgt, TGT, UP)], key=lambda t: t[0]); ys = []
    for y, _, _ in labs: ys.append(max(y, ys[-1] + gap) if ys else y)
    for (y, t, c), yl in zip(labs, ys):
        ax.text(x1 + 0.5, yl, f' {t} {y:,.0f}', color=c, fontsize=9.5, fontweight='bold', va='center', ha='left', clip_on=False,
                bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=c, lw=0.8), zorder=15)
    circle(ax, i, entry)

def fit(ax, d, ys, pad=0.08):
    lo = min(d.low.min(), *ys); hi = max(d.high.max(), *ys); r = hi - lo; ax.set_ylim(lo - pad * r, hi + pad * r)

def res_note(ax, res):
    txt = {'held': 'Result: +2R reached first', 'failed': 'Result: stop hit first', None: 'Result: neither within 80 bars'}[res]
    col = {'held': UP, 'failed': DN, None: GREY}[res]; note(ax, txt, x=0.012, y=0.035, color=col, ec=col)

# ------------------------------------------------------------------ setups
def p_sd(name, rec, out, title=None, pre=25, post=None):
    z = rec['z']; k = rec['k']; side = rec['side']; j = rec['j']
    a = z['li'] - pre; b = max(j, k) + 15
    D, d, a, fig, ax = setup_fig(name, a, b, title or f'{SYM(name)} · {TF(name)} · {"Demand" if side > 0 else "Supply"} zone ({z["form"]}): first return entry')
    fit(ax, d, [rec['stop'], rec['tgt']])
    zonebox(ax, z['li'] - a, k - a, z['prox'], z['dist'], z['side'], alpha=0.2)
    trade_box(ax, k - a, j - a, rec['entry'], rec['stop'], rec['tgt'])
    A = Auto(fig, ax, d)
    A.tag(f'{z["form"]} zone: base before a strong leg-out', (z['b0'] - a, z['prox']), prefer='down' if side > 0 else 'up', color=UP if side > 0 else DN)
    A.tag('First return to the proximal line', (k - a, rec['entry']), prefer='down' if side > 0 else 'up')
    res_note(ax, rec['res']); save(fig, out); return rec['res']

def p_spring(name, rec, out, title=None, vol=None):
    i, c, N = rec['i'], rec['c'], rec['N']; a = i - N - 15; b = max(rec['j'], c) + 15
    if vol is None: vol = name == 'NIFTY_D' and pd.Timestamp('2019-01-15') <= rec['t'] <= pd.Timestamp('2024-02-15')
    D, d, a, fig, ax = setup_fig(name, a, b, title or f'{SYM(name)} · {TF(name)} · Spring: false break below the range, close back inside', vol=vol)
    fit(ax, d, [rec['stop'], rec['tgt']]); y0, y1 = ax.get_ylim(); ax.set_ylim(y0 - 0.15 * (y1 - y0), y1)
    ax.add_patch(Rectangle((i - N - a, rec['lo']), N, rec['hi'] - rec['lo'], color=BLUE, alpha=0.09, zorder=0))
    hline(ax, rec['lo'], i - N - a, c - a + 3, BLUE, ':', 1.3); hline(ax, rec['hi'], i - N - a, c - a + 3, BLUE, ':', 1.3)
    trade_box(ax, c - a, rec['j'] - a, rec['entry'], rec['stop'], rec['tgt'])
    A = Auto(fig, ax, d)
    A.tag('Trading range (cause builds)', (i - N - a + N / 2, rec['hi']), prefer='up', color=BLUE)
    A.tag('Spring: low breaks the range', (i - a, d.low.iloc[i - a]), prefer='down', color=UP)
    res_note(ax, rec['res']); save(fig, out); return rec['res']

def p_wave3(name, rec, out, title=None):
    a = rec['i0'] - 25; b = max(rec['j'], rec['c']) + 12; side = rec['side']
    D, d, a, fig, ax = setup_fig(name, a, b, title or f'{SYM(name)} · {TF(name)} · Wave-3 entry: buy the break of wave 1 after a 38-79% wave 2')
    fit(ax, d, [rec['stop'], rec['tgt']])
    xs = [rec['i0'] - a, rec['i1'] - a, rec['i2'] - a, rec['c'] - a]; ys = [rec['p0'], rec['p1'], rec['p2'], rec['entry']]
    ax.plot(xs, ys, color=PURP, lw=2.0, zorder=6)
    hline(ax, rec['p1'], rec['i1'] - a, rec['c'] - a + 2, PURP, ':', 1.2)
    trade_box(ax, rec['c'] - a, rec['j'] - a, rec['entry'], rec['stop'], rec['tgt'])
    A = Auto(fig, ax, d)
    for lab, x, y, up in (('0', xs[0], ys[0], side < 0), ('1', xs[1], ys[1], side > 0), ('2', xs[2], ys[2], side < 0)):
        A.tag(lab, (x, y), prefer='up' if up else 'down', color=PURP)
    A.tag(f'Wave 2 retraces {rec["ret"]*100:.0f}% of wave 1', (xs[2], ys[2]), prefer='down' if side > 0 else 'up', color=PURP)
    A.tag('Close beyond the end of wave 1', (xs[3], ys[3]), prefer='up' if side > 0 else 'down')
    res_note(ax, rec['res']); save(fig, out); return rec['res']

def p_cwave(name, rec, out, title=None):
    a = rec['i0'] - 30; b = max(rec['j'], rec['c']) + 12; side = rec['side']
    D, d, a, fig, ax = setup_fig(name, a, b, title or f'{SYM(name)} · {TF(name)} · C-wave entry: correction A-B-C ends, trend resumes')
    s200 = sma(D.close, 200).iloc[a:a + len(d)]; ax.plot(range(len(d)), s200.values, color=WHITE, lw=1.2, ls='--')
    fit(ax, d, [rec['stop'], rec['tgt']] + [v for v in s200.values if not np.isnan(v)]); y0, y1 = ax.get_ylim(); ax.set_ylim(y0 - 0.12 * (y1 - y0), y1 + 0.06 * (y1 - y0))
    xs = [rec['i0'] - a, rec['ia'] - a, rec['ib'] - a, rec['ic'] - a]; ys = [rec['p0'], rec['pa'], rec['pb'], rec['pc']]
    ax.plot(xs, ys, color=PURP, lw=2.0, zorder=6)
    trade_box(ax, rec['c'] - a, rec['j'] - a, rec['entry'], rec['stop'], rec['tgt'])
    legend(ax, [('200 SMA', WHITE, '--')], loc='upper left')
    A = Auto(fig, ax, d)
    for lab, x, y, up in (('A', xs[1], ys[1], side < 0), ('B', xs[2], ys[2], side > 0), ('C', xs[3], ys[3], side < 0)):
        A.tag(lab, (x, y), prefer='up' if up else 'down', color=PURP)
    A.tag(f'C = {rec["ratio"]:.2f} x A', (xs[3], ys[3]), prefer='down' if side > 0 else 'up', color=PURP)
    A.tag('Commitment candle after C', (rec['c'] - a, rec['entry']), prefer='up' if side > 0 else 'down')
    res_note(ax, rec['res']); save(fig, out); return rec['res']

def p_pull(name, rec, out, title=None):
    a = rec['q'] - 20; b = max(rec['j'], rec['c']) + 12; side = rec['side']
    D, d, a, fig, ax = setup_fig(name, a, b, title or f'{SYM(name)} · {TF(name)} · Trend, area, correction, commitment candle')
    s50 = sma(D.close, 50).iloc[a:a + len(d)]; ax.plot(range(len(d)), s50.values, color=PURP, lw=1.4)
    fit(ax, d, [rec['stop'], rec['tgt']] + [v for v in s50.values if not np.isnan(v)])
    hline(ax, rec['area'], rec['q'] - a, rec['c'] - a + 3, UP if side > 0 else DN, '-', 1.6)
    trade_box(ax, rec['c'] - a, rec['j'] - a, rec['entry'], rec['stop'], rec['tgt'])
    legend(ax, [('50 SMA (trend)', PURP, '-')], loc='upper left' if side > 0 else 'upper right')
    A = Auto(fig, ax, d)
    A.tag('Old swing high = new buyer area' if side > 0 else 'Old swing low = new seller area', (rec['q'] - a, rec['area']), prefer='up' if side > 0 else 'down', color=UP if side > 0 else DN)
    pbv = d.low.iloc[rec['pb'] - a] if side > 0 else d.high.iloc[rec['pb'] - a]
    A.tag('Correction into the area', (rec['pb'] - a, pbv), prefer='down' if side > 0 else 'up', color=GREY)
    A.tag('Commitment candle', (rec['c'] - a, d.high.iloc[rec['c'] - a] if side > 0 else d.low.iloc[rec['c'] - a]), prefer='up' if side > 0 else 'down')
    res_note(ax, rec['res']); save(fig, out); return rec['res']

# ------------------------------------------------------------------ schematics
def sch_axes(title):
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.03, 0.06, 0.94, 0.82]); ax.set_facecolor(BG); ax.axis('off')
    fig.text(0.03, 0.93, title, color=TXT, fontsize=13.5, fontweight='bold'); return fig, ax

def chart_wyckoff_schematic():
    fig, ax = sch_axes('Accumulation schematic (simplified): where swing entries sit')
    pts = [(0, 100), (6, 78), (9, 60), (13, 74), (17, 62), (22, 72), (26, 63), (30, 73), (33, 56), (36, 66), (39, 61), (44, 80), (47, 72), (52, 92), (56, 86), (62, 104)]
    x, y = zip(*pts); ax.plot(x, y, color=TXT, lw=2.4)
    ax.add_patch(Rectangle((9, 60), 36, 14, color=BLUE, alpha=0.10)); ax.plot([9, 50], [74, 74], color=BLUE, ls=':', lw=1.3); ax.plot([9, 50], [60, 60], color=BLUE, ls=':', lw=1.3)
    lab = {(9, 60): ('SC: selling climax', DN, -7), (13, 74): ('AR: automatic rally', TXT, 6), (17, 62): ('ST: secondary test', TXT, -7), (33, 56): ('Spring: false break', UP, -7),
           (36, 66): ('', TXT, 0), (39, 61): ('Test of the spring', UP, -7), (44, 80): ('SOS: break of range high', UP, 6), (47, 72): ('LPS: pullback holds', UP, -7)}
    for (px, py), (t, c, dy) in lab.items():
        if not t: continue
        ax.scatter([px], [py], s=70, color=c, zorder=5); ax.annotate(t, (px, py), (px, py + dy), color=c, fontsize=11.5, fontweight='bold', ha='center',
            arrowprops=dict(arrowstyle='-', color=c, lw=0.8), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=c, lw=0.8))
    for px, py, t in ((39, 61, 'Entry 1'), (47, 72, 'Entry 2')):
        ax.annotate(t, (px, py), (px + 4.5, py - 13), color=GOLD, fontsize=12, fontweight='bold', arrowprops=dict(arrowstyle='->', color=GOLD, lw=1.4), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD, lw=1))
    ax.text(0.5, 40, 'Blue box = trading range (cause builds).  Entry 1: spring test, stop below the spring low.  Entry 2: LPS, stop below the LPS.', color=TXT, fontsize=10.5)
    ax.set_xlim(-1, 64); ax.set_ylim(36, 108)
    fig.savefig(os.path.join(HERE, 'chart_wyckoff_schematic.png'), facecolor=BG); plt.close(fig)

def chart_ew_schematic():
    fig, ax = sch_axes('Impulse 1-2-3-4-5 and correction A-B-C (simplified): where the trades sit')
    pts = [(0, 20), (6, 45), (10, 30), (22, 85), (27, 68), (33, 92), (38, 74), (42, 84), (48, 60)]
    labs = ['0', '1', '2', '3', '4', '5', 'A', 'B', 'C']
    x, y = zip(*pts); ax.plot(x, y, color=TXT, lw=2.4)
    for (px, py), l in zip(pts, labs):
        up = l in ('1', '3', '5', 'B'); ax.text(px, py + (4 if up else -6), l, color=PURP, fontsize=15, fontweight='bold', ha='center')
    ax.annotate('Wave 3: trades with the trend\n(our entry rules: chapter 26)', (10, 30), (2, 72), color=GREY, fontsize=11.5, fontweight='bold', arrowprops=dict(arrowstyle='->', color=GREY, lw=1.4),
                bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=GREY, lw=1))
    ax.plot([48, 52, 55, 62], [60, 66, 63, 82], color=TXT, lw=2.4, ls='--', alpha=0.6)
    ax.annotate("Book's C-wave entry: close beyond\nwave [iv] of C (if beyond A's end), else B;\nstop at the C extreme", (49.5, 62.5), (33, 30), color=GOLD, fontsize=11.5, fontweight='bold', arrowprops=dict(arrowstyle='->', color=GOLD, lw=1.4),
                bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=GOLD, lw=1))
    ax.text(3, 16, 'Rules: wave 2 never below the start of wave 1 · wave 3 never the shortest · wave 4 stays out of wave-1 territory', color=GREY, fontsize=10.5)
    ax.set_xlim(-2, 64); ax.set_ylim(14, 100)
    fig.savefig(os.path.join(HERE, 'chart_ew_schematic.png'), facecolor=BG); plt.close(fig)

def chart_mtf(t='2023-05-22'):
    D = load('NIFTY_D'); W = load('NIFTY_W'); rec = pick(pullback_commit('NIFTY_D'), t); c = rec['c']
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    gs = gridspec.GridSpec(1, 2, width_ratios=[1, 1.35], wspace=0.12, figure=fig)
    aw = fig.add_subplot(gs[0]); ad = fig.add_subplot(gs[1]); style(aw); style(ad)
    wi = W.index.get_indexer([D.index[c]], method='pad')[0]; w = W.iloc[wi - 70:wi + 1]; e20 = ema(W.close, 20).iloc[wi - 70:wi + 1]
    candles(aw, w, w=0.6, lw=0.8); aw.plot(range(len(w)), e20.values, color=GOLD, lw=1.5); xt(aw, w, '%b %y', n=4); yfit(aw, w, pad=0.08)
    aw.set_title('NIFTY · Weekly · higher-timeframe trend', color=TXT, fontsize=11.5, loc='left', fontweight='bold')
    aw.text(0.03, 0.93, 'Weekly: above a rising 20 EMA,\nhigher highs / higher lows', transform=aw.transAxes, color=UP, fontsize=10, fontweight='bold', va='top', bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=UP, lw=0.8))
    aw.add_patch(Rectangle((len(w) - 1.5, w.low.iloc[-1]), 1, w.high.iloc[-1] - w.low.iloc[-1], fill=False, ec=GOLD, lw=1.6))
    a = rec['q'] - 15; d = D.iloc[a:c + 30]; s50 = sma(D.close, 50).iloc[a:c + 30]
    candles(ad, d, w=0.6, lw=0.8); ad.plot(range(len(d)), s50.values, color=PURP, lw=1.3); xt(ad, d, '%d %b', n=5); yfit(ad, d, [s50.dropna().values], 0.08)
    ad.set_title('NIFTY · Daily · entry timing inside that trend', color=TXT, fontsize=11.5, loc='left', fontweight='bold')
    hline(ad, rec['area'], rec['q'] - a, c - a + 3, UP, '-', 1.6); circle(ad, c - a, rec['entry'])
    A = Auto(fig, ad, d)
    A.tag('Area (old high)', (rec['q'] - a, rec['area']), prefer='up', color=UP)
    A.tag('Commitment candle', (c - a, d.high.iloc[c - a]), prefer='up')
    fig.text(0.03, 0.02, 'Rule: trade the daily setup only in the direction of the weekly trend; the weekly area is where the daily entry should form.', color=GREY, fontsize=10)
    fig.subplots_adjust(left=0.02, right=0.95, top=0.92, bottom=0.1); fig.savefig(os.path.join(HERE, 'chart_mtf.png'), facecolor=BG); plt.close(fig)
    return str(D.index[c].date())

def chart_stats():
    rows = []
    for lab, f in (('Supply / demand first return', sd_entries), ('Spring (false break of range)', ranges_springs), ('Wave-3 break (mechanical count)', wave3),
                   ('C-wave end + commitment candle', cwave), ('Pullback to area + commitment', pullback_commit)):
        L = f('NIFTY_D') + f('BANKNIFTY_D'); c = collections.Counter(x['res'] for x in L); n = sum(c.values())
        rows.append((lab, c['held'], c['failed'], c[None], n))
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.32, 0.14, 0.62, 0.72]); style(ax, right=False)
    Y = np.arange(len(rows))[::-1]
    for y, (lab, h, f_, nn, n) in zip(Y, rows):
        ph, pf, pn = h / n * 100, f_ / n * 100, nn / n * 100
        ax.barh(y, ph, color=UP, height=0.6); ax.barh(y, pf, left=ph, color=DN, height=0.6); ax.barh(y, pn, left=ph + pf, color=GREY, height=0.6)
        ax.text(ph / 2, y, f'{ph:.0f}%', ha='center', va='center', color=BG, fontsize=11, fontweight='bold')
        ax.text(101, y, f'n={n}', color=TXT, va='center', fontsize=10.5, fontweight='bold')
    ax.axvline(33.3, color=GOLD, ls='--', lw=1.4); ax.text(34, -0.62, 'break-even at 2R = 33%', color=GOLD, fontsize=10, fontweight='bold')
    ax.set_yticks(Y); ax.set_yticklabels([r[0] for r in rows], fontsize=11, color=TXT); ax.set_xlim(0, 110)
    from matplotlib.patches import Patch
    ax.legend([Patch(color=UP), Patch(color=DN), Patch(color=GREY)], ['+2R first', 'stop first', 'neither in 80 bars'], loc='upper center', bbox_to_anchor=(0.45, 1.1), ncol=3, facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10)
    fig.text(0.02, 0.95, 'NIFTY + BANKNIFTY · Daily 2015-2026 · mechanical detectors, same rule: structural stop, target 2R', color=TXT, fontsize=12, fontweight='bold')
    fig.text(0.02, 0.03, 'Above 33% the setup made money at 2R before costs. Detectors have no judgement; small samples (C-wave n=16). Education only.', color=GREY, fontsize=9.5)
    fig.savefig(os.path.join(HERE, 'chart_swing_stats.png'), facecolor=BG); plt.close(fig)
    return rows

def chart_targets():
    """stop beyond the area, target at the opposing area (prior swing high), shown on a pullback trade."""
    name = 'BANKNIFTY_D'; rec = pick(pullback_commit(name), '2024-05-14'); D = load(name); c = rec['c']
    a = rec['q'] - 20; b = c + 45; d = D.iloc[a:b]
    fig, ax, _ = newfig('BANKNIFTY · Daily · Stop beyond the area, target at the opposing area'); candles(ax, d); xt(ax, d, '%d %b %y')
    ph, _ = pivots(D, 5); opp = [q for q in ph if q < c - 5 and D.high.iloc[q] > rec['entry'] + 0.5 * atr(D).iloc[c] and q > c - 120]
    opp_y = D.high.iloc[opp[-1]] if opp else rec['tgt']
    yfit(ax, d, [rec['stop'], opp_y], 0.08)
    hline(ax, rec['area'], rec['q'] - a, c - a + 3, UP, '-', 1.6)
    hline(ax, opp_y, (opp[-1] - a) if opp else c - a, len(d), DN, '-', 1.6)
    hline(ax, rec['stop'], c - a, len(d), DN, '--', 1.3); hline(ax, rec['entry'], c - a, len(d), GOLD, '-', 1.3); circle(ax, c - a, rec['entry'])
    R = rec['entry'] - rec['stop']; rr = (opp_y - rec['entry']) / R
    A = Auto(fig, ax, d)
    A.tag('Buyer area', (rec['q'] - a, rec['area']), prefer='down', color=UP)
    if opp: A.tag('Opposing area: last swing high = target', (opp[-1] - a, opp_y), prefer='up', color=DN)
    A.tag('Stop: below the pullback low', (c - a + 6, rec['stop']), prefer='down', color=DN)
    note(ax, f'Entry {rec["entry"]:,.0f} · Stop {rec["stop"]:,.0f} · Target {opp_y:,.0f}\nRoom to target = {rr:.1f} x risk', x=0.988, y=0.035, ha='right', color=GOLD, ec=GOLD)
    save(fig, os.path.join(HERE, 'chart_targets.png')); return dict(entry=round(rec['entry']), stop=round(rec['stop']), tgt=round(opp_y), rr=round(rr, 2))

# ------------------------------------------------------------------ concept charts
def c_sd(): return p_sd('NIFTY_D', pick(sd_entries('NIFTY_D'), '2016-08-03'), os.path.join(HERE, 'chart_sd_entry.png'))
def c_spring(): return p_spring('NIFTY_D', pick(ranges_springs('NIFTY_D'), '2023-08-31'), os.path.join(HERE, 'chart_spring.png'))
def c_wave3(): return p_wave3('BANKNIFTY_D', pick(wave3('BANKNIFTY_D'), '2019-03-07'), os.path.join(HERE, 'chart_wave3.png'))
def c_cwave(): return p_cwave('NIFTY_D', pick(cwave('NIFTY_D'), '2023-03-21'), os.path.join(HERE, 'chart_cwave.png'))
def c_pull(): return p_pull('BANKNIFTY_D', pick(pullback_commit('BANKNIFTY_D'), '2024-01-31'), os.path.join(HERE, 'chart_pullback.png'))
def c_fail(): return p_pull('NIFTY_D', pick(pullback_commit('NIFTY_D'), '2025-07-15'), os.path.join(HERE, 'chart_failure.png'), 'NIFTY · Daily · Same checklist, failed: the area did not hold')

# ------------------------------------------------------------------ gallery
G = []
RES = {'held': 'आधी +2R गाठले', 'failed': 'आधी स्टॉप लागला', None: '80 कँडल्समध्ये दोन्ही नाही'}
def gadd(fn, label, name, rec, res, cap): G.append(dict(file=fn, label=label, tf=TF(name), date=str(rec['t'].date()), outcome=res, caption_mr=cap))
def gallery():
    for f in os.listdir(GAL):
        if f.endswith('.png'): os.remove(os.path.join(GAL, f))
    G.clear()
    for n, t in (('BANKNIFTY_D', '2018-07-25'), ('NIFTY_D', '2025-05-20'), ('BANKNIFTY_W', '2021-10-01'), ('NIFTY_D', '2024-04-29')):
        rec = pick(sd_entries(n), t); fn = f'SD_{n}_{t.replace("-", "")}.png'; r = p_sd(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'Supply / Demand', n, rec, r, f'{SYM(n)} · {rec["form"]} क्षेत्रात पहिला परतावा, कलाच्या दिशेने · {RES[r]}')
    for n, t in (('BANKNIFTY_D', '2023-10-09'), ('NIFTY_D', '2022-09-30'), ('BANKNIFTY_W', '2019-08-23'), ('NIFTY_D', '2022-05-11')):
        rec = pick(ranges_springs(n), t); fn = f'SPRING_{n}_{t.replace("-", "")}.png'; r = p_spring(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'Spring', n, rec, r, f'{SYM(n)} · रेंजखाली खोटा ब्रेक, परत आत क्लोज (Spring) · {RES[r]}')
    for n, t in (('NIFTY_W', '2023-06-30'), ('BANKNIFTY_D', '2017-10-25'), ('NIFTY_D', '2024-06-03')):
        rec = pick(wave3(n), t); fn = f'W3_{n}_{t.replace("-", "")}.png'; r = p_wave3(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'Wave 3', n, rec, r, f'{SYM(n)} · वेव्ह 2 नंतर वेव्ह 1 चे टोक मोडले (Wave-3 entry) · {RES[r]}')
    for n, t in (('BANKNIFTY_D', '2017-10-06'), ('NIFTY_W', '2022-07-01'), ('NIFTY_D', '2018-10-12')):
        rec = pick(cwave(n), t); fn = f'CW_{n}_{t.replace("-", "")}.png'; r = p_cwave(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'C-wave', n, rec, r, f'{SYM(n)} · A-B-C करेक्शनचा शेवट, C ≈ A, कमिटमेंट कँडल · {RES[r]}')
    for n, t in (('BANKNIFTY_D', '2023-09-07'), ('NIFTY_W', '2023-11-10'), ('NIFTY_D', '2024-12-09'), ('BANKNIFTY_W', '2025-02-07'), ('BANKNIFTY_D', '2025-12-22')):
        rec = pick(pullback_commit(n), t); fn = f'PB_{n}_{t.replace("-", "")}.png'; r = p_pull(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'Pullback + commitment', n, rec, r, f'{SYM(n)} · कल → क्षेत्र → करेक्शन → कमिटमेंट कँडल · {RES[r]}')
    write_manifest(os.path.join(GAL, 'manifest.json'), G)
    print(collections.Counter(g['outcome'] for g in G), len(G))


# ======================================================================= v2 (agent C) =======================================================
import det17_v2 as V2
import c_struct as CST2
import json as _json
FACTS = {}

def res_note2(ax, rec):
    txt = {'held': 'Result: opposing area (target) reached first', 'failed': 'Result: stop hit first', None: 'Result: neither by the end of the data'}[rec['res']]
    col = {'held': UP, 'failed': DN, None: GREY}[rec['res']]; note(ax, txt, x=0.012, y=0.035, color=col, ec=col)

def tbox2(ax, i, j, entry, stop, tgt):
    j = max(j, i + 4)
    ax.add_patch(Rectangle((i, min(entry, stop)), j - i, abs(entry - stop), color=DN, alpha=0.15, zorder=1))
    ax.add_patch(Rectangle((i, min(entry, tgt)), j - i, abs(tgt - entry), color=UP, alpha=0.12, zorder=1))
    hline(ax, entry, i, j, GOLD, '-', 1.3); hline(ax, stop, i, j, DN, '--', 1.2); hline(ax, tgt, i, j, UP, '--', 1.2)
    x0, x1 = ax.get_xlim(); ax.set_xlim(x0, x1 + 0.22 * (x1 - x0)); ax._ext = x1
    y0, y1 = ax.get_ylim(); gap = 0.045 * (y1 - y0)
    labs = sorted([(entry, 'Entry', GOLD), (stop, 'SL', DN), (tgt, 'Opposing area', UP)], key=lambda t: t[0]); ys = []
    for y, _, _ in labs: ys.append(max(y, ys[-1] + gap) if ys else y)
    for (y, t, c), yl in zip(labs, ys):
        ax.text(x1 + 0.5, yl, f' {t} {y:,.0f}', color=c, fontsize=9.5, fontweight='bold', va='center', ha='left', clip_on=False,
                bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=c, lw=0.8), zorder=15)
    circle(ax, i, entry)

def p_sd2(rec, out, title=None, pre=25):
    name = rec['name']; z = rec['z']; k = rec['k']; side = rec['side']; j = rec['j']
    a = z['b0'] - pre; b = max(j, k) + 15
    D, d, a, fig, ax = setup_fig(name, a, b, title or f'{SYM(name)} · {TF(name)} · {"Demand" if side > 0 else "Supply"} zone: first return, the book\'s touch entry')
    fit(ax, d, [rec['stop'], rec['tgt']])
    zonebox(ax, z['b0'] - a - 0.4, k - a, z['prox'], z['dist'], z['kind'], alpha=0.2)
    tbox2(ax, k - a, j - a, rec['entry'], rec['stop'], rec['tgt'])
    A = Auto(fig, ax, d)
    A.tag('Base: wick extreme to far body edge', (z['b0'] - a, z['dist']), prefer='down' if side > 0 else 'up', color=UP if side > 0 else DN)
    A.tag('Leg-out', (z['lo'] - a, D.high.values[z['lo']] if side > 0 else D.low.values[z['lo']]), prefer='up' if side > 0 else 'down', color=GREY)
    A.tag('First return to the proximal line', (k - a, rec['entry']), prefer='down' if side > 0 else 'up')
    res_note2(ax, rec); save(fig, out); return rec['res']

def p_spring2(rec, out, title=None):
    name = rec['name']; i, c, st_ = rec['i'], rec['c'], rec['start']; a = st_ - 15; b = max(rec['j'], c) + 15
    D, d, a, fig, ax = setup_fig(name, a, b, title or f'{SYM(name)} · {TF(name)} · Spring: false break below a structure range, close back inside')
    fit(ax, d, [rec['stop'], rec['tgt']]); y0, y1 = ax.get_ylim(); ax.set_ylim(y0 - 0.12 * (y1 - y0), y1)
    ax.add_patch(Rectangle((st_ - a, rec['lo']), i - st_, rec['hi'] - rec['lo'], color=BLUE, alpha=0.09, zorder=0))
    hline(ax, rec['lo'], st_ - a, c - a + 3, BLUE, ':', 1.3); hline(ax, rec['hi'], st_ - a, c - a + 3, BLUE, ':', 1.3)
    tbox2(ax, c - a, rec['j'] - a, rec['entry'], rec['stop'], rec['tgt'])
    A = Auto(fig, ax, d)
    note(ax, 'Blue box = range by structure: new swings without a decision', x=0.012, y=0.93, va='top', color=BLUE, ec=BLUE)
    A.tag('Spring: low breaks the range', (i - a, d.low.iloc[i - a]), prefer='down', color=UP)
    res_note2(ax, rec); save(fig, out); return rec['res']

def p_cwave2(rec, out, title=None):
    name = rec['name']; a = rec['i0'] - 30; b = max(rec['j'], rec['c']) + 12; side = rec['side']
    D, d, a, fig, ax = setup_fig(name, a, b, title or f'{SYM(name)} · {TF(name)} · C-wave end: the book\'s trigger, stop beyond C')
    fit(ax, d, [rec['stop'], rec['tgt']]); y0, y1 = ax.get_ylim(); ax.set_ylim(y0 - 0.12 * (y1 - y0), y1 + 0.06 * (y1 - y0))
    xs = [rec['i0'] - a, rec['ia'] - a, rec['ib'] - a, rec['ic'] - a]; ys = [rec['p0'], rec['pa'], rec['pb'], rec['pc']]
    ax.plot(xs, ys, color=PURP, lw=2.0, zorder=6)
    hline(ax, rec['trig'], rec['ib'] - a, rec['c'] - a + 2, GOLD, ':', 1.2)
    tbox2(ax, rec['c'] - a, rec['j'] - a, rec['entry'], rec['stop'], rec['tgt'])
    A = Auto(fig, ax, d)
    for lab, x, y, up in (('A', xs[1], ys[1], side < 0), ('B', xs[2], ys[2], side > 0), ('C', xs[3], ys[3], side < 0)):
        A.tag(lab, (x, y), prefer='up' if up else 'down', color=PURP)
    A.tag(f'Close beyond {"wave [iv] of C" if rec["trig_kind"] == "iv" else "B"}', (rec['c'] - a, rec['entry']), prefer='up' if side > 0 else 'down')
    res_note2(ax, rec); save(fig, out); return rec['res']

def all_v2(names=('NIFTY_D', 'BANKNIFTY_D', 'NIFTY_W', 'BANKNIFTY_W')):
    S = {'sd': [], 'spring': [], 'cw': []}
    for n in names:
        S['sd'] += V2.sd_entries_v2(n); S['spring'] += V2.ranges_springs_v2(n); S['cw'] += V2.cwave_v2(n)
    return S

def chart_stats():
    S = all_v2(); rows = []; FACTS['stats'] = {}
    for key, lab in (('sd', 'Supply / demand first return'), ('spring', 'Spring (structure range)'), ('cw', 'C-wave end (book trigger)')):
        L = [x for x in S[key] if x['res'] is not None]; n = len(L); h = sum(x['res'] == 'held' for x in L)
        rr = [abs(x['tgt'] - x['entry']) / abs(x['entry'] - x['stop']) for x in L if x['entry'] != x['stop']]
        mrr = float(np.median(rr)) if rr else float('nan'); be = 1 / (1 + mrr) * 100 if rr else float('nan')
        rows.append((lab, h, n - h, n, mrr, be)); FACTS['stats'][key] = dict(n=n, held=h, pct=round(h / n * 100) if n else None, room=round(mrr, 2), breakeven=round(be) if rr else None)
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.32, 0.16, 0.62, 0.68]); style(ax, right=False)
    Y = np.arange(len(rows))[::-1]
    for y, (lab, h, f_, n, mrr, be) in zip(Y, rows):
        ph = h / n * 100 if n else 0
        ax.barh(y, ph, color=UP, height=0.6); ax.barh(y, 100 - ph, left=ph, color=DN, height=0.6)
        if ph > 6: ax.text(ph / 2, y, f'{ph:.0f}%', ha='center', va='center', color=BG, fontsize=11, fontweight='bold')
        ax.text(101, y, f'n={n}', color=TXT, va='center', fontsize=10.5, fontweight='bold')
        if n: ax.plot([be, be], [y - 0.34, y + 0.34], color=GOLD, lw=2.2); ax.text(be, y + 0.38, f'break-even {be:.0f}%', color=GOLD, fontsize=9, ha='center', fontweight='bold')
    ax.set_yticks(Y); ax.set_yticklabels([r[0] for r in rows], fontsize=11, color=TXT); ax.set_xlim(0, 110)
    from matplotlib.patches import Patch
    ax.legend([Patch(color=UP), Patch(color=DN)], ['opposing area first', 'stop first'], loc='upper center', bbox_to_anchor=(0.45, 1.12), ncol=2, facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10)
    fig.text(0.02, 0.95, "NIFTY + BANKNIFTY · Daily + Weekly · the book's entry, stop beyond the area, target = next opposing area (no bar cap)", color=TXT, fontsize=11.5, fontweight='bold')
    fig.text(0.02, 0.03, 'Gold mark = break-even win rate for the median room-to-target of that setup (arithmetic). Mechanical detectors; no costs; education only.', color=GREY, fontsize=9.5)
    fig.savefig(os.path.join(HERE, 'chart_swing_stats.png'), facecolor=BG); plt.close(fig)
    return FACTS['stats']

def c_concepts():
    S = all_v2(); FACTS['concept'] = {}
    sd = next(x for x in S['sd'] if x['name'] == 'NIFTY_D' and x['side'] > 0 and x['res'] == 'held' and x['tgt_kind'] == 'zone')
    p_sd2(sd, os.path.join(HERE, 'chart_sd_entry.png'))
    sp = S['spring'][0]; p_spring2(sp, os.path.join(HERE, 'chart_spring.png'))
    cw = max([x for x in S['cw'] if x['res'] == 'held'], key=lambda x: abs(x['tgt'] - x['entry']) / abs(x['entry'] - x['stop'])); p_cwave2(cw, os.path.join(HERE, 'chart_cwave.png'))
    # targets: stop beyond the area, target at the opposing area (another S&D trade, a short if available)
    tg = next(x for x in S['sd'] if x['name'] == 'BANKNIFTY_D' and x['res'] == 'held' and x['tgt_kind'] == 'zone' and x is not sd and abs(x['tgt'] - x['entry']) > abs(x['entry'] - x['stop']))
    p_sd2(tg, os.path.join(HERE, 'chart_targets.png'), title=f'{SYM(tg["name"])} · Daily · Stop beyond the area, target at the opposing area')
    def info(x):
        r = dict(name=x['name'], date=str(x['t'].date()), side=x['side'], entry=round(x['entry']), stop=round(x['stop']), tgt=round(x['tgt']), res=x['res'],
                 room=round(abs(x['tgt'] - x['entry']) / abs(x['entry'] - x['stop']), 2) if x['entry'] != x['stop'] else None)
        for k in ('lo', 'hi', 'ratio', 'trig_kind', 'tgt_kind', 'pa', 'pb', 'pc'):
            if k in x: r[k] = round(x[k], 2) if isinstance(x[k], (float, np.floating)) else x[k]
        if 'z' in x: r['prox'] = round(x['z']['prox']); r['dist'] = round(x['z']['dist'])
        return r
    FACTS['concept'] = dict(sd=info(sd), spring=info(sp), cw=info(cw), targets=info(tg)); return FACTS['concept']

def chart_mtf():
    """Weekly market state from its own swings (no average) + a daily zone entry taken with that state."""
    D = load('NIFTY_D'); W = load('NIFTY_W'); stw = CST2.market_state(W, 'W')
    S = V2.sd_entries_v2('NIFTY_D')
    def wstate(t):
        wi = W.index.get_indexer([t], method='pad')[0]; return wi, (stw[wi - 1] if wi > 0 else None)
    rec = next(x for x in S if x['side'] > 0 and wstate(x['t'])[1] == 'UP' and x['res'] == 'held')
    wi, _ = wstate(rec['t'])
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    gs = gridspec.GridSpec(1, 2, width_ratios=[1, 1.35], wspace=0.12, figure=fig)
    aw = fig.add_subplot(gs[0]); ad = fig.add_subplot(gs[1]); style(aw); style(ad)
    w = W.iloc[max(0, wi - 70):wi + 1]; o = max(0, wi - 70)
    candles(aw, w, w=0.6, lw=0.8); xt(aw, w, '%b %y', n=4); yfit(aw, w, pad=0.08)
    for q in range(len(w)):
        sv = stw[o + q]
        if sv: aw.axvspan(q - 0.5, q + 0.5, color={'UP': UP, 'DOWN': DN, 'RANGE': GREY}[sv], alpha=0.10, zorder=0, lw=0)
    aw.set_title('NIFTY · Weekly · market state from its own swings', color=TXT, fontsize=11, loc='left', fontweight='bold')
    aw.text(0.03, 0.93, 'Weekly: higher highs + higher lows\n(green = up state)', transform=aw.transAxes, color=UP, fontsize=10, fontweight='bold', va='top', bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=UP, lw=0.8))
    z = rec['z']; k = rec['k']; a = z['b0'] - 20; d = D.iloc[a:k + 30]
    candles(ad, d, w=0.6, lw=0.8); xt(ad, d, '%d %b', n=5); yfit(ad, d, [rec['stop']], 0.08)
    zonebox(ad, z['b0'] - a - 0.4, k - a, z['prox'], z['dist'], 'demand', alpha=0.2); circle(ad, k - a, rec['entry'])
    ad.set_title('NIFTY · Daily · zone entry inside that state', color=TXT, fontsize=11, loc='left', fontweight='bold')
    A = Auto(fig, ad, d); A.tag('Demand zone (daily)', (z['b0'] - a, z['dist']), prefer='down', color=UP); A.tag('First return', (k - a, rec['entry']), prefer='down')
    fig.text(0.03, 0.02, "Book: take the daily setup in the direction of the higher timeframe; the higher-timeframe area is stronger.", color=GREY, fontsize=10)
    fig.subplots_adjust(left=0.02, right=0.95, top=0.92, bottom=0.1); fig.savefig(os.path.join(HERE, 'chart_mtf.png'), facecolor=BG); plt.close(fig)
    FACTS['mtf'] = dict(date=str(rec['t'].date())); return FACTS['mtf']

RES2 = {'held': 'आधी विरुद्ध क्षेत्र (टार्गेट) गाठले', 'failed': 'आधी स्टॉप लागला', None: 'डेटा संपेपर्यंत दोन्ही नाही'}
def gallery():
    for f in os.listdir(GAL):
        if f.endswith('.png'): os.remove(os.path.join(GAL, f))
    G.clear(); S = all_v2()
    def mix(L, m):
        held = [x for x in L if x['res'] == 'held']; bad = [x for x in L if x['res'] == 'failed']; out = []
        held = held[::max(1, len(held) // m)]; bad = bad[::max(1, len(bad) // m)]
        while len(out) < m and (held or bad):
            if held: out.append(held.pop(0))
            if bad and len(out) < m: out.append(bad.pop(0))
        return out
    ncw = len(S['cw']); nsp = len(S['spring']); nsd = max(10, 19 - ncw - nsp)
    sdl = mix([x for x in S['sd'] if x['name'].endswith('_D')], nsd - 2) + mix([x for x in S['sd'] if x['name'].endswith('_W')], 2)
    for x in sdl:
        fn = f'SD_{x["name"]}_{str(x["t"].date()).replace("-", "")}.png'; r = p_sd2(x, os.path.join(GAL, fn))
        G.append(dict(file=fn, label='Supply / Demand', tf=TF(x['name']), date=str(x['t'].date()), outcome=r, caption_mr=f'{SYM(x["name"])} · {"डिमांड" if x["side"] > 0 else "सप्लाय"} क्षेत्रात पहिला परतावा (पुस्तकाची टच एंट्री), स्टॉप डिस्टलवर · {RES2[r]}'))
    for x in S['spring']:
        fn = f'SPRING_{x["name"]}_{str(x["t"].date()).replace("-", "")}.png'; r = p_spring2(x, os.path.join(GAL, fn))
        G.append(dict(file=fn, label='Spring', tf=TF(x['name']), date=str(x['t'].date()), outcome=r, caption_mr=f'{SYM(x["name"])} · रचनेच्या रेंजखाली खोटा ब्रेक, परत आत क्लोज (Spring); टार्गेट रेंजची वरची कड · {RES2[r]}'))
    for x in S['cw']:
        fn = f'CW_{x["name"]}_{str(x["t"].date()).replace("-", "")}.png'; r = p_cwave2(x, os.path.join(GAL, fn))
        G.append(dict(file=fn, label='C-wave', tf=TF(x['name']), date=str(x['t'].date()), outcome=r, caption_mr=f'{SYM(x["name"])} · A-B-C चा शेवट, {"C मधील [iv]" if x["trig_kind"] == "iv" else "B"} पलीकडे क्लोज (पुस्तकाची एंट्री), स्टॉप C पलीकडे · {RES2[r]}'))
    for g in G:
        if g['outcome'] is None: g['badge_mr'] = 'निकाल बाकी (Open)'
    write_manifest(os.path.join(GAL, 'manifest.json'), G)
    FACTS['gallery'] = dict(n=len(G), held=sum(g['outcome'] == 'held' for g in G), failed=sum(g['outcome'] == 'failed' for g in G), sd=len(sdl), spring=nsp, cw=ncw)
    return FACTS['gallery']

def write_facts():
    sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib'); import c_kbfacts; FACTS['kb'] = c_kbfacts.kb_facts()
    _json.dump(FACTS, open(os.path.join(HERE, 'facts_v2.json'), 'w'), indent=1, default=str); return 'ok'
ALL = dict(wy=chart_wyckoff_schematic, ew=chart_ew_schematic, mtf=chart_mtf, stats=chart_stats, concepts=c_concepts, gallery=gallery, facts=write_facts)
if __name__ == '__main__':
    for n in (sys.argv[1:] or list(ALL)): print(n, ALL[n]())
