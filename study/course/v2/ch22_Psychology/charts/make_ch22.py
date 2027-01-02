"""Chapter 22 (Trading psychology) charts. Real data from data_pack; trade list = pa_style.find_setups on NIFTY + BANKNIFTY Daily
(the same 158-trade test set as chapter 21), managed with the 3-bar trailing stop unless stated."""
import sys, json
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from e_pa_style import *
from sd import zones
from matplotlib.patches import FancyArrowPatch, Circle
OUT = '/home/claude/trade-data/research/course/v2/ch22_Psychology/charts/'
fm = lambda v: f'{v:,.0f}'
DATA = {s: load(s, 'D') for s in ('NIFTY', 'BANKNIFTY')}


def chase_of(df, s):
    """'Chase' entry = close of the bar that made the impulse extreme (buying strength / selling weakness after the move ran);
    its structural stop = beyond the last swing (base) because no pullback exists yet."""
    A = atr(df).values; h, l, c = df.high.values, df.low.values, df.close.values; L = s['side'] == 'long'; sw = s['swing']
    st = (l[s['base']] - 0.1 * A[sw]) if L else (h[s['base']] + 0.1 * A[sw])
    return dict(side=s['side'], t=sw, entry=c[sw], stop=st, R=abs(c[sw] - st), swing=sw, base=s['base'], atr=A[sw], pb=s['pb'])


def all_trades():
    rows = []
    for sym, df in DATA.items():
        for s in find_setups(df, k=3):
            r = manage(df, s, 'nbar'); ch = chase_of(df, s); rc = manage(df, ch, 'nbar')
            rows.append(dict(sym=sym, date=df.index[s['t']], side=s['side'], R=r['exitR'], pR=s['R'], cR=ch['R'], cres=rc['exitR']))
    return pd.DataFrame(rows).sort_values('date').reset_index(drop=True)


T = all_trades()


def get_setup(df, ts, k=3):
    return [x for x in find_setups(df, k=k) if df.index[x['t']] == pd.Timestamp(ts)][0]


def setup_frame(df, a, b, title, padlo=0.12, padhi=0.14, right=0.79):
    d = df.iloc[a:b]
    fig, ax = newfig(title); fig.subplots_adjust(left=0.07, right=right, top=0.93, bottom=0.08)
    candles(ax, d, w=0.62 if len(d) < 70 else 0.5); style(ax)
    lo, hi = d.low.min(), d.high.max(); r = hi - lo
    ax.set_ylim(lo - padlo * r, hi + padhi * r); ax.set_xlim(-1, len(d) + 0.5)
    tf = 'D' if (df.index[1] - df.index[0]).days >= 1 else '15M'
    xt(ax, d, tf, n=6)
    return fig, ax, d


def chase_chart(sym, tf, ts, k, fn, title=None, main=False):
    df = load(sym, tf); s = get_setup(df, ts, k); ch = chase_of(df, s)
    rp = manage(df, s, 'nbar'); rc = manage(df, ch, 'nbar')
    L = s['side'] == 'long'; h, l = df.high.values, df.low.values
    a = max(0, s['base'] - 5); b = min(len(df), max(rp['exit_i'], rc['exit_i']) + 4)
    title = title or f'{sym} · {TFN[tf]} · Chase vs patient entry ({"long" if L else "short"})'
    fig, ax, d = setup_frame(df, a, b, title, padlo=0.12 if L else 0.30, padhi=0.30 if L else 0.12)
    yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    tc, tp = ch['t'] - a, s['t'] - a
    hline(ax, tc - 0.5, len(d) - 0.5, ch['stop'], VIOLET, '-', 1.8); hline(ax, tp - 0.5, len(d) - 0.5, s['stop'], GOLD, '-', 1.8)
    hline(ax, tc - 0.5, tp + 0.5, ch['entry'], VIOLET, '--', 1.1); hline(ax, tp - 0.5, tp + 3, s['entry'], GOLD, '--', 1.1)
    circle(ax, tc, ch['entry'], VIOLET); circle(ax, tp, s['entry'], GOLD)
    ypb = l[s['pb']] if L else h[s['pb']]
    ax.annotate('', (s['pb'] - a + 0.55, ypb), (s['pb'] - a + 0.55, ch['entry']), arrowprops=dict(arrowstyle='<->', color=DN, lw=1.4), zorder=9)
    heat = abs(ch['entry'] - ypb)
    margin_labels(ax, len(d) + 0.6, [(ch['entry'], f'Chase entry {fm(ch["entry"])}', VIOLET, len(d) - 0.5), (ch['stop'], f'Chase stop {fm(ch["stop"])}', VIOLET, len(d) - 0.5),
                                    (s['entry'], f'Patient entry {fm(s["entry"])}', GOLD, tp + 3), (s['stop'], f'Patient stop {fm(s["stop"])}', GOLD, len(d) - 0.5)], gapf=0.075)
    loc = (0.012, 0.975) if L else (0.012, 0.27)
    legend_box(ax, [(f'Chase: risk {fm(ch["R"])} pts, sat through {fm(heat)} pts against, result {rc["exitR"]:+.1f}R', VIOLET),
                    (f'Patient: risk {fm(s["R"])} pts, result {rp["exitR"]:+.1f}R  (same 3-bar trailing exit rule)', GOLD),
                    ('Patient entry = example detector (entry rule ours)', GREY),
                    ('Red arrow = pullback the chaser had to sit through', DN)], loc=loc, fs=10)
    save(fig, fn)
    return dict(sym=sym, tf=tf, date=str(df.index[s['t']].date()), side=s['side'], cR=ch['R'], pR=s['R'], heat=heat, cres=rc['exitR'], pres=rp['exitR'])


# ---------- p01 main real chase vs patient ----------
def p01():
    return chase_chart('NIFTY', 'D', '2022-07-27', 3, OUT + 'p01_chase_vs_patient.png',
                       'NIFTY · Daily · Chasing the strong candle vs waiting for the pullback')


# ---------- p02 chase stats ----------
def p02():
    ratio = (T.cR / T.pR)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(width_ratios=[1.1, 1]))
    fig.patch.set_facecolor(BG); fig.subplots_adjust(left=0.07, right=0.97, top=0.84, bottom=0.12, wspace=0.25)
    for ax in (a1, a2): ax.set_facecolor(BG); style(ax)
    bins = np.arange(0, 8.5, 0.5)
    a1.hist(ratio.clip(upper=8), bins=bins, color=VIOLET, edgecolor=BG, zorder=3)
    med = ratio.median(); a1.axvline(med, color=GOLD, lw=2)
    a1.text(med + 0.15, a1.get_ylim()[1] * 0.9, f'median {med:.1f}x', color=GOLD, fontsize=11.5, fontweight='bold')
    a1.set_title('Chase stop size / patient stop size', color=TXT, fontsize=12, loc='left', fontweight='bold')
    a1.set_xlabel('times wider (8 = 8 or more)', color=TXT); a1.set_ylabel('trades', color=TXT)
    lab = ['Stopped out (%)', 'Average result (R)']
    pv = [(T.R < -0.5).mean() * 100, T.R.mean()]; cv = [(T.cres < -0.5).mean() * 100, T.cres.mean()]
    x = np.arange(2); w = 0.36
    a2.set_title('Same 158 trades, same exit rule', color=TXT, fontsize=12, loc='left', fontweight='bold')
    a2b = a2.twinx(); a2b.set_facecolor('none')
    a2.bar([0 - w / 2], [pv[0]], w, color=GOLD, zorder=3); a2.bar([0 + w / 2], [cv[0]], w, color=VIOLET, zorder=3)
    a2b.bar([1 - w / 2], [pv[1]], w, color=GOLD, zorder=3); a2b.bar([1 + w / 2], [cv[1]], w, color=VIOLET, zorder=3)
    a2.set_ylim(0, 75); a2b.set_ylim(0, 0.3)
    a2.text(0 - w / 2, pv[0] + 1.5, f'{pv[0]:.0f}%', color=TXT, ha='center', fontsize=11.5, fontweight='bold')
    a2.text(0 + w / 2, cv[0] + 1.5, f'{cv[0]:.0f}%', color=TXT, ha='center', fontsize=11.5, fontweight='bold')
    a2b.text(1 - w / 2, pv[1] + 0.006, f'{pv[1]:+.2f}R', color=TXT, ha='center', fontsize=11.5, fontweight='bold')
    a2b.text(1 + w / 2, cv[1] + 0.006, f'{cv[1]:+.2f}R', color=TXT, ha='center', fontsize=11.5, fontweight='bold')
    a2.set_xticks(x); a2.set_xticklabels(lab, color=TXT, fontsize=11); a2b.set_yticks([])
    for sp in a2b.spines.values(): sp.set_color(GRID)
    a2.text(0.02, 0.95, 'Gold = patient   Violet = chase', transform=a2.transAxes, color=TXT, fontsize=10.5, fontweight='bold', va='top')
    fig.suptitle('NIFTY + BANKNIFTY · Daily · 158 trades · Chasing gives a wider stop and a lower result per unit of risk',
                 color=TXT, fontsize=12, x=0.02, ha='left', fontweight='bold')
    fig.text(0.02, 0.02, 'Patient entry = example detector (entry rule ours). Historical test set, not a forecast.', color=GREY, fontsize=10)
    save(fig, OUT + 'p02_chase_stats.png')
    return dict(median_ratio=float(med), p_stop=pv[0], c_stop=cv[0], p_avg=pv[1], c_avg=cv[1], patient_better=float((T.R > T.cres).mean() * 100))


# ---------- p03 holding a loser ----------
def p03():
    df = DATA['BANKNIFTY']; s = get_setup(df, '2021-12-24'); r = manage(df, s, 'fixed')
    h, l = df.high.values, df.low.values
    a = s['t'] - 18; b = r['exit_i'] + 16
    fig, ax, d = setup_frame(df, a, b, 'BANKNIFTY · Daily · Holding a loser "until it comes back"')
    yr = ax.get_ylim()[1] - ax.get_ylim()[0]; t = s['t'] - a; ex = r['exit_i'] - a
    hline(ax, t - 0.5, len(d) - 0.5, s['entry'], WHITE, '--', 1.1); hline(ax, t - 0.5, len(d) - 0.5, s['stop'], DN, '-', 1.8)
    circle(ax, t, s['entry']); circle(ax, ex, s['stop'], WHITE)
    hi_i = r['exit_i'] + int(np.argmax(h[r['exit_i']:b])); adv = (h[hi_i] - s['entry']) / s['R']
    circle(ax, hi_i - a, h[hi_i], DN)
    tag(ax, 'Short entry', (t, s['entry']), (t - 6, s['entry'] - 0.12 * yr))
    tag(ax, 'Plan: exit here, -1R', (ex, s['stop']), (ex - 8, s['stop'] + 0.13 * yr), WHITE)
    tag(ax, f'Hoping instead: -{adv:.1f}R at the worst', (hi_i - a, h[hi_i]), (hi_i - a - 9, h[hi_i] + 0.04 * yr), DN)
    margin_labels(ax, len(d) + 0.6, [(s['entry'], f'Entry {fm(s["entry"])}', WHITE, len(d) - 0.5), (s['stop'], f'Stop {fm(s["stop"])}', DN, len(d) - 0.5)])
    save(fig, OUT + 'p03_holding_loser.png')
    return dict(adv=adv, R=s['R'])


# ---------- p04 recovery maths ----------
def p04():
    loss = np.array([5, 10, 20, 30, 40, 50, 60, 75]); gain = loss / (100 - loss) * 100
    fig, ax = newfig('Maths · Loss on the account vs gain needed just to get back to the start')
    fig.subplots_adjust(left=0.08, right=0.97, top=0.92, bottom=0.12)
    x = np.arange(len(loss)); w = 0.38
    ax.bar(x - w / 2, loss, w, color=DN, zorder=3, label='Loss %'); ax.bar(x + w / 2, gain, w, color=UP, zorder=3, label='Gain needed %')
    for xi, a_, g_ in zip(x, loss, gain):
        ax.text(xi - w / 2, a_ + 4, f'-{a_}%', color=TXT, ha='center', fontsize=10.5, fontweight='bold')
        ax.text(xi + w / 2, g_ + 4, f'+{g_:.0f}%', color=TXT, ha='center', fontsize=10.5, fontweight='bold')
    style(ax); ax.set_xticks(x); ax.set_xticklabels([f'{v}%' for v in loss], color=TXT, fontsize=11)
    ax.set_xlabel('loss on the account', color=TXT); ax.set_ylim(0, 330)
    fig.text(0.08, 0.015, 'Arithmetic: general information (outside our library).', color=GREY, fontsize=10)
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=11, loc='upper left')
    save(fig, OUT + 'p04_recovery_maths.png')


# ---------- p05 streaks in the real sequence ----------
def p05():
    v = T.R.values; n = len(v)
    fig, ax = newfig(f'NIFTY + BANKNIFTY · Daily · {n} trades in time order (3-bar trailing exit), result in R')
    fig.subplots_adjust(left=0.07, right=0.97, top=0.92, bottom=0.12)
    fig.text(0.07, 0.015, 'Entries = example detector (entry rule ours). Before costs.', color=GREY, fontsize=10)
    cols = [UP if x > 0.05 else (GREY if x > -0.05 else DN) for x in v]
    ax.bar(np.arange(n), np.clip(v, -2, 6), color=cols, width=0.8, zorder=3)
    streak, best, start, runs = 0, 0, 0, []
    for i, x in enumerate(v):
        if x < -0.05:
            streak += 1
            if streak == 1: start = i
        else:
            if streak >= 5: runs.append((start, i - 1, streak))
            streak = 0
    if streak >= 5: runs.append((start, n - 1, streak))
    for m, (s0, s1, k) in enumerate(runs):
        ax.axvspan(s0 - 0.5, s1 + 0.5, color=GOLD, alpha=0.15, zorder=1)
        ax.text((s0 + s1) / 2, 5.5 - 1.1 * (m % 2), f'{k} losses\nin a row', color=GOLD, ha='center', fontsize=10, fontweight='bold', va='top')
    big = int(np.argmax(v)); ax.text(big, 6.05, f'{v[big]:.1f}R (cut at 6)', color=UP, ha='center', fontsize=10, fontweight='bold', va='bottom')
    style(ax); ax.set_ylim(-2.2, 6.9); ax.axhline(0, color=TXT, lw=0.7)
    ticks = list(range(0, n, 20)); ax.set_xticks(ticks); ax.set_xticklabels([T.date[i].strftime('%b %y') for i in ticks])
    ax.set_ylabel('R per trade', color=TXT)
    save(fig, OUT + 'p05_streaks.png')
    return dict(runs=[(int(a), int(b), int(k)) for a, b, k in runs], win=float((v > 0.05).mean() * 100))


# ---------- p06 independence ----------
def p06():
    w = (T.R.values > 0.05).astype(int); n = len(w)
    base = w.mean() * 100
    after2l = [w[i] for i in range(2, n) if w[i - 1] == 0 and w[i - 2] == 0]
    after2w = [w[i] for i in range(2, n) if w[i - 1] == 1 and w[i - 2] == 1]
    after1l = [w[i] for i in range(1, n) if w[i - 1] == 0]
    after1w = [w[i] for i in range(1, n) if w[i - 1] == 1]
    lab = ['All trades', 'After 1 loss', 'After 2 losses', 'After 1 win', 'After 2 wins']
    val = [base, np.mean(after1l) * 100, np.mean(after2l) * 100, np.mean(after1w) * 100, np.mean(after2w) * 100]
    cnt = [n, len(after1l), len(after2l), len(after1w), len(after2w)]
    fig, ax = newfig('NIFTY + BANKNIFTY · Daily · Win rate of the next trade: a loss does not make a win "due"')
    fig.subplots_adjust(left=0.08, right=0.97, top=0.92, bottom=0.12)
    ax.bar(range(5), val, color=[GREY, DN, DN, UP, UP], width=0.6, zorder=3)
    for i, (v_, c_) in enumerate(zip(val, cnt)):
        ax.text(i, v_ + 1.2, f'{v_:.0f}%', color=TXT, ha='center', fontsize=12.5, fontweight='bold')
        ax.text(i, 2, f'n = {c_}', color=BG, ha='center', fontsize=10.5, fontweight='bold')
    ax.axhline(base, color=GOLD, ls='--', lw=1.4); ax.text(4.45, base + 1.2, 'average', color=GOLD, fontsize=10.5, fontweight='bold', ha='right')
    style(ax); ax.set_xticks(range(5)); ax.set_xticklabels(lab, color=TXT, fontsize=11.5); ax.set_ylim(0, 70); ax.set_ylabel('% winners', color=TXT)
    fig.text(0.08, 0.02, 'Small samples: differences of a few % are noise. Entries = example detector (entry rule ours).', color=GREY, fontsize=10)
    save(fig, OUT + 'p06_independence.png')
    return dict(zip(lab, [round(x, 1) for x in val]), counts=cnt)


# ---------- p07 equity + drawdown (process vs outcome) ----------
def p07():
    eq = T.R.cumsum().values; peak = np.maximum.accumulate(np.concatenate([[0], eq]))[1:]; dd = eq - peak
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, sharex=True, gridspec_kw=dict(height_ratios=[2.2, 1]))
    fig.patch.set_facecolor(BG); fig.subplots_adjust(left=0.08, right=0.97, top=0.91, bottom=0.08, hspace=0.08)
    for ax in (a1, a2): ax.set_facecolor(BG); style(ax)
    x = T.date.values
    a1.plot(x, eq, color=GOLD, lw=2, drawstyle='steps-post'); a1.set_ylabel('cumulative R', color=TXT)
    a2.fill_between(x, dd, 0, color=DN, alpha=0.5, step='post'); a2.set_ylabel('drawdown R', color=TXT)
    i = int(np.argmin(dd)); a2.text(x[i], dd[i] - 0.5, f'{dd[i]:.1f}R', color=DN, fontsize=11, fontweight='bold', ha='center', va='top')
    a2.set_ylim(dd.min() - 3, 1)
    # longest time without a new equity high
    newhigh = [T.date[0]] + [T.date[k] for k in range(len(eq)) if eq[k] >= peak[k] - 1e-9]
    gaps = [(newhigh[k + 1] - newhigh[k]).days for k in range(len(newhigh) - 1)]
    g = int(np.argmax(gaps)); g0, g1 = newhigh[g], newhigh[g + 1]
    a1.axvspan(g0, g1, color=GREY, alpha=0.18)
    a1.text(g0 + (g1 - g0) / 2, eq.max() * 0.9, f'{gaps[g] / 30.4:.0f} months\nwith no new high', color=TXT, ha='center', fontsize=11, fontweight='bold', va='top')
    a1.set_title('NIFTY + BANKNIFTY · Daily · Same rules every trade: flat and losing stretches are normal',
                 color=TXT, fontsize=12, loc='left', fontweight='bold')
    fig.text(0.08, 0.005, 'Entries = example detector (entry rule ours). Before costs.', color=GREY, fontsize=9.5)
    save(fig, OUT + 'p07_equity_drawdown.png')
    return dict(maxdd=float(dd.min()), flat_months=gaps[g] / 30.4, final=float(eq[-1]), flat=(str(g0.date()), str(g1.date())))


# ---------- p08 uneven months (no money targets) ----------
def p08():
    q = T.set_index('date').R.resample('QE').sum()
    cnt = T.set_index('date').R.resample('QE').count()
    fig, ax = newfig('NIFTY + BANKNIFTY · Daily · Result per quarter (R): the market does not pay a fixed salary')
    fig.subplots_adjust(left=0.07, right=0.97, top=0.92, bottom=0.12)
    cols = [UP if v > 0.05 else (DN if v < -0.05 else GREY) for v in q.values]
    ax.bar(range(len(q)), np.clip(q.values, -8, 12), color=cols, width=0.75, zorder=3)
    style(ax); ax.axhline(0, color=TXT, lw=0.7)
    ticks = list(range(0, len(q), 4)); ax.set_xticks(ticks); ax.set_xticklabels([q.index[i].strftime('%Y') for i in ticks])
    pos = int((q > 0.05).sum()); neg = int((q < -0.05).sum()); zero = len(q) - pos - neg
    legend_box(ax, [(f'{pos} quarters up', UP), (f'{neg} quarters down', DN), (f'{zero} quarters flat / no trade', GREY)], fs=10.5)
    fig.text(0.07, 0.015, 'Entries = example detector (entry rule ours). Before costs.', color=GREY, fontsize=10)
    mx = int(np.argmax(q.values))
    if q.values[mx] > 12: ax.text(mx, 12.2, f'{q.values[mx]:.0f}R', color=UP, ha='center', fontsize=10, fontweight='bold')
    ax.set_ylim(-9, 14); ax.set_ylabel('R per quarter', color=TXT)
    save(fig, OUT + 'p08_uneven_quarters.png')
    return dict(up=pos, down=neg, flat=zero, n=len(q), median_trades=float(cnt.median()))


# ---------- p09 patience: price comes to the area ----------
def p09():
    df = DATA['NIFTY']; Z = zones(df, legK=1.0, legBody=0.5, outK=1.3, outBody=0.55, baseBody=0.55, baseRangeK=1.0, maxBase=4)
    z = [x for x in Z if df.index[x['lo']] == pd.Timestamp('2024-02-14')][0]
    h, l = df.high.values, df.low.values
    j = z['lo']; ft = next(m for m in range(j + 2, len(df)) if l[m] <= z['prox'])
    a = z['li'] - 5; b = ft + 18
    fig, ax, d = setup_frame(df, a, b, 'NIFTY · Daily · Patience: mark the area, then let price come to you')
    yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    xs = z['b0'] - a - 0.5
    ax.add_patch(Rectangle((xs, z['dist']), len(d) - xs - 0.5, z['prox'] - z['dist'], color=UP, alpha=0.18, zorder=1))
    hline(ax, xs, len(d) - 0.5, z['prox'], UP, '-', 1.4); hline(ax, xs, len(d) - 0.5, z['dist'], UP, '--', 1.1)
    wait = ft - j
    ax.annotate('', (ft - a, z['prox'] - 0.04 * yr), (j - a, z['prox'] - 0.04 * yr), arrowprops=dict(arrowstyle='<->', color=GOLD, lw=1.6))
    box(ax, (j + ft) / 2 - a, z['prox'] - 0.09 * yr, f'{wait} bars of waiting: no trade', GOLD, 11)
    circle(ax, ft - a, l[ft])
    hi = ft + int(np.argmax(h[ft:b])); mv = h[hi] - z['prox']
    tag(ax, 'Price arrives:\nfirst return', (ft - a, l[ft]), (ft - a + 4, l[ft] - 0.10 * yr))
    tag(ax, f'Reaction {fm(mv)} pts', (hi - a, h[hi]), (hi - a - 5, h[hi] + 0.06 * yr), UP)
    tag(ax, 'Zone forms\n(strong move out)', (j - a, h[j]), (j - a + 4, h[j] + 0.30 * yr))
    margin_labels(ax, len(d) + 0.6, [(z['prox'], f'Proximal {fm(z["prox"])}', UP, len(d) - 0.5), (z['dist'], f'Distal {fm(z["dist"])}', UP, len(d) - 0.5)])
    save(fig, OUT + 'p09_patience_area.png')
    return dict(wait=wait, mv=mv)


# ---------- p10 fear exit ----------
def p10():
    df = DATA['NIFTY']; s = get_setup(df, '2018-01-04'); r = manage(df, s, 'nbar')
    o, h, l, c = [df[x].values for x in ('open', 'high', 'low', 'close')]
    fi = next(i for i in range(s['t'] + 1, len(df)) if c[i] < o[i])
    fr = (c[fi] - s['entry']) / s['R']
    a = s['t'] - 12; b = r['exit_i'] + 5
    fig, ax, d = setup_frame(df, a, b, 'NIFTY · Daily · Fear exit at the first red candle vs following the plan')
    yr = ax.get_ylim()[1] - ax.get_ylim()[0]; t = s['t'] - a
    path = r['path']; xs, ys = [], []
    for bi, st in path[:-1]: xs += [bi + 1 - a - 0.5, bi + 1 - a + 0.5]; ys += [st, st]
    ax.plot(xs, ys, color=GOLD, lw=1.8, zorder=6)
    hline(ax, t - 0.5, len(d) - 0.5, s['entry'], WHITE, '--', 1.1)
    circle(ax, t, s['entry']); circle(ax, fi - a, c[fi], DN); circle(ax, r['exit_i'] - a, r['exit_px'], WHITE)
    tag(ax, 'Entry', (t, s['entry']), (t - 4, s['entry'] + 0.10 * yr))
    tag(ax, f'First red candle: fear exit {fr:+.1f}R', (fi - a, c[fi]), (fi - a + 1, c[fi] - 0.22 * yr), DN)
    tag(ax, f'Plan (3-bar trail): {r["exitR"]:+.1f}R', (r['exit_i'] - a, r['exit_px']), (r['exit_i'] - a - 5, r['exit_px'] - 0.30 * yr), WHITE)
    margin_labels(ax, len(d) + 0.6, [(s['entry'], f'Entry {fm(s["entry"])}', WHITE, len(d) - 0.5), (s['stop'], f'Stop {fm(s["stop"])}', DN, t + 2)])
    hline(ax, t - 0.5, t + 2, s['stop'], DN, '-', 1.6)
    legend_box(ax, [('Gold steps = planned 3-bar trailing stop', GOLD), ('Trail starts when price clears the nearest minor pivot;', GREY), ('3 bars counted back from the move\'s extreme point', GREY)], fs=10.5)
    save(fig, OUT + 'p10_fear_exit.png')
    return dict(fear=fr, plan=r['exitR'])


# ---------- p11 emotion cycle (schematic) ----------
def p11():
    fig, ax = newfig('Schematic · The emotional cycle of one trade')
    fig.subplots_adjust(left=0.03, right=0.97, top=0.92, bottom=0.05)
    x = np.linspace(0, 10, 400)
    y = 2 + 3 * np.sin((x - 1.2) / 10 * 2 * np.pi * 0.95) + 0.25 * np.sin(x * 3)
    ax.plot(x, y, color=TXT, lw=2.4)
    pts = [(0.6, 'Hope', BLUE), (1.6, 'Optimism', UP), (2.6, 'Excitement', UP), (3.05, 'Euphoria / greed\n(largest size here)', GOLD),
           (4.4, 'Anxiety', GOLD), (5.2, 'Denial', DN), (6.1, 'Fear', DN), (6.9, 'Panic / capitulation', DN), (7.9, 'Despair', VIOLET), (9.2, 'Hope again', BLUE)]
    for xx, t, col in pts:
        yy = np.interp(xx, x, y); up = yy > 2
        ax.scatter([xx], [yy], color=col, s=70, zorder=5)
        ax.text(xx + (0.45 if t == 'Anxiety' else 0) + (0.95 if t.startswith('Panic') else 0) - (0.75 if t == 'Excitement' else 0), yy + (0.65 if up else -0.65), t, color=col, ha='center', va='bottom' if up else 'top', fontsize=12, fontweight='bold')
    ax.text(0.2, 6.3, 'Feelings follow price. A written plan decides before the feelings arrive.', color=TXT, fontsize=12)
    ax.text(0.2, -2.15, 'The sequence of feelings: general information (outside our library).', color=GREY, fontsize=10)
    ax.set_xlim(-0.3, 10.3); ax.set_ylim(-2.3, 6.8); ax.axis('off')
    save(fig, OUT + 'p11_emotion_cycle.png')


# ---------- p12 decision flow after a loss ----------
def p12():
    fig, ax = newfig('Schematic · What to do after a stop is hit')
    fig.subplots_adjust(left=0.02, right=0.98, top=0.92, bottom=0.03)
    ax.set_xlim(0, 11); ax.set_ylim(0, 6.2); ax.axis('off')

    def node(x, y, t, col, w=2.6, hgt=0.85):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - hgt / 2), w, hgt, boxstyle='round,pad=0.05,rounding_size=0.12', fc=BG, ec=col, lw=1.8))
        ax.text(x, y, t, color=col, ha='center', va='center', fontsize=11.5, fontweight='bold')

    def arr(p, q, t=None, col=TXT):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=14, color=col, lw=1.4))
        if t: ax.text((p[0] + q[0]) / 2 + 0.12, (p[1] + q[1]) / 2 + 0.05, t, color=col, fontsize=11, fontweight='bold')
    node(1.6, 5.3, 'Stop hit', DN)
    node(5.3, 5.3, 'Was the plan\nfollowed?', GOLD, 2.8)
    node(9.3, 5.3, 'Yes: normal cost\nof business. Log it.', UP, 3.0)
    node(5.3, 3.4, 'No: log the\nrule broken', DN, 2.8)
    node(5.3, 1.3, 'A rule was broken today:\nstop for the day.\nWalk away from the screen.', DN, 3.6, 1.2)
    node(9.3, 3.4, 'Daily money limit\nhit today?', GOLD, 3.0)
    node(9.3, 1.3, 'Yes: stop for the day.\nNo: wait for the next\nfull setup. Same size.', UP, 3.0, 1.2)
    arr((2.9, 5.3), (3.9, 5.3)); arr((6.7, 5.3), (7.8, 5.3), 'yes', UP); arr((5.3, 4.85), (5.3, 3.85), 'no', DN)
    arr((5.3, 2.95), (5.3, 1.95)); arr((9.3, 4.85), (9.3, 3.85)); arr((9.3, 2.95), (9.3, 1.95))
    ax.text(0.3, 0.25, 'Book: stop trading after the FIRST rule breach. Exits always stay active.', color=GREY, fontsize=10.5)
    save(fig, OUT + 'p12_after_loss_flow.png')


# ---------- p13 sizing behaviour on the real trade sequence ----------
def p13():
    v = T.R.values
    def run(rule):
        eq = [100.0]; risk = 1.0; wins = losses = 0
        for x in v:
            r = rule(risk, wins, losses)
            eq.append(max(eq[-1] * (1 + r / 100 * x), 0.0))
            if x > 0.05: wins += 1; losses = 0
            elif x < -0.05: losses += 1; wins = 0
        return np.array(eq)
    fixed = run(lambda r, w, l: 1.0)
    revenge = run(lambda r, w, l: min(1.0 * 2 ** l, 16.0))
    cocky = run(lambda r, w, l: min(1.0 * 2 ** w, 16.0))
    fig, ax = newfig('Real 158-trade sequence · Same trades, three sizing habits (account starts at 100)')
    fig.subplots_adjust(left=0.08, right=0.80, top=0.92, bottom=0.1)
    x = np.arange(len(fixed))
    ax.plot(x, fixed, color=UP, lw=2.2); ax.plot(x, revenge, color=DN, lw=2.0); ax.plot(x, cocky, color=GOLD, lw=2.0)
    style(ax); ax.set_xlabel('trade number', color=TXT); ax.set_ylabel('account value', color=TXT)
    ax.set_yscale('log'); ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v_, p: f'{v_:g}'))
    def dd(e): pk = np.maximum.accumulate(e); return ((e - pk) / pk).min() * 100
    items = [(fixed[-1], f'Fixed 1% risk: {fixed[-1]:.0f}\nworst fall {dd(fixed):.0f}%', UP), (revenge[-1], f'Double after each loss: {revenge[-1]:.0f}\nworst fall {dd(revenge):.0f}%', DN),
             (cocky[-1], f'Double after each win: {cocky[-1]:.0f}\nworst fall {dd(cocky):.0f}%', GOLD)]
    lo, hi = ax.get_ylim()
    items = sorted(items, key=lambda t: t[0]); ys = np.geomspace(max(lo * 1.3, 1e-3), hi / 1.3, len(items))
    for (yv, t, col), yl in zip(items, ys):
        ax.text(len(fixed) + 3, yl, t, color=col, fontsize=10.5, fontweight='bold', va='center', clip_on=False,
                bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=col, lw=0.9))
        ax.plot([len(fixed) - 1, len(fixed) + 2.5], [yv, yl], color=col, lw=0.8, ls=':', clip_on=False)
    rng = np.random.default_rng(7); fall = {'f': 0, 'r': 0, 'c': 0}; NS = 1000
    v0 = v.copy()
    for _ in range(NS):
        vv = rng.permutation(v0)
        for key, rule in (('f', lambda r, w, l: 1.0), ('r', lambda r, w, l: min(2 ** l, 16.0)), ('c', lambda r, w, l: min(2 ** w, 16.0))):
            e = 100.0; pk = 100.0; w_ = l_ = 0; worst = 0
            for x in vv:
                e = max(e * (1 + rule(1, w_, l_) / 100 * x), 0.0); pk = max(pk, e); worst = min(worst, (e - pk) / pk)
                if x > 0.05: w_ += 1; l_ = 0
                elif x < -0.05: l_ += 1; w_ = 0
            fall[key] += worst < -0.5
    P = {k: fall[k] / NS * 100 for k in fall}
    box(ax, 2, 420, f'Same trades in 1,000 random orders: account fell more than 50% in\n'
        f'{P["f"]:.0f}% of orders (fixed 1%), {P["r"]:.0f}% (double after loss), {P["c"]:.0f}% (double after win)', WHITE, 10.5, ha='left')
    fig.text(0.08, 0.015, 'Risk per trade capped at 16% in the doubling rules. Same entries (example detector, entry rule ours) and exits in all three lines.', color=GREY, fontsize=9.5)
    save(fig, OUT + 'p13_sizing_habits.png')
    return dict(P50=P, fixed=float(fixed[-1]), revenge=float(revenge[-1]), cocky=float(cocky[-1]), dd_fixed=dd(fixed), dd_rev=dd(revenge), dd_cocky=dd(cocky),
                min_rev=float(revenge.min()))


# ---------- gallery: chase vs patient ----------
GAL = [('NIFTY', 'D', '2018-01-04', 3), ('NIFTY', 'D', '2019-07-18', 3), ('BANKNIFTY', 'D', '2018-01-12', 3), ('BANKNIFTY', 'D', '2022-05-31', 3),
       ('NIFTY', 'D', '2024-09-10', 3), ('BANKNIFTY', 'D', '2018-06-06', 3), ('NIFTY', 'W', '2019-03-01', 2), ('NIFTY', '15M', '2026-08-26 15:00:00', 3),
       ('BANKNIFTY', '15M', '2026-07-21 13:45:00', 3), ('NIFTY', 'D', '2020-12-01', 3), ('NIFTY', 'D', '2017-03-01', 3), ('BANKNIFTY', 'D', '2020-10-27', 3),
       ('NIFTY', 'D', '2026-02-19', 3)]


def gallery():
    man = []
    for sym, tf, ts, k in GAL:
        fn = f'{sym}_{tf}_{pd.Timestamp(ts).strftime("%Y%m%d%H%M")}.png'
        r = chase_chart(sym, tf, ts, k, OUT + 'gallery/' + fn)
        better = r['pres'] > r['cres'] + 0.05
        side = 'खरेदी' if r['side'] == 'long' else 'विक्री'
        cap = (f'{sym} · {side} · घाईच्या एंट्रीचा स्टॉप {fm(r["cR"])} पॉइंट्स विरुद्ध संयमी एंट्रीचा {fm(r["pR"])} · '
               f'निकाल: घाई {r["cres"]:+.1f}R, संयम {r["pres"]:+.1f}R')
        man.append(dict(file=fn, label='Chase vs patient', tf=TFN[tf], date=r['date'], outcome='held' if better else 'failed',
                        badge_mr='संयम सरस (Patient)' if better else 'घाई सरस (Chase)', caption_mr=cap, cres=round(r['cres'], 2), pres=round(r['pres'], 2)))
    json.dump(man, open(OUT + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)
    return [(m['file'], m['cres'], m['pres']) for m in man]


if __name__ == '__main__':
    info = dict(n=len(T))
    info['p01'] = p01(); info['p02'] = p02(); info['p03'] = p03(); p04(); info['p05'] = p05(); info['p06'] = p06(); info['p07'] = p07()
    info['p08'] = p08(); info['p09'] = p09(); info['p10'] = p10(); p11(); p12(); info['p13'] = p13(); info['gallery'] = gallery()
    json.dump(info, open(OUT + 'facts_v2.json', 'w'), indent=1, default=str)
    print(json.dumps(info, indent=1, default=str))
