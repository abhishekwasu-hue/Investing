"""Shared chart style + trade engine for the trade-management / psychology / plan chapters.
Course style: dark navy, teal up, coral down, gold labels, 11 x 6.2 in @ 170 dpi, English labels only."""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
BG = '#0F1B2D'; GRID = '#22324A'; UP = '#2EC4A6'; DN = '#F2545B'; TXT = '#DCE6F2'; GOLD = '#F4B942'
BLUE = '#3D7BFD'; VIOLET = '#9B87FF'; GREY = '#8A94A6'; WHITE = '#FFFFFF'
DP = '/home/claude/trade-data/research/course/data_pack/'
TFN = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min', '5M': '5 Min'}
plt.rcParams['font.family'] = 'DejaVu Sans'


def load(sym, tf):
    df = pd.read_csv(DP + f'{sym}_{tf}.csv', parse_dates=['timestamp']).set_index('timestamp')
    return df[['open', 'high', 'low', 'close']].astype(float)


def atr(df, n=14):
    h, l, c = df.high, df.low, df.close
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()


def newfig(title, h=6.2, w=11):
    fig, ax = plt.subplots(figsize=(w, h), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12.5, loc='left', fontweight='bold')
    return fig, ax


def style(ax, left=True):
    ax.grid(color=GRID, lw=0.6); ax.tick_params(colors=TXT, labelsize=9.5)
    for s in ax.spines.values(): s.set_color(GRID)
    if left: ax.yaxis.tick_left()
    else: ax.yaxis.tick_right()


def candles(ax, d, x0=0, w=0.64, lw=1.1, alpha=1.0):
    for i, (o, h, l, c) in enumerate(d[['open', 'high', 'low', 'close']].values):
        col = UP if c >= o else DN; x = x0 + i
        ax.plot([x, x], [l, h], color=col, lw=lw, zorder=3, alpha=alpha)
        ax.add_patch(Rectangle((x - w / 2, min(o, c)), w, max(abs(c - o), (h - l) * 0.012), color=col, zorder=4, alpha=alpha))


def xt(ax, d, tf, n=7, x0=0):
    fmt = '%d %b %y' if tf in ('D', 'W') else '%d %b %H:%M'
    ticks = list(range(0, len(d), max(1, len(d) // n)))
    ax.set_xticks([x0 + t for t in ticks]); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])


def box(ax, x, y, txt, color=GOLD, fs=11, ha='center', va='center', tc=None):
    return ax.text(x, y, txt, color=tc or color, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=10,
                   bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=color, lw=0.9))


def tag(ax, txt, xy, xytext, color=GOLD, fs=11, ha='center'):
    return ax.annotate(txt, xy, xytext, color=color, fontsize=fs, fontweight='bold', ha=ha, va='center',
                       arrowprops=dict(arrowstyle='-', color=color, lw=0.9, shrinkA=0, shrinkB=3), zorder=10,
                       bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=color, lw=0.9))


def circle(ax, x, y, color=GOLD, s=300):
    ax.scatter([x], [y], s=s, facecolors='none', edgecolors=color, lw=2.2, zorder=8)


def hline(ax, x0, x1, y, color, ls='-', lw=1.4, alpha=1):
    ax.plot([x0, x1], [y, y], color=color, ls=ls, lw=lw, zorder=5, alpha=alpha)


def margin_labels(ax, xlab, items, fs=10.5, gapf=0.07):
    """items: (y, text, color, x_from). Labels stacked at the right margin, leader lines from x_from."""
    y0, y1 = ax.get_ylim(); gap = gapf * (y1 - y0)
    items = sorted(items, key=lambda t: t[0]); ys = []
    for y, *_ in items: ys.append(max(y, ys[-1] + gap) if ys else max(y, y0 + 0.04 * (y1 - y0)))
    over = ys[-1] - (y1 - 0.04 * (y1 - y0))
    if over > 0: ys = [v - over for v in ys]
    for (y, txt, col, xf), yl in zip(items, ys):
        ax.plot([xf, xlab - 0.3], [y, yl], color=col, lw=0.8, zorder=2, clip_on=False, ls=':')
        ax.text(xlab, yl, txt, color=TXT, fontsize=fs, fontweight='bold', ha='left', va='center', zorder=9, clip_on=False,
                bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9))


def save(fig, path):
    fig.savefig(path, facecolor=BG); plt.close(fig)


def legend_box(ax, lines, loc=(0.012, 0.975), fs=10.5):
    """lines: list of (text, color). Drawn top-left inside axes."""
    txt = '\n'.join(t for t, _ in lines)
    t = ax.text(loc[0], loc[1], ' ', transform=ax.transAxes, fontsize=fs, va='top', ha='left')
    t.remove()
    y = loc[1]
    for s, c in lines:
        ax.text(loc[0], y, s, transform=ax.transAxes, color=c, fontsize=fs, fontweight='bold', va='top', ha='left', zorder=11,
                bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=c, lw=0.8))
        y -= 0.068


# ---------------- trade engine (no look-ahead) ----------------
def pivots(df, k):
    """Return lists of (index, price) of swing highs/lows; a pivot at i is known only at bar i+k."""
    h, l = df.high.values, df.low.values; n = len(df); sh, sl = [], []
    for i in range(k, n - k):
        if h[i] == h[i - k:i + k + 1].max() and (h[i] > h[i - k:i]).all(): sh.append(i)
        if l[i] == l[i - k:i + k + 1].min() and (l[i] < l[i - k:i]).all(): sl.append(i)
    return sh, sl


def find_setups(df, k=3, minret=0.3, maxrisk_atr=2.5, side='both'):
    """Trend -> pullback into the area above the last higher low -> commitment candle (close beyond prior bar's extreme).
    Long: last 2 confirmed swing highs and lows rising; pullback from latest swing high retraces >= minret of the leg,
    holds above the last swing low; entry on the close of a bullish bar closing above the previous high.
    Stop = pullback extreme -/+ 0.1 ATR buffer. Short mirrors. One trade at a time."""
    o, h, l, c = [df[x].values for x in ('open', 'high', 'low', 'close')]
    A = atr(df).values; sh, sl = pivots(df, k); out = []; busy_until = -1
    for t in range(30, len(df) - 1):
        if t <= busy_until: continue
        SH = [i for i in sh if i + k <= t]; SL = [i for i in sl if i + k <= t]
        if len(SH) < 2 or len(SL) < 2 or np.isnan(A[t]): continue
        for sd in (('long', 'short') if side == 'both' else (side,)):
            if sd == 'long':
                if not (h[SH[-1]] > h[SH[-2]] and l[SL[-1]] > l[SL[-2]] and SL[-1] < SH[-1]): continue
                top = SH[-1]; base = SL[-1]; leg = h[top] - l[base]
                if t - top < 2 or t - top > 12: continue
                pl_i = top + int(np.argmin(l[top:t + 1])); plow = l[pl_i]
                if plow <= l[base] or (h[top] - plow) < minret * leg: continue
                if not (c[t] > o[t] and c[t] > h[t - 1]): continue
                if h[t] > h[top]: continue
                stop = plow - 0.1 * A[t]; R = c[t] - stop
            else:
                if not (l[SL[-1]] < l[SL[-2]] and h[SH[-1]] < h[SH[-2]] and SH[-1] < SL[-1]): continue
                top = SL[-1]; base = SH[-1]; leg = h[base] - l[top]
                if t - top < 2 or t - top > 12: continue
                pl_i = top + int(np.argmax(h[top:t + 1])); plow = h[pl_i]
                if plow >= h[base] or (plow - l[top]) < minret * leg: continue
                if not (c[t] < o[t] and c[t] < l[t - 1]): continue
                if l[t] < l[top]: continue
                stop = plow + 0.1 * A[t]; R = stop - c[t]
            if R <= 0 or R > maxrisk_atr * A[t]: continue
            out.append(dict(side=sd, t=t, entry=c[t], stop=stop, R=R, pb=pl_i, swing=top, base=base, atr=A[t]))
            busy_until = t + 3
            break
    return out


def inside(h, l, i):
    return h[i] <= h[i - 1] and l[i] >= l[i - 1]


def nbar_level(h, l, i, n, side):
    """N-bar low (long) / high (short) counting back from bar i, inside bars skipped."""
    vals = []; j = i
    while len(vals) < n and j > 0:
        if not inside(h, l, j): vals.append(l[j] if side == 'long' else h[j])
        j -= 1
    return min(vals) if side == 'long' else max(vals)


def manage(df, s, method, maxbars=60, tgtR=2.0, k_sw=2, stag=8, nbar=3, tighten=None):
    """Simulate one trade. Returns dict(exitR, exit_i, exit_px, path=[(i, stop)], partials=[(i, px, frac)], reason).
    Bar order assumption: stop checked before target inside the same bar (conservative)."""
    o, h, l, c = [df[x].values for x in ('open', 'high', 'low', 'close')]
    L = s['side'] == 'long'; e, R = s['entry'], s['R']; stop = s['stop']; t0 = s['t']
    sgn = 1 if L else -1
    path = [(t0, stop)]; parts = []; pos = 1.0; realized = 0.0; trailing = False; be = False
    best = h[t0] if L else l[t0]; last_new = t0
    sh, sl = pivots(df, k_sw)
    for i in range(t0 + 1, min(len(df), t0 + maxbars + 1)):
        # 1) stop check
        hit = (l[i] <= stop) if L else (h[i] >= stop)
        if hit:
            px = (min(o[i], stop) if L else max(o[i], stop))
            realized += pos * sgn * (px - e) / R
            return dict(exitR=realized, exit_i=i, exit_px=px, path=path + [(i, stop)], partials=parts, reason='stop')
        fav = (h[i] - e) / R if L else (e - l[i]) / R
        # 2) targets / partials
        if method in ('fixed', 'be', 'stag') and fav >= tgtR:
            px = e + sgn * tgtR * R
            realized += pos * tgtR
            return dict(exitR=realized, exit_i=i, exit_px=px, path=path + [(i, stop)], partials=parts, reason='target')
        if method == 'partial':
            if pos == 1.0 and fav >= 1.0:
                parts.append((i, e + sgn * R, 0.5)); realized += 0.5 * 1.0; pos = 0.5
            if pos == 0.5 and fav >= 3.0:
                realized += 0.5 * 3.0
                return dict(exitR=realized, exit_i=i, exit_px=e + sgn * 3 * R, path=path + [(i, stop)], partials=parts, reason='target')
        # 3) stop adjustments at the bar close (apply from next bar)
        newstop = stop
        if method in ('be', 'partial') and fav >= 1.0: newstop = e
        if method == 'stag':
            if (h[i] > best) if L else (l[i] < best): best = h[i] if L else l[i]; last_new = i
            if i - last_new >= stag:
                px = c[i]; realized += pos * sgn * (px - e) / R
                return dict(exitR=realized, exit_i=i, exit_px=px, path=path + [(i, stop)], partials=parts, reason='stagnation')
        if method == 'nbar':
            if not trailing and ((c[i] > h[s['swing']]) if L else (c[i] < l[s['swing']])): trailing = True
            if trailing:
                n = nbar
                if tighten:
                    prog = sgn * (c[i] - e) / R
                    n = 3 if prog < tighten[0] else (2 if prog < tighten[1] else 1)
                lv = nbar_level(h, l, i, n, s['side'])
                newstop = max(stop, lv) if L else min(stop, lv)
        if method == 'swing':
            piv = [j for j in (sl if L else sh) if j > t0 - 1 and j + k_sw <= i]
            if piv:
                j = piv[-1]; lv = (l[j] - 0.1 * s['atr']) if L else (h[j] + 0.1 * s['atr'])
                newstop = max(stop, lv) if L else min(stop, lv)
        if newstop != stop: stop = newstop
        path.append((i, stop))
    i = min(len(df) - 1, t0 + maxbars)
    realized += pos * sgn * (c[i] - e) / R
    return dict(exitR=realized, exit_i=i, exit_px=c[i], path=path, partials=parts, reason='time/open')


def stairs(ax, path, a, color, lw=1.6, ls='-'):
    xs, ys = [], []
    for i, (bi, st) in enumerate(path):
        xs += [bi - a - 0.5, bi - a + 0.5]; ys += [st, st]
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, zorder=6, drawstyle='default')


# ======================= v2 (agent D, SOURCE_AUDIT/v2/ch21) =======================
# Owner default A: find_setups (entry rule ours) is kept unchanged as the test entry set; only management changes:
# - 3-bar trail counted back from the EXTREME point of the move, inside bars excluded (IEW p.51-56; CONFLICT-FIX S14);
# - trail starts once price closes beyond the nearest minor pivot before entry (IEW p.58-61) - same as v1;
# - break-even only after the first partial at the first target (R25 rule 21);
# - target = the next opposing zone (proximal) known at entry, else the impulse end (MK p.35-36; SD24 sec.6; KB stage 7);
# - tightening 3 -> 2 -> 1 bar by proximity to that target region (IEW p.64-69): 2-bar once the close is within one
#   zone height of the target, 1-bar once price has touched the target (proximity measure = the zone's own height, ours).
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))


def nbar_level_x(h, l, i, n, side, start):
    """N-bar low (long) / high (short) counted back from the extreme bar of the move in [start, i], inside bars skipped."""
    seg = slice(start, i + 1)
    ext = start + (int(np.argmax(h[seg])) if side == 'long' else int(np.argmin(l[seg])))
    vals = []; j = ext
    while len(vals) < n and j > 0:
        if not inside(h, l, j): vals.append(l[j] if side == 'long' else h[j])
        j -= 1
    return min(vals) if side == 'long' else max(vals)


_ZC = {}


def opp_zones(df, key):
    if key not in _ZC:
        from sd_v2 import zones as _z
        _ZC[key] = _z(df, life=False)
    return _ZC[key]


def target_for(df, s, key):
    """Next opposing zone known at the entry bar (born <= t, not closed beyond its distal before t), nearest proximal beyond
    entry; else the impulse end (the swing extreme before the pullback). Returns (price, kind, zone height or None)."""
    o, h, l, c = [df[x].values for x in ('open', 'high', 'low', 'close')]
    t = s['t']; L = s['side'] == 'long'; e = s['entry']; best = None
    for z in opp_zones(df, key):
        if z['born'] > t or z['side'] != ('supply' if L else 'demand'): continue
        if L and not z['prox'] > e: continue
        if (not L) and not z['prox'] < e: continue
        seg = c[z['born'] + 1:t + 1]
        if L and len(seg) and (seg > z['dist']).any(): continue
        if (not L) and len(seg) and (seg < z['dist']).any(): continue
        if best is None or (z['prox'] < best['prox'] if L else z['prox'] > best['prox']): best = z
    if best is not None:
        return best['prox'], 'zone', abs(best['dist'] - best['prox'])
    return (h[s['swing']] if L else l[s['swing']]), 'impulse end', None


def manage2(df, s, method, tgt=None, zh=None, maxbars=60, k_sw=2, stag=8, nbar=3):
    """v2 management. methods: fixed (exit at tgt), partial (half at +1R, stop to entry after that sale, rest at tgt),
    nbar (3-bar trail from the extreme), swing, tight (nbar tightening near tgt), stag (illustration), hold (stop only).
    Stop is checked before target inside a bar (conservative); stop changes apply from the next bar. No look-ahead."""
    o, h, l, c = [df[x].values for x in ('open', 'high', 'low', 'close')]
    L = s['side'] == 'long'; e, R = s['entry'], s['R']; stop = s['stop']; t0 = s['t']
    sgn = 1 if L else -1
    path = [(t0, stop)]; parts = []; pos = 1.0; realized = 0.0; trailing = False; touched = False
    best = h[t0] if L else l[t0]; last_new = t0
    sh, sl = pivots(df, k_sw)
    for i in range(t0 + 1, min(len(df), t0 + maxbars + 1)):
        hit = (l[i] <= stop) if L else (h[i] >= stop)
        if hit:
            px = (min(o[i], stop) if L else max(o[i], stop))
            realized += pos * sgn * (px - e) / R
            return dict(exitR=realized, exit_i=i, exit_px=px, path=path + [(i, stop)], partials=parts, reason='stop')
        fav = (h[i] - e) / R if L else (e - l[i]) / R
        reach = tgt is not None and ((h[i] >= tgt) if L else (l[i] <= tgt))
        if method == 'fixed' and reach:
            realized += pos * sgn * (tgt - e) / R
            return dict(exitR=realized, exit_i=i, exit_px=tgt, path=path + [(i, stop)], partials=parts, reason='target')
        if method == 'partial':
            if pos == 1.0 and fav >= 1.0:
                parts.append((i, e + sgn * R, 0.5)); realized += 0.5; pos = 0.5
            if pos == 0.5 and reach and sgn * (tgt - e) / R >= 1.0:
                realized += 0.5 * sgn * (tgt - e) / R
                return dict(exitR=realized, exit_i=i, exit_px=tgt, path=path + [(i, stop)], partials=parts, reason='target')
        newstop = stop
        if method == 'partial' and pos == 0.5: newstop = (max(stop, e) if L else min(stop, e))
        if method == 'stag':
            if (h[i] > best) if L else (l[i] < best): best = h[i] if L else l[i]; last_new = i
            if i - last_new >= stag:
                px = c[i]; realized += pos * sgn * (px - e) / R
                return dict(exitR=realized, exit_i=i, exit_px=px, path=path + [(i, stop)], partials=parts, reason='stagnation')
        if method in ('nbar', 'tight'):
            if not trailing and ((c[i] > h[s['swing']]) if L else (c[i] < l[s['swing']])): trailing = True
            if trailing:
                n = nbar
                if method == 'tight' and tgt is not None:
                    touched = touched or reach
                    dist = sgn * (tgt - c[i])
                    n = 1 if touched else (2 if (zh is not None and dist <= zh) else 3)
                lv = nbar_level_x(h, l, i, n, s['side'], t0 + 1)
                newstop = max(stop, lv) if L else min(stop, lv)
        if method == 'swing':
            piv = [j for j in (sl if L else sh) if j > t0 - 1 and j + k_sw <= i]
            if piv:
                j = piv[-1]; lv = (l[j] - 0.1 * s['atr']) if L else (h[j] + 0.1 * s['atr'])
                newstop = max(stop, lv) if L else min(stop, lv)
        stop = newstop
        path.append((i, stop))
    i = min(len(df) - 1, t0 + maxbars)
    realized += pos * sgn * (c[i] - e) / R
    return dict(exitR=realized, exit_i=i, exit_px=c[i], path=path, partials=parts, reason='time/open')
