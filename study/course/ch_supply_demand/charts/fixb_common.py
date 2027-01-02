"""Shared helpers for the audit-B chart fixes (same dark style as the course charts; a white print edition is derived later)."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course/ch12_Elliott_Basics/charts')
from ewlib import load, newfig, style, candles, BG, GRID, UP, DN, TXT, GOLD, BLUE, VIOL, MUTED
import numpy as np, pandas as pd, matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
WHITE = '#FFFFFF'; ORANGE = '#FF9F43'


import math
def fm(v): return f"{math.floor(v + 0.5):,}"   # round half up (22,808.5 -> 22,809)


def body_pct(r): return round(abs(r.close - r.open) / (r.high - r.low) * 100)


def xavg(df, t, n=20):
    rng = (df.high - df.low); avg = rng.rolling(n).mean().shift(1)
    return round(float(rng.loc[t] / avg.loc[t]), 2)


class Placer:
    """Greedy label placer: avoids candles and earlier labels (copied from course/place.py)."""
    def __init__(s, fig, ax, d, x0=0):
        s.fig, s.ax, s.d, s.x0 = fig, ax, d, x0; s.boxes = []; s.warn = []; s.zones = []   # zones: label boxes may not cover them; leader lines may cross
        s.fig.canvas.draw(); s.r = fig.canvas.get_renderer(); s.cb = []
        for i, (o, h, l, c) in enumerate(d[['open', 'high', 'low', 'close']].values):
            p = ax.transData.transform([(x0 + i - 0.42, l), (x0 + i + 0.42, h)]); s.cb.append((p[0][0], p[0][1], p[1][0], p[1][1]))

    def hit(s, bb, pad=3):
        x0, y0, x1, y1 = bb.x0 - pad, bb.y0 - pad, bb.x1 + pad, bb.y1 + pad
        for a in s.cb + s.boxes + s.zones:
            if not (x1 < a[0] or x0 > a[2] or y1 < a[1] or y0 > a[3]): return True
        return False

    def reg(s, t):
        s.fig.canvas.draw(); bb = matplotlib.text.Text.get_window_extent(t, s.r)
        s.boxes.append((bb.x0 - 5, bb.y0 - 4, bb.x1 + 5, bb.y1 + 4))

    def add_box(s, x, y, w=0, h=0):
        p = s.ax.transData.transform([(x, y)]); s.boxes.append((p[0][0] - w / 2, p[0][1] - h / 2, p[0][0] + w / 2, p[0][1] + h / 2))

    def tag(s, txt, anchor, prefer='up', color=GOLD, fs=9.5, levels=(0.07, 0.11, 0.15, 0.19, 0.23, 0.27, 0.31, 0.36, 0.41),
            dxs=(0, -2, 2, -4, 4, -6, 6, -8, 8, -11, 11, -14, 14, -18, 18)):
        ax = s.ax; y0, y1 = ax.get_ylim(); yr = y1 - y0
        sides = [1, -1] if prefer == 'up' else [-1, 1]
        xr = ax.get_xlim()[1] - ax.get_xlim()[0]; sc = max(1.0, xr / 60)
        for sd in sides:
            for lv in levels:
                for dx in dxs:
                    xy = (anchor[0] + dx * sc, anchor[1] + sd * lv * yr)
                    if not (ax.get_xlim()[0] + 0.5 < xy[0] < ax.get_xlim()[1] - 0.5 and y0 + 0.02 * yr < xy[1] < y1 - 0.02 * yr): continue
                    t = ax.annotate(txt, anchor, xy, color=color, fontsize=fs, fontweight='bold', ha='center', va='center',
                                    arrowprops=dict(arrowstyle='-', color=color, lw=0.9, shrinkA=0, shrinkB=2), zorder=12,
                                    bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=color, lw=0.9))
                    s.fig.canvas.draw()
                    bb = matplotlib.text.Text.get_window_extent(t, s.r)
                    bb = matplotlib.transforms.Bbox.from_extents(bb.x0 - 4, bb.y0 - 3, bb.x1 + 4, bb.y1 + 3)
                    ab = ax.get_window_extent()
                    inside = bb.x0 > ab.x0 + 2 and bb.x1 < ab.x1 - 2 and bb.y0 > ab.y0 + 2 and bb.y1 < ab.y1 - 2
                    if inside and not s.hit(bb) and s._line_ok(anchor, xy):
                        s.boxes.append((bb.x0, bb.y0, bb.x1, bb.y1)); return t
                    t.remove()
        s.warn.append(txt)
        return ax.annotate(txt, anchor, (anchor[0], anchor[1] + 0.25 * yr), color=color, fontsize=fs, ha='center', zorder=12,
                           arrowprops=dict(arrowstyle='-', color=color))

    def _line_ok(s, a, b):
        pa = s.ax.transData.transform([a])[0]; pb = s.ax.transData.transform([b])[0]
        for t in np.linspace(0.15, 0.95, 14):
            x = pa[0] + (pb[0] - pa[0]) * t; y = pa[1] + (pb[1] - pa[1]) * t
            for c in s.boxes:
                if c[0] <= x <= c[2] and c[1] <= y <= c[3]: return False
            for c in s.cb:
                if c[0] <= x <= c[2] and c[1] <= y <= c[3] and not (abs(x - pa[0]) < 2 and abs(y - pa[1]) < 2): return False
        return True


def margin_labels(ax, xline, xlab, items, fs=9.5, gapf=0.06, pl=None):
    """Right-margin level tags; items = [(y, text, colour)], spread so they never overlap."""
    y0, y1 = ax.get_ylim(); gap = gapf * (y1 - y0)
    items = sorted(items, key=lambda t: t[0]); ys = []
    for y, _, _ in items: ys.append(max(y, ys[-1] + gap) if ys else y)
    over = ys[-1] - (y1 - 0.04 * (y1 - y0))
    if over > 0: ys = [v - over for v in ys]
    for (y, txt, col), yl in zip(items, ys):
        ax.plot([xline, xlab - 0.2], [y, yl], color=col, lw=1.3, zorder=2, clip_on=False)
        t = ax.text(xlab, yl, txt, color=TXT, fontsize=fs, fontweight='bold', ha='left', va='center', zorder=9, clip_on=False,
                    bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9))
        if pl is not None: pl.reg(t)


def base_fig(d, title, tf, right=0.80, pad=0.10, ylim=None, ntick=7, extra_y=()):
    fig, ax = newfig(title)
    fig.subplots_adjust(left=0.065, right=right, top=0.93, bottom=0.12)
    candles(ax, d)
    nb = len(d)
    vals = list(d.high) + list(d.low) + list(extra_y)
    lo, hi = min(vals), max(vals); r = hi - lo
    ax.set_ylim(*(ylim or (lo - pad * r, hi + pad * r))); ax.set_xlim(-1, nb + 0.5)
    style(ax); ax.yaxis.tick_left(); ax.tick_params(labelsize=9)
    fmt = '%d %b %y' if tf in ('D', 'W') else '%d %b %y %H:%M'
    ticks = list(range(0, nb, max(1, nb // ntick)))
    ax.set_xticks(ticks); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])
    return fig, ax


def band(ax, x0, x1, lo, hi, col, alpha=0.2, ls_dist='--', prox=None):
    ax.add_patch(Rectangle((x0, min(lo, hi)), x1 - x0, abs(hi - lo), color=col, alpha=alpha, zorder=1))


def hl(ax, x0, x1, y, col, ls='-', lw=1.3):
    ax.plot([x0, x1], [y, y], color=col, lw=lw, ls=ls, zorder=2)


def ring(ax, x, y, col=GOLD, s=240):
    ax.scatter([x], [y], s=s, facecolors='none', edgecolors=col, lw=2.0, zorder=8)


def box_candle(ax, x, d, col=WHITE):
    r = d.iloc[x]; pad = (r.high - r.low) * 0.08
    ax.add_patch(Rectangle((x - 0.55, r.low - pad), 1.1, r.high - r.low + 2 * pad, fill=False, ec=col, lw=1.8, zorder=7))


def wlab(ax, x, y, txt, above, yr, color=GOLD, fs=11.5, off=0.045):
    yy = y + (off * yr if above else -off * yr)
    ax.text(x, yy, txt, color=color, fontsize=fs, fontweight='bold', ha='center', va='center', zorder=10,
            bbox=dict(boxstyle='round,pad=0.18', fc=BG, ec=color, lw=1.0))


def foot(ax, txt):
    """one-line note BELOW the plot (never covers candles or labels)"""
    ax.figure.text(0.065, 0.012, txt, color=TXT, fontsize=8.8, ha='left', va='bottom')


def save(fig, path):
    fig.savefig(path, facecolor=BG); plt.close(fig)
