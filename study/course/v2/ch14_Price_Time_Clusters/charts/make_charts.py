# Ch14 charts: schematics (tools, golden section, cluster idea, time counts) + real cluster examples + trigger + gallery.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts')
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch12_Elliott_Basics/charts')
from clchart import *
from schem import sfig, legs, labs, txt
import json
OUT = '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts/'
MF = []
def clean(ax): [sp.set_visible(False) for sp in ax.spines.values()]
def rl(ax, y, s, col, x, fs=9):
    ax.text(x, y, s, color=TXT, fontsize=fs, fontweight='bold', ha='left', va='center', zorder=11,
            bbox=dict(boxstyle='round,pad=0.22', fc=BG, ec=col, lw=0.9))

# 1. tools on a real swing: retracement set + projection set (BANKNIFTY daily)
df = load('BANKNIFTY', 'D'); pv = zigzag(df, degree=1)          # v2: swings2 D1 calibration
j = [q for q, p in enumerate(pv) if str(df.index[p[0]])[:10] == '2025-03-11'][0]
L0, H1, L2, H3 = pv[j:j + 4]; sw = H1[1] - L0[1]
a, b = L0[0] - 6, H3[0] + 6; d = df.iloc[a:b]; nb = len(d)
fig, ax = newfig('BANKNIFTY · Daily · One swing, two tools: retracement and projection')
fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.08)
candles(ax, d); ax.set_xlim(-1, nb + int(0.45 * nb)); style(ax); xticks(ax, d, 'D')
vals = list(d.high) + list(d.low) + [L2[1] + 1.618 * sw]; ax.set_ylim(min(vals) - 0.05 * (max(vals) - min(vals)), max(vals) + 0.08 * (max(vals) - min(vals)))
ax.plot([L0[0] - a, H1[0] - a], [L0[1], H1[1]], color=GOLD, lw=2); ax.plot([H1[0] - a, L2[0] - a, H3[0] - a], [H1[1], L2[1], H3[1]], color=MUTED, lw=1.2)
for r in RET:
    y = H1[1] - sw * r; ax.plot([H1[0] - a, nb + 0.5], [y, y], color=BLUE, ls='--', lw=1); rl(ax, y, f'Retracement {r*100:.1f}%  {fmt(y)}', BLUE, nb + 1)
for r in (1.0, 1.618):
    y = L2[1] + sw * r; ax.plot([L2[0] - a, nb + 0.5], [y, y], color=VIOL, ls='--', lw=1); rl(ax, y, f'Projection {r} x swing  {fmt(y)}', VIOL, nb + 1)
tag(ax, f'Swing {fmt(L0[1])} -> {fmt(H1[1])}', ((L0[0] + H1[0]) / 2 - a, (L0[1] + H1[1]) / 2), ((L0[0] + H1[0]) / 2 - a - 4, H1[1] + 0.05 * sw), color=GOLD)
tag(ax, f'Pullback low {fmt(L2[1])} ({(H1[1]-L2[1])/sw*100:.0f}%)', (L2[0] - a, L2[1]), (L2[0] - a + 8, L2[1] - 0.25 * sw), color=BLUE)
tag(ax, f'Next high {fmt(H3[1])} ({(H3[1]-L2[1])/sw:.2f} x)', (H3[0] - a, H3[1]), (H3[0] - a - 10, H3[1] + 0.08 * sw), color=VIOL)
save(fig, OUT + 'chart_tools.png')
MF.append(dict(file='chart_tools.png', swing=[round(L0[1]), round(H1[1])], pullback=round(L2[1]), pb_pct=round((H1[1] - L2[1]) / sw, 3), next_high=round(H3[1]), proj=round((H3[1] - L2[1]) / sw, 3)))

# 2. golden section schematic
fig, axs = sfig('Schematic · Golden-section split: the end of one wave often divides the whole move 0.382 / 0.618 or 50 / 50', ncols=2)
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.05)
for ax, (t, fr, note) in zip(axs, [('0.382 split', 0.382, 'Known S and E -> F = S + (E - S) / 0.382'), ('50 / 50 split', 0.5, 'Known S and E -> F = S + 2 x (E - S)')]):
    S_, E_, F_ = 10, 10 + 80 * fr, 90
    P = [(0, S_), (1.2, S_ + 0.65 * (E_ - S_) + 4), (1.8, S_ + 0.5 * (E_ - S_)), (2.8, E_ + 6), (3.4, E_), (5, F_)]
    legs(ax, P, lw=2.4)
    for y, s_, c in [(S_, 'S (start)', MUTED), (E_, 'E (end of wave 4)', BLUE), (F_, 'F (projected end)', GOLD)]:
        ax.plot([-0.3, 6.2], [y, y], color=c, ls='--', lw=1.1); txt(ax, 6.25, y, s_, c, fs=10, ha='left')
    ax.annotate('', (5.6, E_), (5.6, S_), arrowprops=dict(arrowstyle='<->', color=BLUE, lw=1.3)); txt(ax, 5.5, (S_ + E_) / 2, f'{fr:g}', BLUE, fs=11, ha='right')
    ax.annotate('', (5.6, F_), (5.6, E_), arrowprops=dict(arrowstyle='<->', color=GOLD, lw=1.3)); txt(ax, 5.5, (E_ + F_) / 2, f'{1-fr:g}', GOLD, fs=11, ha='right')
    txt(ax, 3.4, 104, t, TXT, fs=12.5); txt(ax, 3.4, 0, note, MUTED, fs=10)
    ax.set_xlim(-0.5, 8.3); ax.set_ylim(-6, 110)
save(fig, OUT + 'chart_golden.png')

# 3. cluster concept schematic
fig, ax = sfig('Schematic · A price cluster: levels from different swings landing close together'); clean(ax)
P = [(0, 20), (1.5, 70), (2.3, 45), (3.6, 92), (5.4, 52)]
legs(ax, P, lw=2.2); labs(ax, P, ['', 'S1', '', 'S2', ''], fs=10, circle=False, off=5)
lvls = [(52, '61.8% of swing S1', BLUE), (58, '1.0 x previous fall', VIOL), (64, '38.2% of swing S2', BLUE), (34.0, '78.6% of swing S1', BLUE), (80.0, '23.6% of swing S2', BLUE), (42, '50% of swing S2', BLUE)]
for y, s_, c in lvls:
    ax.plot([3.6, 7.2], [y, y], color=c, ls='--', lw=1.1); txt(ax, 7.3, y, s_, c, fs=9.5, ha='left')
ax.add_patch(Rectangle((3.6, 50), 3.6, 16, color=GOLD, alpha=0.22))
txt(ax, 9.4, 58, '<- cluster zone:\n2 or more levels from\ndifferent measures', GOLD, fs=10.5, ha='left')
txt(ax, 5.0, 28, 'One line = weak hint\nSeveral independent lines close together = stronger zone\nStill only a zone to watch, not a signal', TXT, fs=10.5, ha='left', va='top')
ax.set_xlim(-0.3, 11.6); ax.set_ylim(15, 104)
save(fig, OUT + 'chart_cluster_concept.png')

# 4. time schematic
fig, ax = sfig('Schematic · Time tools: Fibonacci bar counts from earlier turns and ratios of the previous leg'); clean(ax)
P = [(0, 30), (21, 80), (34, 50), (55, 85)]
legs(ax, P, lw=2.2); labs(ax, P, ['T1', 'T2', 'T3', '?'], fs=10, circle=False, off=5)
for n, c in [(13, MUTED), (21, GOLD), (34, MUTED), (55, GOLD)]:
    ax.axvline(n, color=c, ls=':', lw=1.3); txt(ax, n, 18, f'{n}', c, fs=10)
txt(ax, 0, 10, 'bars counted from T1', MUTED, fs=9.5, ha='left')
ax.annotate('', (34, 96), (21, 96), arrowprops=dict(arrowstyle='<->', color=BLUE, lw=1.2)); txt(ax, 27.5, 99.5, 'previous leg = 13 bars', BLUE, fs=9.5)
for r, c in [(0.618, BLUE), (1.0, BLUE), (1.618, BLUE)]:
    x = 34 + 13 * r; ax.plot([x, x], [40, 92], color=c, lw=1.2, ls='--'); txt(ax, x, 37, f'{r:g}x', c, fs=9.5)
ax.add_patch(Rectangle((53.5, 30), 3, 70, color=GOLD, alpha=0.2)); txt(ax, 55, 104, 'time cluster: 55 from T1 ≈ 1.618 x from T3', GOLD, fs=10)
ax.set_xlim(-2, 66); ax.set_ylim(5, 110)
save(fig, OUT + 'chart_time_concept.png')

# 5. real examples (v2: FOUND by scanning; zones built only from pivots known when the leg starts)
CANDS = scan_v2()
USED = set()
def pick(test):
    for I in CANDS:
        key = (I['sym'], I['tf'], I['deg'], I['j'])
        if key not in USED and test(I): USED.add(key); return I
    raise SystemExit('no example')
TFN_ = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min'}
EX = [('chart_cluster_real1.png', lambda I: I['out'] == 'held' and not I['down'] and I['tf'] == 'D', 'Rally into a cluster (zone built before the rally)'),
      ('chart_cluster_real2.png', lambda I: I['out'] == 'held' and I['down'] and I['tf'] == 'D', 'Pullback into a cluster'),
      ('chart_box.png', lambda I: I['out'] == 'held' and I['thit'], 'Price zone + time marks together (gold dotted = time mark hit)'),
      ('chart_cluster_fail.png', lambda I: I['out'] == 'failed' and I['tf'] in ('W', 'D') and ((I['en'][1] < I['cl'][0] - I['band']) if I['down'] else (I['en'][1] > I['cl'][1] + I['band'])), 'A cluster that failed: price went straight through'),
      ('chart_time_real.png', lambda I: I['thit'] and I['tf'] == 'D', 'Fibonacci time marks around a swing end')]
for fn, test, what in EX:
    I = pick(test); sym, tf = I['sym'], I['tf']
    m = cluster_chart(I, sym, tf, f"{sym} · {TFN_[tf]} · {what}", OUT + fn); m.update(file=fn, sym=sym, tf=tf, degree=I['deg']); MF.append(m)

# 6. trigger inside the zone (the book's entry: Sanden reversal day): first reversal candle after price enters the zone
def trigger(I):
    df, st, en, band, cl = I['df'], I['st'], I['en'], I['band'], I['cl']
    o, h, l, c = [df[x].values for x in ('open', 'high', 'low', 'close')]; up = not I['down']   # up leg -> sell at resistance
    zlo, zhi = cl[0] - band, cl[1] + band
    inz = next((i for i in range(st[0] + 1, len(df)) if (h[i] >= zlo if up else l[i] <= zhi)), None)
    if inz is None or inz < 1: return None
    rev = (lambda i: c[i] < o[i] and c[i] < c[i - 1]) if up else (lambda i: c[i] > o[i] and c[i] > c[i - 1])
    trg = next((i for i in range(inz, len(df)) if rev(i)), None)
    if trg is None: return None
    stop = h[inz:trg + 1].max() if up else l[inz:trg + 1].min(); tgt = st[1]; res = None
    for i in range(trg + 1, len(df)):
        if (h[i] >= stop if up else l[i] <= stop): res = ('stop', i); break
        if (l[i] <= tgt if up else h[i] >= tgt): res = ('target', i); break
    return I, up, zlo, zhi, inz, trg, stop, tgt, res
for I0 in CANDS:
    if I0['tf'] != 'D' or I0['out'] != 'held': continue
    T_ = trigger(I0)
    if T_ and T_[-1] and T_[-1][0] == 'target': break
I, up, zlo, zhi, inz, trg, stop, tgt, res = T_; cand = (I['sym'], I['tf'], None)
sym, tf, _ = cand; df, st = I['df'], I['st']; c = df.close.values; h = df.high.values; l = df.low.values
a, b = st[0] - 12, res[1] + 6; d = df.iloc[a:b]; nb = len(d)
fig, ax = newfig(f'{sym} · Daily · Trigger inside the zone: a reversal candle, then entry with a tight stop')
fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.08)
candles(ax, d); ax.set_xlim(-1, nb + int(0.5 * nb)); style(ax); xticks(ax, d, 'D')
ax.add_patch(Rectangle((st[0] - a, zlo), nb - (st[0] - a), zhi - zlo, color=GOLD, alpha=0.18))
side = 'Sell' if up else 'Buy'
yr_ = ax.get_ylim()[1] - ax.get_ylim()[0]
items = sorted([(zhi, f'Cluster {fmt(zlo)}-{fmt(zhi)}', GOLD, st[0]), (c[trg], f'{side} {fmt(c[trg])} at the close', GOLD, trg),
                (stop, f'Stop {fmt(stop)} beyond the extreme', DN, trg), (tgt, f'Target {fmt(tgt)} (start of the leg)', UP, trg)])
ys = []
for it in items: ys.append(max(it[0], ys[-1] + 0.06 * yr_) if ys else it[0])
for (y, s_, col, x0), yl in zip(items, ys):
    if not s_.startswith('Cluster'): ax.plot([x0 - a, nb], [y, y], color=col, ls='--', lw=1.2)
    ax.plot([nb, nb + 0.8], [y, yl], color=col, lw=0.8); rl(ax, yl, s_, col, nb + 1)
ax.scatter([trg - a], [c[trg]], s=90, color=GOLD, zorder=12)
tag(ax, 'Reversal candle: closes ' + ('below' if up else 'above') + ' its open\nand ' + ('below' if up else 'above') + ' the prior close',
    (trg - a, c[trg]), (trg - a - 6, c[trg] + (0.15 if up else 0.25) * yr_), color=GOLD)
ax.scatter([res[1] - a], [tgt], s=90, color=UP, zorder=12)
save(fig, OUT + 'chart_trigger.png')
MF.append(dict(file='chart_trigger.png', sym=sym, tf=tf, side=side, entry=round(c[trg]), entry_bar=str(df.index[trg])[:10], stop=round(stop), target=round(tgt),
               result=res[0], result_bar=str(df.index[res[1]])[:10], zone=[round(zlo), round(zhi)]))
json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1)
for m in MF: print({k: v for k, v in m.items() if k != 'members'})
