"""Build every chart of chapter 08 (chart patterns): concept charts, schematics and the gallery + manifest.
Run: python3 make_ch08.py  (needs scan_patterns.py output regenerated in memory - it re-runs the scanners)."""
import sys, json
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch08_Chart_Patterns/charts')
from draw_patterns import *
import scan_patterns as SC
from gapview import gaps_in

OUT = '/home/claude/trade-data/research/course/v2/ch08_Chart_Patterns/charts/'
GAL = OUT + 'gallery/'

# ---------- candidates ----------
ALL = []
for nm, k in SC.DS.items():
    ALL += [x for x in SC.scan(nm, k) if x['kind'] not in ('bull_flag', 'bear_flag')] + SC.scan_flags(nm)
def pick(kind, ds, date):
    r = [c for c in ALL if c['kind'] == kind and c['ds'] == ds and c['date'].startswith(date)]
    assert r, (kind, ds, date)
    return r[0]

def bars_to(c):
    return (c['kres'] - c['bo']) if c.get('kres') else None

# ---------- swing structure chart ----------
def chart_swings():
    df = load('NIFTY_D'); a = df.index.get_loc(pd.Timestamp('2023-08-01')); b = df.index.get_loc(pd.Timestamp('2024-02-15'))
    d = df.iloc[a:b]; P = [p for p in zigzag(df, 2.2) if a <= p[0] < b]
    fig, ax = newfig('NIFTY · Daily · Swing structure: the base of every pattern')
    candles(ax, d); xt(ax, d); lo, hi = d.low.min(), d.high.max(); pad = (hi - lo) * 0.1
    ax.set_ylim(lo - pad, hi + pad); ax.set_xlim(-1, len(d) + 3); finish(fig)
    pl = Placer(fig, ax, d)
    xs = [p[0] - a for p in P]; ys = [p[1] for p in P]
    ax.plot(xs, ys, color=GOLD, lw=1.4, zorder=6, alpha=0.9)
    lastH = lastL = None
    for (i, v, t) in P:
        if t == 'H': lab = 'H' if lastH is None else ('HH' if v > lastH else 'LH'); lastH = v
        else: lab = 'L' if lastL is None else ('HL' if v > lastL else 'LL'); lastL = v
        col = UP if lab in ('HH', 'HL') else (DN if lab in ('LH', 'LL') else GOLD)
        pl.tag(lab, (i - a, v), prefer='up' if t == 'H' else 'down', color=col, levels=(0.05, 0.08, 0.11, 0.15))
    save(fig, OUT + 'chart_swings.png'); return pl.warn

# ---------- schematic panels ----------
def _sch_ax(ax, title):
    ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color(GRID)
    ax.set_title(title, color=TXT, fontsize=12, fontweight='bold', loc='left')
def chart_schematics():
    fig, axs = plt.subplots(3, 3, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    L = lambda ax, xs, ys, c=TXT, ls='-', lw=2.0: ax.plot(xs, ys, color=c, ls=ls, lw=lw)
    # bull flag
    ax = axs[0, 0]; _sch_ax(ax, 'Bull flag (continuation)')
    L(ax, [0, 2, 3, 3.6, 4.2, 4.8, 5.4, 7.5], [1, 5, 4.4, 4.8, 4.1, 4.5, 3.9, 7.6]); L(ax, [2, 5.4], [5.1, 4.5], BLUE, '--', 1.2); L(ax, [2.2, 5.6], [4.4, 3.8], BLUE, '--', 1.2)
    ax.annotate('', (0.8, 5), (0.8, 1), arrowprops=dict(arrowstyle='<->', color=GOLD)); ax.text(0.95, 3, 'pole', color=GOLD, fontsize=9)
    # bear flag
    ax = axs[0, 1]; _sch_ax(ax, 'Bear flag (continuation)')
    L(ax, [0, 2, 3, 3.6, 4.2, 4.8, 5.4, 7.5], [7, 3, 3.6, 3.2, 3.9, 3.5, 4.1, 0.4]); L(ax, [2, 5.4], [2.9, 3.5], BLUE, '--', 1.2); L(ax, [2.2, 5.6], [3.6, 4.2], BLUE, '--', 1.2)
    # ABCD
    ax = axs[0, 2]; _sch_ax(ax, 'ABCD (continuation)')
    L(ax, [0, 2.5, 4, 7], [0.5, 4.5, 2.5, 6.5]); L(ax, [2.5, 7.2], [4.5, 4.5], MUTE, ':', 1.0)
    for x, y, t in ((0, 0.5, 'A'), (2.5, 4.5, 'B'), (4, 2.5, 'C'), (7, 6.5, 'D')): ax.text(x, y + (0.5 if t in 'BD' else -0.9), t, color=GOLD, fontsize=11, fontweight='bold', ha='center')
    ax.set_ylim(-1, 7.6)
    # H&S
    ax = axs[1, 0]; _sch_ax(ax, 'Head & shoulders (reversal)')
    L(ax, [0, 1.2, 2, 3.2, 4.3, 5.4, 6.2, 7.5], [1, 4, 2.6, 5.6, 2.5, 3.9, 2.0, 0.2]); L(ax, [1.5, 7.3], [2.65, 2.35], BLUE, '-', 1.4)
    for x, y, t in ((1.2, 4.4, 'LS'), (3.2, 6.0, 'H'), (5.4, 4.3, 'RS')): ax.text(x, y, t, color=GOLD, fontsize=10, fontweight='bold', ha='center')
    ax.set_ylim(-0.3, 6.8)
    # Inverse H&S
    ax = axs[1, 1]; _sch_ax(ax, 'Inverse H&S (reversal)')
    L(ax, [0, 1.2, 2, 3.2, 4.3, 5.4, 6.2, 7.5], [6, 3, 4.4, 1.4, 4.5, 3.1, 5.0, 6.8]); L(ax, [1.5, 7.3], [4.35, 4.65], BLUE, '-', 1.4)
    for x, y, t in ((1.2, 2.3, 'LS'), (3.2, 0.6, 'H'), (5.4, 2.4, 'RS')): ax.text(x, y, t, color=GOLD, fontsize=10, fontweight='bold', ha='center')
    ax.set_ylim(0.1, 7.4)
    # Triangle
    ax = axs[1, 2]; _sch_ax(ax, 'Triangle (either side)')
    L(ax, [0, 1, 2.2, 3.2, 4.2, 5.0, 5.7, 7.5], [3, 6, 1.5, 5, 2.4, 4.3, 3.0, 6.8]); L(ax, [1, 6.2], [6.1, 3.9], BLUE, '--', 1.2); L(ax, [2.2, 6.2], [1.4, 3.5], BLUE, '--', 1.2)
    # Double top
    ax = axs[2, 0]; _sch_ax(ax, 'Double top (reversal)')
    L(ax, [0, 1.5, 3, 4.5, 5.6, 7.5], [1, 5.5, 3, 5.4, 2.6, 0.3]); L(ax, [1.2, 7.3], [3, 3], BLUE, '-', 1.4)
    # Double bottom
    ax = axs[2, 1]; _sch_ax(ax, 'Double bottom (reversal)')
    L(ax, [0, 1.5, 3, 4.5, 5.6, 7.5], [6, 1.5, 4, 1.6, 4.4, 6.7]); L(ax, [1.2, 7.3], [4, 4], BLUE, '-', 1.4)
    # Cup & handle
    ax = axs[2, 2]; _sch_ax(ax, 'Cup & handle (continuation)')
    xs = np.linspace(0, 5, 50); L(ax, xs, 5 - 3.6 * (1 - ((xs - 2.5) / 2.5) ** 2)); L(ax, [5, 5.6, 6.2, 7.5], [5, 4.2, 4.5, 6.8]); L(ax, [0, 7.3], [5.05, 5.05], BLUE, '--', 1.2)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.94, bottom=0.03, hspace=0.32, wspace=0.08)
    save(fig, OUT + 'chart_schematics.png')

def chart_measured():
    fig, axs = plt.subplots(1, 4, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Measured targets: the pattern height projected from the break', color=TXT, fontsize=12.5, fontweight='bold', x=0.02, ha='left')
    L = lambda ax, xs, ys, c=TXT, ls='-', lw=2.0: ax.plot(xs, ys, color=c, ls=ls, lw=lw)
    def arr(ax, x, y0, y1, t, col=GOLD):
        ax.annotate('', (x, y1), (x, y0), arrowprops=dict(arrowstyle='<->', color=col, lw=1.4)); ax.text(x + 0.2, (y0 + y1) / 2, t, color=col, fontsize=10.5, fontweight='bold', va='center')
    ax = axs[0]; _sch_ax(ax, 'Flag: pole length')
    L(ax, [0, 2, 2.6, 3.2, 3.8, 4.4, 6.5], [1, 5, 4.4, 4.8, 4.2, 5.2, 9.0]); arr(ax, 0.6, 1, 5, 'h'); arr(ax, 5.3, 5.2, 9.2, 'h')
    L(ax, [4.4, 7.4], [9.2, 9.2], UP, '--', 1.2); ax.text(4.0, 9.65, 'Target', color=UP, fontsize=10.5, fontweight='bold')
    ax = axs[1]; _sch_ax(ax, 'H&S: head to neckline')
    L(ax, [0, 1, 1.8, 3, 4, 5, 5.8, 7.5], [3, 6, 4.5, 8.5, 4.5, 6, 4.5, 0.6]); L(ax, [0.6, 7.5], [4.5, 4.5], BLUE, '-', 1.4)
    arr(ax, 3, 4.5, 8.5, 'h'); arr(ax, 6.4, 0.5, 4.5, 'h'); L(ax, [5.6, 7.6], [0.5, 0.5], DN, '--', 1.2); ax.text(4.1, 0.05, 'Target', color=DN, fontsize=10.5, fontweight='bold')
    ax = axs[2]; _sch_ax(ax, 'Triangle: widest part')
    L(ax, [0, 1.2, 2.4, 3.4, 4.4, 5.2, 7.2], [2, 7, 2.8, 6, 3.8, 5.0, 9.0]); L(ax, [1.2, 5.6], [7.1, 4.9], BLUE, '--', 1.2); L(ax, [0, 5.6], [2, 4.6], BLUE, '--', 1.2)
    arr(ax, 0.7, 2.3, 6.9, 'w'); arr(ax, 6.3, 4.9, 9.5, 'w'); L(ax, [5.2, 7.6], [9.5, 9.5], UP, '--', 1.2)
    ax = axs[3]; _sch_ax(ax, 'Double top: top to neckline')
    L(ax, [0, 1.5, 3, 4.5, 5.6, 7.5], [3, 8, 4.5, 8, 4.5, 0.6]); L(ax, [1, 7.5], [4.5, 4.5], BLUE, '-', 1.4)
    arr(ax, 3, 4.5, 8, 'h'); arr(ax, 6.4, 1.0, 4.5, 'h'); L(ax, [5.6, 7.6], [1.0, 1.0], DN, '--', 1.2)
    for a_ in axs: a_.set_ylim(-0.4, 10.4); a_.set_xlim(-0.4, 7.9)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.06)
    save(fig, OUT + 'chart_measured.png')

# ---------- gap charts ----------
def chart_gap(nm, s, e, labels, path, what, levels=()):
    df = load(nm); a = df.index.get_indexer([pd.Timestamp(s)], method='bfill')[0]; b = df.index.get_indexer([pd.Timestamp(e)], method='ffill')[0] + 1
    d = df.iloc[a:b]; fig, ax = newfig(f'{nm.split("_")[0]} · Daily · {what}'); candles(ax, d); xt(ax, d)
    lo, hi = d.low.min(), d.high.max(); lv = [y for y, _, _ in levels]; lo = min([lo] + lv); hi = max([hi] + lv); pad = (hi - lo) * 0.1
    ax.set_ylim(lo - pad, hi + pad); ax.set_xlim(-1, len(d) + max(10, len(d) * 0.18)); finish(fig); pl = Placer(fig, ax, d)
    G = {df.index[g['i']].strftime('%Y-%m-%d'): g for g in gaps_in(df, a, b, 0.2)}
    for dt, txt, col, pr in labels:
        g = G[dt]; x0 = g['i'] - a; x1 = (g['fill'] - a) if g['fill'] and g['fill'] < b else len(d)
        ax.add_patch(Rectangle((x0 - 0.5, g['lo']), x1 - x0 + 0.5, g['hi'] - g['lo'], fc=col, alpha=0.25, ec=col, lw=0.8, zorder=1))
        pl.block(x0 - 0.5, g['lo'], x0 + 1.5, g['hi'])
        pl.tag(txt, (x0 - 0.5, (g['lo'] + g['hi']) / 2), prefer=pr, color=col, levels=(0.08, 0.12, 0.16, 0.2, 0.25, 0.3, 0.36, 0.42, 0.5, 0.58))
    for (y, t, col) in levels:
        hline(ax, 0, len(d) + 1, y, col, '--', 1.1); rlabel(ax, y, t, col)
    save(fig, path); return pl.warn

# ---------- run ----------
if __name__ == '__main__':
    W = {}
    W['swings'] = chart_swings(); chart_schematics(); chart_measured()
    C = dict(
        bull_flag=pick('bull_flag', 'BANKNIFTY_15M', '2026-07-24'), bear_flag=pick('bear_flag', 'NIFTY_5M', '2026-09-01'),
        abcd=pick('abcd', 'BANKNIFTY_D', '2017-03-29'), rev_abcd=pick('rev_abcd', 'NIFTY_D', '2022-02-14'),
        hs=pick('hs_top', 'NIFTY_D', '2021-11-22'), inv_hs=pick('inv_hs', 'BANKNIFTY_D', '2025-10-06'),
        double_top=pick('double_top', 'NIFTY_D', '2026-01-09'), double_bottom=pick('double_bottom', 'BANKNIFTY_D', '2019-03-07'),
        cup=pick('cup_handle', 'NIFTY_W', '2022-11-04'), triangle=pick('triangle', 'NIFTY_D', '2016-05-25'),
        failure=pick('triangle', 'NIFTY_D', '2019-09-17'))
    T = dict(bull_flag='Bull flag: pole, flag, breakout', bear_flag='Bear flag: pole, flag, breakdown', abcd='ABCD: higher low at C, D = C + AB',
             rev_abcd='Reverse ABCD: lower high at C', hs='Head & shoulders top', inv_hs='Inverse head & shoulders', double_top='Double top (structure view)',
             double_bottom='Double bottom (structure view)', cup='Cup & handle', triangle='Contracting triangle', failure='Failed triangle break: price closes back through the stop')
    for k, c in C.items():
        W[k] = draw(c, OUT + f'chart_{k}.png', T[k], maxn=150 if k == 'cup' else 130)
    # trade plan on the daily bull flag
    tp = pick('bull_flag', 'BANKNIFTY_D', '2017-02-01')
    df = load(tp['ds']); entry = df.close.iloc[tp['bo']]
    W['trade'] = draw(tp, OUT + 'chart_trade.png', 'Trade plan on a bull flag: entry, stop, target', extra_levels=[(entry, f'Entry {entry:,.0f}', GOLD)])
    W['gaps'] = chart_gap('NIFTY_D', '2025-03-10', '2025-05-02', [('2025-04-07', 'Exhaustion gap (filled in 4 bars)', DN, 'down'), ('2025-04-11', 'Breakaway gap', UP, 'up'), ('2025-04-15', 'Runaway / measuring gap', UP, 'up')],
                          OUT + 'chart_gaps.png', 'Three kinds of gaps')
    # ---------- gallery ----------
    G = [  # (kind-label, candidate or gap-spec, file, caption builder)
        ('Bull flag', pick('bull_flag', 'BANKNIFTY_D', '2017-02-01')), ('Bull flag', pick('bull_flag', 'NIFTY_D', '2017-02-01')),
        ('Bull flag', pick('bull_flag', 'BANKNIFTY_D', '2021-02-15')),
        ('Bear flag', pick('bear_flag', 'BANKNIFTY_D', '2019-07-30')), ('Bear flag', pick('bear_flag', 'BANKNIFTY_1H', '2026-09-28')),
        ('ABCD', pick('abcd', 'NIFTY_D', '2018-07-10')), ('ABCD', pick('abcd', 'NIFTY_15M', '2026-09-17')),
        ('Reverse ABCD', pick('rev_abcd', 'BANKNIFTY_1H', '2026-09-08')),
        ('Head & shoulders', pick('hs_top', 'BANKNIFTY_W', '2020-02-28')), ('Head & shoulders', pick('hs_top', 'BANKNIFTY_1H', '2026-07-22')),
        ('Inverse H&S', pick('inv_hs', 'NIFTY_D', '2018-07-10')), ('Inverse H&S', pick('inv_hs', 'BANKNIFTY_W', '2019-11-08')),
        ('Double top', pick('double_top', 'BANKNIFTY_15M', '2026-09-24')), ('Double top', pick('double_top', 'BANKNIFTY_D', '2017-09-27')),
        ('Double bottom', pick('double_bottom', 'BANKNIFTY_W', '2022-08-12')), ('Double bottom', pick('double_bottom', 'NIFTY_15M', '2026-08-25')),
        ('Double bottom', pick('double_bottom', 'BANKNIFTY_D', '2020-08-26')),
        ('Triangle', pick('triangle', 'BANKNIFTY_15M', '2026-07-30')), ('Triangle', pick('triangle', 'NIFTY_D', '2016-09-26')),
    ]
    MR = {'held': 'टार्गेट गाठले', 'failed': 'स्टॉपपलीकडे क्लोज: पॅटर्न अयशस्वी'}
    man = []
    for lab, c in G:
        f = f"{lab.replace(' & ', '_').replace(' ', '_')}_{c['ds']}_{c['outcome']}_{c['date'][:10].replace('-', '')}.png"
        W[f] = draw(c, GAL + f, None)
        df = load(c['ds']); bt = bars_to(c)
        if c['outcome'] == 'held':
            cap = f"{SYM(c['ds'])} · {pd.Timestamp(c['date']).strftime('%d %b %Y')} · ब्रेकनंतर {bt} कँडलमध्ये मोजलेले टार्गेट (Measured target) {c['target']:,.0f} गाठले"
        else:
            cap = f"{SYM(c['ds'])} · {pd.Timestamp(c['date']).strftime('%d %b %Y')} · ब्रेकनंतर {bt} कँडलमध्ये भाव स्टॉप {c['stop']:,.0f} पलीकडे बंद झाला: पॅटर्न अयशस्वी (Failure)"
        man.append(dict(file=f, label=lab, tf=TF(c['ds']), date=c['date'][:16], symbol=SYM(c['ds']), outcome=c['outcome'],
                        badge_mr='टार्गेट गाठले (Held)' if c['outcome'] == 'held' else 'अयशस्वी (Failed)', caption_mr=cap,
                        breakout=round(float(df.close.iloc[c['bo']]), 1), target=round(float(c['target']), 1), stop=round(float(c['stop']), 1), bars_to_result=bt))
    # gap gallery items
    gspecs = [
        ('BANKNIFTY_D', '2020-02-12', '2020-04-03', [('2020-02-28', 'Breakaway gap', DN, 'down'), ('2020-03-06', 'Runaway gap', DN, 'down'), ('2020-03-12', 'Runaway gap', DN, 'down')],
         'Gap_BANKNIFTY_D_held_20200228.png', 'Down-trend gaps', 'held', 'BANKNIFTY · Feb-Mar 2020 · खाली ब्रेकअवे गॅप, नंतर दोन रनअवे गॅप; चार्टवरील काळात एकही गॅप भरला नाही (Unfilled)'),
        ('NIFTY_D', '2024-05-15', '2024-06-20', [('2024-06-03', 'Gap up filled next day', DN, 'up')],
         'Gap_NIFTY_D_failed_20240603.png', 'Gap that failed', 'failed', 'NIFTY · 03 Jun 2024 · मोठा वरचा गॅप दुसऱ्याच दिवशी पूर्ण भरला: अयशस्वी गॅप (Failed gap)'),
        ('BANKNIFTY_D', '2023-11-10', '2024-01-05', [('2023-12-04', 'Breakaway gap', UP, 'up')],
         'Gap_BANKNIFTY_D_held_20231204.png', 'Breakaway gap from a range', 'held', 'BANKNIFTY · 04 Dec 2023 · रेंजच्या वर ब्रेकअवे गॅप; चार्टवरील काळात भाव गॅपमध्ये परत आला नाही'),
    ]
    for nm, s, e, labs, f, what, oc, cap in gspecs:
        W[f] = chart_gap(nm, s, e, labs, GAL + f, what)
        man.append(dict(file=f, label='Gap', tf='Daily', date=s, symbol=nm.split('_')[0], outcome=oc,
                        badge_mr='गॅप टिकला (Held)' if oc == 'held' else 'गॅप भरला (Failed)', caption_mr=cap))
    json.dump(man, open(GAL + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
    # concept manifest
    cm = []
    for k, c in list(C.items()) + [('trade', tp)]:
        cm.append(dict(file=f'chart_{k}.png', kind=c['kind'], symbol=SYM(c['ds']), tf=TF(c['ds']), breakout_date=c['date'][:16], outcome=c['outcome'],
                       target=round(float(c['target']), 1), stop=round(float(c['stop']), 1), bars_to_result=bars_to(c)))
    json.dump(cm, open(OUT + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
    print({k: v for k, v in W.items() if v})
    print(len(man), 'gallery')
    for x in cm: print(x)
