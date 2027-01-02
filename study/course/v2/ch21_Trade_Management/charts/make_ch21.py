"""Chapter 21 v2 (Trade management) charts. All from data_pack; test entries = pa_style.find_setups (entry rule ours,
owner default A; no look-ahead). v2 management (SOURCE_AUDIT/v2/ch21): see d_pa_style.manage2 - target = next opposing
zone else impulse end, break-even only after the first partial, 3-bar trail counted from the extreme bar, tightening by
proximity to the target, no +1R / +2R / +3R / +3.5R / 8-bar / 0.1 ATR labels. Every slide number -> facts_v2.json."""
import sys, json
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from d_pa_style import *
from sd import zones          # v1 zone definition, used only for the c02 example (S06 KEEP)
OUT = '/home/claude/trade-data/research/course/v2/ch21_Trade_Management/charts/'
fm = lambda v: f'{v:,.0f}'
FXP = OUT + 'facts_v2.json'
FX = {}


def put(k, v, src):
    v = v.item() if hasattr(v, 'item') else v
    if isinstance(v, (list, tuple)): v = [x.item() if hasattr(x, 'item') else x for x in v]
    FX[k] = {'value': v, 'source': src}

ND = load('NIFTY', 'D'); BD = load('BANKNIFTY', 'D')


def get_setup(df, ts, k=3):
    S = find_setups(df, k=k)
    return [x for x in S if df.index[x['t']] == pd.Timestamp(ts)][0]


MAIN = get_setup(ND, '2023-06-27')
TG, TGK, ZH = target_for(ND, MAIN, 'NIFTY')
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
        f'Stop = a little below the pullback low {fm(l[s["pb"]])}   |   1R = {fm(R)} pts', GOLD, 10.5, ha='left')
    save(fig, OUT + 'c01_initial_stop.png')
    put('m_entry', round(e), 'MAIN entry'); put('m_stop', round(st), 'MAIN stop'); put('m_R', round(R), 'MAIN 1R pts'); put('m_pbl', round(l[s['pb']]), 'MAIN pullback low')
    put('m_date', str(ND.index[s['t']].date()), 'MAIN entry date'); put('m_tgt', round(TG), 'MAIN target'); put('m_tgt_kind', TGK, 'MAIN target kind')
    put('m_tgt_R', round((TG - e) / R, 2), 'MAIN target distance in R')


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
    box(ax, 0.6, ax.get_ylim()[0] + 0.06 * yr, f'Stop a little beyond the distal   |   1R = {fm(R)} pts', GOLD, 10.5, ha='left')
    save(fig, OUT + 'c02_zone_distal_stop.png')
    put('z_gap', round(z['dist'] - hh[ft:b].max()), 'c02 high stayed below distal'); put('z_mv', round(mv), 'c02 move after entry'); put('z_mvR', round(mv / R, 1), 'c02 move in R')
    return dict(prox=z['prox'], dist=z['dist'], stop=stop, R=R, mv=mv)


# ---------- c03: never widen ----------
def c03():
    df = ND; s = get_setup(df, '2020-05-22')
    tg, _, _ = target_for(df, s, 'NIFTY'); r = manage2(df, s, 'fixed', tgt=tg); assert r['reason'] == 'stop'; hh, ll, cc = df.high.values, df.low.values, df.close.values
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
    put('w_adv', round(adv, 1), 'c03 adverse move in R'); put('w_loss', round(r['exitR'], 1), 'c03 loss R')
    return dict(adv=adv, R=s['R'], entry=s['entry'], stop=s['stop'])


# ---------- c04: break-even (book) vs our invalidation (show both) ----------
def run(method, **kw):
    return manage2(ND, MAIN, method, tgt=TG, zh=ZH, **kw)


def c04():
    s = MAIN; a = A0 + 10; b = s['t'] + 12
    r = run('partial')
    fig, ax, d = base_chart('NIFTY · Daily · Book: stop to entry after the first partial sale  |  Our method: exit only on a real break', a, b)
    t = s['t'] - a; e, R = s['entry'], s['R']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    path = [p for p in r['path'] if p[0] < b - 1]
    stop_steps(ax, path + [path[-1]], a, GOLD)
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2); hline(ax, t - 0.5, len(d) - 0.5, e + R, UP, ':', 1.4)
    hline(ax, t - 0.5, len(d) - 0.5, s['stop'], DN, ':', 1.6)
    circle(ax, t, e)
    pi, ppx, _ = r['partials'][0]; circle(ax, pi - a, ppx, UP)
    tag(ax, 'Entry', (t, e), (t - 4, e + 0.10 * yr))
    tag(ax, 'Book: half sold at the first\ntarget, then stop to entry', (pi - a, ppx), (pi - a - 5, ppx + 0.13 * yr), UP)
    tag(ax, 'Our method: the invalidation stays;\nexit only on a real break, not on a touch', (t + 2, s['stop']), (t + 10, s['stop'] + 0.07 * yr), DN)
    margin_labels(ax, len(d) + 0.6, [(e + R, f'First target {fm(e + R)}', UP, len(d) - 0.5), (e, f'Entry {fm(e)}', WHITE, len(d) - 0.5),
                                    (s['stop'], f'Invalidation {fm(s["stop"])}', DN, len(d) - 0.5)])
    save(fig, OUT + 'c04_breakeven.png')
    put('be_first_tgt', round(e + R), 'c04 first target price (+1R, R25 rule 21 / AZ 5.6 first target)')


# ---------- c05: partials ----------
def c05():
    s = MAIN; r = run('partial'); a = A0 + 10; b = max(s['t'] + 12, r['exit_i'] + 3)
    fig, ax, d = base_chart('NIFTY · Daily · Scale out: half at the first target, stop to entry, rest at the opposing area', a, b)
    t = s['t'] - a; e, R = s['entry'], s['R']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    hline(ax, t - 0.5, len(d) - 0.5, e + R, UP, ':', 1.4); hline(ax, t - 0.5, len(d) - 0.5, TG, GOLD, ':', 1.4)
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2)
    stop_steps(ax, r['path'], a, GOLD)
    circle(ax, t, e)
    pi, ppx, _ = r['partials'][0]; circle(ax, pi - a, ppx, UP); circle(ax, r['exit_i'] - a, r['exit_px'], WHITE)
    tag(ax, 'Sell 50% at the first target', (pi - a, ppx), (pi - a - 4.5, ppx + 0.13 * yr), UP)
    tag(ax, f'Rest: {dict(stop="stop", target="target").get(r["reason"], "end of test window")} at {fm(r["exit_px"])}', (r['exit_i'] - a, r['exit_px']), (r['exit_i'] - a - 6, r['exit_px'] + 0.10 * yr), WHITE)
    box(ax, 0.6, ax.get_ylim()[1] - 0.06 * yr, f'Target here = {TGK} {fm(TG)} (below the first target) -> rest held with the stop at entry   |   result {r["exitR"]:+.1f}R', GOLD, 10, ha='left')
    margin_labels(ax, len(d) + 0.6, [(e + R, f'First target {fm(e + R)}', UP, len(d) - 0.5), (TG, f'{TGK} {fm(TG)}', GOLD, len(d) - 0.5),
                                    (e, f'Entry {fm(e)}', WHITE, len(d) - 0.5), (s['stop'], f'Initial stop {fm(s["stop"])}', DN, t + 1.5)])
    save(fig, OUT + 'c05_partials.png')
    put('maxbars', 60, 'test window (bars) of manage2 - parameter ours'); put('p_res', round(r['exitR'], 1), 'c05 partial result R'); put('p_reason', r['reason'], 'c05'); put('p_bars', r['exit_i'] - s['t'], 'c05 bars held')
    return r['exitR']


# ---------- c06: 3-bar trailing with inside-bar skip ----------
def c06():
    s = MAIN; a = s['t'] - 3; r = run('nbar'); b = r['exit_i'] + 4
    fig, ax, d = base_chart('NIFTY · Daily · 3-bar trailing stop counted back from the extreme bar (inside bars skipped)', a, b)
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
    put('n_res', round(r['exitR'], 1), 'c06 3-bar trail result R'); put('n_bars', r['exit_i'] - s['t'], 'c06 bars'); put('n_exit', round(r['exit_px']), 'c06 exit price')
    put('n_exit_date', str(ND.index[r['exit_i']].date()), 'c06 exit date')
    return r


# ---------- c06s: schematic of counting ----------
def c06s():
    fig, ax = newfig('Schematic · How to count a 3-bar low (long trade)')
    fig.subplots_adjust(left=0.04, right=0.98, top=0.92, bottom=0.06)
    bars = [(100, 104, 99, 103.5), (103.5, 107, 102, 106.5), (106.5, 106.8, 103.8, 105), (105, 109.5, 104.6, 109), (109, 109.3, 106.8, 108.6), (108.6, 112, 107.5, 111.6), (111.6, 111.8, 107.0, 107.6)]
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
    ax.plot([1.6 - 0.6, 6 * 1.6 + 1.0], [lv, lv], color=GOLD, lw=2.2)
    ax.text(6 * 1.6 + 1.1, lv, '3-bar low\n= new stop', color=GOLD, va='center', fontsize=12, fontweight='bold')
    ax.text(-0.4, 113.4, 'Count back from the bar with the highest high of the move. Inside bars do not use up a count.', color=TXT, fontsize=11.5)
    ax.text(6 * 1.6 + 0.3, bars[6][1] + 0.5, 'after the extreme:\nnot the start', color=GREY, ha='center', fontsize=10.5, fontweight='bold')
    ax.text(5 * 1.6, bars[5][1] + 0.4, 'extreme', color=GOLD, ha='center', fontsize=10.5, fontweight='bold')
    ax.set_xlim(-0.8, 14.0); ax.set_ylim(97.5, 114.4); ax.axis('off')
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
    put('s_res', round(r['exitR'], 1), 'c07 swing trail R'); put('s_bars', r['exit_i'] - s['t'], 'c07 bars')
    return r


# ---------- c08: tightening by proximity to the target ----------
def c08():
    s = MAIN; a = s['t'] - 3; r3 = run('nbar'); rt = run('tight'); b = r3['exit_i'] + 4
    fig, ax, d = base_chart('NIFTY · Daily · Tightening the trail 3 -> 2 -> 1 bar as price reaches the target region', a, b)
    t = s['t'] - a; e, R = s['entry'], s['R']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    stop_steps(ax, r3['path'], a, GOLD, 1.6, '--'); stop_steps(ax, rt['path'], a, UP, 2.2)
    hline(ax, t - 0.5, len(d) - 0.5, TG, GREY, ':', 1.4)
    circle(ax, rt['exit_i'] - a, rt['exit_px'], UP); circle(ax, r3['exit_i'] - a, r3['exit_px'], GOLD)
    tag(ax, f'Tight trail exit {rt["exitR"]:+.1f}R', (rt['exit_i'] - a, rt['exit_px']), (rt['exit_i'] - a + 3, rt['exit_px'] - 0.17 * yr), UP)
    tag(ax, f'3-bar trail exit {r3["exitR"]:+.1f}R', (r3['exit_i'] - a, r3['exit_px']), (r3['exit_i'] - a + 1, r3['exit_px'] - 0.24 * yr), GOLD)
    margin_labels(ax, len(d) + 0.6, [(TG, f'Target {fm(TG)}', GREY, len(d) - 0.5), (e, f'Entry {fm(e)}', WHITE, t + 2)])
    hline(ax, t - 0.5, t + 2, e, WHITE, '--', 1.2)
    legend_box(ax, [('Teal = tightening trail', UP), ('Gold dashed = plain 3-bar trail', GOLD)])
    save(fig, OUT + 'c08_tighten.png')
    put('t_res', round(rt['exitR'], 1), 'c08 tightening R'); put('t_bars', rt['exit_i'] - s['t'], 'c08 bars')
    return rt, r3


# ---------- c09: lower-timeframe exit (NIFTY 15M + 5M) ----------
def c09():
    d15 = load('NIFTY', '15M'); d5 = load('NIFTY', '5M')
    s = get_setup(d15, '2026-09-08 12:45:00', k=3)
    tg15, tk15, zh15 = target_for(d15, s, 'NIFTY15'); r = manage2(d15, s, 'nbar', tgt=tg15)
    sh5, sl5 = pivots(d5, 2); e, R = s['entry'], s['R']
    i0 = d5.index.searchsorted(d15.index[s['t']] + pd.Timedelta(minutes=15)); armed = False; arm_i = None
    for i in range(i0, len(d5)):
        if d5.high.iloc[i] >= s['stop']: break
        if d5.low.iloc[i] <= tg15 and not armed: armed = True; arm_i = i      # price reached the target region (opposing area / impulse end)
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
    put('l_R', round(R), 'c09 1R pts (15M)'); put('l_xr', round(xr, 1), 'c09 5-min exit R'); put('l_tk', tk15, 'c09 target kind'); put('l_nbar', round(r['exitR'], 1), 'c09 3-bar trail R')
    return dict(xr=xr, nbarR=r['exitR'], R=R)


# ---------- c10: stagnation ----------
def c10():
    df = ND; s = get_setup(df, '2026-07-02'); rs = manage2(df, s, 'stag'); rf = manage2(df, s, 'hold')
    hh, ll, cc = df.high.values, df.low.values, df.close.values
    a = s['t'] - 20; b = min(len(df), rf['exit_i'] + 6)
    fig, ax, d = base_chart('NIFTY · Daily · A trade that is not going anywhere (illustration of the book rule)', a, b, df)
    t = s['t'] - a; e = s['entry']; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2); hline(ax, t - 0.5, len(d) - 0.5, s['stop'], DN, '-', 1.8)
    best = s['t'] + 1 + int(np.argmax(hh[s['t'] + 1:rs['exit_i'] + 1]))
    ax.add_patch(Rectangle((best - a + 0.5, ax.get_ylim()[0]), rs['exit_i'] - best, yr, color=GOLD, alpha=0.08, zorder=0))
    circle(ax, t, e); circle(ax, best - a, hh[best], UP); circle(ax, rs['exit_i'] - a, rs['exit_px'], GOLD); circle(ax, rf['exit_i'] - a, s['stop'], WHITE)
    tag(ax, 'Long entry', (t, e), (t - 6, e + 0.10 * yr))
    tag(ax, 'Last new high', (best - a, hh[best]), (best - a + 4, hh[best] + 0.02 * yr), UP)
    tag(ax, f'No progress:\nexit at close {rs["exitR"]:+.1f}R', (rs['exit_i'] - a, rs['exit_px']), (rs['exit_i'] - a + 6, rs['exit_px'] + 0.10 * yr))
    tag(ax, f'Holding on: stop hit {rf["exitR"]:+.1f}R', (rf['exit_i'] - a, s['stop']), (rf['exit_i'] - a - 8, s['stop'] - 0.07 * yr), WHITE)
    margin_labels(ax, len(d) + 0.6, [(e, f'Entry {fm(e)}', WHITE, len(d) - 0.5), (s['stop'], f'Stop {fm(s["stop"])}', DN, len(d) - 0.5)])
    save(fig, OUT + 'c10_stagnation.png')
    put('g_exit', round(rs['exitR'], 1), 'c10 stagnation-illustration exit R'); put('g_hold', round(rf['exitR'], 1), 'c10 holding to the stop R')
    return rs['exitR'], rf['exitR']


# ---------- c11: scaling in (book: add to a winner when the broken level holds on a retest) ----------
def retest_add(df, s, r1):
    hh, ll, cc = df.high.values, df.low.values, df.close.values; L = s['side'] == 'long'; lvl = hh[s['swing']] if L else ll[s['swing']]
    brk = next((i for i in range(s['t'] + 1, r1['exit_i']) if (cc[i] > lvl if L else cc[i] < lvl)), None)
    if brk is None: return lvl, None, None
    add = next((i for i in range(brk + 1, r1['exit_i']) if ((ll[i] <= lvl and cc[i] > lvl) if L else (hh[i] >= lvl and cc[i] < lvl))), None)
    return lvl, brk, add


def c11():
    # example = the most recent NIFTY Daily long test trade (3-bar trail winner) in which the broken level was retested and held
    cand = []
    for s_ in find_setups(ND, k=3):
        if s_['side'] != 'long': continue
        tg_, _, zh_ = target_for(ND, s_, 'NIFTY'); r_ = manage2(ND, s_, 'nbar', tgt=tg_)
        lv_, bk_, ad_ = retest_add(ND, s_, r_)
        if ad_ is not None and r_['exitR'] > 1: cand.append((s_, r_))
    put('a_cands', len(cand), 'c11 NIFTY D long winners with a retest add')
    s, r1 = cand[-1]; e, R = s['entry'], s['R']; hh, ll, cc = h, l, c
    lvl, brk, add = retest_add(ND, s, r1)
    a = s['t'] - 3; b = r1['exit_i'] + 4
    fig, ax, d = base_chart(f'NIFTY · Daily · {ND.index[s["t"]]:%b %Y} · Scaling in (book): add to a winner when the broken level holds on a retest', a, b)
    t = s['t'] - a; yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    stop_steps(ax, r1['path'], a, GOLD)
    hline(ax, t - 0.5, len(d) - 0.5, e, WHITE, '--', 1.2); hline(ax, s['swing'] - a, len(d) - 0.5, lvl, BLUE, ':', 1.4)
    circle(ax, t, e); circle(ax, brk - a, cc[brk], UP)
    tag(ax, 'Unit 1: entry', (t, e), (t + 4, e - 0.08 * yr))
    tag(ax, 'Old swing high broken', (brk - a, cc[brk]), (brk - a - 5, cc[brk] + 0.16 * yr), UP)
    out = dict(lvl=lvl, brk=str(ND.index[brk].date()))
    if add is not None:
        a_e = cc[add]; a_stop = ll[add]; circle(ax, add - a, a_e, BLUE)
        tag(ax, 'Retest held: unit 2 added,\nits own stop below this bar', (add - a, a_e), (add - a + 4, a_e - 0.16 * yr), BLUE)
        u2 = None
        for i in range(add + 1, r1['exit_i'] + 1):
            st = max(a_stop, [x for bi, x in r1['path'] if bi == i - 1][0])
            if ll[i] <= st: u2 = (min(ND.open.values[i], st) - a_e); break
        if u2 is None: u2 = r1['exit_px'] - a_e
        put('a_u2R', round(u2 / (a_e - a_stop), 1), 'c11 unit 2 result in its own R')
        out.update(add_date=str(ND.index[add].date()), a_e=a_e, a_risk=a_e - a_stop, u2=u2)
        box(ax, 0.6, ax.get_ylim()[1] - 0.05 * yr, f'Unit 2: entry {fm(a_e)}, own stop {fm(a_stop)} ({fm(a_e - a_stop)} pts); result {u2:+,.0f} pts', GOLD, 10.5, ha='left')
    else:
        box(ax, 0.6, ax.get_ylim()[1] - 0.05 * yr, 'No retest of the broken level before the exit: no add in this trade', GOLD, 10.5, ha='left')
    margin_labels(ax, len(d) + 0.6, [(lvl, f'Broken level {fm(lvl)}', BLUE, len(d) - 0.5), (e, f'Unit 1 entry {fm(e)}', WHITE, len(d) - 0.5)])
    out.update(u1=r1['exitR'], date=str(ND.index[s['t']].date()))
    save(fig, OUT + 'c11_scale_in.png')
    for k_, v_ in out.items(): put('a_' + k_, round(v_) if isinstance(v_, float) else v_, 'c11')
    return out


# ---------- c12: same trade, every method ----------
M5 = [('Opposing-area target', 'fixed'), ('Half at 1R + rest at target', 'partial'), ('3-bar trail', 'nbar'), ('Swing trail', 'swing'), ('Tightening trail', 'tight')]


def c12():
    rr = [run(m) for _, m in M5]; vals = [r['exitR'] for r in rr]; bars_held = [r['exit_i'] - MAIN['t'] for r in rr]
    fig, ax = newfig(f'NIFTY · Daily · Same entry, five ways to manage it (result in R)')
    fig.subplots_adjust(left=0.25, right=0.95, top=0.92, bottom=0.1)
    y = np.arange(len(M5))[::-1]
    ax.barh(y, vals, color=[GREY, UP, GOLD, VIOLET, BLUE], height=0.6, zorder=3)
    for yy, v, n in zip(y, vals, bars_held):
        ax.text(v + 0.06, yy, f'{v:+.1f}R  ({n} bars held)', color=TXT, va='center', fontsize=11.5, fontweight='bold')
    ax.set_yticks(y); ax.set_yticklabels([n for n, _ in M5], fontsize=12, color=TXT)
    style(ax); ax.set_xlim(0, max(vals) * 1.35); ax.set_xlabel('R multiple (1R = initial risk)', color=TXT)
    fig.text(0.02, 0.02, 'Entry rule ours (example detector, owner default A).', color=GREY, fontsize=10)
    save(fig, OUT + 'c12_same_trade.png')
    for (n, m), v, nb in zip(M5, vals, bars_held): put(f'one_{m}', round(v, 1), 'c12 ' + n); put(f'one_{m}_bars', nb, 'c12 bars')
    return dict(zip([n for n, _ in M5], [round(v, 2) for v in vals]))


# ---------- c13: all trades ----------
def c13():
    stats = {}; allr = {m: [] for _, m in M5}; kinds = {'zone': 0, 'impulse end': 0}
    for key, df in (('NIFTY', ND), ('BANKNIFTY', BD)):
        for s in find_setups(df, k=3):
            tg, kd, zh = target_for(df, s, key); kinds[kd] += 1
            for _, m in M5: allr[m].append(manage2(df, s, m, tgt=tg, zh=zh)['exitR'])
    for m in allr:
        v = np.array(allr[m]); streak = mx = 0
        for x in v:
            streak = streak + 1 if x < -0.05 else 0; mx = max(mx, streak)
        vb = np.delete(v, int(np.argmax(v)))
        stats[m] = dict(n=len(v), win=float((v > 0.05).mean() * 100), scratch=float((abs(v) <= 0.05).mean() * 100), avg=float(v.mean()), best=float(v.max()), streak=mx,
                        avg_nobest=float(vb.mean()))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.subplots_adjust(left=0.2, right=0.97, top=0.86, bottom=0.1, wspace=0.75)
    names = [n for n, _ in M5]; keys = [m for _, m in M5]; y = np.arange(len(names))[::-1]
    cols = [GREY, UP, GOLD, VIOLET, BLUE]
    for ax, key, ttl, fmt in ((a1, 'win', 'Winning trades %', '{:.0f}%'), (a2, 'avg', 'Average result per trade (R)', '{:+.2f}R')):
        ax.set_facecolor(BG); v = [stats[m][key] for m in keys]
        ax.barh(y, v, color=cols, height=0.6, zorder=3); style(ax)
        ax.set_yticks(y); ax.set_yticklabels(names, fontsize=10.5, color=TXT)
        ax.set_title(ttl, color=TXT, fontsize=12, loc='left', fontweight='bold')
        span = max(abs(min(v)), max(v))
        ax.set_xlim(min(0, min(v)) - 0.1 * span, max(v) + 0.45 * span)
        for yy, vv in zip(y, v): ax.text(max(vv, 0) + 0.04 * span, yy, fmt.format(vv), color=TXT, va='center', fontsize=11, fontweight='bold')
        ax.axvline(0, color=TXT, lw=0.8)
    fig.suptitle(f'NIFTY + BANKNIFTY · Daily · {stats[keys[0]]["n"]} trades (2015-2026), same entries (entry rule ours), five management methods',
                 color=TXT, fontsize=12, x=0.02, ha='left', fontweight='bold')
    fig.text(0.02, 0.02, f'Targets: opposing area {kinds["zone"]} trades, impulse end {kinds["impulse end"]}. Historical illustration; not a forecast.', color=GREY, fontsize=10)
    save(fig, OUT + 'c13_all_trades.png')
    put('all_n', stats['fixed']['n'], 'c13'); put('all_tgt_zone', kinds['zone'], 'c13'); put('all_tgt_imp', kinds['impulse end'], 'c13')
    for m in keys:
        st = stats[m]
        for k_ in ('win', 'scratch'): put(f'all_{m}_{k_}', round(st[k_]), 'c13 %')
        put(f'all_{m}_avg', round(st['avg'], 2), 'c13 avg R'); put(f'all_{m}_best', round(st['best'], 1), 'c13 best R'); put(f'all_{m}_streak', st['streak'], 'c13 max losing streak')
        put(f'all_{m}_avgnb', round(st['avg_nobest'], 2), 'c13 avg R without the best trade')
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
        r = manage2(df, s, 'nbar'); hh, ll = df.high.values, df.low.values
        L = s['side'] == 'long'; e, R = s['entry'], s['R']
        a = max(0, s['base'] - 4); b = min(len(df), r['exit_i'] + 6)
        d = df.iloc[a:b]
        out = 'won' if r['exitR'] > 0.05 else ('scratch' if r['exitR'] > -0.05 else 'stopped')
        title = f'{sym} · {TFN[tf]} · {"Long" if L else "Short"}: 3-bar trail from the extreme · {"+" if r["exitR"] >= 0 else ""}{r["exitR"]:.1f}R · entry rule ours'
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
    put('gal_n', len(man), 'gallery'); put('gal_fail', sum(m['outcome'] == 'failed' for m in man), 'gallery')
    for m in man: put('gal_' + m['file'], m['caption_mr'] + ' ' + str(m['r']), 'gallery caption')
    return man


if __name__ == '__main__':
    info = {}
    c01(); info['c02'] = c02(); info['c03'] = c03(); c04(); info['c05'] = c05(); c06(); c06s(); c07(); c08()
    info['c09'] = c09(); info['c10'] = c10(); info['c11'] = c11(); info['c12'] = c12(); info['c13'] = c13(); c14()
    info['gallery'] = [(m['file'], m['r']) for m in gallery()]
    json.dump(FX, open(FXP, 'w'), ensure_ascii=False, indent=1, sort_keys=True, default=float)
    print(json.dumps({k: v['value'] for k, v in FX.items() if not k.startswith('gal_')}, indent=0, default=float))
