"""Ch24 concept charts: timeframe ladder, trend structure, area confluence, correction vs impulse,
commitment candle schematics, plan/risk diagram, management diagram, routine flow, trade results."""
import sys; sys.path.insert(0, '.')
from tdlib import *
from matplotlib.patches import FancyBboxPatch
O = '/home/claude/trade-data/research/course/v2/ch24_Top_Down_Analysis/charts/'
def mini(ax, d, title, box=None):
    style(ax); candles(ax, d, w=0.62, lw=0.8); xt(ax, d, fmt='%d %b' if d.index[-1]-d.index[0] < pd.Timedelta(days=200) else '%b %y', n=4)
    ax.set_title(title, color=GOLD, fontsize=11.5, loc='left', fontweight='bold'); ax.tick_params(labelsize=8)
    if box is not None:
        i0 = d.index.searchsorted(pd.Timestamp(box[0])); i1 = d.index.searchsorted(pd.Timestamp(box[1])) - 1
        seg = d.iloc[i0:i1+1]; lo, hi = seg.low.min(), seg.high.max(); r = hi - lo
        ax.add_patch(Rectangle((i0-0.6, lo-0.08*r), i1-i0+1.2, r*1.16, fill=False, ec=GOLD, lw=1.6, ls='--', zorder=8))
# 1. timeframe ladder (NIFTY, Sep 2026 short)
fig, axs = plt.subplots(2, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
for a in axs.flat: a.set_facecolor(BG)
W = load('NIFTY', 'W'); D = load('NIFTY', 'D'); H = load('NIFTY', '1H'); M = load('NIFTY', '15M')
mini(axs[0, 0], W.loc['2025-06-01':'2026-09-25'], '1  Weekly', ('2026-07-20', '2026-09-26'))
mini(axs[0, 1], D.loc['2026-07-20':'2026-09-25'], '2  Daily', ('2026-09-14', '2026-09-26'))
mini(axs[1, 0], H.loc['2026-09-14':'2026-09-24 15:15'], '3  1 Hour', ('2026-09-21', '2026-09-23 15:16'))
mini(axs[1, 1], M.loc['2026-09-21':'2026-09-23 15:15'], '4  15 Min', None)
ring(axs[1, 1], M.loc['2026-09-21':'2026-09-23 15:15'].index.get_loc(pd.Timestamp('2026-09-22 10:30')), 23383)
fig.suptitle('NIFTY · W → D → 1H → 15M · the same move, zoomed step by step', color=TXT, fontsize=12, fontweight='bold', x=0.01, ha='left')
fig.subplots_adjust(bottom=0.1, top=0.9)
fig.text(0.01, 0.005, 'Book: weekly trend · daily pattern · intraday entry/exit.   Our method: W state → D trend → 1H areas → 15M pullback → 5M trigger.', color=GREY, fontsize=9.5)
save(fig, O + 'chart_tf_ladder.png')
# 2. trend structure (NIFTY daily, pivots labelled automatically)
d = load('NIFTY', 'D').loc['2026-05-25':'2026-10-13']; Hs, Ls = pivots(d, 4); tags = []; ph = pl_ = None
for i in sorted(Hs + Ls):
    if i in Hs:
        lab = 'H' if ph is None else ('HH' if d.high.iloc[i] > ph else 'LH'); ph = d.high.iloc[i]
        tags.append(dict(t=d.index[i], y=d.high.iloc[i], text=lab, col=UP if lab == 'HH' else DN if lab == 'LH' else GOLD))
    if i in Ls:
        lab = 'L' if pl_ is None else ('HL' if d.low.iloc[i] > pl_ else 'LL'); pl_ = d.low.iloc[i]
        tags.append(dict(t=d.index[i], y=d.low.iloc[i], text=lab, prefer='down', col=UP if lab == 'HL' else DN if lab == 'LL' else GOLD))
pts = sorted([(i, d.high.iloc[i]) for i in Hs] + [(i, d.low.iloc[i]) for i in Ls])
draw(dict(data=d, sym='NIFTY', tf='D', title='NIFTY · Daily · Step 1: label every swing - HH/HL = up, LH/LL = down', fmt='%d %b', tags=tags,
          lines=[((pts[k][0], pts[k][1]), (pts[k+1][0], pts[k+1][1]), GREY, ':') for k in range(len(pts)-1)], pad=3), O + 'chart_trend.png')
# 3. area confluence (BANKNIFTY daily 2025)
draw(dict(sym='BANKNIFTY', tf='D', start='2025-04-21', end='2025-06-27', title='BANKNIFTY · Daily · Step 2: tools that meet at one area = confluence (evidence)', fmt='%d %b',
          fib=dict(ta='2025-05-22', a=54577, tb='2025-06-09', b=57050, lv=[0.5, 0.618]),
          zones=[dict(t0='2025-06-04', lo=55408, hi=55807, col=UP, label='DBR demand 55,408–55,807')],
          levels=[dict(y=55876, col=GOLD, ls='--', label='Old resistance 55,876', t0='2025-05-26')],
          tags=[dict(t='2025-06-06', y=56695, text='Leg-out'), dict(t='2025-06-13', y=55149, text='Return into the cluster', prefer='down'),
                dict(t='2025-06-16', y=56000, text='Close back up'), dict(t='2025-06-26', y=57263, text='Target 57,050 hit', col=UP)],
          rings=[('2025-06-16', 55945)]), O + 'chart_area.png')
# 4. impulse vs correction (NIFTY 1H) with RSI
draw(dict(sym='NIFTY', tf='1H', start='2026-07-14', end='2026-07-29 15:15', title='NIFTY · 1 Hour · Step 3: correction bars are small and overlapping', fmt='%d %b', rsi=True,
          lines=[(('2026-07-17 10:15', 24367), ('2026-07-24 09:15', 23660), GREY, '--')],
          tags=[dict(t='2026-07-15 11:15', y=24250, text='Impulse up: big bars'), dict(t='2026-07-21 12:15', y=24136, text='Correction: overlapping bars', prefer='down'),
                dict(t='2026-07-24 09:15', y=23606, text='Low 23,606 (near Fib 61.8%)', prefer='down'), dict(t='2026-07-29 09:15', y=24284, text='Trend resumes')],
          rsi_tags=[('2026-07-21 12:15', 78, 'RSI: smaller swings in the correction')]), O + 'chart_correction.png')
# 5. commitment candle schematics
fig, ax = newfig('Book trigger forms at the area - bullish shown, bearish is the mirror'); ax.axis('off'); ax.set_xlim(0, 40); ax.set_ylim(0, 20)
def c(x, o, h, l, cl, col=None):
    col = col or (UP if cl >= o else DN); ax.plot([x, x], [l, h], color=col, lw=2); ax.add_patch(Rectangle((x-0.45, min(o, cl)), 0.9, max(abs(cl-o), 0.15), color=col, zorder=3))
groups = [('Engulfing', [(10, 11, 8.6, 8.8), (8.7, 11.8, 8.4, 11.6)], 'Body covers the\nprevious body'),
          ('Rejection wick', [(10.5, 10.8, 8.5, 9), (9.2, 10.4, 6.4, 10.2)], 'Long lower wick,\nclose near high'),
          ('Inside-bar break', [(8.8, 11.6, 8.4, 11.2), (10.6, 10.9, 9.6, 9.9), (10, 12.4, 9.8, 12.2)], 'Break of the small\ninside bar')]
for g, (name, cs, txt) in enumerate(groups):
    x0 = 6.7 + g*12.5
    ax.add_patch(FancyBboxPatch((x0-1.6, 4.2), 8.2, 12.6, boxstyle='round,pad=0.2', fc='#14243B', ec=GRID, lw=1))
    ax.add_patch(Rectangle((x0-1.2, 5.4), 7.4, 2.0, color=UP, alpha=0.15)); ax.text(x0+2.5, 6.4, 'area', color=UP, fontsize=10, ha='center', va='center')
    for k, (o, h, l, cl) in enumerate(cs): c(x0+1.2+k*1.7, o, h, l, cl)
    ax.plot([x0+1.2+(len(cs)-1)*1.7], [cs[-1][3]], 'o', ms=20, mfc='none', mec=GOLD, mew=2)
    ax.text(x0+2.5, 15.6, name, color=GOLD, fontsize=13, fontweight='bold', ha='center')
    ax.text(x0+2.5, 2.8, txt, color=TXT, fontsize=11, ha='center', va='center')
ax.text(20, 0.6, 'Books: act only after the candle CLOSES. Our entry conditions: chapter 26.', color=TXT, fontsize=11.5, ha='center', fontweight='bold')
save(fig, O + 'chart_triggers.png')
# 6. plan / risk diagram
fig, ax = newfig('Step 5 · The plan before the order: entry, stop, target, size'); style(ax); ax.set_xlim(0, 30); ax.set_ylim(97, 106.5); ax.set_yticks([]); ax.set_xticks([])
xs = np.arange(0, 18); ys = [104, 103.6, 103, 102.4, 101.6, 100.9, 100.4, 100.1, 99.7, 99.9, 99.6, 99.8, 100.6, 101.2, 101.8, 102.6, 103.4, 104.4]
ax.plot(xs, ys, color=TXT, lw=2)
ax.add_patch(Rectangle((-1, 99.2), 31, 1.0, color=UP, alpha=0.15)); ax.text(0.3, 99.45, 'Area (demand)', color=UP, fontsize=11, fontweight='bold')
for y, lab, col, ls in [(100.6, 'Entry  (conditions: chapter 26)', GOLD, '-'), (98.9, 'Stop-loss  (beyond the area = idea is wrong)', DN, '--'), (104.0, 'Target  (next opposing area)', UP, '--')]:
    ax.plot([12, 29], [y, y], color=col, lw=1.8, ls=ls); ax.text(19, y+(-0.42 if col == DN else 0.22), lab, color=col, fontsize=11.5, fontweight='bold')
ax.annotate('', (13.5, 98.9), (13.5, 100.6), arrowprops=dict(arrowstyle='<->', color=DN, lw=1.5)); ax.text(13.8, 99.75, '1R = risk', color=DN, fontsize=11, fontweight='bold')
ax.annotate('', (13.5, 104.0), (13.5, 100.6), arrowprops=dict(arrowstyle='<->', color=UP, lw=1.5)); ax.text(13.2, 102.3, 'Reward', ha='right', color=UP, fontsize=11, fontweight='bold')
ax.text(0.4, 105.9, 'Lots = (Capital × Risk %) ÷ (Stop points × Lot size)', color=GOLD, fontsize=12.5, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.4', fc=BG, ec=GOLD))
ax.text(0.4, 97.5, 'Example: ₹40,00,000 × 1% = ₹40,000;  stop 237 pts × 65 = ₹15,405 per lot  →  2 lots (₹30,810)', color=TXT, fontsize=11)
save(fig, O + 'chart_plan.png')
# 7. management diagram
fig, ax = newfig('Managing the trade: the books\' method (partial at T1, stop to entry)'); style(ax); ax.set_xlim(0, 32); ax.set_ylim(97, 107); ax.set_yticks([]); ax.set_xticks([])
xs = np.arange(0, 30); ys = [100, 100.3, 100.1, 100.6, 101.2, 101, 101.7, 102.4, 102.1, 102.9, 103.3, 103.0, 102.6, 103.4, 104.1, 104.5, 104.2, 104.9, 105.3, 105.1, 104.6, 104.9, 105.6, 106.0, 105.7, 105.2, 104.8, 104.6, 104.2, 103.9]
ax.plot(xs, ys, color=TXT, lw=2)
steps = [(0, 9, 98.8, 'Initial stop (1R)', DN), (9, 30, 100.0, 'After T1: stop to entry', GOLD)]
for a, b, y, t, col in steps: ax.plot([a, b], [y, y], color=col, lw=2, ls='--'); ax.text(a+0.3, y-0.45, t, color=col, fontsize=11, fontweight='bold')
for x, y, t in [(10, 103.3, 'T1: book part'), (23, 106.0, 'T2: book rest')]:
    ax.plot([x], [y], 'o', ms=18, mfc='none', mec=UP, mew=2); ax.text(x, y+0.6, t, color=UP, fontsize=11, fontweight='bold', ha='center')
ax.plot([0, 30], [100, 100], color=GREY, lw=0.8, ls=':'); ax.text(26.2, 100.25, 'Entry', color=GREY, fontsize=10.5)
ax.text(0.4, 106.3, 'Never widen the stop  ·  never add to a loser', color=GOLD, fontsize=12, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.4', fc=BG, ec=GOLD))
ax.text(0.4, 97.4, 'Our method: exit only on a real break (not a false break); spread target 60-80% of premium; exits = dashboard settings.', color=GREY, fontsize=10.5)
save(fig, O + 'chart_manage.png')
# 8. routine flow
fig, ax = newfig('The top-down routine: four questions, one order'); ax.axis('off'); ax.set_xlim(0, 44); ax.set_ylim(0, 20)
boxes = [('WEEKLY', 'Market state?', 'HH-HL / LH-LL\nmajor areas'), ('DAILY', 'Trend and the\nnext area?', 'zone + S/R;\nFib = measuring tool'),
         ('1H / 15M', 'Areas (1H) and the\npullback (15M)', 'our method; book:\nintraday for timing'), ('ENTRY', 'Entry conditions', 'chapter 26')]
cols = [BLUE, VIO, GOLD, UP]
for k, (h, q, a) in enumerate(boxes):
    x = 1 + k*11
    ax.add_patch(FancyBboxPatch((x, 4), 8.6, 12, boxstyle='round,pad=0.3', fc='#14243B', ec=cols[k], lw=2))
    ax.text(x+4.3, 14.3, h, color=cols[k], fontsize=15, fontweight='bold', ha='center')
    ax.text(x+4.3, 10.6, q, color=TXT, fontsize=12.5, fontweight='bold', ha='center', va='center')
    ax.text(x+4.3, 6.4, a, color=GREY, fontsize=11, ha='center', va='center')
    if k < 3: ax.annotate('', (x+10.7, 10), (x+8.95, 10), arrowprops=dict(arrowstyle='-|>', color=GOLD, lw=2.2, mutation_scale=20))
ax.text(22, 1.6, 'Any answer "no"  →  no trade. Go back up one timeframe and wait.', color=DN, fontsize=12.5, fontweight='bold', ha='center')
save(fig, O + 'chart_routine.png')
# 9. results of the four worked trades
fig, ax = newfig('The four worked trades in R (risk units): one loss, three wins'); style(ax)
names = ['T1 BANKNIFTY\nlong', 'T2 NIFTY\nlong', 'T3 NIFTY\nshort', 'T4 BANKNIFTY\nshort']; import json; R = [t['R'] for t in json.load(open(O + 'facts_v2.json'))['trades']]
ax.bar(range(4), R, color=[UP if r > 0 else DN for r in R], width=0.55)
for i, r in enumerate(R): ax.text(i, r/2, f'{r:+.1f}R', color=BG, fontsize=14, fontweight='bold', ha='center', va='center')
cum = np.cumsum(R); ax.plot(range(4), cum, color=GOLD, lw=2, marker='o'); ax.text(3.32, cum[-1], f'Total {cum[-1]:+.1f}R', color=GOLD, fontsize=12, fontweight='bold', va='center')
ax.axhline(0, color=GREY, lw=1); ax.set_xticks(range(4)); ax.set_xticklabels(names, fontsize=10.5); ax.set_xlim(-0.6, 4.2); ax.set_ylim(-1.6, 6.8)
ax.text(-0.5, 6.3, 'Gold line = running total. A 1R loss is a normal business cost.', color=GOLD, fontsize=11.5, fontweight='bold')
save(fig, O + 'chart_results.png')
print('done')
