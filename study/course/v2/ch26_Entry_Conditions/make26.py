"""make26.py - every chart of Ch26 (v2) + charts/facts_v2.json. Run scan26.py first.
Data: data_pack spot (+ stored BANKNIFTY spot 5M on near-month FUT days) and near-month FUT 5M via v2/lib/f_futclean.py. Reader: v2/lib/f_entry.py (closed bars, no look-ahead)."""
import sys, os, json, re, subprocess
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
import numpy as np, pandas as pd
import f_entry as fe
from place import newfig, style, candles, Placer, BG, GRID, UP, DN, TXT, GOLD
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(HERE, 'charts'); GAL = os.path.join(CH, 'gallery')
os.makedirs(GAL, exist_ok=True)
BLUE = '#3D7BFD'; GREY = '#8A94A6'; VIO = '#9B87FF'; WHITE = '#FFFFFF'
FACTS = {}
SCAN = json.load(open(os.path.join(CH, 'scan26.json')))
def scan_at(sym, side, area_ts, visit):
    """The scanned visit with this key (stable when the scan gains rows)."""
    return next(r for r in SCAN if (r['sym'], r['side'], r['area_ts'], r['visit']) == (sym, side, area_ts, visit))


AREAS = {s: {str(a['ts']) + a['side']: a for a in fe.areas_1h(s)} for s in ('NIFTY', 'BANKNIFTY')}
FMT = '%d %b %H:%M'


def fm(v): return f"{v:,.0f}"


def fig_ax(title, vol=False):
    if not vol:
        fig, ax = newfig(title); fig.subplots_adjust(left=0.07, right=0.80, top=0.935, bottom=0.09); return fig, ax, None
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0.07, 0.33, 0.73, 0.60]); axv = fig.add_axes([0.07, 0.09, 0.73, 0.21], sharex=ax)
    for a in (ax, axv): a.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12, loc='left', fontweight='bold')
    return fig, ax, axv


def draw(ax, d, pad=0.10, ntick=6, ylim=None):
    nb = len(d); candles(ax, d, 0, w=0.66 if nb > 30 else 0.6, lw=0.9 if nb > 120 else 1.1)
    if ylim is None:
        lo, hi = d.low.min(), d.high.max(); r = hi - lo; ylim = (lo - pad * r, hi + pad * r)
    ax.set_ylim(*ylim); ax.set_xlim(-1, nb + 0.5); style(ax); ax.yaxis.tick_left(); ax.tick_params(labelsize=9)
    ticks = list(range(0, nb, max(1, nb // ntick)))
    ax.set_xticks(ticks); ax.set_xticklabels([d.index[i].strftime(FMT if d.index[1] - d.index[0] < pd.Timedelta('1D') else '%d %b %y') for i in ticks])


def band(ax, x0, x1, lo, hi, col, alpha=0.16, edge=True, ls='-'):
    lo, hi = min(lo, hi), max(lo, hi)
    ax.add_patch(Rectangle((x0, lo), x1 - x0, hi - lo, color=col, alpha=alpha, zorder=1))
    if edge:
        ax.plot([x0, x1], [hi, hi], color=col, lw=1.0, ls=ls, zorder=2); ax.plot([x0, x1], [lo, lo], color=col, lw=1.0, ls=ls, zorder=2)


def hl(ax, x0, x1, y, col, ls='--', lw=1.3): ax.plot([x0, x1], [y, y], color=col, ls=ls, lw=lw, zorder=2)


def circ(ax, x, y, col=GOLD, s=230): ax.scatter([x], [y], s=s, facecolors='none', edgecolors=col, lw=2.0, zorder=8)


def rlab(ax, y, txt, col, x=None):
    """Label in the right margin at price y (clip off)."""
    xl = ax.get_xlim()[1] + 0.6 if x is None else x
    return ax.text(xl, y, txt, color=TXT, fontsize=9, fontweight='bold', ha='left', va='center', zorder=9, clip_on=False,
                   bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9))


def spread_right(ax, items, gapf=0.075):
    y0, y1 = ax.get_ylim(); gap = gapf * (y1 - y0); items = sorted(items); ys = []
    for y, _, _ in items: ys.append(max(y, ys[-1] + gap) if ys else y)
    over = ys[-1] - (y1 - 0.03 * (y1 - y0))
    if over > 0: ys = [v - over for v in ys]
    under = (y0 + 0.03 * (y1 - y0)) - ys[0]
    if under > 0: ys = [v + under for v in ys]
    xr = ax.get_xlim()[1]
    for (y, t, c), yl in zip(items, ys):
        ax.plot([xr - 0.3, xr + 0.5], [y, yl], color=c, lw=0.8, clip_on=False, zorder=2); rlab(ax, yl, t, c)


def save(fig, name, folder=CH):
    fig.savefig(os.path.join(folder, name), facecolor=BG); plt.close(fig)


def xi(d, ts):
    ts = pd.Timestamp(ts)
    if ts in d.index: return d.index.get_loc(ts)
    return int(np.searchsorted(d.index.values, np.datetime64(ts)) - (0 if ts in d.index else 1))


def rb_segments(a, d, t0, t1):
    """Refined base as known at each closed 5M bar between t0 and t1: list of (x0, x1, lo, hi)."""
    segs = []; cur = None
    for ts in d.index:
        if ts < t0 or ts > t1: continue
        rb = fe.refined_base(a, ts + fe.BAR['5M'])
        key = None if rb is None else rb['band']
        if cur is None or key != cur[2]:
            if cur is not None and cur[2] is not None: segs.append((cur[0], xi(d, ts), *cur[2]))
            cur = (xi(d, ts), None, key)
    if cur is not None and cur[2] is not None: segs.append((cur[0], xi(d, t1) + 1, *cur[2]))
    return segs


def area_of(r): return AREAS[r['sym']][r['area_ts'] + r['side']]


# =============================== 1. trend side (Daily) ===============================
def chart_trend():
    sym = 'NIFTY'; D = fe.load(sym, 'D'); d = D.iloc[-160:]; P = [p for p in fe.piv(sym, 'D') if p['ts'] >= d.index[0]]
    st, H, L = fe.daily_trend(sym, D.index[-1] + pd.Timedelta('1D'))
    fig, ax, _ = fig_ax(f'{sym} · Daily · Condition 1: trend side (Dow structure)'); draw(ax, d, pad=0.08)
    allp = fe.piv(sym, 'D'); prev = {'H': None, 'L': None}; pl = Placer(fig, ax, d)
    for p in allp:
        q = prev[p['t']]; prev[p['t']] = p
        if p['ts'] < d.index[0] or q is None: continue
        lab = ('HH' if p['p'] > q['p'] else 'LH') if p['t'] == 'H' else ('HL' if p['p'] > q['p'] else 'LL')
        x = xi(d, p['ts']); col = UP if lab in ('HH', 'HL') else DN
        ax.text(x, p['p'] + (1 if p['t'] == 'H' else -1) * 0.035 * (ax.get_ylim()[1] - ax.get_ylim()[0]), lab, color=col,
                fontsize=10.5, fontweight='bold', ha='center', va='bottom' if p['t'] == 'H' else 'top', zorder=9)
    xs = [xi(d, p['ts']) for p in P]; ys = [p['p'] for p in P]
    ax.plot(xs, ys, color=GOLD, lw=1.0, alpha=0.7, zorder=5)
    rlab(ax, d.close.iloc[-1], f'Trend: {st}\n(LH + LL)' if st == 'DOWN' else f'Trend: {st}', DN if st == 'DOWN' else UP)
    FACTS['trend_nifty_last'] = dict(state=st, asof=str(D.index[-1].date()), H=[round(h['p'], 2) for h in H], L=[round(l['p'], 2) for l in L])
    save(fig, 'chart_trend.png')


# =============================== 2. the 1H area ===============================
def chart_area():
    sym = 'NIFTY'; a = AREAS[sym]['2026-09-30 12:15:00supply']; H1 = fe.load(sym, '1H')
    d = H1[(H1.index >= pd.Timestamp('2026-09-25')) & (H1.index <= pd.Timestamp('2026-10-09'))]
    fig, ax, _ = fig_ax(f'{sym} · 1H · Condition 2: a seller area (one base)'); draw(ax, d, pad=0.10)
    xb = xi(d, a['ts']); xe = len(d) - 0.5
    band(ax, xb - 0.4, xe, a['dist'], a['prox'], DN, 0.18)
    circ(ax, xb, a['dist'], col=DN)
    pl = Placer(fig, ax, d)
    pl.tag('Base candle (wick to far body edge)', (xb, a['dist']), prefer='up', color=DN)
    spread_right(ax, [(a['dist'], f'Distal {fm(a["dist"])}', DN), (a['prox'], f'Proximal {fm(a["prox"])}', DN)])
    FACTS['area_example'] = dict(sym=sym, ts=str(a['ts']), dist=round(a['dist'], 2), prox=round(a['prox'], 2))
    save(fig, 'chart_area.png')


# =============================== 5M visit charts ===============================
def visit_frame(r, before=24, after=12, end=None):
    F = fe.load(r['sym'], '5M'); ap = pd.Timestamp(r['approach']['ts']); e = pd.Timestamp(end or r['end'])
    i0 = max(0, F.index.get_loc(ap) - 4); i1 = min(len(F), F.index.get_loc(e) + after + 1)
    return F.iloc[i0:i1]


def chart_refined():
    r = scan_at('NIFTY', 'supply', '2026-09-30 12:15:00', '2026-10-06 12:40:00'); a = area_of(r); d = visit_frame(r, after=6); v = pd.Timestamp(r['visit'])
    fig, ax, _ = fig_ax('NIFTY · 5M · 1H seller area and the 15M refined base inside it'); draw(ax, d, pad=0.12)
    band(ax, xi(d, v) - 3, len(d), a['dist'], a['prox'], DN, 0.10, ls=':')
    for x0, x1, lo, hi in rb_segments(a, d, v, pd.Timestamp(r['end'])): band(ax, x0, x1, lo, hi, GOLD, 0.30)
    pl = Placer(fig, ax, d); xv = xi(d, v)
    circ(ax, xv, d.high.iloc[xv]); pl.tag('Visit starts', (xv, d.high.iloc[xv]), prefer='up')
    for w, c in r['log']:
        x = xi(d, c['ts']); circ(ax, x, d.low.iloc[x], col=GREY); pl.tag('Strong candle,\nnot into the base', (x, d.low.iloc[x]), prefer='down', color=GREY)
    rb0 = rb_segments(a, d, v, pd.Timestamp(r['end']))
    spread_right(ax, [(a['dist'], '1H area (context)', DN), (rb0[0][3], '15M refined base', GOLD)] +
                 ([(rb0[-1][2], 'Refined base (newer turn)', GOLD)] if len(rb0) > 1 else []))
    FACTS['refined_example'] = dict(visit=r['visit'], area=[round(a['dist'], 2), round(a['prox'], 2)],
                                    bases=[[round(s[2], 2), round(s[3], 2)] for s in rb0], candidates=len(r['log']))
    save(fig, 'chart_refined.png')


def handover_detail(r, upto_ts=None):
    a = area_of(r); F = fe.load(r['sym'], '5M'); v = pd.Timestamp(r['visit']); e = pd.Timestamp(upto_ts or r['end'])
    V = F[(F.index >= v) & (F.index <= e)]; return a, V


def chart_handover_fast():
    r = scan_at('NIFTY', 'supply', '2026-07-17 14:15:00', '2026-07-29 14:55:00'); a, V = handover_detail(r)
    for k in range(1, len(V)):
        h, p, ab = fe.handover(V, a['side'], k)
        if h == 'fast': break
    d = visit_frame(r, after=8); xp = xi(d, V.index[p]); xq = xi(d, V.index[p + 1])
    fig, ax, _ = fig_ax('NIFTY · 5M · Handover, fast form (seller area)'); draw(ax, d, pad=0.14)
    band(ax, xi(d, r['visit']) - 3, len(d), a['dist'], a['prox'], DN, 0.16)
    pl = Placer(fig, ax, d); circ(ax, xp, d.high.iloc[xp]); circ(ax, xq, d.low.iloc[xq], col=DN)
    pl.tag('Push rejected\n(long wick on the push side)', (xp, d.high.iloc[xp]), prefer='up')
    pl.tag('Dominant opposite candle closes\nbeyond the push candle body', (xq, d.low.iloc[xq]), prefer='down', color=DN)
    spread_right(ax, [(a['dist'], '1H seller area', DN)])
    FACTS['handover_fast'] = dict(visit=r['visit'], push=str(V.index[p]), takeback=str(V.index[p + 1]))
    save(fig, 'chart_handover_fast.png')


def chart_handover_slow():
    r = scan_at('NIFTY', 'demand', '2026-07-15 12:15:00', '2026-07-20 09:15:00'); a, V = handover_detail(r)
    kk = None
    for k in range(1, len(V)):
        h, p, ab = fe.handover(V, a['side'], k)
        if h == 'slow': kk = k; break
    W = V.iloc[:kk + 1]; e = int(np.argmin(W.low.values))
    d = visit_frame(r, after=4, end=V.index[kk] + pd.Timedelta('60min'))
    fig, ax, _ = fig_ax('NIFTY · 5M · Handover, slow form (buyer area)'); draw(ax, d, pad=0.14)
    band(ax, xi(d, r['visit']) - 3, len(d), a['dist'], a['prox'], UP, 0.14)
    xe = xi(d, W.index[e]); xk = xi(d, W.index[kk]); xv = xi(d, r['visit'])
    ax.axvspan(xv - 0.5, xe + 0.5, color=DN, alpha=0.07, zorder=0); ax.axvspan(xe + 0.5, xk + 0.5, color=UP, alpha=0.08, zorder=0)
    pl = Placer(fig, ax, d); circ(ax, xe, W.low.iloc[e], col=GOLD)
    pl.tag('Visit extreme', (xe, W.low.iloc[e]), prefer='down')
    ob = [abs(x.close - x.open) for _, x in W.iloc[:e + 1].iterrows() if x.close < x.open]
    oa = [abs(x.close - x.open) for _, x in W.iloc[e + 1:].iterrows() if x.close < x.open]
    tb = [abs(x.close - x.open) for _, x in W.iloc[:e + 1].iterrows() if x.close > x.open]
    ta = [abs(x.close - x.open) for _, x in W.iloc[e + 1:].iterrows() if x.close > x.open]
    y1 = ax.get_ylim()[1]
    ax.text((xv + xe) / 2, y1 - 0.06 * (y1 - ax.get_ylim()[0]), 'Before the extreme:\nsellers larger', color=DN, fontsize=9.5, fontweight='bold', ha='center', va='top',
            bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=DN, lw=0.8))
    ax.text((xe + xk) / 2 + 0.5, y1 - 0.06 * (y1 - ax.get_ylim()[0]), 'After it: buyer candles grow,\nseller candles shrink', color=UP, fontsize=9.5, fontweight='bold', ha='center', va='top',
            bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=UP, lw=0.8))
    spread_right(ax, [(a['prox'], '1H buyer area', UP)])
    FACTS['handover_slow'] = dict(visit=r['visit'], seen=str(W.index[kk]), opp_before=round(float(np.mean(ob)), 1), opp_after=round(float(np.mean(oa)), 1),
                                  trend_before=round(float(np.mean(tb)), 1), trend_after=round(float(np.mean(ta)), 1))
    save(fig, 'chart_handover_slow.png')


def chart_absorption():
    r = scan_at('NIFTY', 'supply', '2026-09-15 09:15:00', '2026-09-23 09:15:00'); a, V = handover_detail(r); lo, hi = sorted([a['dist'], a['prox']])
    ks = None
    for k in range(1, len(V)):
        h, p, ab = fe.handover(V, a['side'], k)
        ext = int(np.argmax(V.iloc[:k + 1].high.values))
        if ab and h is None and all(lo <= x <= hi for x in V.close.values[ext:k + 1]): ks = k; break
    ke = ks
    for k in range(ks + 1, len(V)):
        h, p, ab = fe.handover(V, a['side'], k); ext2 = int(np.argmax(V.iloc[:k + 1].high.values))
        if ab and h is None and all(lo <= x <= hi for x in V.close.values[ext2:k + 1]): ke = k
        else: break
    W = V.iloc[:ks + 1]; ext = int(np.argmax(W.high.values)); ks_end = ke
    d = visit_frame(r, after=0, end=V.index[min(len(V) - 1, ks + 30)])
    fig, ax, _ = fig_ax('NIFTY · 5M · Absorption inside a seller area = no trade'); draw(ax, d, pad=0.14)
    band(ax, xi(d, r['visit']) - 3, len(d), a['dist'], a['prox'], DN, 0.16)
    xe = xi(d, W.index[ext]); xk = xi(d, V.index[ks_end])
    ax.axvspan(xe + 0.5, xk + 0.5, color=GREY, alpha=0.16, zorder=0)
    pl = Placer(fig, ax, d); pl.tag('Small buyer candles keep coming,\ncloses stay inside: absorption', (xk, d.high.iloc[xk]), prefer='up', color=GREY)
    end_how = r['verdict']
    spread_right(ax, [(a['prox'], '1H seller area', DN)])
    FACTS['absorption'] = dict(visit=r['visit'], seen=str(W.index[ks]), until=str(V.index[ks_end]))
    save(fig, 'chart_absorption.png')


def chart_commit():
    r = scan_at('NIFTY', 'supply', '2026-10-06 13:15:00', '2026-10-13 14:50:00'); a = area_of(r); sym = r['sym']; F = fe.load(sym, '5M'); FV = fe.load(sym, 'FUTV')
    c = [c for w, c in r['log']][0]; ap = pd.Timestamp(r['approach']['ts']); v = pd.Timestamp(r['visit']); ct = pd.Timestamp(c['ts'])
    d = F[(F.index >= ap - pd.Timedelta('20min')) & (F.index <= pd.Timestamp(r['end']))]
    V = F[(F.index >= v) & (F.index <= ct)]
    comp = list(F[(F.index >= ap) & (F.index < v)].index) + [t for t, x in V.iterrows() if x.close > x.open and t != ct]
    push = pd.Timestamp(c['push']) if c.get('push') not in (None, 'None') else None
    comp = [t for t in comp if t != push]
    fig, ax, axv = fig_ax('NIFTY · 5M + FUT volume · Condition 5: the commitment candle and its volume', vol=True)
    draw(ax, d, pad=0.10); band(ax, xi(d, v) - 2, len(d), a['dist'], a['prox'], DN, 0.16)
    vols = FV.reindex(d.index).values; cols = []
    for t in d.index:
        cols.append(GOLD if t == ct else (BLUE if t in comp else ('#45556F')))
    axv.bar(range(len(d)), vols, color=cols, width=0.7); style(axv); axv.yaxis.tick_left(); axv.tick_params(labelsize=8)
    avg = float(np.mean([FV.loc[t] for t in comp])); xc = xi(d, ct)
    axv.plot([0, len(d)], [avg, avg], color=BLUE, ls='--', lw=1.1)
    axv.text(1, avg, f' comparison average {fm(avg)}', color=BLUE, fontsize=8.5, fontweight='bold', va='bottom')
    axv.text(xc - 1, FV.loc[ct], f'{fm(FV.loc[ct])} ', color=GOLD, fontsize=8.5, fontweight='bold', va='top', ha='right')
    plt.setp(ax.get_xticklabels(), visible=False); axv.set_ylabel('FUT vol', color=TXT, fontsize=8)
    ax.axvspan(xi(d, ap) - 0.5, xi(d, v) - 0.5, color=BLUE, alpha=0.06, zorder=0)
    pl = Placer(fig, ax, d); circ(ax, xc, d.high.iloc[xc])
    y0, y1 = ax.get_ylim(); ty = y0 + 0.62 * (y1 - y0); tx = xc - 14
    ax.annotate('Commitment candle: dominant body,\ncloses beyond the previous close', (xc, d.high.iloc[xc]), (tx, ty), color=GOLD, fontsize=9,
                fontweight='bold', ha='center', va='center', zorder=9, arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.8),
                bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD, lw=0.8))
    pl.tag('Approach leg (compared)', (xi(d, ap) + (xi(d, v) - xi(d, ap)) // 2, d.low.iloc[xi(d, ap) + (xi(d, v) - xi(d, ap)) // 2]), prefer='down', color=BLUE)
    spread_right(ax, [(a['prox'], '1H seller area', DN)])
    FACTS['commit_example'] = dict(ts=str(ct), form=c['form'], vol=float(FV.loc[ct]), avg=round(avg), n_comp=len(comp), choch=c.get('choch'),
                                   verdict=r['verdict'])
    save(fig, 'chart_commit.png')


def chart_choch():
    r = scan_at('NIFTY', 'demand', '2026-07-15 12:15:00', '2026-07-20 09:15:00'); a, V = handover_detail(r); ap = pd.Timestamp(r['approach']['ts'])
    for k in range(1, len(V)):
        j, lvl, swts = fe.choch_5m(r['sym'], a['side'], V, ap, k)
        if j is not None: break
    e = int(np.argmin(V.iloc[:j + 1].low.values))
    d = visit_frame(r, after=6, end=V.index[j] + pd.Timedelta('30min'))
    fig, ax, _ = fig_ax('NIFTY · 5M · Condition 6: change of character by close (buyer area)'); draw(ax, d, pad=0.12)
    band(ax, xi(d, r['visit']) - 3, len(d), a['dist'], a['prox'], UP, 0.14)
    xs = xi(d, swts); xj = xi(d, V.index[j]); xe = xi(d, V.index[e])
    hl(ax, xs, xj + 1, lvl, GOLD); circ(ax, xs, lvl, col=GOLD, s=160); circ(ax, xj, d.close.iloc[xj], col=UP)
    pl = Placer(fig, ax, d)
    pl.tag('Confirmed 5M swing high\nbefore the extreme', (xs, lvl), prefer='up')
    pl.tag('First close above it\n= CHoCH', (xj, d.close.iloc[xj]), prefer='up', color=UP)
    pl.tag('Visit extreme', (xe, d.low.iloc[xe]), prefer='down', color=TXT)
    spread_right(ax, [(a['prox'], '1H buyer area', UP)])
    FACTS['choch_example'] = dict(visit=r['visit'], swing=str(swts), level=round(lvl, 2), choch_ts=str(V.index[j]), close=round(float(V.close.iloc[j]), 2))
    save(fig, 'chart_choch.png')


def chart_invalidation():
    r = scan_at('NIFTY', 'demand', '2026-08-25 10:15:00', '2026-08-27 15:00:00'); a = area_of(r); F = fe.load(r['sym'], '5M')
    c = [c for w, c in r['log'] if c.get('into_base')][0]; ct = pd.Timestamp(c['ts']); v = pd.Timestamp(r['visit'])
    rb = fe.refined_base(a, ct + fe.BAR['5M']); V = F[(F.index >= v) & (F.index <= ct)]
    ext = float(V.low.min()); inv = min(rb['band'][0], ext)
    d = visit_frame(r, after=10)
    fig, ax, _ = fig_ax('NIFTY · 5M · Invalidation is structural (buyer area)'); draw(ax, d, pad=0.12)
    band(ax, xi(d, v) - 3, len(d), a['dist'], a['prox'], UP, 0.10, ls=':')
    band(ax, xi(d, v) - 3, len(d), rb['band'][0], rb['band'][1], GOLD, 0.30)
    hl(ax, xi(d, v), len(d), inv, DN, lw=1.6)
    xc = xi(d, ct); circ(ax, xc, d.low.iloc[xc])
    pl = Placer(fig, ax, d); pl.tag('Commitment candle traded\ninto the refined base', (xc, d.low.iloc[xc]), prefer='down')
    items = [(inv, f'Invalidation {fm(inv)}', DN), (rb['band'][1], '15M refined base', GOLD), (a['prox'], '1H buyer area', UP)]
    spread_right(ax, items)
    FACTS['invalidation_example'] = dict(ts=str(ct), base=[round(x, 2) for x in rb['band']], visit_extreme=round(ext, 2), inv=round(inv, 2),
                                         candle_low=round(float(F.loc[ct].low), 2), vol=c.get('vol'))
    save(fig, 'chart_invalidation.png')


# =============================== breakout ban (real) + stats ===============================
def breakouts(sym):
    """15M closes beyond the last confirmed 15M swing (in the Daily trend direction). Measures whether price later traded
    back to the broken level before the next confirmed 15M swing beyond it (comparison only)."""
    M = fe.load(sym, '15M'); P = fe.piv(sym, '15M'); out = []
    for n in range(len(P)):
        p = P[n]; t = p['t']
        nxt = next((q for q in P[n + 1:] if q['t'] == t), None)
        for j in range(p['c'] + 1, len(M)):
            if nxt is not None and j >= nxt['c']: break
            c = M.close.iloc[j]
            if (t == 'L' and c < p['p']) or (t == 'H' and c > p['p']):
                tr = fe.daily_trend(sym, M.index[j])[0]
                if not ((t == 'L' and tr == 'DOWN') or (t == 'H' and tr == 'UP')): break
                # next confirmed swing beyond (same type, after the break)
                q2 = next((q for q in P if q['t'] == t and q['i'] >= j), None)
                back = None
                if q2 is not None:
                    for k in range(q2['i'] + 1, len(M)):
                        if (t == 'L' and M.high.iloc[k] >= p['p']) or (t == 'H' and M.low.iloc[k] <= p['p']): back = k; break
                        q3 = next((q for q in P if q['t'] == t and q['i'] > q2['i'] and q['c'] <= k), None)
                        if q3 is not None: break
                out.append(dict(sym=sym, swing=p, j=j, ts=M.index[j], back=back))
                break
    return out


def chart_breakout():
    B = breakouts('NIFTY') + breakouts('BANKNIFTY')
    n = len(B); nb = sum(1 for b in B if b['back'] is not None)
    FACTS['breakouts'] = dict(n=n, came_back=nb, by_sym={s: [sum(1 for b in B if b['sym'] == s), sum(1 for b in B if b['sym'] == s and b['back'] is not None)] for s in ('NIFTY', 'BANKNIFTY')})
    b = next(b for b in B if b['sym'] == 'NIFTY' and b['back'] is not None and b['ts'] >= pd.Timestamp('2026-09-01'))
    M = fe.load('NIFTY', '15M'); i0 = max(0, b['swing']['i'] - 20); i1 = min(len(M), b['back'] + 14)
    d = M.iloc[i0:i1]
    fig, ax, _ = fig_ax('NIFTY · 15M · A breakout close away from an area: never an entry'); draw(ax, d, pad=0.10)
    xs = b['swing']['i'] - i0; xj = b['j'] - i0; xb = b['back'] - i0
    hl(ax, xs, len(d), b['swing']['p'], GOLD); circ(ax, xj, d.close.iloc[xj], col=DN); circ(ax, xb, d.high.iloc[xb], col=GOLD)
    pl = Placer(fig, ax, d)
    pl.tag('Breakout close: no entry\n(chase ban)', (xj, d.close.iloc[xj]), prefer='down', color=DN)
    pl.tag('Price came back to the\nbroken level later', (xb, d.high.iloc[xb]), prefer='up')
    pl.tag('Confirmed 15M swing low', (xs, b['swing']['p']), prefer='down')
    FACTS['breakout_example'] = dict(swing=str(b['swing']['ts']), level=round(b['swing']['p'], 2), close_ts=str(b['ts']), back_ts=str(M.index[b['back']]))
    save(fig, 'chart_breakout.png')


# =============================== schematics ===============================
def sch(title):
    fig, ax = newfig(title); fig.subplots_adjust(left=0.015, right=0.985, top=0.93, bottom=0.025)
    ax.grid(False); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color(GRID)
    return fig, ax


def cdl(ax, x, o, h, l, c, w=0.5, col=None):
    col = col or (UP if c >= o else DN); ax.plot([x, x], [l, h], color=col, lw=1.6, zorder=3)
    ax.add_patch(Rectangle((x - w / 2, min(o, c)), w, max(abs(c - o), 0.04), color=col, zorder=4))


def chart_forms():
    fig, ax = sch('Commitment forms (described by comparing body and wicks, buyer side shown)')
    ax.set_xlim(0, 24); ax.set_ylim(0, 10)
    S = [('Engulfing', [(6, 6.4, 4.6, 4.8), (4.7, 7.2, 4.5, 7.0)]),
         ('Pin', [(5.6, 5.9, 4.0, 5.4), (5.5, 5.9, 2.2, 5.8)]),
         ('Strong close', [(5.6, 5.8, 4.8, 5.0), (4.9, 7.3, 4.7, 7.1)]),
         ('Star', [(7.0, 7.2, 4.6, 4.8), (4.6, 4.9, 4.2, 4.5), (4.6, 6.6, 4.5, 6.4)]),
         ('Tweezer', [(6.0, 6.2, 4.0, 4.4), (4.4, 6.0, 4.0, 5.8)]),
         ('Inside bar,\nthen a close beyond', [(6.4, 6.6, 4.2, 4.5), (4.7, 5.6, 4.5, 5.3), (5.2, 7.0, 5.1, 6.9)])]
    for k, (name, cs) in enumerate(S):
        x0 = 1.6 + k * 3.8
        for m, (o, h, l, c) in enumerate(cs): cdl(ax, x0 + m * 0.9, o, h, l, c)
        ax.text(x0 + 0.9, 8.6, name, color=GOLD, fontsize=11, fontweight='bold', ha='center', va='center')
    ax.add_patch(Rectangle((0.4, 1.0), 23.2, 0.9, color=UP, alpha=0.12)); ax.text(12, 1.45, 'All of them: only at an area marked BEFORE the candle, on a CLOSED candle', color=TXT, fontsize=11, fontweight='bold', ha='center', va='center')
    save(fig, 'chart_forms.png')


def chart_trigger_line():
    fig, ax = sch('Trigger form: the correction\'s own line closed through AT the area')
    ax.set_xlim(0, 24); ax.set_ylim(0, 10)
    ax.add_patch(Rectangle((8.5, 1.2), 4.5, 1.3, color=UP, alpha=0.2)); ax.text(10.7, 0.8, 'Buyer area', color=UP, fontsize=11, fontweight='bold', ha='center')
    pts = [(1, 8.5), (3, 6.2), (4, 7.0), (6.2, 4.6), (7.2, 5.4), (9.5, 2.0)]
    ax.plot(*zip(*pts), color=TXT, lw=1.6)
    ax.plot([1, 10.5], [8.9, 3.7], color=GOLD, lw=1.4, ls='--'); ax.text(2.0, 9.3, "Correction's own line", color=GOLD, fontsize=10.5, fontweight='bold')
    cdl(ax, 10.3, 2.2, 4.9, 1.9, 4.7, w=0.45); ax.scatter([10.3], [4.7], s=300, facecolors='none', edgecolors=GOLD, lw=2)
    ax.text(10.3, 6.3, 'Valid: dominant commitment\ncandle closes through the line\nAT the area', color=UP, fontsize=10.5, fontweight='bold', ha='center')
    pts2 = [(14, 8.6), (15.4, 6.6), (16.2, 7.3), (17.6, 5.6), (18.2, 6.1)]
    ax.plot(*zip(*pts2), color=TXT, lw=1.6); ax.plot([14, 19.5], [9.0, 5.8], color=GOLD, lw=1.4, ls='--')
    cdl(ax, 19.0, 5.9, 7.4, 5.8, 7.2, w=0.45)
    ax.add_patch(Rectangle((19.6, 1.2), 3.8, 1.3, color=UP, alpha=0.2)); ax.text(21.5, 0.8, 'Area far below', color=UP, fontsize=11, fontweight='bold', ha='center')
    ax.text(19.0, 8.6, 'Noise: line break away\nfrom the area', color=DN, fontsize=10.5, fontweight='bold', ha='center')
    save(fig, 'chart_trigger_line.png')


def chart_coverage():
    rows = [('NIFTY 5M spot', fe.load('NIFTY', '5M').index), ('NIFTY FUT 5M volume', fe.load('NIFTY', 'FUTV').index),
            ('BANKNIFTY 15M spot', fe.load('BANKNIFTY', '15M').index), ('BANKNIFTY 5M spot', fe.load('BANKNIFTY', '5M').index),
            ('BANKNIFTY FUT 5M volume', fe.load('BANKNIFTY', 'FUTV').index)]
    fig, ax = newfig('Our data: where 5M spot and near-month futures volume exist'); fig.subplots_adjust(left=0.23, right=0.97, top=0.92, bottom=0.12)
    t0 = min(r[1][0] for r in rows).normalize(); FACTS['coverage'] = {}
    for k, (name, idx) in enumerate(rows):
        days = sorted(set(idx.normalize())); FACTS['coverage'][name] = dict(days=len(days), first=str(days[0].date()), last=str(days[-1].date()))
        col = GOLD if 'volume' in name else BLUE
        for dday in days: ax.add_patch(Rectangle(((dday - t0).days, k - 0.32), 1, 0.64, color=col))
        ax.text((days[-1] - t0).days + 2, k, f'{len(days)} days', color=TXT, fontsize=10, fontweight='bold', va='center')
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows]); ax.invert_yaxis()
    style(ax); ax.yaxis.tick_left(); ax.tick_params(labelsize=10)
    span = (max(r[1][-1] for r in rows).normalize() - t0).days + 12; ax.set_xlim(-1, span)
    ticks = list(range(0, span, 14)); ax.set_xticks(ticks); ax.set_xticklabels([(t0 + pd.Timedelta(days=t)).strftime('%d %b') for t in ticks])
    FACTS['fut_spot_days'] = {s: len(set(fe.load(s, '5M').index.normalize()) & set(fe.load(s, 'FUTV').index.normalize())) for s in ('NIFTY', 'BANKNIFTY')}
    save(fig, 'chart_coverage.png')


# =============================== gallery ===============================
VERD = {
    'ENTER': ('ENTER', 'सर्व अटी पूर्ण: entry'),
    'SET_NO_VOL': ('NO ENTRY: FUT volume missing', 'बाकी अटी पूर्ण, पण FUT volume नाही: entry नाही'),
    'area broken': ('NO TRADE: area broken', 'क्षेत्र मोडले (close + पलीकडे swing): पुढचे क्षेत्र पाहा'),
    'no trade: absorption': ('NO TRADE: absorption', 'क्षेत्रात absorption: trade नाही'),
    'no trade: 5M still against the trade': ('NO TRADE: 5M still against', 'commitment होती, पण 5M अजून विरुद्ध: trade नाही'),
    'no entry: FUT volume missing (data problem)': ('NO ENTRY: FUT volume missing', 'FUT volume नाही (data problem): entry नाही'),
    'visit ended (moved away without the full set)': ('NO TRADE: set incomplete', 'पूर्ण संच न होता भाव दूर गेला: trade नाही'),
    'wait: no handover': ('NO TRADE: no handover', 'handover दिसला नाही: trade नाही'),
}


def summary_5m(r):
    a = area_of(r); F = fe.load(r['sym'], '5M'); v = pd.Timestamp(r['visit']); e = pd.Timestamp(r['end'])
    V = F[(F.index >= v) & (F.index <= e)]; ap = pd.Timestamp(r['approach']['ts']); side = a['side']
    forms = []; absorb = False; ch = None
    lo, hi = sorted([a['dist'], a['prox']])
    for k in range(1, len(V)):
        h, p, ab = fe.handover(V, side, k)
        if h and h not in forms: forms.append(h)
        ext = int(np.argmin(V.iloc[:k + 1].low.values)) if side == 'demand' else int(np.argmax(V.iloc[:k + 1].high.values))
        if ab and h is None and all(lo <= x <= hi for x in V.close.values[ext:k + 1]): absorb = True
        if ch is None:
            j, l, s = fe.choch_5m(r['sym'], side, V, ap, k)
            if j is not None: ch = (V.index[j], l, s)
    reach = any((x.low <= rb[1] and x.high >= rb[0]) for t, x in V.iterrows()
                for rb in [(fe.refined_base(a, t + fe.BAR['5M']) or {'band': (np.inf, -np.inf)})['band']])
    cands = [c for w, c in r['log']] + ([r['entry']] if r.get('entry') else []); into = [c for c in cands if c.get('into_base')]   # the set candle of an ENTER row is in r['entry']
    return dict(a=a, V=V, forms=forms, absorb=absorb, choch=ch, reach=reach, cands=cands, into=into)


def panel(fig, lines, verdict, after):
    x = 0.635; y = 0.925
    fig.text(x, y, 'Condition check', color=GOLD, fontsize=11, fontweight='bold', ha='left'); y -= 0.058
    for n, (name, ok, val) in enumerate(lines):
        col = UP if ok is True else (DN if ok is False else GREY); mark = '\u2713' if ok is True else ('\u2717' if ok is False else '\u2013')
        fig.text(x, y, f'{n + 1}. {name}', color=TXT, fontsize=8.8, fontweight='bold', ha='left'); y -= 0.033
        fig.text(x + 0.015, y, f'{mark} {val}', color=col, fontsize=8.8, fontweight='bold', ha='left'); y -= 0.046
    y -= 0.005
    fig.text(x, y, 'Verdict', color=GOLD, fontsize=10, fontweight='bold'); y -= 0.035
    fig.text(x, y, verdict, color=WHITE, fontsize=8.8, fontweight='bold', va='top'); y -= 0.065
    fig.text(x, y, 'Afterwards (study only)', color=GOLD, fontsize=9.5, fontweight='bold'); y -= 0.035
    fig.text(x, y, after, color=TXT, fontsize=8.8, va='top')


def check_5m(r, S):
    """Condition lines + verdict of one 5M visit (no drawing)."""
    a = S['a']; side = a['side']; sym = r['sym']; Fv = S['V']; c0 = (S['into'] or S['cands'] or [None])[0]
    tr_ok = r['trend_ok']
    hov = (S['forms'][0] if S['forms'] else None)
    hov_txt = ('absorption' if S['absorb'] and not hov else (hov + ' form' if hov else 'not seen'))
    if hov and S['absorb']: hov_txt = hov + ', then absorption'
    if S['into']:
        c = S['into'][0]; cm = (True, f'{c["form"]}, into base')
        if c.get('vol') is None: vv = (False, 'missing (data)')
        else: vv = (c['vol'] > c['vol_avg'], f'{fm(c["vol"])} vs avg {fm(c["vol_avg"])}')
    elif S['cands']: cm = (False, 'only outside the base'); vv = (None, 'not reached')
    else: cm = (False, 'none'); vv = (None, 'not reached')
    if c0 is None or not S['into']:
        has_vol = Fv.index.isin(fe.load(sym, 'FUTV').index).all()
        if not has_vol: vv = (None, 'no FUT data')
    lines = [('Trend side (Daily)', tr_ok, f'{r["trend"]} vs {"buyer" if side == "demand" else "seller"} area'),
             ('Area armed (1H)', True, 'yes, ahead of price'),
             ('Refined base reached', S['reach'], 'yes' if S['reach'] else 'no'),
             ('Handover', bool(hov) and not (S['absorb'] and r['verdict'] == 'no trade: absorption'), hov_txt),
             ('Commitment candle', cm[0], cm[1]),
             ('FUT volume vs comparison', vv[0], vv[1]),
             ('5M CHoCH by close', S['choch'] is not None, S['choch'][0].strftime('%d %b %H:%M') if S['choch'] else 'not seen')]
    if not tr_ok: verdict = f'NO TRADE: Daily {r["trend"]}, not trend side'
    else: verdict = VERD.get(r['verdict'], (r['verdict'], ''))[0]
    return lines, verdict


def gal_5m(n, r):
    S = summary_5m(r); a = S['a']; side = a['side']; V = S['V']; sym = r['sym']
    F = fe.load(sym, '5M'); ap = pd.Timestamp(r['approach']['ts']); v = pd.Timestamp(r['visit']); e = pd.Timestamp(r['end'])
    i0 = max(0, F.index.get_loc(ap) - 4); i1 = min(len(F), F.index.get_loc(e) + 13)
    d = F.iloc[i0:i1]; tf = '5M'
    if len(d) > 170:   # long visit: show 15M candles, events mapped to their 15M bar
        M = fe.load(sym, '15M'); d = M[(M.index >= d.index[0].floor('15min')) & (M.index <= d.index[-1])]; tf = '15M'
    def X(ts):
        ts = pd.Timestamp(ts)
        if tf == '15M': ts = ts.floor('15min') if ts.minute % 15 or True else ts
        return xi(d, ts)
    col = UP if side == 'demand' else DN
    fig, ax, _ = fig_ax(f'{sym} · {tf} · {"buyer" if side == "demand" else "seller"} area visit · {v.strftime("%d %b %Y")}')
    fig.subplots_adjust(left=0.065, right=0.58, top=0.935, bottom=0.09)
    draw(ax, d, pad=0.12, ntick=5)
    band(ax, X(v) - 2, len(d), a['dist'], a['prox'], col, 0.12, ls=':')
    Fv = F[(F.index >= v) & (F.index <= e)]
    for x0, x1, lo, hi in rb_segments(a, F.iloc[i0:i1], v, e):
        if tf == '15M':
            x0 = X(F.iloc[i0:i1].index[min(x0, len(F.iloc[i0:i1]) - 1)]); x1 = X(F.iloc[i0:i1].index[min(x1, len(F.iloc[i0:i1]) - 1)]) + 1
        band(ax, x0, x1, lo, hi, GOLD, 0.28, edge=False)
    pl = Placer(fig, ax, d); xv = X(v)
    pl.tag('Visit', (xv, d.high.iloc[xv] if side == 'supply' else d.low.iloc[xv]), prefer='down' if side == 'supply' else 'up')
    pl.tag('Approach start', (X(ap), r['approach']['p']), prefer='down' if side == 'demand' else 'up', color=BLUE)
    c0 = (S['into'] or S['cands'] or [None])[0]
    if c0 is not None:
        xc = X(c0['ts']); yc = d.low.iloc[xc] if side == 'demand' else d.high.iloc[xc]
        circ(ax, xc, yc); pl.tag(f'Commitment? ({c0["form"]})', (xc, yc), prefer='down' if side == 'demand' else 'up')
    if S['choch'] is not None:
        tj, lvl, sw = S['choch']; hl(ax, X(sw), X(tj) + 1, lvl, GOLD); pl.tag('5M CHoCH', (X(tj), lvl), prefer='up' if side == 'demand' else 'down')
    if r['verdict'] == 'area broken':
        xb = min(len(d) - 1, X(e)); pl.tag('Area broken', (xb, d.close.iloc[xb]), prefer='down' if side == 'demand' else 'up', color=DN)
    lines, verdict = check_5m(r, S); tr_ok = r['trend_ok']
    after = 'area broken' if r['verdict'] == 'area broken' else ('our 5M data ends here' if e == F.index[-1] else 'price moved away (visit ended)')
    panel(fig, lines, verdict, after)
    fname = f'G{n:02d}_{sym}_{v.strftime("%Y%m%d_%H%M")}.png'; save(fig, fname, GAL)
    return dict(file=fname, sym=sym, tf=tf, side=side, visit=str(v), trend=r['trend'], trend_ok=tr_ok, verdict=verdict, raw=r['verdict'],
                lines=[(l[0], l[1], l[2]) for l in lines], broken=r['verdict'] == 'area broken')


def gal_15m(n, a, vts, res, trend):
    sym = a['sym']; M = fe.load(sym, '15M'); side = a['side']; v = pd.Timestamp(vts); e = pd.Timestamp(res['end'])
    ap = fe.approach_start(sym, a, v)
    i0 = max(0, M.index.get_loc(ap['ts']) - 6) if ap else max(0, M.index.get_loc(v) - 30)
    i1 = min(len(M), M.index.get_loc(e) + 10); d = M.iloc[i0:i1]
    if len(d) > 170: d = d.iloc[-170:]
    col = UP if side == 'demand' else DN; tr_ok = (trend == 'UP' and side == 'demand') or (trend == 'DOWN' and side == 'supply')
    fig, ax, _ = fig_ax(f'{sym} · 15M · {"buyer" if side == "demand" else "seller"} area visit · {v.strftime("%d %b %Y")}')
    fig.subplots_adjust(left=0.065, right=0.58, top=0.935, bottom=0.09)
    draw(ax, d, pad=0.12, ntick=5); xv = xi(d, v)
    band(ax, xv - 2, len(d), a['dist'], a['prox'], col, 0.16)
    pl = Placer(fig, ax, d)
    pl.tag('Visit', (xv, d.high.iloc[xv] if side == 'supply' else d.low.iloc[xv]), prefer='up' if side == 'supply' else 'down')
    xe = min(len(d) - 1, xi(d, e))
    pl.tag('Area broken' if res['how'] == 'area broken' else 'Moved away', (xe, d.close.iloc[xe]), prefer='down' if side == 'demand' else 'up',
           color=DN if res['how'] == 'area broken' else GOLD)
    hov = res['forms'][0] if res['forms'] else None
    lines = [('Trend side (Daily)', tr_ok, f'{trend} vs {"buyer" if side == "demand" else "seller"} area'),
             ('Area armed (1H)', True, 'yes, ahead of price'),
             ('Handover (15M context)', bool(hov), hov if hov else 'not seen'),
             ('5M trigger candles', None, 'no 5M spot data'),
             ('FUT volume', None, 'no FUT data'),
             ('5M CHoCH by close', None, 'cannot be read')]
    verdict = f'NO TRADE: Daily {trend}, not trend side' if not tr_ok else 'NO ENTRY: 5M + FUT volume missing'
    after = 'area broken' if res['how'] == 'area broken' else 'price moved away (visit ended)'
    panel(fig, lines, verdict, after)
    fname = f'G{n:02d}_{sym}_{v.strftime("%Y%m%d_%H%M")}.png'; save(fig, fname, GAL)
    return dict(file=fname, sym=sym, tf='15M', side=side, visit=str(v), trend=trend, trend_ok=tr_ok, verdict=verdict, raw=res['how'],
                lines=lines, broken=res['how'] == 'area broken')


def bn_visits():
    sym = 'BANKNIFTY'; M = fe.load(sym, '15M'); out = []
    for a in fe.areas_1h(sym):
        lo, hi = sorted([a['dist'], a['prox']]); away = False; k = 0
        while k < len(M):
            ts = M.index[k]; r = M.iloc[k]; now = ts + fe.BAR['15M']
            if not fe.closed_at('1H', a['born_ts'], now): k += 1; continue
            if not fe.area_alive(a, now): break
            touch = r.low <= hi if a['side'] == 'demand' else r.high >= lo
            if not touch: away = True; k += 1; continue
            if not away: k += 1; continue
            tr = fe.daily_trend(sym, ts)[0]; res = fe.read_visit_15m(a, ts)
            out.append((a, ts, res, tr)); away = False; k = M.index.get_loc(res['end']) + 1
    return out


ALLROWS = []
GAL_CAP = 24   # owner decision: the gallery holds 24 charts, a balanced mix


def _spread(lst, k):
    """k items spread evenly over a list ordered by time (deterministic)."""
    if k >= len(lst): return list(lst)
    return [lst[round(i * (len(lst) - 1) / max(1, k - 1))] for i in range(k)] if k > 1 else [lst[len(lst) // 2]]


def gallery():
    # 1. read every 5M visit (no drawing); overlapping areas visited together = one place; a visit cut by the data edge is not readable
    rows = []; seen = set()
    for idx, r in enumerate(SCAN):
        key = (r['sym'], r['visit'][:13], r['side'])
        if key in seen or r['verdict'] in ('data ended', 'no approach swing'): continue
        seen.add(key); S = summary_5m(r); lines, verdict = check_5m(r, S)
        rows.append(dict(idx=idx, r=r, lines=lines, verdict=verdict, fails=[l[0] for l in lines if l[1] is False],
                         commit=next(l[2] for l in lines if l[0] == 'Commitment candle')))
    ALLROWS[:] = [(x['r']['sym'], x['verdict']) for x in rows]
    FACTS['nifty_5m_visits_total'] = sum(1 for r in SCAN if r['sym'] == 'NIFTY')
    FACTS['visits_scanned'] = {s: sum(1 for r in SCAN if r['sym'] == s) for s in ('NIFTY', 'BANKNIFTY')}
    FACTS['visits_read'] = {s: sum(1 for x in rows if x['r']['sym'] == s) for s in ('NIFTY', 'BANKNIFTY')}
    FACTS['visits_read_with_fut'] = {s: sum(1 for x in rows if x['r']['sym'] == s and
                                            fe.load(s, '5M')[(fe.load(s, '5M').index >= pd.Timestamp(x['r']['visit'])) &
                                                             (fe.load(s, '5M').index <= pd.Timestamp(x['r']['end']))].index.isin(fe.load(s, 'FUTV').index).all())
                                     for s in ('NIFTY', 'BANKNIFTY')}
    FACTS['read_broken'] = {s: sum(1 for x in rows if x['r']['sym'] == s and x['r']['verdict'] == 'area broken') for s in ('NIFTY', 'BANKNIFTY')}
    FACTS['entries_by_sym'] = {s: sum(1 for r in SCAN if r['sym'] == s and r['verdict'] == 'ENTER' and r['trend_ok']) for s in ('NIFTY', 'BANKNIFTY')}
    FACTS['set_but_counter_trend'] = {s: sum(1 for r in SCAN if r['sym'] == s and r['verdict'] == 'ENTER' and not r['trend_ok']) for s in ('NIFTY', 'BANKNIFTY')}
    FACTS['fail_counts'] = {}
    for x in rows:
        for f in x['fails']: FACTS['fail_counts'][f] = FACTS['fail_counts'].get(f, 0) + 1
    FACTS['fail_counts'] = dict(sorted(FACTS['fail_counts'].items(), key=lambda kv: -kv[1]))
    FACTS['commit_split'] = dict(read=len(rows), into_base=sum(1 for x in rows if 'into base' in x['commit']),
                                 outside_base=sum(1 for x in rows if x['commit'] == 'only outside the base'),
                                 none=sum(1 for x in rows if x['commit'] == 'none'))
    FACTS['commit_split']['candidate'] = FACTS['commit_split']['into_base'] + FACTS['commit_split']['outside_base']
    # 2. the balanced mix: every full entry, near-misses (one failed condition, one per condition type first), broken areas, no-trade cases
    used = set(); pick = []
    def take(x, cat):
        used.add(x['idx']); pick.append((cat, x))
    for x in rows:
        if x['r']['verdict'] == 'ENTER' and x['r']['trend_ok']: take(x, 'entry')     # a full entry needs every condition, trend side included
    near = [x for x in rows if len(x['fails']) == 1 and x['r']['verdict'] != 'area broken' and x['idx'] not in used]
    types = []
    for x in near:
        if x['fails'][0] not in types: types.append(x['fails'][0])
    n_near = 0
    for rnd in range(3):
        for t in types:
            c = [x for x in near if x['fails'][0] == t and x['idx'] not in used]
            if c and n_near < 5: take(c[0] if rnd == 0 else c[-1], 'near-miss'); n_near += 1
    FACTS['near_miss_pool'] = {t: sum(1 for x in near if x['fails'][0] == t) for t in types}
    for sym, k in (('NIFTY', 3), ('BANKNIFTY', 2)):
        brk = [x for x in rows if x['r']['verdict'] == 'area broken' and x['r']['sym'] == sym and x['idx'] not in used]
        for x in _spread(brk, k): take(x, 'broken')
    N15 = 2                                  # BANKNIFTY 15M context visits added below (one broken, one moved away)
    n_rest = GAL_CAP - len(pick) - N15
    pools = {}
    for sym in ('NIFTY', 'BANKNIFTY'):
        rest = [x for x in rows if x['r']['sym'] == sym and x['idx'] not in used and x['r']['verdict'] != 'area broken']
        cats = []
        for x in rest:
            if x['verdict'] not in cats: cats.append(x['verdict'])
        pools[sym] = (rest, cats)
    share = {'NIFTY': n_rest - n_rest // 2 + 0, 'BANKNIFTY': n_rest // 2}
    share['BANKNIFTY'] = min(share['BANKNIFTY'], len(pools['BANKNIFTY'][0])); share['NIFTY'] = n_rest - share['BANKNIFTY']
    for sym in ('NIFTY', 'BANKNIFTY'):
        rest, cats = pools[sym]; left = share[sym]; rnd = 0
        while left > 0 and any(x['idx'] not in used for x in rest):
            for cv in cats:
                c = [x for x in rest if x['verdict'] == cv and x['idx'] not in used]
                if c and left > 0: take(_spread(c, 2)[rnd % 2] if len(c) > 1 else c[0], 'no trade'); left -= 1
            rnd += 1
    order = {'entry': 0, 'near-miss': 1, 'broken': 2, 'no trade': 3}
    pick.sort(key=lambda p: (order[p[0]], p[1]['r']['sym'] != 'NIFTY', p[1]['r']['visit']))
    man = []; n = 1
    for cat, x in pick:
        g = gal_5m(n, x['r']); g['scan_idx'] = x['idx']; g['cat'] = cat; man.append(g); n += 1
    # 3. BANKNIFTY 15M context visits (5M spot exists only on a few BANKNIFTY days)
    BV = bn_visits(); FACTS['banknifty_15m_visits_total'] = len(BV)
    FACTS['banknifty_15m_by_how'] = {h: sum(1 for x in BV if x[2]['how'] == h) for h in ('moved away', 'area broken', 'data ended')}
    ts_ok = [x for x in BV if ((x[3] == 'UP' and x[0]['side'] == 'demand') or (x[3] == 'DOWN' and x[0]['side'] == 'supply')) and x[2]['how'] != 'data ended']
    ct = [x for x in BV if ((x[3] == 'UP' and x[0]['side'] == 'supply') or (x[3] == 'DOWN' and x[0]['side'] == 'demand')) and x[2]['how'] != 'data ended']
    FACTS['banknifty_15m_trend_side'] = dict(n=len(ts_ok), moved_away=sum(1 for x in ts_ok if x[2]['how'] == 'moved away'), broken=sum(1 for x in ts_ok if x[2]['how'] == 'area broken'))
    FACTS['banknifty_15m_counter'] = dict(n=len(ct), moved_away=sum(1 for x in ct if x[2]['how'] == 'moved away'), broken=sum(1 for x in ct if x[2]['how'] == 'area broken'))
    pickb = []; seenb = set()
    for grp, want in ((ts_ok, {'moved away': 1, 'area broken': 1}),):
        for x in grp:
            k2 = (str(x[1])[:13], x[0]['side'])
            if k2 in seenb or want.get(x[2]['how'], 0) == 0: continue
            want[x[2]['how']] -= 1; seenb.add(k2); pickb.append(x)
    for a, ts, res, tr in pickb:
        g = gal_15m(n, a, ts, res, tr); g['cat'] = 'broken' if res['how'] == 'area broken' else 'no trade'; man.append(g); n += 1
    FACTS['nifty_verdicts'] = {}
    for g in man:
        if g['sym'] == 'NIFTY': FACTS['nifty_verdicts'][g['verdict']] = FACTS['nifty_verdicts'].get(g['verdict'], 0) + 1
    FACTS['gallery_n'] = len(man); FACTS['gallery_broken'] = sum(1 for g in man if g['broken'])
    FACTS['gallery_mix'] = {c: sum(1 for g in man if g['cat'] == c) for c in ('entry', 'near-miss', 'broken', 'no trade')}
    FACTS['gallery_by_sym'] = {s: sum(1 for g in man if g['sym'] == s) for s in ('NIFTY', 'BANKNIFTY')}
    FACTS['entries_full_set'] = sum(1 for r in SCAN if r['verdict'] == 'ENTER' and r['trend_ok'])
    assert len(man) <= GAL_CAP, len(man)
    json.dump(man, open(os.path.join(CH, 'gallery_raw.json'), 'w'), indent=1, default=str)
    return man


def chart_results(man):
    cats = {}
    for sym, v in ALLROWS:          # every readable 5M visit (the whole scan), not only the gallery
        k = v.replace('NO TRADE: ', 'No trade: ').replace('NO ENTRY: ', 'No entry: ')
        cats.setdefault(k, [0, 0]); cats[k][0 if sym == 'NIFTY' else 1] += 1
    items = sorted(cats.items(), key=lambda kv: -(kv[1][0] + kv[1][1]))
    fig, ax = newfig(f'Every readable 5M area visit, by verdict ({len(ALLROWS)} real visits, NIFTY + BANKNIFTY)')
    fig.subplots_adjust(left=0.36, right=0.95, top=0.92, bottom=0.10)
    ys = range(len(items)); a0 = [v[0] for _, v in items]; a1 = [v[1] for _, v in items]
    ax.barh(ys, a0, color=BLUE, label='NIFTY (5M read)'); ax.barh(ys, a1, left=a0, color=GOLD, label='BANKNIFTY (5M read)')
    for y, (k, v) in zip(ys, items): ax.text(v[0] + v[1] + 0.1, y, str(v[0] + v[1]), color=TXT, fontsize=10, fontweight='bold', va='center')
    ax.set_yticks(list(ys)); ax.set_yticklabels([k for k, _ in items]); ax.invert_yaxis(); style(ax); ax.yaxis.tick_left()
    ax.tick_params(labelsize=10); ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=9, loc='lower right')
    ax.set_xlim(0, max(a + b for a, b in zip(a0, a1)) + 1.5)
    FACTS['verdict_tally'] = {k: v for k, v in items}
    save(fig, 'chart_results.png')


def moves_facts():
    base = '/home/claude/trade-data/research/course/SOURCE_AUDIT/v2'; per = {}
    for f in sorted(os.listdir(base)):
        if not f.startswith('ch'): continue
        n = sum(1 for line in open(os.path.join(base, f)) if line.startswith('|') and '| MOVE-TO-ENTRY-CHAPTER |' in line and 'Action counts' not in line)
        if n: per[f[:-3]] = n
    FACTS['moved_rows'] = per; FACTS['moved_total'] = sum(per.values())


def source_numbers():
    kb = open('/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/KB.md', encoding='utf8').read()
    m = re.search(r'\*\*R:R ≥ (1:3)\*\* spot वर', kb); FACTS['kb_rr'] = m.group(1)
    m = re.search(r'लक्ष्य: (60–80)% premium', kb); FACTS['kb_premium_target'] = m.group(1)
    FACTS['crm_required_items'] = 4


if __name__ == '__main__':
    chart_trend(); chart_area(); chart_refined(); chart_handover_fast(); chart_handover_slow(); chart_absorption()
    chart_commit(); chart_choch(); chart_invalidation(); chart_breakout(); chart_forms(); chart_trigger_line(); chart_coverage()
    man = gallery(); chart_results(man); moves_facts(); source_numbers()
    json.dump(FACTS, open(os.path.join(CH, 'facts_v2.json'), 'w'), indent=1, ensure_ascii=False, default=str)
    print(json.dumps(FACTS, indent=1, ensure_ascii=False, default=str))
