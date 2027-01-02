"""Chapter 23 (Plan, journal, practice) charts. The sample journal = the 158-trade test set (NIFTY + BANKNIFTY Daily,
pa_style.find_setups, 3-bar trailing exit), the same set used in chapters 21-22. Tags are computed from data, not invented."""
import sys, json
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from e_pa_style import *
OUT = '/home/claude/trade-data/research/course/v2/ch23_Plan_Journal/charts/'
fm = lambda v: f'{v:,.0f}'
DATA = {s: load(s, 'D') for s in ('NIFTY', 'BANKNIFTY')}
WK = {s: load(s, 'W') for s in ('NIFTY', 'BANKNIFTY')}


def weekly_side(sym, t):
    W = WK[sym]; sh, sl = pivots(W, 2); wi = W.index.searchsorted(t) - 1
    SH = [i for i in sh if i + 2 <= wi]; SL = [i for i in sl if i + 2 <= wi]
    if len(SH) < 2 or len(SL) < 2: return 'mixed'
    h, l = W.high.values, W.low.values
    if h[SH[-1]] > h[SH[-2]] and l[SL[-1]] > l[SL[-2]]: return 'up'
    if h[SH[-1]] < h[SH[-2]] and l[SL[-1]] < l[SL[-2]]: return 'down'
    return 'mixed'


def build_journal():
    rows = []
    for sym, df in DATA.items():
        for s in find_setups(df, k=3):
            r = manage(df, s, 'nbar'); t = df.index[s['t']]; wk = weekly_side(sym, t)
            al = 'with' if (wk, s['side']) in (('up', 'long'), ('down', 'short')) else ('against' if wk != 'mixed' else 'mixed')
            tags = []
            if r['exitR'] < -1.05: tags.append('Gap through stop')
            tags.append(('WIDE', s['R'] / s['atr']))
            if al == 'against': tags.append('Against weekly structure')
            if -0.05 <= r['exitR'] <= 0.3 and r['reason'] == 'stop': tags.append('Trail gave back')
            rows.append(dict(sym=sym, date=t, side=s['side'], entry=s['entry'], stop=s['stop'], risk=s['R'], exit=r['exit_px'],
                             exit_date=df.index[r['exit_i']], R=r['exitR'], bars=r['exit_i'] - s['t'], weekly=al, tags=tags, s=s, r=r))
    J = pd.DataFrame(rows).sort_values('date').reset_index(drop=True); J['n'] = np.arange(1, len(J) + 1)
    # v2 (J16 REPLACE-NUMBER): 'wide stop' = wider than the median stop of the set itself (in ATR), no fixed threshold
    w = np.array([[x[1] for x in t if isinstance(x, tuple)][0] for t in J.tags]); med = np.median(w)
    J['tags'] = [[x for x in t if not isinstance(x, tuple)] + (['Wide stop (vs set)'] if wv > med else []) for t, wv in zip(J.tags, w)]
    J.attrs['wide_median_atr'] = float(med)
    return J


J = build_journal()


def stats(v):
    v = np.asarray(v); w = v[v > 0.05]; lo = v[v < -0.05]
    eq = np.cumsum(v); pk = np.maximum.accumulate(np.concatenate([[0], eq]))[1:]
    return dict(n=len(v), win=(v > 0.05).mean() * 100 if len(v) else 0, avg=v.mean() if len(v) else 0, avgw=w.mean() if len(w) else 0,
                avgl=lo.mean() if len(lo) else 0, dd=(eq - pk).min() if len(v) else 0, total=v.sum())


# ---------- j01 hand backtest on a chart ----------
def j01():
    df = DATA['NIFTY']; a = df.index.searchsorted(pd.Timestamp('2023-01-01')); b = df.index.searchsorted(pd.Timestamp('2024-01-01'))
    d = df.iloc[a:b]
    fig, ax = newfig('NIFTY · Daily · 2023 · Backtest by hand: every setup numbered, entry and exit marked')
    fig.subplots_adjust(left=0.07, right=0.97, top=0.92, bottom=0.08)
    candles(ax, d, w=0.6, lw=0.8); style(ax)
    lo, hi = d.low.min(), d.high.max(); yr = hi - lo; ax.set_ylim(lo - 0.12 * yr, hi + 0.12 * yr); ax.set_xlim(-2, len(d) + 1)
    sub = J[(J.sym == 'NIFTY') & (J.date >= d.index[0]) & (J.date < d.index[-1])]
    yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    for k, (_, x) in enumerate(sub.iterrows()):
        s, r = x.s, x.r; t = s['t'] - a; ex = min(r['exit_i'] - a, len(d) - 1)
        L = s['side'] == 'long'; col = UP if x.R > 0.05 else (GREY if x.R > -0.05 else DN)
        ax.plot([t, ex], [s['entry'], r['exit_px']], color=col, lw=1.6, ls='--', zorder=6)
        circle(ax, t, s['entry'], GOLD, 180); ax.scatter([ex], [r['exit_px']], marker='s', color=col, s=50, zorder=8)
        yl = s['entry'] + (-0.09 if L else 0.09) * yr
        ax.text(t, yl, f'{k + 1}', color=BG, fontsize=10.5, fontweight='bold', ha='center', va='center', zorder=10,
                bbox=dict(boxstyle='circle,pad=0.25', fc=GOLD, ec=GOLD))
        ax.text(ex + 0.6, r['exit_px'], f'{x.R:+.1f}R', color=col, fontsize=10, fontweight='bold', va='center', zorder=10,
                bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=col, lw=0.7))
    xt(ax, d, 'D', n=8)
    fig.text(0.07, 0.015, 'Entries = example detector (entry rule ours). Results before costs.', color=GREY, fontsize=10)
    legend_box(ax, [('Gold circle = entry (example detector)', GOLD), ('Square = exit (3-bar trailing stop)', TXT),
                    (f'{len(sub)} trades in the year: {(sub.R > 0.05).sum()} won, {(sub.R < -0.05).sum()} lost, total {sub.R.sum():+.1f}R', GOLD)], fs=10)
    save(fig, OUT + 'j01_hand_backtest.png')
    return dict(n=len(sub), won=int((sub.R > 0.05).sum()), lost=int((sub.R < -0.05).sum()), total=float(sub.R.sum()))


# ---------- j02 journal sample table ----------
def j02():
    sub = J[J.date >= pd.Timestamp('2023-01-01')].head(12)
    cols = ['#', 'Date', 'Market', 'Side', 'Entry', 'Stop', '1R pts', 'Exit', 'Bars', 'Result', 'Tags']
    rows = []
    for _, x in sub.iterrows():
        rows.append([str(x.n), x.date.strftime('%d %b %y'), x.sym, x.side, fm(x.entry), fm(x.stop), fm(x.risk), fm(x.exit), str(x.bars),
                     f'{x.R:+.1f}R', ', '.join(x.tags) if x.tags else '-'])
    fig, ax = newfig('Sample journal · real trades from the test set (NIFTY + BANKNIFTY Daily) · before costs')
    fig.subplots_adjust(left=0.01, right=0.99, top=0.92, bottom=0.02); ax.axis('off')
    tb = ax.table(cellText=rows, colLabels=cols, loc='upper center', cellLoc='center',
                  colWidths=[0.04, 0.09, 0.1, 0.06, 0.08, 0.08, 0.07, 0.08, 0.05, 0.07, 0.28])
    tb.auto_set_font_size(False); tb.set_fontsize(9.6); tb.scale(1, 2.35)
    for (i, j), c in tb.get_celld().items():
        c.set_edgecolor(GRID); c.set_facecolor('#16243A' if i % 2 else BG); c.get_text().set_color(TXT)
        if i == 0: c.set_facecolor('#22324A'); c.get_text().set_color(GOLD); c.get_text().set_fontweight('bold')
        elif j == 9:
            v = float(rows[i - 1][9][:-1]); c.get_text().set_color(UP if v > 0.05 else (DN if v < -0.05 else GREY)); c.get_text().set_fontweight('bold')
        if j == 10 and i > 0: c.get_text().set_fontsize(8.6)
    save(fig, OUT + 'j02_journal_sample.png')
    return dict(n=len(sub), won=int((sub.R > 0.05).sum()), best=float(sub.R.max()), share_best=float(sub.R.max() / sub.R[sub.R > 0].sum()))


# ---------- j03 R distribution ----------
def j03():
    v = J.R.values; st = stats(v)
    fig, ax = newfig('NIFTY + BANKNIFTY · Daily · 158 trades · How results are spread (R per trade, before costs)')
    fig.subplots_adjust(left=0.08, right=0.97, top=0.92, bottom=0.11)
    bins = np.arange(-1.5, 7.01, 0.5)
    n, b_, p = ax.hist(np.clip(v, -1.5, 6.99), bins=bins, color=GREY, edgecolor=BG, zorder=3)
    for patch, left in zip(p, b_[:-1]):
        patch.set_facecolor(UP if left >= 0 else DN)
    style(ax); ax.set_xlabel('result per trade (R); last bar = 6.5R or more', color=TXT); ax.set_ylabel('trades', color=TXT)
    legend_box(ax, [(f'Winners {st["win"]:.0f}%   average win {st["avgw"]:+.2f}R', UP), (f'Losers {(v < -0.05).mean() * 100:.0f}%   average loss {st["avgl"]:+.2f}R', DN),
                    (f'Expectancy {st["avg"]:+.2f}R per trade', GOLD)], loc=(0.55, 0.95), fs=11)
    save(fig, OUT + 'j03_r_distribution.png')
    return st


# ---------- j04 yearly review dashboard ----------
def j04():
    J['year'] = J.date.dt.year
    g = J.groupby('year').R
    yrs = list(g.groups.keys()); win = [((g.get_group(y) > 0.05).mean() * 100) for y in yrs]; tot = [g.get_group(y).sum() for y in yrs]; cnt = [len(g.get_group(y)) for y in yrs]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, sharex=True); fig.patch.set_facecolor(BG)
    fig.subplots_adjust(left=0.08, right=0.97, top=0.9, bottom=0.08, hspace=0.18)
    for ax in (a1, a2): ax.set_facecolor(BG); style(ax)
    x = np.arange(len(yrs))
    a1.bar(x, tot, color=[UP if t > 0 else DN for t in tot], width=0.6, zorder=3); a1.axhline(0, color=TXT, lw=0.7)
    for xi, t in zip(x, tot): a1.text(xi, t + (0.8 if t >= 0 else -0.8), f'{t:+.1f}', color=TXT, ha='center', va='bottom' if t >= 0 else 'top', fontsize=10, fontweight='bold')
    a1.set_ylabel('total R', color=TXT); a1.set_ylim(min(tot) - 4, max(tot) + 5)
    a2.bar(x, win, color=GOLD, width=0.6, zorder=3)
    for xi, w_, c_ in zip(x, win, cnt): a2.text(xi, w_ + 2, f'{w_:.0f}%\n({c_})', color=TXT, ha='center', fontsize=9.5, fontweight='bold')
    a2.set_ylabel('% winners (trades)', color=TXT); a2.set_ylim(0, 100)
    a2.set_xticks(x); a2.set_xticklabels([str(y) for y in yrs], color=TXT)
    fig.suptitle('Review by year (before costs) · same rules: some years lose, a few years carry the result', color=TXT, fontsize=12.5, x=0.02, ha='left', fontweight='bold')
    save(fig, OUT + 'j04_yearly_review.png')
    return dict(zip([str(y) for y in yrs], [round(t, 1) for t in tot]))


# ---------- j05 periodic review sheet (last 20 trades) ----------
def j05():
    sub = J.tail(20).reset_index(drop=True); v = sub.R.values; st = stats(v)
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.07, 0.12, 0.6, 0.72]); ax.set_facecolor(BG); style(ax)
    x = np.arange(len(v))
    ax.bar(x, v, color=[UP if r > 0.05 else (GREY if r > -0.05 else DN) for r in v], width=0.7, zorder=3)
    ax.plot(x, np.cumsum(v), color=GOLD, lw=2.2, marker='o', ms=4, zorder=4)
    ax.axhline(0, color=TXT, lw=0.7)
    ax.set_xticks(x[::3]); ax.set_xticklabels([sub.date[i].strftime('%b %y') for i in x[::3]])
    ax.set_ylabel('R per trade (bars) / running total (gold)', color=TXT)
    fig.text(0.02, 0.93, f'Review sheet · the last 20 trades of the test set ({sub.date.iloc[0].strftime("%b %Y")} - {sub.date.iloc[-1].strftime("%b %Y")})',
             color=TXT, fontsize=12.5, fontweight='bold')
    lines = [('Trades', f'{st["n"]}'), ('Winners', f'{st["win"]:.0f}%'), ('Average win', f'{st["avgw"]:+.2f}R'), ('Average loss', f'{st["avgl"]:+.2f}R'),
             ('Expectancy', f'{st["avg"]:+.2f}R'), ('Total', f'{st["total"]:+.1f}R'), ('Max drawdown', f'{st["dd"]:.1f}R'),
             ('Rule breaks', '0 (backtest)'), ('Gap losses', f'{sum("Gap through stop" in t for t in sub.tags)}')]
    y = 0.84
    for k, (a_, b_) in enumerate(lines):
        fig.text(0.72, y, a_, color=TXT, fontsize=12, fontweight='bold'); fig.text(0.96, y, b_, color=GOLD, fontsize=12, fontweight='bold', ha='right')
        y -= 0.075
    fig.text(0.72, 0.14, 'Results before costs.\nBook: professionals review P&L\nquarterly.', color=GREY, fontsize=10.5)
    save(fig, OUT + 'j05_review_sheet.png')
    return st


# ---------- j06 tags ----------
def j06():
    names = ['Gap through stop', 'Wide stop (vs set)', 'Against weekly structure', 'Trail gave back']
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.subplots_adjust(left=0.2, right=0.97, top=0.85, bottom=0.12, wspace=0.12)
    for ax in (a1, a2): ax.set_facecolor(BG); style(ax)
    cnt = []; avg = []; avg_ex = []
    for n_ in names:
        m = J.tags.apply(lambda t: n_ in t); v = J.R[m].values; cnt.append(m.sum()); avg.append(v.mean())
        avg_ex.append(np.sort(v)[:-1].mean() if len(v) > 1 else v.mean())
    allv = J.R.values; names2 = names + ['All trades']; cnt.append(len(allv)); avg.append(allv.mean()); avg_ex.append(np.sort(allv)[:-1].mean())
    y = np.arange(len(names2))[::-1]
    a1.barh(y, cnt, color=[DN, GOLD, VIOLET, GREY, BLUE], height=0.6, zorder=3)
    for yy, c_ in zip(y, cnt): a1.text(c_ + 2, yy, str(c_), color=TXT, va='center', fontsize=11, fontweight='bold')
    a1.set_yticks(y); a1.set_yticklabels(names2, color=TXT, fontsize=11); a1.set_title('How many trades carry the tag', color=TXT, fontsize=12, loc='left', fontweight='bold')
    a1.set_xlim(0, 190)
    w = 0.38
    a2.barh(y + w / 2, avg, w, color=GOLD, zorder=3); a2.barh(y - w / 2, avg_ex, w, color=GREY, zorder=3)
    for yy, v1, v2 in zip(y, avg, avg_ex):
        a2.text(max(v1, 0) + 0.04, yy + w / 2, f'{v1:+.2f}', color=GOLD, va='center', fontsize=10, fontweight='bold')
        a2.text(max(v2, 0) + 0.04, yy - w / 2, f'{v2:+.2f}', color=GREY, va='center', fontsize=10, fontweight='bold')
    a2.axvline(0, color=TXT, lw=0.8); a2.set_yticks([]); a2.set_xlim(min(avg + avg_ex) - 0.3, max(avg + avg_ex) + 0.5)
    a2.set_title('Average R (grey = without best trade)', color=TXT, fontsize=12, loc='left', fontweight='bold')
    fig.suptitle('Tag review · 158 trades · before costs · tags computed from the data (a trade can carry several)', color=TXT, fontsize=12.5, x=0.02, ha='left', fontweight='bold')
    fig.text(0.02, 0.025, 'Wide stop = wider than the median stop of this set (tag ours). Check a tag without its best trade before changing a rule.', color=GREY, fontsize=10)
    save(fig, OUT + 'j06_tag_review.png')
    return dict(zip(names2, [(int(c), round(a, 2), round(b, 2)) for c, a, b in zip(cnt, avg, avg_ex)]))


# ---------- j07 expectancy grid ----------
def j07():
    wins = np.arange(20, 75, 5); ratio = np.arange(0.5, 4.01, 0.25)
    E = np.array([[w / 100 * r - (1 - w / 100) * 1 for w in wins] for r in ratio])
    fig, ax = newfig('Expectancy per trade (R) = win% x average win - loss% x average loss  (average loss = 1R)')
    fig.subplots_adjust(left=0.1, right=0.93, top=0.92, bottom=0.11)
    from matplotlib.colors import TwoSlopeNorm, LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list('pn', [DN, BG, UP])
    im = ax.imshow(E, origin='lower', aspect='auto', cmap=cmap, norm=TwoSlopeNorm(0, -0.8, 1.6), extent=[17.5, 72.5, 0.375, 4.125])
    cs = ax.contour(wins, ratio, E, levels=[0], colors=[GOLD], linewidths=2)
    ax.clabel(cs, fmt={0: 'break-even'}, colors=GOLD, fontsize=10.5)
    st = stats(J.R.values); rr = st['avgw'] / abs(st['avgl'])
    ax.scatter([st['win']], [rr], s=160, color=WHITE, edgecolor=BG, zorder=5)
    ax.annotate(f'Our 158 trades (before costs)\n{st["win"]:.0f}% wins, avg win {rr:.1f}x avg loss', (st['win'], rr), (st['win'] + 7, rr + 0.7), color=WHITE, fontsize=11, fontweight='bold',
                arrowprops=dict(arrowstyle='-', color=WHITE), bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=WHITE))
    style(ax); ax.set_xlabel('% winning trades', color=TXT); ax.set_ylabel('average win / average loss', color=TXT)
    cb = fig.colorbar(im, ax=ax, pad=0.02); cb.ax.tick_params(colors=TXT); cb.set_label('R per trade', color=TXT)
    save(fig, OUT + 'j07_expectancy_grid.png')
    return dict(win=st['win'], ratio=rr)


# ---------- j08 practice path ----------
def j08():
    v = J.R.values; phases = [(0, 50, 0.0, 'Paper / simulator', BLUE), (50, 100, 0.5, 'Small live: 0.5% risk', GOLD), (100, len(v), 1.0, 'Normal: 1% risk', UP)]
    acct = [100.0]; money = []
    for i, x in enumerate(v):
        risk = [p[2] for p in phases if p[0] <= i < p[1]][0]
        acct.append(acct[-1] * (1 + risk / 100 * x))
    eqR = np.concatenate([[0], np.cumsum(v)])
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, sharex=True, gridspec_kw=dict(height_ratios=[1.3, 1]))
    fig.patch.set_facecolor(BG); fig.subplots_adjust(left=0.08, right=0.97, top=0.9, bottom=0.13, hspace=0.1)
    for ax in (a1, a2): ax.set_facecolor(BG); style(ax)
    x = np.arange(len(eqR))
    a1.plot(x, eqR, color=TXT, lw=1.8); a1.set_ylabel('cumulative R', color=TXT)
    a2.plot(x, acct, color=GOLD, lw=2); a2.set_ylabel('account (start 100)', color=TXT); a2.set_xlabel('trade number', color=TXT)
    for s0, s1, rk, name, col in phases:
        st = stats(v[s0:s1])
        for ax in (a1, a2): ax.axvspan(s0, s1, color=col, alpha=0.10)
        a1.text((s0 + s1) / 2, eqR.max() * 1.02 + 2, f'{name}\n{st["n"]} trades · {st["win"]:.0f}% wins · {st["avg"]:+.2f}R', color=col, ha='center', va='bottom', fontsize=10, fontweight='bold')
    a1.set_ylim(eqR.min() - 3, eqR.max() * 1.02 + 13)
    fig.suptitle('Practice path on the real 158-trade sequence · before costs', color=TXT, fontsize=12.5, x=0.02, ha='left', fontweight='bold')
    fig.text(0.08, 0.005, 'Phase split every 50 trades = example (ours). Entries = example detector (entry rule ours).', color=GREY, fontsize=9.5)
    save(fig, OUT + 'j08_practice_path.png')
    return dict(phases=[(p[3], stats(v[p[0]:p[1]])['avg'], stats(v[p[0]:p[1]])['win']) for p in phases], final=acct[-1])


# ---------- j09 checklist on a real trade ----------
def j09():
    x = J[(J.sym == 'NIFTY') & (J.date == pd.Timestamp('2025-10-01'))].iloc[0]; s, r = x.s, x.r; df = DATA['NIFTY']
    h, l = df.high.values, df.low.values
    a = s['base'] - 8; b = s['t'] + 6; d = df.iloc[a:b]
    fig, ax = newfig('NIFTY · Daily · Pre-trade checklist applied to a real entry')
    fig.subplots_adjust(left=0.06, right=0.60, top=0.92, bottom=0.08)
    candles(ax, d); style(ax); lo, hi = d.low.min(), d.high.max(); yr = hi - lo
    ax.set_ylim(lo - 0.1 * yr, hi + 0.12 * yr); ax.set_xlim(-1, len(d) + 0.5); xt(ax, d, 'D', n=5)
    t = s['t'] - a
    circle(ax, t, s['entry']); hline(ax, t - 0.5, len(d), s['entry'], WHITE, '--', 1.1); hline(ax, t - 0.5, len(d), s['stop'], DN, '-', 1.8)
    for k_, idx, y_, txt in ((1, s['base'], l[s['base']], 'HL'), (2, s['swing'], h[s['swing']], 'HH'), (3, s['pb'], l[s['pb']], 'PB')):
        ax.text(idx - a, y_ + (-0.05 if txt != 'HH' else 0.05) * yr, txt, color=GOLD, ha='center', fontsize=10.5, fontweight='bold')
    items = [('Setup and entry conditions', 'see chapter 26 (entry chapter)'),
             ('Entry (example detector, rule ours)', f'close {fm(s["entry"])}'),
             ('Stop beyond the pullback extreme', f'{fm(s["stop"])} (1R = {fm(s["R"])} pts)'),
             ('Size from risk (e.g. 1% of capital)', 'lots = risk / (1R x lot size)'),
             ('Exit plan written', '3-bar trail after minor-pivot break'),
             ('State of mind / daily limit OK', 'yes')]
    y = 0.86
    fig.text(0.62, 0.92, 'Checklist (all must be yes)', color=GOLD, fontsize=12.5, fontweight='bold')
    fig.text(0.62, 0.04, f'Result {x.R:+.1f}R before costs.', color=GREY, fontsize=10)
    for k_, (q, ans) in enumerate(items):
        fig.text(0.62, y, f'{k_ + 1}. {q}', color=TXT, fontsize=10.5, fontweight='bold')
        fig.text(0.645, y - 0.037, ans, color=UP, fontsize=10)
        y -= 0.13
    save(fig, OUT + 'j09_checklist_trade.png')
    return dict(R=x.R)


# ---------- j10 top-down (plan: markets and timeframes) ----------
def j10():
    W = WK['NIFTY']; df = DATA['NIFTY']; t = pd.Timestamp('2025-10-01')
    wi = W.index.searchsorted(t); w = W.iloc[wi - 60:wi + 1]
    di = df.index.searchsorted(t); dd = df.iloc[di - 45:di + 12]
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    a1 = fig.add_axes([0.06, 0.1, 0.42, 0.78]); a2 = fig.add_axes([0.55, 0.1, 0.42, 0.78])
    for ax in (a1, a2): ax.set_facecolor(BG)
    candles(a1, w, w=0.6, lw=0.8); style(a1); xt(a1, w, 'W', n=4)
    candles(a2, dd, w=0.6, lw=0.9); style(a2, left=False); xt(a2, dd, 'D', n=4)
    a1.set_title('NIFTY · Weekly · direction and big areas', color=TXT, fontsize=12, loc='left', fontweight='bold')
    a2.set_title('NIFTY · Daily · setup', color=TXT, fontsize=12, loc='left', fontweight='bold')
    a1.axvspan(len(w) - 1.5, len(w) - 0.5, color=GOLD, alpha=0.2)
    x = J[(J.sym == 'NIFTY') & (J.date == t)].iloc[0]
    tt = df.index.searchsorted(t) - (di - 45)
    circle(a2, tt, x.entry); hline(a2, tt - 0.5, len(dd), x.stop, DN, '-', 1.6)
    a2.text(tt - 1, x.stop - (dd.high.max() - dd.low.min()) * 0.05, 'stop', color=DN, fontsize=10.5, fontweight='bold', ha='right')
    a1.text(len(w) - 2, w.low.min(), 'this week', color=GOLD, fontsize=10.5, fontweight='bold', ha='right')
    save(fig, OUT + 'j10_top_down.png')


# ---------- j11 sample size ----------
def j11():
    v = (J.R.values > 0.05).astype(float); roll = pd.Series(v).rolling(20).mean() * 100
    fig, ax = newfig('158 trades · Win % over every 20 consecutive trades (before costs): small samples swing a lot')
    fig.subplots_adjust(left=0.08, right=0.97, top=0.92, bottom=0.11)
    ax.plot(np.arange(len(v)), roll, color=GOLD, lw=2.2)
    ax.axhline(v.mean() * 100, color=TXT, ls='--', lw=1.2)
    ax.text(110, v.mean() * 100 + 2.5, f'all 158 trades: {v.mean() * 100:.0f}%', color=TXT, fontsize=11, fontweight='bold')
    i1, i2 = int(roll.idxmin()), int(roll.idxmax())
    ax.scatter([i1, i2], [roll[i1], roll[i2]], color=[DN, UP], s=80, zorder=5)
    ax.text(i1, roll[i1] - 3, f'{roll[i1]:.0f}%', color=DN, ha='center', va='top', fontsize=11, fontweight='bold')
    ax.text(i2, roll[i2] + 2, f'{roll[i2]:.0f}%', color=UP, ha='center', va='bottom', fontsize=11, fontweight='bold')
    style(ax); ax.set_ylim(0, 80); ax.set_xlabel('trade number', color=TXT); ax.set_ylabel('% winners in the last 20 trades', color=TXT)
    save(fig, OUT + 'j11_sample_size.png')
    return dict(lo=float(roll.min()), hi=float(roll.max()))


# ---------- gallery: journal cards ----------
GAL = [('NIFTY', 'D', '2023-06-27', 3), ('BANKNIFTY', 'D', '2021-10-04', 3), ('NIFTY', 'D', '2019-07-18', 3), ('BANKNIFTY', 'D', '2022-02-09', 3),
       ('NIFTY', 'D', '2016-06-15', 3), ('NIFTY', 'W', '2019-03-01', 2), ('BANKNIFTY', '1H', '2026-07-31 12:15:00', 3), ('NIFTY', '15M', '2026-08-26 15:00:00', 3),
       ('BANKNIFTY', '15M', '2026-07-21 13:45:00', 3), ('NIFTY', 'D', '2015-07-13', 3), ('BANKNIFTY', 'D', '2018-01-12', 3), ('NIFTY', 'W', '2025-11-14', 2)]


def gallery():
    man = []
    for sym, tf, ts, k in GAL:
        df = load(sym, tf); s = [x for x in find_setups(df, k=k) if df.index[x['t']] == pd.Timestamp(ts)][0]; r = manage(df, s, 'nbar')
        L = s['side'] == 'long'; a = max(0, s['base'] - 4); b = min(len(df), r['exit_i'] + 5); d = df.iloc[a:b]
        fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
        ax = fig.add_axes([0.06, 0.09, 0.6, 0.8]); ax.set_facecolor(BG)
        candles(ax, d, w=0.6 if len(d) < 60 else 0.5, lw=0.9); style(ax)
        lo, hi = d.low.min(), d.high.max(); yr = hi - lo; ax.set_ylim(lo - 0.1 * yr, hi + 0.1 * yr); ax.set_xlim(-1, len(d) + 0.5)
        xt(ax, d, tf, n=4)
        xs, ys = [], []
        for bi, st in r['path'][:-1]: xs += [bi + 1 - a - 0.5, bi + 1 - a + 0.5]; ys += [st, st]
        ax.plot(xs, ys, color=GOLD, lw=1.8, zorder=6)
        t = s['t'] - a; ex = r['exit_i'] - a
        hline(ax, t - 0.5, ex + 0.5, s['entry'], WHITE, '--', 1.1)
        circle(ax, t, s['entry']); circle(ax, ex, r['exit_px'], WHITE)
        res = 'won' if r['exitR'] > 0.05 else ('scratch' if r['exitR'] > -0.2 else 'lost')
        ax.set_title(f'{sym} · {TFN[tf]} · journal entry', color=TXT, fontsize=12, loc='left', fontweight='bold')
        tags = []
        if r['exitR'] < -1.05: tags.append('gap through stop')
        if s['R'] / s['atr'] > J.attrs['wide_median_atr']: tags.append('wide stop (vs set)')
        if -0.05 <= r['exitR'] <= 0.3 and r['reason'] == 'stop': tags.append('trail gave back')
        fmt = '%d %b %Y' if tf in ('D', 'W') else '%d %b %Y %H:%M'
        fields = [('Date', df.index[s['t']].strftime(fmt)), ('Market / TF', f'{sym} / {TFN[tf]}'), ('Side', 'Long' if L else 'Short'),
                  ('Setup', 'Example detector\n(entry rule ours)'), ('Entry', fm(s['entry'])), ('Stop', fm(s['stop'])), ('1R', f'{fm(s["R"])} pts'),
                  ('Exit', f'{fm(r["exit_px"])} ({r["exit_i"] - s["t"]} bars)'), ('Exit rule', '3-bar trailing stop'), ('Result', f'{r["exitR"]:+.2f}R (before costs)'),
                  ('Rules followed', 'Yes'), ('Tags', '\n'.join(tags) if tags else '-')]
        y = 0.89
        for kf, (f_, v_) in enumerate(fields):
            col = (UP if r['exitR'] > 0.05 else (DN if r['exitR'] < -0.05 else GREY)) if f_ == 'Result' else TXT
            fig.text(0.70, y, f_, color=GREY, fontsize=10.5, fontweight='bold', va='top')
            fig.text(0.82, y, v_, color=col, fontsize=10.5, fontweight='bold', va='top')
            y -= 0.07 + (0.035 if '\n' in v_ else 0)
        fn = f'{sym}_{tf}_{res}_{pd.Timestamp(ts).strftime("%Y%m%d%H%M")}.png'
        save(fig, OUT + 'gallery/' + fn)
        side = 'खरेदी' if L else 'विक्री'
        cap = {'won': f'{sym} · {side} · 1R = {fm(s["R"])} पॉइंट्स · {r["exitR"]:+.1f}R · नोंद: सेटअप, स्टॉप, बाहेर पडण्याचे कारण आणि टॅग',
               'scratch': f'{sym} · {side} · 1R = {fm(s["R"])} पॉइंट्स · जवळजवळ शून्य ({r["exitR"]:+.1f}R) · स्टॉप एंट्रीजवळ सरकल्यानंतर लागला',
               'lost': f'{sym} · {side} · 1R = {fm(s["R"])} पॉइंट्स · तोटा {r["exitR"]:+.1f}R' + (' · टॅग: गॅपमुळे स्टॉपपलीकडे' if r['exitR'] < -1.05 else ' · नियम पाळले, तोटा स्वीकारला')}[res]
        man.append(dict(file=fn, label='Journal entry', tf=TFN[tf], date=str(df.index[s['t']].date()), outcome='failed' if res == 'lost' else 'held',
                        badge_mr={'won': 'नफा (Won)', 'scratch': 'शून्य (Scratch)', 'lost': 'तोटा (Lost)'}[res], caption_mr=cap, r=round(r['exitR'], 2)))
    json.dump(man, open(OUT + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)
    return [(m['file'], m['r']) for m in man]


if __name__ == '__main__':
    info = dict(n=len(J))
    info['j01'] = j01(); info['j02'] = j02(); info['j03'] = j03(); info['j04'] = j04(); info['j05'] = j05(); info['j06'] = j06(); info['j07'] = j07()
    info['wide_median_atr'] = J.attrs['wide_median_atr']
    info['j08'] = j08(); info['j09'] = j09(); j10(); info['j11'] = j11(); info['gallery'] = gallery()
    bym = J.groupby('sym').R.agg(['count', 'mean']); info['by_market'] = {k: (int(v['count']), round(v['mean'], 2)) for k, v in bym.iterrows()}
    bys = J.groupby('side').R.agg(['count', 'mean']); info['by_side'] = {k: (int(v['count']), round(v['mean'], 2)) for k, v in bys.iterrows()}
    J.drop(columns=['s', 'r']).to_csv(OUT + 'journal_158_trades.csv', index=False)
    json.dump(info, open(OUT + 'facts_v2.json', 'w'), indent=1, default=str)
    print(json.dumps(info, indent=1, default=str))
