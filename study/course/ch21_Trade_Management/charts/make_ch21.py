"""Chapter 21 (Trade management) charts. All from data_pack; trades found by pa_style.find_setups (no look-ahead)."""
import sys, json
sys.path.insert(0, '/home/claude/trade-data/research/course/ch21_Trade_Management/charts')
sys.path.insert(0, '/home/claude/trade-data/research/course')
from pa_style import *
from sd import zones
OUT = '/home/claude/trade-data/research/course/ch21_Trade_Management/charts/'
fm = lambda v: f'{v:,.0f}'

ND = load('NIFTY', 'D'); BD = load('BANKNIFTY', 'D')


def get_setup(df, ts, k=3):
    S = find_setups(df, k=k)
    return [x for x in S if df.index[x['t']] == pd.Timestamp(ts)][0]


MAIN = get_setup(ND, '2023-06-27')
A0 = MAIN['base'] - 6; B0 = MAIN['t'] + 32
DM = ND.iloc[A0:B0]
h, l, c = ND.high.values, ND.low.values, ND.close.values


def base_chart(title, a=A0, b=B0, df=ND, pad=(0.08, 0.10), right=0.80):
    d = df.iloc[a:b]
    fig, ax = newfig(title); fig.subplots_adjust(left=0.07, right=right, top=0.93, bottom=0.08)
    candles(ax, d); style(ax)
    lo, hi = d.low.min(), d.high.max(); r = hi - lo
    ax.set_ylim(lo - pad[0] * r, hi + pad[1] * r); ax.set_xlim(-1, len(d) + 0.5)
    xt(ax, d, 'D', n=7)
    return fig, ax, d


def stop_steps(ax, path, a, color, lw=2.0, ls='-'):
    """path entries (i, stop-after-close-of-i) -> stop effective on bar i+1."""
    xs, ys = [], []
    for bi, st in path[:-1]:
        x = bi + 1 - a; xs += [x - 0.5, x + 0.5]; ys += [st, st]
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, zorder=6)


def mark_setup(ax, s, a, df=ND, full=True):
    L = s['side'] == 'long'
    t = s['t'] - a
    circle(ax, t, s['entry'])
    hline(ax, t - 0.5, t + 3.5, s['entry'], WHITE, '--', 1.2)
    hline(ax, t - 0.5, t + 3.5, s['stop'], DN if L else DN, '-', 2.0)


# ---------- c01: initial stop from structure ----------
def c01():
    s = MAIN; a = A0
    fig, ax, d = base_chart('NIFTY · Daily · Initial stop from structure (pullback low + buffer)', a, s['t'] + 8)
    t = s['t'] - a; pb = s['pb'] - a; sw = s['swing'] - a; bs = s['base'] - a
    e, st, R = s['entry'], s['stop'], s['R']
    ax.axhspan(st, e, xmin=0, xmax=1, color=DN, alpha=0.0)
    ax.add_patch(Rectangle((t - 0.5, st), 9, e - st, color=DN, alpha=0.13, zorder=1))
    ax.add_patch(Rectangle((t - 0.5, e), 9, 2 * R, color=UP, alpha=0.10, zorder=1))
    for y, col, ls in ((e, WHITE, '--'), (st, DN, '-'), (e + R, UP, ':'), (e + 2 * R, UP, ':')):
        hline(ax, t - 0.5, len(d) - 0.5, y, col, ls, 1.6)
    hline(ax, pb - 0.5, t + 0.5, l[s['pb']], GOLD, ':', 1.2)
    circle(ax, t, e)
    tag(ax, 'Higher low (trend intact)', (bs, l[s['base']]), (bs + 1, l[s['base']] - 0.06 * (ax.get_ylim()[1] - ax.get_ylim()[0])))
    tag(ax, 'Swing high', (sw, h[s['swing']]), (sw - 6, h[s['swing']] + 260))
    tag(ax, 'Pullback low', (pb, l[s['pb']]), (pb - 4, l[s['pb']] - 110))
    tag(ax, 'Commitment candle\n= entry on close', (t, e), (t + 5, e - 90))
    margin_labels(ax, len(d) + 0.6, [(e + 2 * R, f'2R  {fm(e + 2 * R)}', UP, len(d) - 0.5), (e + R, f'1R  {fm(e + R)}', UP, len(d) - 0.5),
                                    (e, f'Entry {fm(e)}', WHITE, len(d) - 0.5), (st, f'Stop {fm(st)}', DN, len(d) - 0.5)])
    box(ax, 0.6, ax.get_ylim()[1] - 0.06 * (ax.get_ylim()[1] - ax.get_ylim()[0]),
        f'Stop = pullback low {fm(l[s["pb"]])} - buffer {fm(l[s["pb"]] - st)} (0.1 ATR)   |   1R = {fm(R)} pts', GOLD, 10.5, ha='left')
    save(fig, OUT + 'c01_initial_stop.png')


# ---------- c02: stop beyond zone distal ----------
def c02():
    df = ND; Z = zones(df, legK=1.0, legBody=0.5, outK=1.3, outBody=0.55, baseBody=0.55, baseRangeK=1.0, maxBase=4)
    z = [x for x in Z if df.index[x['lo']] == pd.Timestamp('2026-01-08')][0]
    hh, ll, cc = df.high.values, df.low.values, df.close.values; A = atr(df).values
    j = z['lo']; ft = next(m for m in range(j + 2, len(df)) if hh[m] >= z['prox'])
    a = z['li'] - 6; b = ft + 22; d = df.iloc[a:b]
    buf = 0.1 * A[ft]; stop = z['dist'] + buf; entry = z['prox']; R = stop - entry
    fig, ax, d = base_chart('NIFTY · Daily · Supply zone: stop above distal + buffer', a, b, df)
    xs = z['b0'] - a - 0.5
    ax.add_patch(Rectangle((xs, z['prox']), len(d) - xs - 0.5, z['dist'] - z['prox'], color=DN, alpha=0.18, zorder=1))
    hline(ax, xs, len(d) - 0.5, z['prox'], DN, '-', 1.4); hline(ax, xs, len(d) - 0.5, z['dist'], DN, '--', 1.2)
    hline(ax, ft - a - 0.5, len(d) - 0.5, stop, GOLD, '-', 2.0)
    circle(ax, ft - a, hh[ft])
    lowi = ft + int(np.argmin(ll[ft:b])); mv = entry - ll[lowi]
    yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    tag(ax, 'First return to supply\n(entry at proximal)', (ft - a, hh[ft]), (ft - a - 9, (z['prox'] + z['dist']) / 2))
    tag(ax, f'High stayed {fm(z["dist"] - hh[ft:b].max())} pts\nbelow distal', (ft - a, hh[ft]), (ft - a + 11, (z['prox'] + z['dist']) / 2))
    tag(ax, f'Move after entry: {fm(mv)} pts = {mv / R:.1f}R', (lowi - a, ll[lowi]), (lowi - a - 6, ll[lowi] - 0.04 * yr))
    margin_labels(ax, len(d) + 0.6, [(stop, f'Stop {fm(stop)}', GOLD, len(d) - 0.5), (z['dist'], f'Distal {fm(z["dist"])}', DN, len(d) - 0.5),
                                    (z['prox'], f'Proximal {fm(z["prox"])}', DN, len(d) - 0.5)])
    box(ax, 0.6, ax.get_ylim()[0] + 0.06 * yr, f'Buffer = 0.1 ATR = {fm(buf)} pts   |   1R = {fm(R)} pts', GOLD, 10.5, ha='left')
    save(fig, OUT + 'c02_zone_distal_stop.png')
    return dict(prox=z['prox'], dist=z['dist'], stop=stop, R=R, mv=mv)


# ---------- c03: never widen ----------
def c03():
    df = ND; s = get_setup(df, '2020-05-22')
    r = manage(df, s, 'fixed'); hh, ll, cc = df.high.values, df.low.values, df.close.values
    a = s['t'] - 25; b = r['exit_i'] + 16; d = df.iloc[a:b]
    fig, ax, d = base_chart('NIFTY · Daily · Stop hit: exit at the plan, never move the stop away', a, b, df)
    t = s['t'] - a; ex = r['exit_i'] - a; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    hline(ax, t - 0.5, ex + 0.5, s['stop'], DN, '-', 2.0); hline(ax, t - 0.5, ex + 0.5, s['entry'], WHITE, '--', 1.2)
    w1 = s['stop'] + s['R']; w2 = s['stop'] + 2 * s['R']
    hline(ax, ex - 0.5, len(d) - 0.5, w1, GREY, ':', 1.4); hline(ax, ex - 0.5, len(d) - 0.5, w2, GREY, ':', 1.4)
    circle(ax, t, s['entry']); circle(ax, ex, s['stop'], WHITE)
    hi_i = r['exit_i'] + int(np.argmax(hh[r['exit_i']:b])); adv = (hh[hi_i] - s['entry']) / s['R']
    tag(ax, 'Short entry\n(commitment candle)', (t, s['entry']), (t - 7, s['entry'] - 0.12 * yr))
    tag(ax, 'Stop hit: loss = 1R', (ex, s['stop']), (ex - 8, s['stop'] + 0.10 * yr), WHITE)
    tag(ax, f'Price went on to {adv:.1f}R\nagainst the entry', (hi_i - a, hh[hi_i]), (hi_i - a - 7, hh[hi_i] - 0.02 * yr), DN)
    margin_labels(ax, len(d) + 0.6, [(s['stop'], f'Stop {fm(s["stop"])}', DN, len(d) - 0.5), (s['entry'], f'Entry {fm(s["entry"])}', WHITE, ex + 0.5),
                                    (w1, f'"Widened" +1R: hit', GREY, len(d) - 0.5), (w2, f'"Widened" +2R: hit', GREY, len(d) - 0.5)])
    save(fig, OUT + 'c03_never_widen.png')
    return dict(adv=adv, R=s['R'], entry=s['entry'], stop=s['stop'])


# ---------- c04: break-even ----------
def run(method, **kw):
    return manage(ND, MAIN, method, **kw)


def c04():
    s = MAIN; a = A0 + 10; b = s['t'] + 12
    r = run('be', tgtR=99, maxbars=30)
    fig, ax, d = base_chart('NIFTY · Daily · Stop to break-even after +1R', a, b)
    t = s['t'] - a; e, R = s['entry'], s['R']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    path = [p for p in r['path'] if p[0] < b - 1]
    stop_steps(ax, path + [path[-1]], a, GOLD)
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2); hline(ax, t - 0.5, len(d) - 0.5, e + R, UP, ':', 1.4)
    circle(ax, t, e)
    k = next(i for i in range(s['t'] + 1, b) if h[i] >= e + R)
    circle(ax, k - a, h[k], UP)
    tag(ax, 'Entry', (t, e), (t - 4, e + 0.10 * yr))
    tag(ax, '+1R reached', (k - a, h[k]), (k - a - 4, h[k] + 0.12 * yr), UP)
    tag(ax, 'From the next bar the stop sits at entry:\nworst case now = 0R (a scratch)', (k - a + 1.5, e), (k - a + 4.5, e - 0.17 * yr))
    margin_labels(ax, len(d) + 0.6, [(e + R, f'+1R {fm(e + R)}', UP, len(d) - 0.5), (e, f'Entry = new stop {fm(e)}', WHITE, len(d) - 0.5),
                                    (s['stop'], f'Initial stop {fm(s["stop"])}', DN, t + 1.5)])
    save(fig, OUT + 'c04_breakeven.png')


# ---------- c05: partials ----------
def c05():
    s = MAIN; a = A0 + 10; b = s['t'] + 12
    r = run('partial')
    fig, ax, d = base_chart('NIFTY · Daily · Scale out: half at 1R, stop to entry, rest at 3R', a, b)
    t = s['t'] - a; e, R = s['entry'], s['R']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    for m, col in ((1, UP), (3, UP)):
        hline(ax, t - 0.5, len(d) - 0.5, e + m * R, col, ':', 1.4)
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2)
    stop_steps(ax, r['path'], a, GOLD)
    circle(ax, t, e)
    pi, ppx, _ = r['partials'][0]; circle(ax, pi - a, ppx, UP); circle(ax, r['exit_i'] - a, r['exit_px'], UP)
    tag(ax, 'Sell 50% at +1R', (pi - a, ppx), (pi - a - 4.5, ppx + 0.13 * yr), UP)
    tag(ax, 'Last 50% at +3R', (r['exit_i'] - a, r['exit_px']), (r['exit_i'] - a - 5, r['exit_px'] + 0.08 * yr), UP)
    box(ax, 0.6, ax.get_ylim()[1] - 0.06 * yr, f'Result: 0.5 x 1R + 0.5 x 3R = {r["exitR"]:.1f}R   |   after the first sale the worst case is +0.5R', GOLD, 10.5, ha='left')
    margin_labels(ax, len(d) + 0.6, [(e + 3 * R, f'+3R {fm(e + 3 * R)}', UP, len(d) - 0.5), (e + R, f'+1R {fm(e + R)}', UP, len(d) - 0.5),
                                    (e, f'Entry {fm(e)}', WHITE, len(d) - 0.5), (s['stop'], f'Initial stop {fm(s["stop"])}', DN, t + 1.5)])
    save(fig, OUT + 'c05_partials.png')
    return r['exitR']


# ---------- c06: 3-bar trailing with inside-bar skip ----------
def c06():
    s = MAIN; a = s['t'] - 3; r = run('nbar'); b = r['exit_i'] + 4
    fig, ax, d = base_chart('NIFTY · Daily · 3-bar trailing stop (inside bars are skipped)', a, b)
    t = s['t'] - a; e, R = s['entry'], s['R']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    stop_steps(ax, r['path'], a, GOLD)
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2)
    circle(ax, t, e); circle(ax, r['exit_i'] - a, r['exit_px'], WHITE)
    mig = next(i for i, (bi, st) in enumerate(r['path']) if st != s['stop'])
    mi = r['path'][mig][0]
    for i in range(s['t'] + 1, r['exit_i'] + 1):
        if inside(h, l, i):
            ax.text(i - a, h[i] + 0.025 * yr, 'IB', color=VIOLET, fontsize=9.5, fontweight='bold', ha='center', zorder=9)
    tag(ax, 'Entry', (t, e), (t + 3.5, e - 0.10 * yr))
    tag(ax, 'Close above the old swing high:\nstop moves to the 3-bar low', (mi - a, c[mi]), (mi - a - 0.5, c[mi] + 0.22 * yr))
    tag(ax, f'Exit {fm(r["exit_px"])} = +{r["exitR"]:.1f}R', (r['exit_i'] - a, r['exit_px']), (r['exit_i'] - a - 5, r['exit_px'] - 0.14 * yr), WHITE)
    legend_box(ax, [('Gold steps = stop for each bar', GOLD), ('IB = inside bar (not counted)', VIOLET)])
    margin_labels(ax, len(d) + 0.6, [(e, f'Entry {fm(e)}', WHITE, len(d) - 0.5), (s['stop'], f'Initial stop {fm(s["stop"])}', DN, t + 2)])
    save(fig, OUT + 'c06_nbar_trail.png')
    return r


# ---------- c06s: schematic of counting ----------
def c06s():
    fig, ax = newfig('Schematic · How to count a 3-bar low (long trade)')
    fig.subplots_adjust(left=0.04, right=0.98, top=0.92, bottom=0.06)
    bars = [(100, 104, 99, 103.5), (103.5, 107, 102, 106.5), (106.5, 106.8, 103.8, 105), (105, 109.5, 104.6, 109), (109, 109.3, 106.8, 108.6), (108.6, 112, 107.5, 111.6)]
    d = pd.DataFrame(bars, columns=['open', 'high', 'low', 'close'])
    for i, (o, hh, ll, cc) in enumerate(bars):
        x = i * 1.6
        col = UP if cc >= o else DN
        ax.plot([x, x], [ll, hh], color=col, lw=2); ax.add_patch(Rectangle((x - 0.35, min(o, cc)), 0.7, abs(cc - o), color=col, zorder=4))
    ins = [2, 4]
    for i in ins:
        ax.text(i * 1.6, bars[i][1] + 0.5, 'Inside bar\nskip', color=VIOLET, ha='center', fontsize=11, fontweight='bold')
    counted = [5, 3, 1]
    for n, i in enumerate(counted):
        ax.text(i * 1.6, bars[i][2] - 0.9, f'count {n + 1}', color=GOLD, ha='center', fontsize=11.5, fontweight='bold')
    lv = min(bars[i][2] for i in counted)
    ax.plot([1.6 - 0.6, 5 * 1.6 + 1.2], [lv, lv], color=GOLD, lw=2.2)
    ax.text(5 * 1.6 + 1.3, lv, f'3-bar low = new stop', color=GOLD, va='center', fontsize=12, fontweight='bold')
    ax.text(-0.4, 112.6, 'Count back from the latest bar. Inside bars (high and low within the previous bar) do not use up a count.', color=TXT, fontsize=11.5)
    ax.set_xlim(-0.8, 12.5); ax.set_ylim(97.5, 113.6); ax.axis('off')
    save(fig, OUT + 'c06s_count_schematic.png')


# ---------- c07: swing trailing ----------
def c07():
    s = MAIN; a = s['t'] - 3; r = run('swing'); b = r['exit_i'] + 4
    fig, ax, d = base_chart('NIFTY · Daily · Swing trailing: stop under each new higher low', a, b)
    t = s['t'] - a; e = s['entry']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    stop_steps(ax, r['path'], a, VIOLET)
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2)
    circle(ax, t, e); circle(ax, r['exit_i'] - a, r['exit_px'], WHITE)
    sh, sl = pivots(ND, 2)
    piv = [j for j in sl if s['t'] <= j < r['exit_i'] - 2]
    for j in piv:
        ax.scatter([j - a], [l[j] - 0.02 * yr], marker='^', color=VIOLET, s=70, zorder=9)
    if piv:
        j = piv[0]; tag(ax, 'Higher low confirmed\n(2 bars each side)', (j - a, l[j] - 0.03 * yr), (j - a + 3, l[j] - 0.16 * yr), VIOLET)
    tag(ax, f'Exit {fm(r["exit_px"])} = +{r["exitR"]:.1f}R', (r['exit_i'] - a, r['exit_px']), (r['exit_i'] - a - 6, r['exit_px'] - 0.12 * yr), WHITE)
    margin_labels(ax, len(d) + 0.6, [(e, f'Entry {fm(e)}', WHITE, len(d) - 0.5), (s['stop'], f'Initial stop {fm(s["stop"])}', DN, t + 2)])
    legend_box(ax, [('Violet steps = swing stop', VIOLET), ('Triangles = confirmed higher lows', VIOLET)])
    save(fig, OUT + 'c07_swing_trail.png')
    return r


# ---------- c08: tightening ----------
def c08():
    s = MAIN; a = s['t'] - 3; r3 = run('nbar'); rt = run('nbar', tighten=(2, 3.5)); b = r3['exit_i'] + 4
    fig, ax, d = base_chart('NIFTY · Daily · Tightening the trail 3 -> 2 -> 1 bar as profit grows', a, b)
    t = s['t'] - a; e, R = s['entry'], s['R']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    stop_steps(ax, r3['path'], a, GOLD, 1.6, '--'); stop_steps(ax, rt['path'], a, UP, 2.2)
    hline(ax, t - 0.5, len(d) - 0.5, e + 2 * R, GREY, ':', 1.2); hline(ax, t - 0.5, len(d) - 0.5, e + 3.5 * R, GREY, ':', 1.2)
    circle(ax, rt['exit_i'] - a, rt['exit_px'], UP); circle(ax, r3['exit_i'] - a, r3['exit_px'], GOLD)
    tag(ax, f'Tight trail exit +{rt["exitR"]:.1f}R', (rt['exit_i'] - a, rt['exit_px']), (rt['exit_i'] - a + 3, rt['exit_px'] - 0.17 * yr), UP)
    tag(ax, f'3-bar trail exit +{r3["exitR"]:.1f}R', (r3['exit_i'] - a, r3['exit_px']), (r3['exit_i'] - a + 1, r3['exit_px'] - 0.24 * yr), GOLD)
    margin_labels(ax, len(d) + 0.6, [(e + 3.5 * R, '+3.5R: switch to 1-bar', GREY, len(d) - 0.5), (e + 2 * R, '+2R: switch to 2-bar', GREY, len(d) - 0.5),
                                    (e, f'Entry {fm(e)}', WHITE, t + 2)])
    hline(ax, t - 0.5, t + 2, e, WHITE, '--', 1.2)
    legend_box(ax, [('Teal = tightening trail', UP), ('Gold dashed = plain 3-bar trail', GOLD)])
    save(fig, OUT + 'c08_tighten.png')
    return rt, r3


# ---------- c09: lower-timeframe exit (NIFTY 15M + 5M) ----------
def c09():
    d15 = load('NIFTY', '15M'); d5 = load('NIFTY', '5M')
    s = get_setup(d15, '2026-09-08 12:45:00', k=3)
    r = manage(d15, s, 'nbar')
    sh5, sl5 = pivots(d5, 2); e, R = s['entry'], s['R']
    i0 = d5.index.searchsorted(d15.index[s['t']] + pd.Timedelta(minutes=15)); armed = False; arm_i = None
    for i in range(i0, len(d5)):
        if d5.high.iloc[i] >= s['stop']: break
        if (e - d5.low.iloc[i]) / R >= 2 and not armed: armed = True; arm_i = i
        if armed:
            piv = [j for j in sh5 if j + 2 <= i and j >= i0]
            if piv and d5.close.iloc[i] > d5.high.iloc[piv[-1]]:
                xi = i; lv = d5.high.iloc[piv[-1]]; pj = piv[-1]; break
    xr = (e - d5.close.iloc[xi]) / R
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    ax1 = fig.add_axes([0.06, 0.10, 0.40, 0.78]); ax2 = fig.add_axes([0.53, 0.10, 0.40, 0.78])
    for ax in (ax1, ax2): ax.set_facecolor(BG)
    a = s['t'] - 14; b = s['t'] + 26; d = d15.iloc[a:b]
    candles(ax1, d, w=0.6); style(ax1)
    t = s['t'] - a
    hline(ax1, t - 0.5, len(d), e, WHITE, '--', 1.2); hline(ax1, t - 0.5, len(d), s['stop'], DN, '-', 1.8)
    circle(ax1, t, e, s=200)
    x15 = d15.index.searchsorted(d5.index[xi].floor('15min')) - a
    circle(ax1, x15, d5.close.iloc[xi], WHITE, s=200)
    yr = d.high.max() - d.low.min(); ax1.set_ylim(d.low.min() - 0.1 * yr, d.high.max() + 0.12 * yr); ax1.set_xlim(-1, len(d))
    ax1.set_title('NIFTY · 15 Min · trade timeframe', color=TXT, fontsize=12, loc='left', fontweight='bold')
    tag(ax1, 'Short entry', (t, e), (t - 5, e + 0.12 * yr), fs=10)
    tag(ax1, 'Exit from\n5-min signal', (x15, d5.close.iloc[xi]), (x15 - 6, d5.close.iloc[xi] - 0.10 * yr), WHITE, fs=10)
    xt(ax1, d, '15M', n=4)
    a5 = arm_i - 30; b5 = xi + 14; e5 = d5.iloc[a5:b5]
    candles(ax2, e5, w=0.6); style(ax2, left=False)
    yr5 = e5.high.max() - e5.low.min(); ax2.set_ylim(e5.low.min() - 0.12 * yr5, e5.high.max() + 0.16 * yr5); ax2.set_xlim(-1, len(e5))
    ax2.set_title('NIFTY · 5 Min · lower timeframe for the exit', color=TXT, fontsize=12, loc='left', fontweight='bold')
    hline(ax2, pj - a5 - 0.5, xi - a5 + 0.5, lv, GOLD, '-', 1.8)
    circle(ax2, xi - a5, d5.close.iloc[xi], WHITE, s=200)
    lowi = a5 + int(np.argmin(d5.low.values[a5:xi]))
    tag(ax2, 'Lowest low: sellers\nstop making progress', (lowi - a5, d5.low.iloc[lowi]), (lowi - a5 - 9, d5.low.iloc[lowi] + 0.02 * yr5), fs=10)
    tag(ax2, 'Last 5-min\nlower high', (pj - a5, lv), (pj - a5 - 6, lv + 0.12 * yr5), fs=10)
    tag(ax2, f'Close above it:\nexit +{xr:.1f}R', (xi - a5, d5.close.iloc[xi]), (xi - a5 + 1, d5.close.iloc[xi] + 0.30 * yr5), WHITE, fs=10)
    xt(ax2, e5, '5M', n=3)
    save(fig, OUT + 'c09_ltf_exit.png')
    return dict(xr=xr, nbarR=r['exitR'], R=R)


# ---------- c10: stagnation ----------
def c10():
    df = ND; s = get_setup(df, '2026-07-02'); rs = manage(df, s, 'stag'); rf = manage(df, s, 'fixed')
    hh, ll, cc = df.high.values, df.low.values, df.close.values
    a = s['t'] - 20; b = min(len(df), rf['exit_i'] + 6)
    fig, ax, d = base_chart('NIFTY · Daily · Stagnation exit (8 bars without a new high)', a, b, df)
    t = s['t'] - a; e = s['entry']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2); hline(ax, t - 0.5, len(d) - 0.5, s['stop'], DN, '-', 1.8)
    best = s['t'] + 1 + int(np.argmax(hh[s['t'] + 1:rs['exit_i'] + 1]))
    ax.add_patch(Rectangle((best - a + 0.5, ax.get_ylim()[0]), rs['exit_i'] - best, yr, color=GOLD, alpha=0.08, zorder=0))
    circle(ax, t, e); circle(ax, best - a, hh[best], UP); circle(ax, rs['exit_i'] - a, rs['exit_px'], GOLD); circle(ax, rf['exit_i'] - a, s['stop'], WHITE)
    tag(ax, 'Long entry', (t, e), (t - 6, e + 0.10 * yr))
    tag(ax, 'Last new high', (best - a, hh[best]), (best - a + 4, hh[best] + 0.02 * yr), UP)
    tag(ax, f'8 bars, no progress:\nexit at close {rs["exitR"]:+.1f}R', (rs['exit_i'] - a, rs['exit_px']), (rs['exit_i'] - a + 6, rs['exit_px'] + 0.10 * yr))
    tag(ax, f'Holding on: stop hit {rf["exitR"]:+.1f}R', (rf['exit_i'] - a, s['stop']), (rf['exit_i'] - a - 8, s['stop'] - 0.07 * yr), WHITE)
    margin_labels(ax, len(d) + 0.6, [(e, f'Entry {fm(e)}', WHITE, len(d) - 0.5), (s['stop'], f'Stop {fm(s["stop"])}', DN, len(d) - 0.5)])
    save(fig, OUT + 'c10_stagnation.png')
    return rs['exitR'], rf['exitR']


# ---------- c11: scaling in ----------
def c11():
    s = MAIN; e, R = s['entry'], s['R']
    # add-on: first pullback after the stop is at break-even, then a bullish close above the prior high (same commitment rule)
    rb = run('be', tgtR=99, maxbars=40)
    be_i = next(bi for bi, st in rb['path'] if st >= e)
    hh, ll, cc, oo = h, l, c, ND.open.values
    add = None
    for i in range(be_i + 3, be_i + 25):
        if cc[i] > oo[i] and cc[i] > hh[i - 1] and ll[i - 1] < ll[i - 2] or (cc[i] > hh[i - 1] and min(ll[i - 3:i]) < ll[i - 4]):
            if i > be_i + 2: add = i; break
    pl = add - 1 - int(np.argmin(ll[add - 3:add][::-1]))
    pl = add - 3 + int(np.argmin(ll[add - 3:add]))
    a_stop = ll[pl] - 0.1 * s['atr']; a_e = cc[add]; aR = a_e - a_stop
    r1 = run('nbar')
    a = s['t'] - 3; b = r1['exit_i'] + 4
    fig, ax, d = base_chart('NIFTY · Daily · Scaling in: add only to a winner, on a new pullback', a, b)
    t = s['t'] - a; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    stop_steps(ax, r1['path'], a, GOLD)
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2)
    hline(ax, add - a - 0.5, len(d) - 0.5, a_e, BLUE, '--', 1.2)
    circle(ax, t, e); circle(ax, add - a, a_e, BLUE)
    stop_at_add = [st for bi, st in r1['path'] if bi == add - 1][0]
    tag(ax, 'Unit 1: entry', (t, e), (t + 4, e - 0.08 * yr))
    tag(ax, 'Unit 2 added: pullback + new\ncommitment candle, unit 1 already safe', (add - a, a_e), (add - a - 6, a_e + 0.20 * yr), BLUE)
    exit_px = r1['exit_px']; tot = (exit_px - e) / R + (exit_px - a_e) / R
    tag(ax, f'Both exit on the trail {fm(exit_px)}', (r1['exit_i'] - a, exit_px), (r1['exit_i'] - a + 1, exit_px - 0.32 * yr), WHITE)
    margin_labels(ax, len(d) + 0.6, [(a_e, f'Unit 2 entry {fm(a_e)}', BLUE, len(d) - 0.5), (e, f'Unit 1 entry {fm(e)}', WHITE, len(d) - 0.5)])
    box(ax, 0.6, ax.get_ylim()[1] - 0.05 * yr, f'Risk on unit 2 = {fm(a_e - stop_at_add)} pts to the shared stop  |  unit 1 locked above entry', GOLD, 10.5, ha='left')
    save(fig, OUT + 'c11_scale_in.png')
    return dict(add_date=str(ND.index[add].date()), a_e=a_e, exit_px=exit_px, u1=(exit_px - e) / R, u2pts=exit_px - a_e)


# ---------- c12: same trade, every method ----------
def c12():
    names = [('Fixed 2R', 'fixed', {}), ('Break-even + 2R', 'be', {}), ('Half at 1R, rest 3R', 'partial', {}),
             ('3-bar trail', 'nbar', {}), ('Swing trail', 'swing', {}), ('Tightening trail', 'nbar', dict(tighten=(2, 3.5)))]
    vals = [run(m, **kw)['exitR'] for _, m, kw in names]
    bars_held = [run(m, **kw)['exit_i'] - MAIN['t'] for _, m, kw in names]
    fig, ax = newfig('NIFTY · Daily · Same entry, six ways to manage it (result in R)')
    fig.subplots_adjust(left=0.22, right=0.95, top=0.92, bottom=0.1)
    y = np.arange(len(names))[::-1]
    ax.barh(y, vals, color=[GREY, BLUE, UP, GOLD, VIOLET, UP], height=0.6, zorder=3)
    for yy, v, n in zip(y, vals, bars_held):
        ax.text(v + 0.06, yy, f'{v:+.1f}R  ({n} bars held)', color=TXT, va='center', fontsize=11.5, fontweight='bold')
    ax.set_yticks(y); ax.set_yticklabels([n for n, _, _ in names], fontsize=12, color=TXT)
    style(ax); ax.set_xlim(0, max(vals) * 1.35); ax.set_xlabel('R multiple (1R = initial risk)', color=TXT)
    save(fig, OUT + 'c12_same_trade.png')
    return dict(zip([n for n, _, _ in names], [round(v, 2) for v in vals]))


# ---------- c13: all trades ----------
def c13():
    meths = [('Fixed 2R', 'fixed', {}), ('BE + 2R', 'be', {}), ('Half 1R / 3R', 'partial', {}), ('3-bar trail', 'nbar', {}),
             ('Swing trail', 'swing', {}), ('Tightening', 'nbar', dict(tighten=(2, 3.5)))]
    stats = {}
    allr = {n: [] for n, _, _ in meths}
    for df in (ND, BD):
        for s in find_setups(df, k=3):
            for n, m, kw in meths: allr[n].append(manage(df, s, m, **kw)['exitR'])
    for n in allr:
        v = np.array(allr[n]); streak = mx = 0
        for x in v:
            streak = streak + 1 if x < -0.05 else 0; mx = max(mx, streak)
        stats[n] = dict(n=len(v), win=float((v > 0.05).mean() * 100), scratch=float((abs(v) <= 0.05).mean() * 100), avg=float(v.mean()), best=float(v.max()), streak=mx, total=float(v.sum()))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.subplots_adjust(left=0.14, right=0.97, top=0.86, bottom=0.1, wspace=0.55)
    names = [n for n, _, _ in meths]; y = np.arange(len(names))[::-1]
    cols = [GREY, BLUE, UP, GOLD, VIOLET, UP]
    for ax, key, ttl, fmt in ((a1, 'win', 'Winning trades %', '{:.0f}%'), (a2, 'avg', 'Average result per trade (R)', '{:+.2f}R')):
        ax.set_facecolor(BG); v = [stats[n][key] for n in names]
        ax.barh(y, v, color=cols, height=0.6, zorder=3); style(ax)
        ax.set_yticks(y); ax.set_yticklabels(names, fontsize=11, color=TXT)
        ax.set_title(ttl, color=TXT, fontsize=12, loc='left', fontweight='bold')
        span = max(abs(min(v)), max(v))
        ax.set_xlim(min(0, min(v)) - 0.1 * span, max(v) + 0.45 * span)
        for yy, vv in zip(y, v): ax.text(max(vv, 0) + 0.04 * span, yy, fmt.format(vv), color=TXT, va='center', fontsize=11, fontweight='bold')
        ax.axvline(0, color=TXT, lw=0.8)
    fig.suptitle(f'NIFTY + BANKNIFTY · Daily · {stats[names[0]]["n"]} trades (2015-2026), same entries, six management methods',
                 color=TXT, fontsize=12.5, x=0.02, ha='left', fontweight='bold')
    fig.text(0.02, 0.02, 'Historical illustration on our test set; not a forecast. Stop checked before target inside a bar.', color=GREY, fontsize=10)
    save(fig, OUT + 'c13_all_trades.png')
    return stats


# ---------- c14: three phases schematic ----------
def c14():
    fig, ax = newfig('Schematic · The three phases of a stop after entry (long trade)')
    fig.subplots_adjust(left=0.05, right=0.97, top=0.92, bottom=0.08)
    x = np.arange(0, 40); rng = np.random.default_rng(3)
    price = 100 + np.concatenate([np.linspace(0, 1.2, 8), np.linspace(1.2, 3.2, 10), np.linspace(3.2, 6.5, 22)]) + rng.normal(0, 0.25, 40)
    ax.plot(x, price, color=TXT, lw=1.8)
    stop = np.concatenate([np.full(8, 98.6), np.full(10, 100.0), np.maximum.accumulate(np.concatenate([[100], price[19:] - 1.3]))[:22]])
    ax.step(x, stop, where='post', color=GOLD, lw=2.4)
    ax.axhline(100, color=WHITE, ls='--', lw=1)
    for xs, xe, t, col in ((0, 8, '1. Initial risk\nstop at structure', DN), (8, 18, '2. Risk removed\nstop at entry', BLUE), (18, 39, '3. Profit protected\nstop trails price', UP)):
        ax.axvspan(xs, xe, color=col, alpha=0.10)
        ax.text((xs + xe) / 2, 107.4, t, color=col, ha='center', fontsize=12.5, fontweight='bold', va='center')
    ax.text(0.3, 100.25, 'Entry', color=WHITE, fontsize=11, fontweight='bold')
    ax.text(30, stop[30] - 0.7, 'Stop (gold) only moves up', color=GOLD, fontsize=11.5, fontweight='bold')
    ax.set_ylim(97.5, 108.6); ax.set_xlim(-0.5, 39.5); ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_color(GRID)
    save(fig, OUT + 'c14_phases.png')


# ---------- gallery ----------
GAL = [('NIFTY', 'D', '2018-01-04', 3), ('NIFTY', 'D', '2022-07-27', 3), ('BANKNIFTY', 'D', '2021-10-04', 3), ('NIFTY', 'D', '2019-07-18', 3),
       ('BANKNIFTY', 'D', '2018-01-12', 3), ('NIFTY', 'D', '2026-02-19', 3), ('BANKNIFTY', '15M', '2026-07-21 13:45:00', 3), ('NIFTY', '15M', '2026-08-26 15:00:00', 3),
       ('NIFTY', 'W', '2019-03-01', 2), ('NIFTY', 'D', '2016-06-15', 3), ('BANKNIFTY', 'D', '2022-02-09', 3), ('NIFTY', 'D', '2015-07-13', 3),
       ('BANKNIFTY', '1H', '2026-07-31 12:15:00', 3), ('NIFTY', 'W', '2025-11-14', 2)]


def gallery():
    G = OUT + 'gallery/'; man = []
    for sym, tf, ts, k in GAL:
        df = load(sym, tf); S = find_setups(df, k=k); s = [x for x in S if df.index[x['t']] == pd.Timestamp(ts)][0]
        r = manage(df, s, 'nbar'); hh, ll = df.high.values, df.low.values
        L = s['side'] == 'long'; e, R = s['entry'], s['R']
        a = max(0, s['base'] - 4); b = min(len(df), r['exit_i'] + 6)
        d = df.iloc[a:b]
        out = 'won' if r['exitR'] > 0.05 else ('scratch' if r['exitR'] > -0.05 else 'stopped')
        title = f'{sym} · {TFN[tf]} · {"Long" if L else "Short"}: 3-bar trailing stop · {"+" if r["exitR"] >= 0 else ""}{r["exitR"]:.1f}R'
        fig, ax = newfig(title); fig.subplots_adjust(left=0.07, right=0.80, top=0.93, bottom=0.08)
        candles(ax, d, w=0.62 if len(d) < 60 else 0.5); style(ax)
        lo, hi = d.low.min(), d.high.max(); yr = hi - lo; ax.set_ylim(lo - (0.12 if L else 0.2) * yr, hi + (0.2 if L else 0.24) * yr); ax.set_xlim(-1, len(d) + 0.5)
        yr = ax.get_ylim()[1] - ax.get_ylim()[0]
        t = s['t'] - a; ex = r['exit_i'] - a
        stop_steps(ax, r['path'], a, GOLD)
        hline(ax, t - 0.5, ex + 0.5, e, WHITE, '--', 1.2)
        circle(ax, t, e); circle(ax, ex, r['exit_px'], WHITE)
        legend_box(ax, [('Gold circle = entry   White circle = exit', GOLD), ('Gold steps = stop level for each bar', GOLD)], fs=10, loc=(0.012, 0.975) if L else (0.012, 0.15))
        pb = s['pb'] - a; ypb = ll[s['pb']] if L else hh[s['pb']]
        tag(ax, 'Pullback ' + ('low' if L else 'high'), (pb, ypb), (pb - 3, ypb + (-0.12 if L else 0.12) * yr), fs=10.5)
        margin_labels(ax, len(d) + 0.6, [(e, f'Entry {fm(e)}', WHITE, ex + 0.5), (s['stop'], f'Initial stop {fm(s["stop"])}', DN, t + 1.5),
                                        (r['exit_px'], f'Exit {fm(r["exit_px"])}', GOLD, ex + 0.5)], gapf=0.08)
        xt(ax, d, tf, n=6)
        fn = f'{sym}_{tf}_{out}_{pd.Timestamp(ts).strftime("%Y%m%d%H%M")}.png'
        save(fig, G + fn)
        nb = r['exit_i'] - s['t']
        if out == 'won':
            cap = f'{"खरेदी" if L else "विक्री"} · 1R = {fm(R)} पॉइंट्स · स्टॉप टप्प्याटप्प्याने पुढे सरकला, {nb} कँडल्सनंतर {r["exitR"]:+.1f}R वर बाहेर'
        elif out == 'scratch':
            cap = f'{"खरेदी" if L else "विक्री"} · 1R = {fm(R)} पॉइंट्स · स्टॉप एंट्रीजवळ आला होता, ट्रेड जवळजवळ शून्यावर (Scratch) बंद'
        else:
            cap = f'{"खरेदी" if L else "विक्री"} · 1R = {fm(R)} पॉइंट्स · ' + (f'गॅपमुळे (Gap) स्टॉपपलीकडे उघडले, तोटा {r["exitR"]:.1f}R' if r['exitR'] < -1.05 else (f'स्टॉप एंट्रीवर सरकल्यावर लागला, फक्त {r["exitR"]:.1f}R' if r['exitR'] > -0.5 else f'स्टॉप लागला, तोटा {r["exitR"]:.1f}R पुरता मर्यादित; योजना पाळली'))
        man.append(dict(file=fn, label='Trailing stop', tf=TFN[tf], date=str(pd.Timestamp(ts).date()), outcome='held' if out != 'stopped' else 'failed',
                        badge_mr={'won': 'नफा (Won)', 'scratch': 'शून्य (Scratch)', 'stopped': 'स्टॉप (Stopped)'}[out],
                        caption_mr=f'{sym} · ' + cap, r=round(r['exitR'], 2)))
    json.dump(man, open(G + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
    return man


if __name__ == '__main__':
    info = {}
    c01(); info['c02'] = c02(); info['c03'] = c03(); c04(); info['c05'] = c05(); c06(); c06s(); c07(); c08()
    info['c09'] = c09(); info['c10'] = c10(); info['c11'] = c11(); info['c12'] = c12(); info['c13'] = c13(); c14()
    info['gallery'] = [(m['file'], m['r']) for m in gallery()]
    json.dump(info, open(OUT + 'facts.json', 'w'), indent=1, default=float)
    print(json.dumps(info, indent=1, default=float))
