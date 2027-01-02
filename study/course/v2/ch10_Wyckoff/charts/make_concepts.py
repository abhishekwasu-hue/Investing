"""Chapter 10 concept charts from real NIFTY futures data (volume) - one teaching point per chart."""
from wylib import *

N = load_csv('NIFTY_FUT_D.csv'); NW = weekly(N)
G = dict(gold=True); RED, GRN = DN, UP


def v(d, t, k, win=3):
    i = snap(d, t, k, win); return float(d.high.iloc[i] if k == 'H' else d.low.iloc[i])


def effort_result():
    print(wchart('chart_effort_result.png', N, '2020-02-24', '2020-04-24', 'NIFTY FUT · Daily · Effort (volume) vs Result (price), March 2020',
                 [('Huge effort, close far off the low', '2020-03-13', 'L', dict(exact=True, gold=True)),
                  ('New low on LESS effort', '2020-03-24', 'L', dict(exact=True)),
                  ('Low-volume narrow test', '2020-04-03', 'L', dict(exact=True)),
                  ('Wide drop on rising volume = harmony', '2020-03-12', 'H', dict(exact=True))], [], [], tagfs=8.5,
                 note='13 Mar 2020: read here as PS (structure); Chapter 9 VSA reads the same bar as selling climax'))


def phase_a():
    sc, ar = v(N, '2022-06-20', 'L'), v(N, '2022-06-27', 'H')
    print(wchart('chart_phaseA.png', N, '2022-05-27', '2022-07-08', 'NIFTY FUT · Daily · Phase A: the fall is stopped (June 2022)',
                 [('PS', '2022-06-13', 'L', dict(exact=True)), ('SC', '2022-06-16', 'L', dict(exact=True, gold=True)), ('AR', '2022-06-27', 'H'), ('ST', '2022-07-01', 'L')],
                 [(ar, '2022-06-16', None, RED, f'AR high = range top {fmt(ar)}'), (sc, '2022-06-16', None, GRN, f'SC area low = range bottom {fmt(sc)}')],
                 [('A', '2022-06-13', '2022-07-01')]))


def phase_b():
    hi, lo = v(N, '2021-02-24', 'H'), v(N, '2021-02-26', 'L')
    print(wchart('chart_phaseB.png', N, '2021-02-01', '2021-04-20', 'NIFTY FUT · Daily · Phase B: building the cause inside the range (2021)',
                 [('BC', '2021-02-16', 'H', dict(exact=True)), ('AR', '2021-02-26', 'L', dict(exact=True)), ('UA', '2021-03-12', 'H', dict(exact=True)),
                  ('ST as SOW', '2021-03-25', 'L', dict(exact=True)), ('ST', '2021-04-12', 'L', dict(exact=True))],
                 [(15375, '2021-02-16', None, RED, 'Phase B highs 15,375'), (lo, '2021-02-16', None, GRN, f'AR low {fmt(lo)}')],
                 [('A', '2021-02-16', '2021-03-03'), ('B', '2021-03-04', '2021-04-16')]))


def spring_real():
    lo = 14261
    print(wchart('chart_spring_real.png', N, '2021-03-15', '2021-05-31', 'NIFTY FUT · Daily · Phase C: Spring below the range lows (April 2021)',
                 [('Range low', '2021-03-25', 'L', dict(exact=True)), ('Spring', '2021-04-22', 'L', dict(exact=True, gold=True)),
                  ('SOS', '2021-04-29', 'H', dict(exact=True)), ('LPS', '2021-05-03', 'L', dict(exact=True)), ('LPS', '2021-05-14', 'L', dict(exact=True)),
                  ('Markup', '2021-05-31', 'H', dict(exact=True, vr=False))],
                 [(15045, '2021-03-15', None, RED, 'Range top 15,045'), (lo, '2021-03-15', None, GRN, f'Range low {fmt(lo)}')],
                 [('B', '2021-03-15', '2021-04-16'), ('C', '2021-04-19', '2021-04-23'), ('D', '2021-04-26', '2021-05-21'), ('E', '2021-05-24', '2021-05-31')]))


def sos_lps():
    cr = v(N, '2019-08-09', 'H')
    print(wchart('chart_sos_bu.png', N, '2019-08-26', '2019-11-08', 'NIFTY FUT · Daily · Phase D: SOS jumps the Creek, BU tests it (2019)',
                 [('Test (Phase C)', '2019-09-19', 'L', dict(exact=True)), ('SOS bar', '2019-09-20', 'H', dict(exact=True, gold=True)),
                  ('BU / LPS', '2019-10-09', 'L', dict(exact=True)), ('Markup (Phase E)', '2019-11-06', 'H', dict(exact=True, vr=False))],
                 [(cr, '2019-08-26', None, RED, f'Creek {fmt(cr)}')],
                 [('C', '2019-09-16', '2019-09-19'), ('D', '2019-09-20', '2019-10-09'), ('E', '2019-10-10', '2019-11-08')]))


def trade_real():
    d = N; a, b = '2022-06-08', '2022-08-05'
    sc, cr = v(N, '2022-06-20', 'L'), v(N, '2022-06-27', 'H')
    entry = float(N.loc['2022-07-15'].close); stop = 15840.0; tgt = cr + (cr - sc)
    hit = N['2022-07-15':][N['2022-07-15':].high >= tgt].index[0]
    out = wchart('chart_trade_real.png', N, a, b, 'NIFTY FUT · Daily · Trade plan on the back-up (BU) after an SOS (2022)',
                 [('SC', '2022-06-16', 'L', dict(exact=True)), ('SOS', '2022-07-07', 'H', dict(exact=True)), ('BU / LPS', '2022-07-14', 'L', dict(exact=True, gold=True)),
                  ('Target hit', str(hit.date()), 'H', dict(exact=True, vr=False))],
                 [(tgt, '2022-07-14', None, UP, f'Target {fmt(tgt)} (1:1 range)'), (cr, '2022-06-16', None, RED, f'Creek {fmt(cr)}'),
                  (entry, '2022-07-15', None, GOLD, f'Entry {fmt(entry)}'), (stop, '2022-07-14', None, DN, f'Stop {fmt(stop)} (below BU low)'), (sc, '2022-06-16', '2022-07-08', GRN, f'SC area low {fmt(sc)}')],
                 [], vol=True)
    print(out, 'entry', entry, 'stop', stop, 'risk', entry - stop, 'tgt', tgt, 'reward', tgt - entry, 'R', round((tgt - entry) / (entry - stop), 2), 'hit', hit.date())


LPS_DATE = '2019-10-09'   # BU / LPS of the 2019 range (chart_sos_bu)


def pnf():
    """1-box point & figure from daily closes, box 50, Jul-Nov 2019, with the Wyckoff horizontal count."""
    x = N['2019-07-20':'2019-11-15']; box = 50
    c = x.close.values; t = x.index
    cols = []; lvl = np.floor(c[0] / box); cur = None
    for i in range(1, len(c)):
        bb = np.floor(c[i] / box)
        if cur is None:
            if bb != lvl: cur = [1 if bb > lvl else -1, lvl + (1 if bb > lvl else -1), bb, t[i]]
            continue
        if cur[0] == 1:
            if bb > cur[2]: cur[2] = bb
            elif bb <= cur[2] - 1: cols.append(cur); cur = [-1, cur[2] - 1, bb, t[i]]
        else:
            if bb < cur[2]: cur[2] = bb
            elif bb >= cur[2] + 1: cols.append(cur); cur = [1, cur[2] + 1, bb, t[i]]
    cols.append(cur)
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_title('NIFTY FUT · Point & Figure (1-box, box 50 = chart setting, daily closes) · Wyckoff count, Aug-Nov 2019', color=TXT, fontsize=12, loc='left', fontweight='bold')
    for k, (dr, s0, s1, t0) in enumerate(cols):
        lo_, hi_ = sorted([s0, s1])
        for bx in np.arange(lo_, hi_ + 1):
            y = bx * box + box / 2
            if dr == 1: ax.text(k, y, 'X', color=UP, fontsize=9, ha='center', va='center', fontweight='bold')
            else: ax.text(k, y, 'O', color=DN, fontsize=9, ha='center', va='center', fontweight='bold')
    i0 = [k for k, cc in enumerate(cols) if cc[3] >= pd.Timestamp('2019-08-01')][0]
    i1 = [k for k, cc in enumerate(cols) if cc[3] >= pd.Timestamp(LPS_DATE)][0]
    ncol = i1 - i0 + 1; base = 10700; tgt = base + ncol * box
    yl = 10850 + box / 2
    ax.plot([i0 - 0.4, i1 + 0.4], [yl, yl], color=GOLD, lw=2)
    ax.text((i0 + i1) / 2, 10540, f'Count: {ncol} columns (SC area to LPS)  x  box {box}  =  {ncol*box} points',
            color=GOLD, fontsize=10.5, fontweight='bold', ha='center', bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=GOLD))
    ax.plot([i1 + 0.6, len(cols) + 0.5], [tgt, tgt], color=UP, lw=1.4, ls='--')
    ax.text(len(cols) + 0.6, tgt, f'Projection {fmt(base)} + {ncol*box} = {fmt(tgt)}', color=UP, fontsize=9.5, fontweight='bold', va='center')
    ax.annotate('', (i1 + 1.2, tgt), (i1 + 1.2, base + box / 2), arrowprops=dict(arrowstyle='->', color=UP, lw=1.5))
    ax.text(i1 + 0.6, base - 40, 'Phase C low 10,700', color=TXT, fontsize=9, ha='left', va='top')
    hit = [k for k, cc in enumerate(cols) if cc[0] == 1 and max(cc[1], cc[2]) * box >= tgt]
    if hit:
        ax.text(hit[0], tgt + 140, 'reached', color=UP, fontsize=9.5, fontweight='bold', ha='center')
    ax.set_xlim(-1, len(cols) + 7); ax.set_ylim(10420, 12150)
    style(ax); ax.set_xticks([k for k in range(0, len(cols), 4)]); ax.set_xticklabels([cols[k][3].strftime('%d %b') for k in range(0, len(cols), 4)])
    ax.text(0.01, 0.97, 'X = rising column, O = falling column; a new column starts when price reverses by one box', transform=ax.transAxes,
            color=SLATE, fontsize=8.5, va='top')
    fig.subplots_adjust(left=0.02, right=0.93, top=0.94, bottom=0.06)
    fig.savefig(HERE + 'chart_pnf.png', facecolor=BG); plt.close(fig)
    print('pnf cols', ncol, 'target', tgt, 'hit col', hit[:1], cols[hit[0]][3] if hit else None)
    return dict(cols=ncol, box=box, base=base, count=ncol * box, target=tgt, reached=str(cols[hit[0]][3].date()) if hit else None, lps=LPS_DATE)


def mtf():
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    ax1 = fig.add_axes([0.02, 0.08, 0.40, 0.82]); ax2 = fig.add_axes([0.47, 0.08, 0.46, 0.82])
    w = NW['2022-10-01':'2024-03-29']; d = N['2023-07-03':'2023-09-20']
    for ax, x, t in [(ax1, w, 'Weekly: the bigger trend is UP'), (ax2, d, 'Daily: a reaccumulation inside it')]:
        ax.set_facecolor(BG); candles(ax, x, 0, w=0.6, lw=0.9); style(ax)
        ax.set_title(t, color=TXT, fontsize=11, loc='left', fontweight='bold')
        tk = list(range(0, len(x), max(1, len(x) // 5))); ax.set_xticks(tk); ax.set_xticklabels([x.index[i].strftime('%b %y' if ax is ax1 else '%d %b') for i in tk])
        ax.set_xlim(-1, len(x) + 1)
    fig.suptitle('NIFTY FUT · Weekly + Daily · Read the higher timeframe first', color=TXT, fontsize=12, x=0.02, ha='left', fontweight='bold', y=0.985)
    i0 = w.index.get_indexer([pd.Timestamp('2023-07-07')], method='nearest')[0]; i1 = w.index.get_indexer([pd.Timestamp('2023-09-22')], method='nearest')[0]
    ax1.add_patch(Rectangle((i0 - 0.5, 19150), i1 - i0 + 1, 1200, fill=False, ec=GOLD, lw=1.6))
    ax1.text((i0 + i1) / 2, 20450, 'daily window', color=GOLD, fontsize=9, ha='center', va='bottom', fontweight='bold')
    j = w.index.get_indexer([pd.Timestamp('2023-03-17')], method='nearest')[0]
    ax1.annotate('Mar 2023\naccumulation', (j, w.low.iloc[j]), (j + 4, w.low.iloc[j] - 900), color=GOLD, fontsize=9, fontweight='bold', ha='center',
                 arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.8))
    ax1.set_ylim(w.low.min() - 1400, w.high.max() + 500)
    lvl_hi, lvl_lo = 19982, 19390
    ax2.plot([12, len(d)], [lvl_hi, lvl_hi], color=DN, ls='--', lw=1.2); ax2.plot([12, len(d)], [lvl_lo, lvl_lo], color=UP, ls='--', lw=1.2)
    k = d.index.get_indexer([pd.Timestamp('2023-08-25')])[0]
    ax2.add_patch(matplotlib.patches.Ellipse((k, d.low.iloc[k]), 2.2, 60, fill=False, ec=GOLD, lw=1.6))
    ax2.annotate('Spring: buy with the\nweekly trend', (k, d.low.iloc[k] - 20), (k - 14, d.low.iloc[k] - 120), color=GOLD, fontsize=9, fontweight='bold', ha='center',
                 arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.8))
    ax2.set_ylim(d.low.min() - 250, d.high.max() + 100)
    fig.savefig(HERE + 'chart_mtf.png', facecolor=BG); plt.close(fig)


if __name__ == '__main__':
    effort_result(); phase_a(); phase_b(); spring_real(); sos_lps(); trade_real(); pnf(); mtf()
