"""Ch16 Intraday strategies - concept charts + gallery. python3 make_ch16.py [names]"""
import sys, os, collections; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from det16 import *
HERE = os.path.dirname(os.path.abspath(__file__)); GAL = os.path.join(HERE, 'gallery')
SYM = lambda n: n.split('_')[0] + (' futures' if 'FUT' in n else '')
TF = lambda n: '15 Min' if n.endswith('15M') else '5 Min'

def window(name, day, prev=False):
    d = load(name); days = sorted(set(d.index.date)); k = days.index(day)
    sel = days[k - 1:k + 1] if prev and k > 0 else [day]
    return d[[x in sel for x in d.index.date]], d

TGT = 'Target 2R' if 'ch17' in __file__ else 'Target 1.5R'
def trade_box(ax, i, j, entry, stop, tgt, res, A=None):
    j = max(j, i + 3)
    ax.add_patch(Rectangle((i, min(entry, stop)), j - i, abs(entry - stop), color=DN, alpha=0.16, zorder=1))
    ax.add_patch(Rectangle((i, min(entry, tgt)), j - i, abs(tgt - entry), color=UP, alpha=0.13, zorder=1))
    hline(ax, entry, i, j, GOLD, '-', 1.3); hline(ax, stop, i, j, DN, '--', 1.2); hline(ax, tgt, i, j, UP, '--', 1.2)
    x0, x1 = ax.get_xlim(); ax.set_xlim(x0, x1 + 0.2 * (x1 - x0)); ax._ext = x1
    y0, y1 = ax.get_ylim(); gap = 0.045 * (y1 - y0)
    labs = sorted([(entry, 'Entry', GOLD), (stop, 'SL', DN), (tgt, TGT, UP)], key=lambda t: t[0]); ys = []
    for y, _, _ in labs: ys.append(max(y, ys[-1] + gap) if ys else y)
    for (y, t, c), yl in zip(labs, ys):
        ax.text(x1 + 0.5, yl, f' {t} {y:,.0f}', color=c, fontsize=9.5, fontweight='bold', va='center', ha='left', clip_on=False,
                bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=c, lw=0.8), zorder=15)
    circle(ax, i, entry)

def finish_ylim(ax, d, ys, pad=0.08):
    lo = min(d.low.min(), *ys); hi = max(d.high.max(), *ys); r = hi - lo; ax.set_ylim(lo - pad * r, hi + pad * r)

def res_note(ax, res, side):
    txt = {'held': 'Result: +1.5R reached first', 'failed': 'Result: stop hit first', 'flat': 'Result: neither, session ended'}[res]
    col = {'held': UP, 'failed': DN, 'flat': GREY}[res]
    note(ax, txt, x=0.012, y=0.035, color=col, ec=col)

# ------------------------------------------------------------------ setups
def p_orb(name, rec, out, title=None):
    d, D = window(name, rec['day']); nb = 3 if '5M' in name else 1
    fig, ax, _ = newfig(title or f'{SYM(name)} · {TF(name)} · Opening range breakout ({nb * (5 if "5M" in name else 15)}-min range)')
    candles(ax, d); xt(ax, d, '%H:%M'); finish_ylim(ax, d, [rec['tgt'], rec['stop']])
    ax.add_patch(Rectangle((-0.5, rec['lo']), len(d), rec['hi'] - rec['lo'], color=BLUE, alpha=0.10, zorder=0))
    hline(ax, rec['hi'], -0.5, len(d), BLUE, ':', 1.1); hline(ax, rec['lo'], -0.5, len(d), BLUE, ':', 1.1)
    ax.axvspan(-0.5, nb - 0.5, color=BLUE, alpha=0.18, zorder=0)
    trade_box(ax, rec['i'], rec['j'], rec['entry'], rec['stop'], rec['tgt'], rec['res'])
    A = Auto(fig, ax, d)
    A.tag('Opening range', (nb / 2 - 0.5, rec['hi']), prefer='up', color=BLUE)
    A.tag('First close outside the range', (rec['i'], rec['entry']), prefer='up' if rec['side'] > 0 else 'down')
    res_note(ax, rec['res'], rec['side']); save(fig, out)

def p_flag(name, rec, out, title=None):
    day = rec['t'].date(); d, D = window(name, day); o = D.index.get_loc(d.index[0])
    s, e, f1, k = rec['s'] - o, rec['e'] - o, rec['f1'] - o, rec['k'] - o
    g_res, j, _ = resolve(d, k, rec['side'], rec['entry'], rec['stop'])
    bull = rec['side'] > 0
    fig, ax, _ = newfig(title or f'{SYM(name)} · {TF(name)} · {"Bull" if bull else "Bear"} flag: pole, flag, break')
    candles(ax, d); xt(ax, d, '%H:%M'); finish_ylim(ax, d, [rec['tgt'], rec['stop']])
    ax.add_patch(Rectangle((e + 0.5, rec['fl']), f1 - e, rec['fh'] - rec['fl'], fill=False, ec=GOLD, lw=1.4, ls='--', zorder=5))
    p0 = d.open.iloc[s]; p1 = d.close.iloc[e]
    ax.annotate('', (e, p1), (s, p0), arrowprops=dict(arrowstyle='->', color=UP if bull else DN, lw=2.2), zorder=6)
    trade_box(ax, k, j, rec['entry'], rec['stop'], rec['tgt'], g_res)
    A = Auto(fig, ax, d)
    A.tag('Pole', ((s + e) / 2, (p0 + p1) / 2), prefer='up' if bull else 'down', color=UP if bull else DN)
    A.tag('Flag: small, shallow pause', ((e + f1) / 2 + 0.5, rec['fh'] if bull else rec['fl']), prefer='up' if bull else 'down')
    A.tag('Close beyond flag', (k, rec['entry']), prefer='up' if bull else 'down')
    res_note(ax, g_res, rec['side']); save(fig, out); return g_res

def p_abcd(name, rec, out, title=None):
    day = rec['t'].date(); d, D = window(name, day); o = D.index.get_loc(d.index[0])
    a, b, c, k = rec['a'] - o, rec['b'] - o, rec['c'] - o, rec['k'] - o; bull = rec['side'] > 0
    res, j, _ = resolve(d, k, rec['side'], rec['entry'], rec['stop'])
    fig, ax, _ = newfig(title or f'{SYM(name)} · {TF(name)} · {"" if bull else "Reverse "}ABCD: buy the higher low C, trigger on break of B')
    candles(ax, d); xt(ax, d, '%H:%M'); finish_ylim(ax, d, [rec['tgt'], rec['stop']])
    xs = [a, b, c, k]; ys = [rec['pa'], rec['pb'], rec['pc'], rec['entry']]
    ax.plot(xs, ys, color=PURP, lw=2.0, zorder=6, alpha=0.9)
    hline(ax, rec['pb'], b, k + 2, PURP, ':', 1.1)
    trade_box(ax, k, j, rec['entry'], rec['stop'], rec['tgt'], res)
    A = Auto(fig, ax, d)
    for lab, x, y, up in (('A', a, rec['pa'], not bull), ('B', b, rec['pb'], bull), ('C', c, rec['pc'], not bull)):
        A.tag(lab, (x, y), prefer='up' if up else 'down', color=PURP)
    A.tag(f'C retraces {rec["ret"]*100:.0f}% of AB', (c, rec['pc']), prefer='down' if bull else 'up', color=PURP)
    A.tag('Close beyond B', (k, rec['entry']), prefer='up' if bull else 'down')
    res_note(ax, res, rec['side']); save(fig, out); return res

def p_level(name, rec, out, title=None):
    d, D = window(name, rec['day'], prev=True); o = len(d) - len(d[d.index.date == rec['day']]); i = o + rec['i']
    g = d.iloc[o:]; res, j, _ = resolve(g, rec['i'], rec['side'], rec['entry'], rec['stop'])
    fig, ax, _ = newfig(title or f'{SYM(name)} · {TF(name)} · Rejection at the previous-day {"high" if rec["kind"] == "PDH" else "low"}')
    candles(ax, d); xt(ax, d, '%d %b %H:%M'); day_seps(ax, d); finish_ylim(ax, d, [rec['tgt'], rec['stop']])
    col = DN if rec['kind'] == 'PDH' else UP
    hline(ax, rec['lvl'], 0, len(d), col, '-', 1.4)
    trade_box(ax, i, o + j, rec['entry'], rec['stop'], rec['tgt'], res)
    A = Auto(fig, ax, d)
    A.tag(f'{"Previous-day high" if rec["kind"] == "PDH" else "Previous-day low"} {rec["lvl"]:,.0f}', (o / 2, rec['lvl']), prefer='up' if rec['kind'] == 'PDH' else 'down', color=col)
    A.tag('Pierce, long wick, close back', (i, d.high.iloc[i] if rec['side'] < 0 else d.low.iloc[i]), prefer='up' if rec['side'] < 0 else 'down')
    res_note(ax, res, rec['side']); save(fig, out); return res

def p_vwap(name, rec, out, title=None, ema_on=True):
    d, D = window(name, rec['day']); v = vwap(D).loc[d.index]
    e9, e20 = ema(D.close, 9).loc[d.index], ema(D.close, 20).loc[d.index]
    fig, ax, (av,) = newfig(title or f'{SYM(name)} · 5 Min · {rec["kind"]}', ['Volume (futures)'], ratios=[3.4, 0.8])
    candles(ax, d); xt(av, d, '%H:%M'); finish_ylim(ax, d, [rec['tgt'], rec['stop'], v.min(), v.max()])
    ax.plot(range(len(d)), v.values, color=CYAN, lw=2.0, zorder=5)
    if ema_on: ax.plot(range(len(d)), e9.values, color=GOLD, lw=1.0, alpha=0.8, zorder=5); ax.plot(range(len(d)), e20.values, color=BLUE, lw=1.0, alpha=0.8, zorder=5)
    av.bar(range(len(d)), d.volume.values, color=[UP if c >= o_ else DN for o_, c in zip(d.open, d.close)], width=0.7, alpha=0.8); av.set_yticks([])
    legend(ax, [('VWAP', CYAN, '-')] + ([('9 EMA', GOLD, '-'), ('20 EMA', BLUE, '-')] if ema_on else []), loc='upper left')
    trade_box(ax, rec['i'], rec['j'], rec['entry'], rec['stop'], rec['tgt'], rec['res'])
    A = Auto(fig, ax, d)
    side = rec['side']
    A.tag('Held above VWAP' if side < 0 else 'Stayed below VWAP', (rec['i'] - 4, d.close.iloc[rec['i'] - 4]), prefer='up' if side < 0 else 'down', color=GREY)
    A.tag('Close back below VWAP' if side < 0 else 'Close back above VWAP', (rec['i'], rec['entry']), prefer='down' if side < 0 else 'up')
    res_note(ax, rec['res'], side); save(fig, out)

# ------------------------------------------------------------------ concept-only charts
def chart_day_levels():
    day = pd.Timestamp('2026-07-13').date(); d, D = window('NIFTY_5M', day, prev=True); g0 = d[d.index.date != day]; o = len(g0)
    fig, ax, _ = newfig('NIFTY · 5 Min · Key intraday levels: previous-day high / low / close and the gap')
    candles(ax, d); xt(ax, d, '%d %b %H:%M'); day_seps(ax, d); yfit(ax, d, pad=0.1)
    pdh, pdl, pdc, op = g0.high.max(), g0.low.min(), g0.close.iloc[-1], d.open.iloc[o]
    ax.set_xlim(-1, len(d) * 1.3)
    for y, t, c in ((pdh, 'PDH (previous-day high)', DN), (pdl, 'PDL (previous-day low)', UP), (pdc, 'PDC (previous close)', GOLD)):
        hline(ax, y, 0, len(d), c, '-' if c != GOLD else '--', 1.3)
        ax.text(len(d) + 0.6, y, f' {t.split(" (")[0]} {y:,.0f}', color=c, fontsize=9.5, fontweight='bold', va='center', clip_on=False, bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=c, lw=0.8))
    ax.annotate('', (o, op), (o, pdc), arrowprops=dict(arrowstyle='<->', color=TXT, lw=1.5), zorder=8)
    A = Auto(fig, ax, d); A.tag(f'Gap {(op / pdc - 1) * 100:+.2f}% at the open', (o, (op + pdc) / 2), prefer='up', color=TXT)
    save(fig, os.path.join(HERE, 'chart_day_levels.png'))

def chart_gap_stats():
    g = gaps('NIFTY_5M'); b = gaps('BANKNIFTY_15M')
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.07, 0.14, 0.55, 0.72]); style(ax, right=False)
    bins = [-1.5, -0.6, -0.3, -0.1, 0.1, 0.3, 0.6, 1.5]; labs = ['< -0.6', '-0.6..-0.3', '-0.3..-0.1', 'flat ±0.1', '0.1..0.3', '0.3..0.6', '> 0.6']
    gs = [x for x in g + b]
    cnt_f = [0] * 7; cnt_n = [0] * 7
    for x in gs:
        k = min(6, max(0, np.searchsorted(bins, x['gap']) - 1))
        (cnt_f if x['filled'] else cnt_n)[k] += 1
    X = np.arange(7); ax.bar(X, cnt_f, color=GOLD, width=0.65, label='gap filled the same session'); ax.bar(X, cnt_n, bottom=cnt_f, color=BLUE, width=0.65, label='gap not filled')
    ax.set_xticks(X); ax.set_xticklabels(labs, fontsize=9.5); ax.set_xlabel('Opening gap vs previous close (%)', color=TXT, fontsize=10.5)
    for i in X:
        t = cnt_f[i] + cnt_n[i]
        if t: ax.text(i, t + 0.4, f'{cnt_f[i]}/{t}', ha='center', color=TXT, fontsize=10, fontweight='bold')
    lg = ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=9.5, loc='upper right')
    big = [x for x in gs if abs(x['gap']) >= 0.3]; small = [x for x in gs if abs(x['gap']) < 0.3]
    fig.text(0.02, 0.94, f'NIFTY 5M + BANKNIFTY 15M · {len(gs)} sessions (Jul-Oct 2026) · How often was the opening gap filled?', color=TXT, fontsize=12, fontweight='bold')
    t1 = f'Gaps under 0.3%:\n{sum(x["filled"] for x in small)} of {len(small)} filled ({sum(x["filled"] for x in small)/len(small)*100:.0f}%)'
    t2 = f'Gaps of 0.3% or more:\n{sum(x["filled"] for x in big)} of {len(big)} filled ({sum(x["filled"] for x in big)/max(1,len(big))*100:.0f}%)'
    fig.text(0.68, 0.66, t1, color=GOLD, fontsize=13, fontweight='bold'); fig.text(0.68, 0.44, t2, color=BLUE, fontsize=13, fontweight='bold')
    fig.text(0.68, 0.24, 'Small sample: 4 months only.\nUse as context, not as a rule.', color=GREY, fontsize=11)
    fig.savefig(os.path.join(HERE, 'chart_gap_stats.png'), facecolor=BG); plt.close(fig)
    return len(small), sum(x['filled'] for x in small), len(big), sum(x['filled'] for x in big)

def chart_tod_map():
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.07, 0.15, 0.86, 0.70]); style(ax, right=False)
    res = {}
    for n, col in (('NIFTY_15M', GOLD), ('BANKNIFTY_15M', CYAN)):
        d = load(n); r = (d.high - d.low) / d.close * 100; slot = d.index.strftime('%H:%M')
        m = r.groupby(slot).mean(); m = m / m.mean(); res[n] = m
        ax.plot(range(len(m)), m.values, color=col, lw=2.2, marker='o', ms=4, label=n.replace('_', ' '))
    ax.set_xticks(range(len(m))); ax.set_xticklabels(m.index, rotation=60, fontsize=8.5)
    ax.axhline(1, color=TXT, ls='--', lw=0.9); ax.set_ylabel('Average 15-min bar range\n(1.0 = session average)', color=TXT, fontsize=10)
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper right')
    fig.text(0.02, 0.93, 'NIFTY + BANKNIFTY · 15 Min · Jul-Oct 2026 · Where in the session do bars move most? (optional context)', color=TXT, fontsize=12, fontweight='bold')
    m = res['NIFTY_15M']
    fig.text(0.07, 0.035, f'First bar = {m.iloc[0]:.1f}x the session average · quietest slot {m.idxmin()} = {m.min():.2f}x. Read structure first; clock only sets expectations for speed.', color=GREY, fontsize=9.5)
    fig.savefig(os.path.join(HERE, 'chart_tod_map.png'), facecolor=BG); plt.close(fig)
    return {k: (round(v.iloc[0], 2), v.idxmin(), round(v.min(), 2)) for k, v in res.items()}

def chart_setup_stats():
    rows = []
    def add(lab, lst):
        c = collections.Counter(x['res'] for x in lst); n = sum(c.values()); rows.append((lab, c['held'], c['failed'], c['flat'], n))
    add('ORB 15-min (NIFTY 5M)', orb('NIFTY_5M', 3)); add('ORB 15-min (BANKNIFTY 15M)', orb('BANKNIFTY_15M', 1))
    add('Bull / bear flag (NIFTY 5M)', flags('NIFTY_5M')); add('ABCD (NIFTY 5M)', abcd('NIFTY_5M'))
    add('Prev-day level rejection (NIFTY 5M)', level_reject('NIFTY_5M')); add('Prev-day level rejection (BANKNIFTY 15M)', level_reject('BANKNIFTY_15M'))
    v = vwap_events('NIFTY_FUT_5M') + vwap_events('BANKNIFTY_FUT_5M_v'); add('VWAP lose / reclaim (futures 5M)', v)
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.33, 0.13, 0.62, 0.74]); style(ax, right=False)
    Y = np.arange(len(rows))[::-1]
    for y, (lab, h, f, fl, n) in zip(Y, rows):
        ph, pf, pfl = h / n * 100, f / n * 100, fl / n * 100
        ax.barh(y, ph, color=UP, height=0.6); ax.barh(y, pf, left=ph, color=DN, height=0.6); ax.barh(y, pfl, left=ph + pf, color=GREY, height=0.6)
        ax.text(101, y, f'n={n}', color=TXT, va='center', fontsize=10, fontweight='bold')
        if ph > 6: ax.text(ph / 2, y, f'{ph:.0f}%', ha='center', va='center', color=BG, fontsize=10, fontweight='bold')
        if pf > 6: ax.text(ph + pf / 2, y, f'{pf:.0f}%', ha='center', va='center', color=BG, fontsize=10, fontweight='bold')
    ax.set_yticks(Y); ax.set_yticklabels([r[0] for r in rows], fontsize=10.5, color=TXT); ax.set_xlim(0, 110)
    from matplotlib.patches import Patch
    ax.legend([Patch(color=UP), Patch(color=DN), Patch(color=GREY)], ['+1.5R first', 'stop first', 'neither by session end'], loc='upper center', bbox_to_anchor=(0.45, 1.09), ncol=3, facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10)
    fig.text(0.02, 0.95, 'Jul-Oct 2026 · Every detected setup, same rule: structural stop, target 1.5R, same session', color=TXT, fontsize=12, fontweight='bold')
    fig.text(0.02, 0.03, 'Detectors are mechanical (no judgement, no context filter). Small samples; education only.', color=GREY, fontsize=9.5)
    fig.savefig(os.path.join(HERE, 'chart_setup_stats.png'), facecolor=BG); plt.close(fig)
    return rows

def chart_trade_mgmt(name='NIFTY_5M', t='2026-09-07 09:50'):
    """manage a winner: half off at +1R, stop to break-even, rest exits on the first close below the prior bar's low (short: above prior high)."""
    rec = [x for x in flags(name) if str(x['t'])[:16] == t][0]; day = rec['t'].date(); d, D = window(name, day); o = D.index.get_loc(d.index[0])
    k = rec['k'] - o; side = rec['side']; e = rec['entry']; s0 = rec['stop']; R = abs(e - s0); t1 = e + side * R
    j1 = next(j for j in range(k + 1, len(d)) if (d.high.iloc[j] >= t1 if side > 0 else d.low.iloc[j] <= t1))
    j2 = None
    for j in range(j1 + 1, len(d)):
        if (side > 0 and d.low.iloc[j] <= e) or (side < 0 and d.high.iloc[j] >= e): j2 = j; x2 = e; why = 'break-even stop'; break
        if (side > 0 and d.close.iloc[j] < d.low.iloc[j - 1]) or (side < 0 and d.close.iloc[j] > d.high.iloc[j - 1]): j2 = j; x2 = d.close.iloc[j]; why = 'first close beyond the prior bar'; break
    if j2 is None: j2 = len(d) - 1; x2 = d.close.iloc[-1]; why = 'session close'
    r2 = side * (x2 - e) / R; tot = 0.5 * 1 + 0.5 * r2
    fig, ax, _ = newfig(f'{SYM(name)} · {TF(name)} · Managing a winner: half at +1R, stop to break-even, trail the rest')
    candles(ax, d); xt(ax, d, '%H:%M'); finish_ylim(ax, d, [s0, t1])
    hline(ax, e, k, j2, GOLD, '-', 1.3); hline(ax, s0, k, j1, DN, '--', 1.3); hline(ax, e, j1, j2, DN, ':', 1.6)
    hline(ax, t1, k, j1, UP, '--', 1.2)
    circle(ax, k, e); circle(ax, j1, t1, color=UP); circle(ax, j2, x2, color=CYAN)
    A = Auto(fig, ax, d)
    A.tag(f'Entry {e:,.0f} (SL {s0:,.0f}, risk {R:.0f} pts = 1R)', (k, e), prefer='up' if side < 0 else 'down')
    A.tag('Half off at +1R; stop moves to entry', (j1, t1), prefer='down' if side < 0 else 'up', color=UP)
    A.tag(f'Rest exits: {why} ({r2:+.1f}R)', (j2, x2), prefer='up' if side < 0 else 'down', color=CYAN)
    note(ax, f'Trade result: 0.5 x 1R + 0.5 x {r2:.1f}R = {tot:+.2f}R', x=0.988, y=0.035, ha='right', color=GOLD, ec=GOLD)
    save(fig, os.path.join(HERE, 'chart_trade_mgmt.png')); return dict(entry=e, stop=s0, R=R, r2=round(r2, 2), tot=round(tot, 2), why=why, j2=str(d.index[j2]))

def chart_pre_open():
    """schematic of the NSE session timeline (pre-open and normal market)."""
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0, 0, 1, 1]); ax.axis('off'); ax.set_xlim(0, 11); ax.set_ylim(0, 6.2)
    ax.text(0.4, 5.7, 'NSE cash-market session (index follows it) · schematic, not to scale', color=TXT, fontsize=15, fontweight='bold')
    segs = [(9.00, 9.08, 'Order entry\n(pre-open)', GOLD), (9.08, 9.15, 'Order matching,\nopen price fixed', CYAN), (9.15, 15.30, 'Normal market (continuous trading)', UP)]
    x0, x1 = 0.6, 10.4
    def X(t): h, m = int(t), round((t - int(t)) * 100); mins = (h - 9) * 60 + m; return x0 + (x1 - x0) * (mins / 390) if mins > 15 else x0 + 2.2 * mins / 15
    def X2(t):
        h, m = int(t), round((t - int(t)) * 100); mins = (h - 9) * 60 + m
        return x0 + 3.4 * mins / 15 if mins <= 15 else x0 + 3.4 + (x1 - x0 - 3.4) * (mins - 15) / 375
    for a, b, t, c in segs:
        xa, xb = X2(a), X2(b)
        ax.add_patch(matplotlib.patches.FancyBboxPatch((xa, 3.2), xb - xa - 0.05, 1.1, boxstyle='round,pad=0.01,rounding_size=0.08', fc=c, ec=c, alpha=0.9))
        ax.text((xa + xb) / 2, 3.75, t, ha='center', va='center', color=BG, fontsize=11.5 if c != UP else 13, fontweight='bold')
    for t, lab in ((9.00, '09:00'), (9.08, '09:08'), (9.15, '09:15'), (12.00, '12:00'), (15.30, '15:30')):
        xx = X2(t); ax.plot([xx, xx], [3.05, 3.2], color=TXT, lw=1); ax.text(xx, 2.8, lab, ha='center', color=TXT, fontsize=10.5)
    ax.add_patch(Rectangle((X2(9.15), 4.45), X2(9.30) - X2(9.15), 0.35, color=BLUE)); ax.text(X2(9.30) + 0.12, 4.62, 'Opening range: first 15 min (example)', color=BLUE, fontsize=11, fontweight='bold', va='center')
    notes_ = ['Pre-open fixes one opening price: the gap vs previous close is known at 09:15.', 'Plan before the open: mark PDH / PDL / PDC, the gap, and the higher-timeframe area.',
              'Index spot has no volume: volume and VWAP come from the near-month future.', 'Session times change rarely; always check the exchange circular.']
    for k, t in enumerate(notes_): ax.text(0.6, 2.05 - k * 0.45, '•  ' + t, color=TXT, fontsize=11.5)
    fig.savefig(os.path.join(HERE, 'chart_pre_open.png'), facecolor=BG); plt.close(fig)

# ------------------------------------------------------------------ concept wrappers
def pick(lst, t): return [x for x in lst if str(x['t'])[:16] == t][0]
def c_orb(): rec = pick(orb('NIFTY_5M', 3), '2026-09-15 09:40'); p_orb('NIFTY_5M', rec, os.path.join(HERE, 'chart_orb.png')); return rec['res']
def c_orb_fail(): rec = pick(orb('NIFTY_5M', 3), '2026-09-16 09:35'); p_orb('NIFTY_5M', rec, os.path.join(HERE, 'chart_orb_failed.png'), 'NIFTY · 5 Min · Opening range breakout that failed (back into the range)'); return rec['res']
def c_flag(): return p_flag('NIFTY_5M', pick(flags('NIFTY_5M'), '2026-09-01 10:50'), os.path.join(HERE, 'chart_bull_flag.png'))
def c_bflag(): return p_flag('NIFTY_5M', pick(flags('NIFTY_5M'), '2026-10-08 10:20'), os.path.join(HERE, 'chart_bear_flag.png'))
def c_level(): return p_level('NIFTY_5M', pick(level_reject('NIFTY_5M'), '2026-09-17 09:35'), os.path.join(HERE, 'chart_level_reject.png'))
def c_vfb(): return p_vwap('NIFTY_FUT_5M', pick(vwap_events('NIFTY_FUT_5M'), '2026-10-05 10:00'), os.path.join(HERE, 'chart_vwap_fb.png'), 'NIFTY futures · 5 Min · VWAP false breakout: buyers lose VWAP')
def c_vtrend():
    """VWAP moving-average trend day: count closes on one side of VWAP and below 20 EMA."""
    D = load('NIFTY_FUT_5M'); v = vwap(D); e9, e20 = ema(D.close, 9), ema(D.close, 20); best = None
    for day, g in sessions(D):
        b = (g.close < v.loc[g.index]).iloc[12:].mean(); a = (g.close > v.loc[g.index]).iloc[12:].mean(); sc = max(a, b)
        if best is None or sc > best[0]: best = (sc, day, 1 if a > b else -1)
    d, _ = window('NIFTY_FUT_5M', best[1]); vv = v.loc[d.index]; side = best[2]
    fig, ax, (av,) = newfig('NIFTY futures · 5 Min · VWAP moving-average trend: one side of VWAP, pullbacks to 9 / 20 EMA', ['Volume (futures)'], ratios=[3.4, 0.8])
    candles(ax, d); xt(av, d, '%H:%M'); yfit(ax, d, [vv.values], 0.08)
    ax.plot(range(len(d)), vv.values, color=CYAN, lw=2.0); ax.plot(range(len(d)), e9.loc[d.index].values, color=GOLD, lw=1.2); ax.plot(range(len(d)), e20.loc[d.index].values, color=BLUE, lw=1.2)
    av.bar(range(len(d)), d.volume.values, color=[UP if c >= o_ else DN for o_, c in zip(d.open, d.close)], width=0.7, alpha=0.8); av.set_yticks([])
    legend(ax, [('VWAP', CYAN, '-'), ('9 EMA', GOLD, '-'), ('20 EMA', BLUE, '-')], loc='upper right' if side < 0 else 'upper left')
    e20v = e20.loc[d.index].values; touches = []
    for i in range(14, len(d)):
        if side < 0 and d.high.iloc[i] >= e20v[i] * 0.9998 and d.close.iloc[i] < e20v[i] and (not touches or i - touches[-1] > 8): touches.append(i)
        if side > 0 and d.low.iloc[i] <= e20v[i] * 1.0002 and d.close.iloc[i] > e20v[i] and (not touches or i - touches[-1] > 8): touches.append(i)
    for i in touches: circle(ax, i, d.high.iloc[i] if side < 0 else d.low.iloc[i], s=180)
    A = Auto(fig, ax, d)
    if touches: A.tag('Pullback stalls at 20 EMA', (touches[0], d.high.iloc[touches[0]] if side < 0 else d.low.iloc[touches[0]]), prefer='up' if side < 0 else 'down')
    note(ax, f'{best[0]*100:.0f}% of closes after the first hour on one side of VWAP', x=0.012, y=0.035, color=GOLD, ec=GOLD)
    save(fig, os.path.join(HERE, 'chart_vwap_trend.png')); FACTS['vtrend'] = dict(day=str(best[1]), pct=round(best[0] * 100), touches=len(touches)); return str(best[1]), len(touches)
def c_abcd(): return p_abcd('NIFTY_5M', abcd_pick('2026-09-11'), os.path.join(HERE, 'chart_abcd.png'))
def abcd_pick(day, res='held', side=None):
    c = [x for x in abcd('NIFTY_5M') if str(x['t'].date()) == day and x['res'] == res and (side is None or x['side'] == side)]
    return c[0]

# ------------------------------------------------------------------ gallery
G = []
def gadd(fn, label, tf, t, res, cap): G.append(dict(file=fn, label=label, tf=tf, date=str(t)[:16], outcome='held' if res == 'held' else ('failed' if res == 'failed' else None), badge_mr=None if res != 'flat' else 'सत्र संपले (Flat)', caption_mr=cap))
RES_MR = {'held': 'आधी +1.5R गाठले', 'failed': 'आधी स्टॉप लागला', 'flat': 'सत्र संपेपर्यंत दोन्ही नाही'}
def gallery():
    for f in os.listdir(GAL):
        if f.endswith('.png'): os.remove(os.path.join(GAL, f))
    G.clear()
    for n, nb, t in (('NIFTY_5M', 3, '2026-08-05 09:30'), ('NIFTY_5M', 3, '2026-10-09 09:30'), ('BANKNIFTY_15M', 1, None), ('NIFTY_5M', 3, '2026-07-24 09:55')):
        L = orb(n, nb); rec = pick(L, t) if t else [x for x in L if x['res'] == 'held'][-1]
        fn = f'ORB_{n}_{str(rec["t"])[:10].replace("-", "")}.png'; p_orb(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'ORB', TF(n), rec['t'], rec['res'], f'{SYM(n)} · पहिल्या रेंजबाहेर पहिला क्लोज, स्टॉप रेंजच्या दुसऱ्या टोकाला · {RES_MR[rec["res"]]}')
    for n, t in (('NIFTY_FUT_5M', '2026-10-05 10:00'), ('BANKNIFTY_FUT_5M_v', '2026-10-01 11:05'), ('NIFTY_FUT_5M', '2026-09-30 10:30'), ('BANKNIFTY_FUT_5M_v', '2026-10-06 10:00')):
        rec = pick(vwap_events(n), t); fn = f'VWAP_{n.split("_")[0]}_{t[:10].replace("-", "")}.png'; p_vwap(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'VWAP', '5 Min', rec['t'], rec['res'], f'{SYM(n)} · VWAP च्या वर टिकलेला भाव VWAP खाली बंद (False breakout) · {RES_MR[rec["res"]]}')
    for n, t in (('NIFTY_5M', '2026-09-07 10:45'), ('NIFTY_5M', '2026-09-21 11:30'), ('NIFTY_15M', '2026-09-22 11:45'), ('BANKNIFTY_15M', '2026-08-04 11:15'), ('NIFTY_5M', '2026-09-29 11:30')):
        rec = pick(flags(n), t); fn = f'FLAG_{n}_{t[:16].replace("-", "").replace(" ", "_").replace(":", "")}.png'; r = p_flag(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'Flag', TF(n), rec['t'], r, f'{SYM(n)} · {"बुल" if rec["side"] > 0 else "बेअर"} फ्लॅग: जोरदार पोल, उथळ विराम, फ्लॅगबाहेर क्लोज · {RES_MR[r]}')
    for day, res, side in (('2026-08-25', 'held', 1), ('2026-07-31', 'held', 1), ('2026-08-24', 'held', -1), ('2026-09-24', 'failed', None)):
        try: rec = abcd_pick(day, res, side)
        except IndexError: print('no abcd', day); continue
        fn = f'ABCD_NIFTY_{day.replace("-", "")}_{res}.png'; r = p_abcd('NIFTY_5M', rec, os.path.join(GAL, fn))
        gadd(fn, 'ABCD', '5 Min', rec['t'], r, f'NIFTY · {"" if rec["side"] > 0 else "रिव्हर्स "}ABCD: C वर उच्च लो, B मोडल्यावर एंट्री, स्टॉप C खाली · {RES_MR[r]}')
    for n, t in (('NIFTY_5M', '2026-08-25 11:10'), ('BANKNIFTY_15M', '2026-10-05 09:45'), ('BANKNIFTY_15M', '2026-08-12 11:15'), ('NIFTY_5M', '2026-08-04 12:00')):
        rec = pick(level_reject(n), t); fn = f'LVL_{n}_{t[:10].replace("-", "")}.png'; r = p_level(n, rec, os.path.join(GAL, fn))
        gadd(fn, 'Level rejection', TF(n), rec['t'], r, f'{SYM(n)} · मागील दिवसाच्या {"हाय" if rec["kind"] == "PDH" else "लो"} पलीकडे शेपूट, आत क्लोज · {RES_MR[r]}')
    write_manifest(os.path.join(GAL, 'manifest.json'), G)
    print(collections.Counter(g['outcome'] for g in G), len(G))


# ======================================================================= v2 (agent C) =======================================================
import det16_v2 as V2
import json as _json
FACTS = {}
WHY_MR = {'stop': 'स्टॉप', 'VWAP close': 'VWAP पलीकडे क्लोज', 'target level': 'पुढची पातळी', 'new bar low': 'नवा बार लो', 'new bar high': 'नवा बार हाय', 'session end': 'सत्र संपले'}
WHY_EN = {'stop': 'stop', 'VWAP close': 'close through VWAP', 'target level': 'next level', 'new bar low': 'new bar low', 'new bar high': 'new bar high', 'session end': 'session end'}

def trade_v2(ax, d, rec):
    i, e, st, side = rec['i'], rec['entry'], rec['stop'], rec['side']; j = max(rec['j'], i + 3)
    hline(ax, e, i, j, GOLD, '-', 1.3); hline(ax, st, i, j, DN, '--', 1.2)
    if rec.get('tgt') is not None: hline(ax, rec['tgt'], i, j, UP, '--', 1.2)
    x0, x1 = ax.get_xlim(); ax.set_xlim(x0, x1 + 0.22 * (x1 - x0)); ax._ext = x1
    y0, y1 = ax.get_ylim(); gap = 0.05 * (y1 - y0)
    labs = [(e, 'Entry', GOLD), (st, 'Stop', DN)] + ([(rec['tgt'], 'Book target', UP)] if rec.get('tgt') is not None else [])
    labs = sorted(labs, key=lambda t: t[0]); ys = []
    for y, _, _ in labs: ys.append(max(y, ys[-1] + gap) if ys else y)
    for (y, t, c), yl in zip(labs, ys):
        ax.text(x1 + 0.5, yl, f' {t} {y:,.0f}', color=c, fontsize=9.5, fontweight='bold', va='center', ha='left', clip_on=False,
                bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=c, lw=0.8), zorder=15)
    circle(ax, i, e)
    for (jj, px, w, why) in rec['legs']:
        ax.scatter([jj], [px], s=70, color=CYAN, zorder=14, edgecolors=BG)
    txt = ' + '.join(f"{int(w*100)}% at {WHY_EN[why]}" for (_, _, w, why) in rec['legs'])
    col = UP if rec['res'] == 'held' else DN
    note(ax, f"Exit: {txt}  ·  result {rec['pts']:+,.0f} pts", x=0.012, y=0.035, color=col, ec=col)

def win_v2(rec):
    d, D = window(rec['name'], rec['day']); return d, D

def p_orb2(rec, out, title=None):
    d, D = win_v2(rec); nb = 3; v = vwap(D).loc[d.index]
    fig, ax, _ = newfig(title or f'{SYM(rec["name"])} · 5 Min · Opening range breakout (first 15 min), the book\'s entry and VWAP stop')
    candles(ax, d); xt(ax, d, '%H:%M'); finish_ylim(ax, d, [rec['stop'], rec['entry']] + ([rec['tgt']] if rec['tgt'] else []) + [v.min(), v.max()])
    ax.plot(range(len(d)), v.values, color=CYAN, lw=1.6, zorder=5)
    ax.add_patch(Rectangle((-0.5, rec['lo']), len(d), rec['hi'] - rec['lo'], color=BLUE, alpha=0.10, zorder=0))
    ax.axvspan(-0.5, nb - 0.5, color=BLUE, alpha=0.18, zorder=0)
    trade_v2(ax, d, rec)
    A = Auto(fig, ax, d); A.tag('Opening range', (nb / 2 - 0.5, rec['hi']), prefer='up', color=BLUE)
    A.tag('Break of the range', (rec['i'], rec['entry']), prefer='up' if rec['side'] > 0 else 'down')
    legend(ax, [('VWAP (stop on a close through it)', CYAN, '-')], loc='upper left'); save(fig, out)

def p_vwap2(rec, out, title=None):
    d, D = win_v2(rec); v = vwap(D).loc[d.index]
    fig, ax, (av,) = newfig(title or f'{SYM(rec["name"])} · 5 Min · {rec["kind"]} (book exit: the session extreme)', ['Volume (futures)'], ratios=[3.4, 0.8])
    candles(ax, d); xt(av, d, '%H:%M'); finish_ylim(ax, d, [rec['stop'], rec['entry'], v.min(), v.max()] + ([rec['tgt']] if rec['tgt'] else []))
    ax.plot(range(len(d)), v.values, color=CYAN, lw=2.0, zorder=5)
    av.bar(range(len(d)), d.volume.values, color=[UP if c >= o_ else DN for o_, c in zip(d.open, d.close)], width=0.7, alpha=0.8); av.set_yticks([])
    legend(ax, [('VWAP', CYAN, '-')], loc='upper left'); trade_v2(ax, d, rec)
    A = Auto(fig, ax, d); side = rec['side']
    A.tag('Close back below VWAP' if side < 0 else 'Close back above VWAP', (rec['i'], rec['entry']), prefer='down' if side < 0 else 'up'); save(fig, out)

def p_flag2(rec, out, title=None):
    d, D = win_v2(rec); o = D.index.get_loc(d.index[0]); s_, e_, f1 = rec['s'] - o, rec['e'] - o, rec['f1'] - o; bull = rec['side'] > 0
    fig, ax, (av,) = newfig(title or f'{SYM(rec["name"])} · 5 Min · {"Bull" if bull else "Bear"} flag: pole, shallow flag, break with higher volume', ['Volume (futures)'], ratios=[3.4, 0.8])
    candles(ax, d); xt(av, d, '%H:%M'); finish_ylim(ax, d, [rec['stop'], rec['entry']] + ([rec['tgt']] if rec['tgt'] else []))
    av.bar(range(len(d)), d.volume.values, color=[UP if c >= o_ else DN for o_, c in zip(d.open, d.close)], width=0.7, alpha=0.8); av.set_yticks([])
    av.scatter([rec['i']], [d.volume.iloc[rec['i']]], s=50, color=GOLD, zorder=7)
    ax.add_patch(Rectangle((e_ + 0.5, rec['fl']), f1 - e_, rec['fh'] - rec['fl'], fill=False, ec=GOLD, lw=1.4, ls='--', zorder=5))
    ax.annotate('', (e_, d.close.iloc[e_]), (s_, d.open.iloc[s_]), arrowprops=dict(arrowstyle='->', color=UP if bull else DN, lw=2.2), zorder=6)
    trade_v2(ax, d, rec)
    A = Auto(fig, ax, d); A.tag(f'Flag: {rec["depth"]*100:.0f}% of the pole', ((e_ + f1) / 2 + 0.5, rec['fh'] if bull else rec['fl']), prefer='up' if bull else 'down')
    A.tag('Break + volume above the flag', (rec['i'], rec['entry']), prefer='up' if bull else 'down'); save(fig, out)

def p_abcd2(rec, out, title=None):
    d, D = win_v2(rec); o = D.index.get_loc(d.index[0]); a, b, c = rec['a'] - o, rec['b'] - o, rec['c'] - o; bull = rec['side'] > 0
    fig, ax, _ = newfig(title or f'{SYM(rec["name"])} · {TF(rec["name"])} · {"" if bull else "Reverse "}ABCD: buy near the higher low C once it holds')
    candles(ax, d); xt(ax, d, '%H:%M'); finish_ylim(ax, d, [rec['stop'], rec['entry']] + ([rec['tgt']] if rec['tgt'] else []))
    ax.plot([a, b, c, rec['i']], [rec['pa'], rec['pb'], rec['pc'], rec['entry']], color=PURP, lw=2.0, zorder=6, alpha=0.9)
    trade_v2(ax, d, rec)
    A = Auto(fig, ax, d)
    for lab, x, y, up in (('A', a, rec['pa'], not bull), ('B', b, rec['pb'], bull), ('C', c, rec['pc'], not bull)):
        if x >= 0: A.tag(lab, (x, y), prefer='up' if up else 'down', color=PURP)
    A.tag('C holds: entry near C', (rec['i'], rec['entry']), prefer='up' if bull else 'down'); save(fig, out)

def p_level2(rec, out, title=None):
    d, D = window(rec['name'], rec['day'], prev=True); o = len(d) - len(d[d.index.date == rec['day']]); r2 = dict(rec); r2['i'] = o + rec['i']; r2['j'] = o + rec['j']
    r2['legs'] = [(o + jj, px, w, why) for (jj, px, w, why) in rec['legs']]
    fig, ax, _ = newfig(title or f'{SYM(rec["name"])} · {TF(rec["name"])} · Rejection at the previous-day {"high" if rec["lk"] == "PDH" else "low"}')
    candles(ax, d); xt(ax, d, '%d %b %H:%M'); day_seps(ax, d); finish_ylim(ax, d, [rec['stop'], rec['entry']])
    col = DN if rec['lk'] == 'PDH' else UP; hline(ax, rec['lvl'], 0, len(d), col, '-', 1.4)
    trade_v2(ax, d, r2)
    A = Auto(fig, ax, d); i = r2['i']
    A.tag('Wick longer than body + other wick, close back', (i, d.high.iloc[i] if rec['side'] < 0 else d.low.iloc[i]), prefer='up' if rec['side'] < 0 else 'down'); save(fig, out)

def chart_gap_stats():
    g = V2.gaps_v2('NIFTY_5M', 'NIFTY_D') + V2.gaps_v2('BANKNIFTY_15M', 'BANKNIFTY_D')
    order = ['G1', 'G2', 'G3', 'G4', 'GX']; lab = {'G1': 'G1 against trend,\ninside range', 'G2': 'G2 with trend,\ninside range', 'G3': 'G3 with trend,\nbeyond PDH / PDL',
                                                 'G4': 'G4 against trend,\nbeyond PDH / PDL', 'GX': 'GX trend unclear'}
    res = {c: [sum(x['filled'] for x in g if x['cls'] == c), sum(1 for x in g if x['cls'] == c)] for c in order}
    order = [c for c in order if res[c][1]]
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.07, 0.17, 0.6, 0.68]); style(ax, right=False)
    X = np.arange(len(order)); f = [res[c][0] for c in order]; n = [res[c][1] - res[c][0] for c in order]
    ax.bar(X, f, color=GOLD, width=0.65, label='filled the same session'); ax.bar(X, n, bottom=f, color=BLUE, width=0.65, label='not filled')
    for i, c in enumerate(order): ax.text(i, res[c][1] + 0.5, f'{res[c][0]}/{res[c][1]}', ha='center', color=TXT, fontsize=10.5, fontweight='bold')
    ax.set_xticks(X); ax.set_xticklabels([lab[c] for c in order], fontsize=9.5)
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=9.5, loc='upper right')
    fig.text(0.02, 0.94, f'NIFTY 5M + BANKNIFTY 15M · {len(g)} sessions · gap classes by trend side and the previous-day range (KB)', color=TXT, fontsize=12, fontweight='bold')
    fig.text(0.70, 0.62, 'Trend = daily price structure\n(HH + HL / LH + LL).\nSize is in ATR14 (daily) multiples;\nno stored size cut-off, so\nG0 (noise) and G5 (stretched)\nare not split out.', color=GREY, fontsize=10.5)
    fig.text(0.70, 0.28, 'Small sample: 4 months only.\nContext, not a rule.', color=GREY, fontsize=10.5)
    fig.savefig(os.path.join(HERE, 'chart_gap_stats.png'), facecolor=BG); plt.close(fig)
    FACTS['gaps'] = dict(n=len(g), cls={c: res[c] for c in order}); return FACTS['gaps']

def all_setups():
    S = {}
    S['ORB'] = V2.orb_v2('NIFTY_FUT_5M') + V2.orb_v2('BANKNIFTY_FUT_5M_v')
    S['VWAP'] = V2.vwap_v2('NIFTY_FUT_5M') + V2.vwap_v2('BANKNIFTY_FUT_5M_v')
    S['Flag'] = V2.flags_v2('NIFTY_FUT_5M') + V2.flags_v2('BANKNIFTY_FUT_5M_v')
    S['ABCD'] = V2.abcd_v2('NIFTY_5M') + V2.abcd_v2('NIFTY_15M') + V2.abcd_v2('BANKNIFTY_15M')
    S['LVL'] = V2.level_reject_v2('NIFTY_5M') + V2.level_reject_v2('BANKNIFTY_15M')
    return S

def chart_setup_stats():
    S = all_setups()
    rows = [('ORB (futures 5M) · exit: next level / VWAP close / new bar extreme', S['ORB']), ('VWAP lose / reclaim (futures 5M) · exit: session extreme', S['VWAP']),
            ('Flag + volume (futures 5M) · exit: half at day high, rest new bar extreme', S['Flag']), ('ABCD (index 5M / 15M) · exit: half at D, rest new bar extreme', S['ABCD']),
            ('Prev-day level rejection (index 5M / 15M) · exit: new bar extreme', S['LVL'])]
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.42, 0.13, 0.52, 0.72]); style(ax, right=False)
    Y = np.arange(len(rows))[::-1]; FACTS['setups'] = {}
    for y, (lab_, L) in zip(Y, rows):
        n = len(L); h = sum(x['res'] == 'held' for x in L); ph = h / n * 100 if n else 0
        ax.barh(y, ph, color=UP, height=0.6); ax.barh(y, 100 - ph, left=ph, color=DN, height=0.6)
        ax.text(101, y, f'n={n}', color=TXT, va='center', fontsize=10, fontweight='bold')
        if ph > 8: ax.text(ph / 2, y, f'{ph:.0f}%', ha='center', va='center', color=BG, fontsize=10, fontweight='bold')
        FACTS['setups'][lab_.split(' (')[0].split(' ·')[0]] = dict(n=n, held=h, pct=round(ph))
    ax.set_yticks(Y); ax.set_yticklabels([r[0].replace(' · ', '\n') for r in rows], fontsize=9.5, color=TXT); ax.set_xlim(0, 112)
    from matplotlib.patches import Patch
    ax.legend([Patch(color=UP), Patch(color=DN)], ['book exit above entry', 'book exit at / below entry'], loc='upper center', bbox_to_anchor=(0.45, 1.1), ncol=2, facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10)
    fig.text(0.02, 0.95, "Every detected setup with the book's own entry, stop and exit, same session (no common R target)", color=TXT, fontsize=12, fontweight='bold')
    fig.text(0.02, 0.03, 'Futures 5M rows: only the sessions with futures volume. Tiny samples; mechanical detectors; no costs; education only.', color=GREY, fontsize=9.5)
    fig.savefig(os.path.join(HERE, 'chart_setup_stats.png'), facecolor=BG); plt.close(fig)
    return FACTS['setups']

def c_concepts():
    S = all_setups(); FACTS['concept'] = {}
    o = [x for x in S['ORB'] if x['name'] == 'NIFTY_FUT_5M']
    ok = next(x for x in o if x['res'] == 'held'); bad = next((x for x in o if x['res'] == 'failed'), None) or next(x for x in S['ORB'] if x['res'] == 'failed')
    p_orb2(ok, os.path.join(HERE, 'chart_orb.png')); p_orb2(bad, os.path.join(HERE, 'chart_orb_failed.png'), f'{SYM(bad["name"])} · 5 Min · Opening range breakout that failed: a close back through VWAP')
    bull = next(x for x in S['Flag'] if x['side'] > 0); bear = next((x for x in S['Flag'] if x['side'] < 0), None)
    p_flag2(bull, os.path.join(HERE, 'chart_bull_flag.png'))
    if bear: p_flag2(bear, os.path.join(HERE, 'chart_bear_flag.png'))
    lv = next(x for x in S['LVL'] if x['name'] == 'NIFTY_5M' and x['res'] == 'held'); p_level2(lv, os.path.join(HERE, 'chart_level_reject.png'))
    vf = next(x for x in S['VWAP'] if x['name'] == 'NIFTY_FUT_5M' and x['side'] < 0); p_vwap2(vf, os.path.join(HERE, 'chart_vwap_fb.png'), f'NIFTY futures · 5 Min · VWAP false breakout: buyers lose VWAP')
    ab = max([x for x in S['ABCD'] if x['name'] == 'NIFTY_5M' and x['res'] == 'held' and x['side'] > 0 and x['tgt'] is not None], key=lambda x: x['pts']); p_abcd2(ab, os.path.join(HERE, 'chart_abcd.png'))
    def info(x):
        r = dict(name=x['name'], day=str(x['day']), time=str(x['t'])[11:16], side=x['side'], entry=round(x['entry']), stop=round(x['stop']), tgt=round(x['tgt']) if x.get('tgt') is not None else None,
                 pts=round(x['pts']), res=x['res'], exits=[(WHY_MR[w], round(px), int(wt * 100)) for (_, px, wt, w) in x['legs']])
        for k in ('hi', 'lo', 'depth', 'pa', 'pb', 'pc', 'lvl', 'lk', 'kind'):
            if k in x: r[k] = round(x[k], 3) if isinstance(x[k], float) and k == 'depth' else (round(x[k]) if isinstance(x[k], (float, np.floating)) else x[k])
        return r
    FACTS['concept'] = dict(orb=info(ok), orb_fail=info(bad), flag=info(bull), bflag=info(bear) if bear else None, level=info(lv), vfb=info(vf), abcd=info(ab))
    return FACTS['concept']

def gallery():
    for f in os.listdir(GAL):
        if f.endswith('.png'): os.remove(os.path.join(GAL, f))
    G.clear(); S = all_setups()
    def pick_mix(L, m):
        held = [x for x in L if x['res'] == 'held']; bad = [x for x in L if x['res'] == 'failed']; out = []
        while len(out) < m and (held or bad):
            if held: out.append(held.pop(len(held) // 2))
            if bad and len(out) < m: out.append(bad.pop(len(bad) // 2))
        return out
    RMR = lambda x: ' + '.join(f"{wt}% {w} ({px:,})" for (w, px, wt) in [(WHY_MR[w], round(p), int(wt_ * 100)) for (_, p, wt_, w) in x['legs']]) + f" · निकाल {x['pts']:+,.0f} पॉइंट्स"
    for x in pick_mix(S['ORB'], 4):
        fn = f'ORB_{x["name"].split("_")[0]}_{str(x["t"])[:16].replace("-", "").replace(" ", "_").replace(":", "")}.png'; p_orb2(x, os.path.join(GAL, fn))
        gadd(fn, 'ORB', '5 Min', x['t'], x['res'], f'{SYM(x["name"])} · पहिल्या 15 मिनिटांची रेंज तुटली (पुस्तकाची एंट्री), स्टॉप VWAP · बाहेर: ' + RMR(x))
    for x in pick_mix(S['VWAP'], 4):
        fn = f'VWAP_{x["name"].split("_")[0]}_{str(x["t"])[:16].replace("-", "").replace(" ", "_").replace(":", "")}.png'; p_vwap2(x, os.path.join(GAL, fn))
        gadd(fn, 'VWAP', '5 Min', x['t'], x['res'], f'{SYM(x["name"])} · {"VWAP खाली क्लोज (False breakout)" if x["side"] < 0 else "VWAP वर क्लोज (Reclaim)"} · बाहेर: ' + RMR(x))
    for x in pick_mix(S['Flag'], 5):
        fn = f'FLAG_{x["name"].split("_")[0]}_{str(x["t"])[:16].replace("-", "").replace(" ", "_").replace(":", "")}.png'; p_flag2(x, os.path.join(GAL, fn))
        gadd(fn, 'Flag', '5 Min', x['t'], x['res'], f'{SYM(x["name"])} · {"बुल" if x["side"] > 0 else "बेअर"} फ्लॅग, खोली पोलच्या {x["depth"]*100:.0f}%, ब्रेकवर जास्त व्हॉल्यूम · बाहेर: ' + RMR(x))
    for x in pick_mix(S['ABCD'], 4):
        fn = f'ABCD_{x["name"]}_{str(x["t"])[:16].replace("-", "").replace(" ", "_").replace(":", "")}.png'; p_abcd2(x, os.path.join(GAL, fn))
        gadd(fn, 'ABCD', TF(x['name']), x['t'], x['res'], f'{SYM(x["name"])} · {"" if x["side"] > 0 else "रिव्हर्स "}ABCD: C वर उच्च लो टिकला, C जवळ एंट्री, स्टॉप C पलीकडे · बाहेर: ' + RMR(x))
    for x in pick_mix(S['LVL'], 4):
        fn = f'LVL_{x["name"]}_{str(x["t"])[:16].replace("-", "").replace(" ", "_").replace(":", "")}.png'; p_level2(x, os.path.join(GAL, fn))
        gadd(fn, 'Level rejection', TF(x['name']), x['t'], x['res'], f'{SYM(x["name"])} · मागील दिवसाच्या {"हाय" if x["lk"] == "PDH" else "लो"} पलीकडे लांब वात, आत क्लोज · बाहेर: ' + RMR(x))
    for g in G: g['badge_mr'] = 'निकाल + (Profit)' if g['outcome'] == 'held' else 'निकाल − (Loss)'
    write_manifest(os.path.join(GAL, 'manifest.json'), G)
    FACTS['gallery'] = dict(n=len(G), held=sum(g['outcome'] == 'held' for g in G), failed=sum(g['outcome'] == 'failed' for g in G))
    return FACTS['gallery']

def write_facts():
    FACTS['tod'] = chart_tod_map(); FACTS['mgmt'] = chart_trade_mgmt()
    day = pd.Timestamp('2026-07-13').date(); d, D = window('NIFTY_5M', day, prev=True); g0 = d[d.index.date != day]; g1 = d[d.index.date == day]
    FACTS['day_levels'] = dict(day=str(day), prev=str(g0.index[0].date()), gap_pct=round(float((g1.open.iloc[0] / g0.close.iloc[-1] - 1) * 100), 2),
                               filled=bool(g1.high.max() >= g0.close.iloc[-1]), reached_pdh=bool(g1.high.max() >= g0.high.max()))
    sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib'); import c_kbfacts; FACTS['kb'] = c_kbfacts.kb_facts()
    FACTS['fut_sessions'] = dict(nifty=len(set(load('NIFTY_FUT_5M').index.date)), banknifty=len(set(load('BANKNIFTY_FUT_5M_v').index.date)))
    _json.dump(FACTS, open(os.path.join(HERE, 'facts_v2.json'), 'w'), indent=1, default=str); return 'ok'
ALL = dict(day_levels=chart_day_levels, gap_stats=chart_gap_stats, setup_stats=chart_setup_stats, pre_open=chart_pre_open,
           concepts=c_concepts, vtrend=c_vtrend, gallery=gallery, facts=write_facts)
if __name__ == '__main__':
    for n in (sys.argv[1:] or list(ALL)): print(n, ALL[n]())
