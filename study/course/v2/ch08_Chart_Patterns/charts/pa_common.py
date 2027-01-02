"""Shared chart helpers for course chapters 08 / 09 (same style as the model chapter)."""
import os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import matplotlib.transforms as mtrans

BG = '#0F1B2D'; GRID = '#22324A'; UP = '#2EC4A6'; DN = '#F2545B'; TXT = '#DCE6F2'; GOLD = '#F4B942'
BLUE = '#3D7BFD'; MUTE = '#8A94A6'
DP = '/home/claude/trade-data/research/course/data_pack/'
plt.rcParams['font.family'] = ['Inter', 'DejaVu Sans']

_cache = {}
def load(name, session=True):
    """name e.g. NIFTY_D, BANKNIFTY_15M, NIFTY_FUT_D, NIFTY_FUT_5M. Intraday: keep 09:15-15:25 only."""
    if name not in _cache:
        df = pd.read_csv(DP + name + '.csv', parse_dates=['timestamp']).set_index('timestamp').sort_index()
        df = df[~df.index.duplicated()]
        if session and df.index[0].hour != 0:
            t = df.index.time
            df = df[(df.index.hour * 60 + df.index.minute >= 555) & (df.index.hour * 60 + df.index.minute <= 925)]
        _cache[name] = df
    return _cache[name].copy()

def atr(df, n=14):
    h, l, c = df.high, df.low, df.close
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()

def zigzag(df, k=2.0, n=14):
    """Swing pivots: a reversal of >= k*ATR from the running extreme confirms a pivot. Returns list of (i, price, 'H'|'L')."""
    a = atr(df, n).bfill().values; h = df.high.values; l = df.low.values
    piv = []; mode = None; ei = 0; ev = None
    for i in range(len(df)):
        if mode is None:
            if i == 0: hi_i, lo_i = 0, 0; continue
            if h[i] > h[hi_i]: hi_i = i
            if l[i] < l[lo_i]: lo_i = i
            if h[hi_i] - l[i] >= k * a[i] and hi_i < i: mode = 'down'; piv.append((hi_i, h[hi_i], 'H')); ei, ev = i, l[i]
            elif h[i] - l[lo_i] >= k * a[i] and lo_i < i: mode = 'up'; piv.append((lo_i, l[lo_i], 'L')); ei, ev = i, h[i]
            continue
        if mode == 'up':
            if h[i] >= ev: ei, ev = i, h[i]
            elif ev - l[i] >= k * a[i]: piv.append((ei, ev, 'H')); mode = 'down'; ei, ev = i, l[i]
        else:
            if l[i] <= ev: ei, ev = i, l[i]
            elif h[i] - ev >= k * a[i]: piv.append((ei, ev, 'L')); mode = 'up'; ei, ev = i, h[i]
    return piv

# ---------------- drawing ----------------
def newfig(title, vol=False, h=6.2):
    if vol:
        fig, (ax, av) = plt.subplots(2, 1, figsize=(11, h), dpi=170, sharex=True, gridspec_kw=dict(height_ratios=[3.1, 1], hspace=0.04))
        axes = (ax, av)
    else:
        fig, ax = plt.subplots(figsize=(11, h), dpi=170); axes = (ax,)
    fig.patch.set_facecolor(BG)
    for a in axes:
        a.set_facecolor(BG); a.grid(color=GRID, lw=0.6); a.tick_params(colors=TXT, labelsize=9)
        for s in a.spines.values(): s.set_color(GRID)
        a.yaxis.tick_right()
    ax.set_title(title, color=TXT, fontsize=12.5, loc='left', fontweight='bold')
    return (fig, ax, av) if vol else (fig, ax)

def candles(ax, d, w=0.66, lw=1.1, alpha=1.0, hl=None):
    n = len(d)
    lw = lw if n < 90 else 0.8
    for i, (o, h, l, c) in enumerate(d[['open', 'high', 'low', 'close']].values):
        col = UP if c >= o else DN
        a = alpha if (hl is None or i in hl) else 0.35
        ax.plot([i, i], [l, h], color=col, lw=lw, zorder=3, alpha=a)
        ax.add_patch(Rectangle((i - w / 2, min(o, c)), w, max(abs(c - o), (h - l) * 0.012 + 1e-9), color=col, zorder=4, alpha=a))
    ax.set_xlim(-1, n + 0.5)

def volbars(av, d, col_by='updown', avgN=20, hi=None, show_avg=True, label='Futures volume'):
    v = d.volume.values; c = d.close.values; o = d.open.values
    cols = []
    for i in range(len(d)):
        if col_by == 'updown':
            up = (c[i] >= c[i - 1]) if i > 0 else c[i] >= o[i]
            cols.append(UP if up else DN)
        else: cols.append(MUTE)
    av.bar(range(len(d)), v, width=0.7, color=cols, alpha=0.85, zorder=3)
    if hi:
        for i in hi: av.bar([i], [v[i]], width=0.7, color=GOLD, zorder=4)
    if show_avg and 'vavg' in d:
        av.plot(range(len(d)), d.vavg.values, color=TXT, lw=1.0, ls='--', zorder=5, alpha=0.8)
    av.set_ylim(0, max(v) * 1.18)
    av.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, p: f'{x/1000:.0f}k' if x >= 1000 else f'{x:.0f}'))
    av.text(0.005, 0.93, label + ('  (dashed = 20-bar avg)' if show_avg and 'vavg' in d else ''), transform=av.transAxes, color=MUTE, fontsize=8.5, va='top', fontweight='bold')

def xt(ax, d, fmt=None, n=7):
    intr = d.index[0].hour != 0 or (len(d) > 1 and (d.index[1] - d.index[0]) < pd.Timedelta('1D'))
    fmt = fmt or ('%d %b %H:%M' if intr else '%d %b %y')
    ticks = list(range(0, len(d), max(1, len(d) // n)))
    ax.set_xticks(ticks); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])

def circle(ax, x, y, r_px=11):
    ax.plot([x], [y], marker='o', ms=r_px * 1.7, mfc='none', mec=GOLD, mew=2.0, zorder=8)

def hline(ax, x0, x1, y, col, ls='-', lw=1.4):
    ax.plot([x0, x1], [y, y], color=col, ls=ls, lw=lw, zorder=5)

def seg(ax, p, q, col=GOLD, lw=1.6, ls='-', z=6):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=col, lw=lw, ls=ls, zorder=z)

def rlabel(ax, y, txt, col, x=None, fs=10):
    """label in the right margin area inside axes at data y (x defaults to last bar + 1)."""
    x = x if x is not None else ax.get_xlim()[1] - 0.3
    return ax.text(x, y, txt, color=TXT, fontsize=fs, fontweight='bold', ha='right', va='center', zorder=9,
                   bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9))

class Placer:
    """Greedy label placer avoiding candles, extra boxes and earlier labels (display space)."""
    def __init__(s, fig, ax, d):
        s.fig, s.ax, s.d = fig, ax, d; s.boxes = []; s.warn = []
        fig.canvas.draw(); s.r = fig.canvas.get_renderer(); s.cb = []
        for i, (o, h, l, c) in enumerate(d[['open', 'high', 'low', 'close']].values):
            p = ax.transData.transform([(i - 0.42, l), (i + 0.42, h)]); s.cb.append((p[0][0], p[0][1], p[1][0], p[1][1]))
    def hit(s, bb, pad=3):
        x0, y0, x1, y1 = bb.x0 - pad, bb.y0 - pad, bb.x1 + pad, bb.y1 + pad
        for a in s.cb + s.boxes:
            if not (x1 < a[0] or x0 > a[2] or y1 < a[1] or y0 > a[3]): return True
        return False
    def block(s, x0, y0, x1, y1):
        p = s.ax.transData.transform([(x0, y0), (x1, y1)]); s.boxes.append((min(p[0][0], p[1][0]), min(p[0][1], p[1][1]), max(p[0][0], p[1][0]), max(p[0][1], p[1][1])))
    def reg(s, t):
        bb = matplotlib.text.Text.get_window_extent(t, s.r); s.boxes.append((bb.x0 - 4, bb.y0 - 3, bb.x1 + 4, bb.y1 + 3))
    def _line_ok(s, a, b):
        pa = s.ax.transData.transform([a])[0]; pb = s.ax.transData.transform([b])[0]
        for t in np.linspace(0.2, 0.95, 12):
            x = pa[0] + (pb[0] - pa[0]) * t; y = pa[1] + (pb[1] - pa[1]) * t
            for c in s.boxes:
                if c[0] <= x <= c[2] and c[1] <= y <= c[3]: return False
            for c in s.cb:
                if c[0] <= x <= c[2] and c[1] <= y <= c[3] and not (abs(x - pa[0]) < 3 and abs(y - pa[1]) < 3): return False
        return True
    def tag(s, txt, anchor, prefer='up', color=GOLD, fs=10, levels=(0.07, 0.11, 0.15, 0.2, 0.25, 0.3, 0.36), dxs=None):
        ax = s.ax; y0, y1 = ax.get_ylim(); yr = y1 - y0; xr = ax.get_xlim()[1] - ax.get_xlim()[0]
        st = xr / 60.0
        dxs = dxs or [0, -2, 2, -4, 4, -6, 6, -9, 9, -12, 12]
        sides = [1, -1] if prefer == 'up' else [-1, 1]
        for sd in sides:
            for lv in levels:
                for dx in dxs:
                    xy = (anchor[0] + dx * st, anchor[1] + sd * lv * yr)
                    if not (y0 + 0.02 * yr < xy[1] < y1 - 0.02 * yr): continue
                    t = ax.annotate(txt, anchor, xy, color=color, fontsize=fs, fontweight='bold', ha='center', va='center',
                                    arrowprops=dict(arrowstyle='-', color=color, lw=0.9, shrinkA=0, shrinkB=2), zorder=9,
                                    bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=color, lw=0.9))
                    t.update_positions(s.r); bb = matplotlib.text.Text.get_window_extent(t, s.r)
                    bb = mtrans.Bbox.from_extents(bb.x0 - 4, bb.y0 - 3, bb.x1 + 4, bb.y1 + 3); ab = ax.get_window_extent()
                    inside = bb.x0 > ab.x0 + 2 and bb.x1 < ab.x1 - 2 and bb.y0 > ab.y0 + 2 and bb.y1 < ab.y1 - 2
                    if inside and not s.hit(bb) and s._line_ok(anchor, xy):
                        s.boxes.append((bb.x0, bb.y0, bb.x1, bb.y1)); return t
                    t.remove()
        s.warn.append(txt)
        t = ax.annotate(txt, anchor, (anchor[0], anchor[1] + 0.3 * yr * (1 if prefer == 'up' else -1)), color=color, fontsize=fs, fontweight='bold', ha='center', zorder=9,
                        arrowprops=dict(arrowstyle='-', color=color), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=color, lw=0.9))
        return t
    def text(s, txt, xy, color=TXT, fs=10, ec=None, ha='center'):
        """free box at a fixed spot (registered)."""
        t = s.ax.text(xy[0], xy[1], txt, color=color, fontsize=fs, fontweight='bold', ha=ha, va='center', zorder=9,
                      bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=ec or color, lw=0.9))
        s.reg(t); return t

def save(fig, path):
    fig.savefig(path, facecolor=BG, bbox_inches=None)
    plt.close(fig)

def finish(fig):
    fig.subplots_adjust(left=0.035, right=0.93, top=0.93, bottom=0.08)
