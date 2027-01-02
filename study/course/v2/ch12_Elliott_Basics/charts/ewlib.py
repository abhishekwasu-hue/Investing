# Shared helpers for the Elliott / Fibonacci chapters (Ch12-Ch14): data, swing detector, pattern scanners, chart style.
import sys, json, math
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
BG = '#0F1B2D'; GRID = '#22324A'; UP = '#2EC4A6'; DN = '#F2545B'; TXT = '#DCE6F2'; GOLD = '#F4B942'
BLUE = '#5B9BFF'; VIOL = '#B79CFF'; MUTED = '#8A94A6'
DP = '/home/claude/trade-data/research/course/data_pack/'
TFN = {'D': 'Daily', 'W': 'Weekly', '1H': '1 Hour', '15M': '15 Min', '5M': '5 Min'}
_c = {}

def load(sym, tf):
    k = (sym, tf)
    if k not in _c:
        import os
        if not os.path.exists(DP + f'{sym}_{tf}.csv') and tf == '1H':   # NIFTY has no 1H file: build it from 15M
            m = load(sym, '15M')
            _c[k] = m.resample('60min', offset='15min').agg({'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna()
        else:
            _c[k] = pd.read_csv(DP + f'{sym}_{tf}.csv', parse_dates=['timestamp']).set_index('timestamp')[['open', 'high', 'low', 'close']]
        _c[k].attrs['tf'] = tf
    return _c[k]

def atr(df, n=14):
    h, l, c = df.high.values, df.low.values, df.close.values
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc)))
    return pd.Series(tr).rolling(n, min_periods=1).mean().values

import c_swings as CS          # v2: swings2 D1 / D2 calibration (CRM s.3), see v2/lib/c_swings.py
DEG = (1, 2)                    # degrees scanned in v2 (D1, D2); replaces the v1 ATR multiples


def zigzag(df, k=None, pct=None, n=14, degree=None, tf=None):
    """v2: when `degree` is given, pivots come from the swings2-calibrated engine (c_swings), (i, price, type) tuples.
    The v1 k x ATR path is kept only for reference and is not called by the v2 scripts."""
    if degree is not None:
        return [p[:3] for p in CS.swings(df, tf or df.attrs.get('tf'), degree)]
    return _zigzag_v1(df, k, pct, n)


def zigzag_known(df, degree, tf=None):
    """v2 pivots with the bar at which each became known (no look-ahead): (i, price, type, known_bar or None)."""
    return CS.swings(df, tf or df.attrs.get('tf'), degree)


def _zigzag_v1(df, k=None, pct=None, n=14):
    """Swing pivots. Reversal threshold = k*ATR(n) or pct% of price. Returns list of (i, price, 'H'/'L')."""
    h, l = df.high.values, df.low.values
    thr = (k * atr(df, n)) if k else (pct / 100.0 * df.close.values)
    piv = []; d = 0; ei = 0; ep = None
    hi_i, lo_i = 0, 0
    for i in range(1, len(df)):
        if d == 0:
            if h[i] > h[hi_i]: hi_i = i
            if l[i] < l[lo_i]: lo_i = i
            if h[hi_i] - l[lo_i] >= thr[i]:
                if hi_i > lo_i: piv.append((lo_i, l[lo_i], 'L')); d = 1; ei = hi_i
                else: piv.append((hi_i, h[hi_i], 'H')); d = -1; ei = lo_i
            continue
        if d == 1:
            if h[i] >= h[ei]: ei = i
            elif h[ei] - l[i] >= thr[i]:
                piv.append((ei, h[ei], 'H')); d = -1; ei = i
        else:
            if l[i] <= l[ei]: ei = i
            elif h[i] - l[ei] >= thr[i]:
                piv.append((ei, l[ei], 'L')); d = 1; ei = i
    # last (unconfirmed) extreme
    piv.append((ei, h[ei] if d == 1 else l[ei], 'H' if d == 1 else 'L'))
    return piv

def wlen(a, b): return abs(b[1] - a[1])

def impulse_check(P):
    """P = 6 pivots (i,price,type). Returns dict of rule results; up if P0 is L."""
    up = P[0][2] == 'L'; s = 1 if up else -1
    p = [x[1] * s for x in P]
    w1, w2, w3, w4, w5 = p[1] - p[0], p[1] - p[2], p[3] - p[2], p[3] - p[4], p[5] - p[4]
    r = dict(up=up, w1=w1, w2=w2, w3=w3, w4=w4, w5=w5,
             rule1=p[2] > p[0], rule2=not (w3 < w1 and w3 < w5), rule3=p[4] > p[1],
             new3=p[3] > p[1], new5=p[5] > p[3])
    r['valid'] = r['rule1'] and r['rule2'] and r['rule3'] and r['new3']
    r['r2'] = w2 / w1; r['r4'] = w4 / w3; r['x3'] = w3 / w1; r['x5'] = w5 / w1
    return r

def fmt(v): return f"{v:,.0f}"

# ---------------- chart style ----------------
def newfig(title, h=6.2):
    fig, ax = plt.subplots(figsize=(11, h), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12.5, loc='left', fontweight='bold')
    return fig, ax

def style(ax):
    ax.grid(color=GRID, lw=0.6); ax.tick_params(colors=TXT, labelsize=8.5)
    for s in ax.spines.values(): s.set_color(GRID)
    ax.yaxis.tick_right()

def candles(ax, d, x0=0, w=0.66, lw=1.0):
    n = len(d); w = 0.66 if n < 120 else (0.7 if n < 260 else 0.8)
    lw = 1.0 if n < 150 else 0.7
    for i, (o, h, l, c) in enumerate(d[['open', 'high', 'low', 'close']].values):
        col = UP if c >= o else DN; x = x0 + i
        ax.plot([x, x], [l, h], color=col, lw=lw, zorder=3)
        ax.add_patch(Rectangle((x - w / 2, min(o, c)), w, max(abs(c - o), (h - l) * 0.012), color=col, zorder=4))

def xticks(ax, d, tf, n=7):
    fmtd = '%b %Y' if tf in ('W',) else ('%d %b %y' if tf == 'D' else '%d %b %H:%M')
    nb = len(d); ticks = list(range(0, nb, max(1, nb // n)))
    ax.set_xticks(ticks); ax.set_xticklabels([d.index[i].strftime(fmtd) for i in ticks])

def wave_label(ax, x, y, txt, above, yr, color=GOLD, fs=12, circle=False, off=0.045):
    yy = y + (off * yr if above else -off * yr)
    ax.text(x, yy, txt, color=color, fontsize=fs, fontweight='bold', ha='center', va='center', zorder=10,
            bbox=dict(boxstyle='circle,pad=0.18' if circle else 'round,pad=0.2', fc=BG, ec=color, lw=1.0))

def hline_label(ax, y, x0, x1, txt, color, xlab, ls='--', lw=1.1, fs=9, alpha=1):
    ax.plot([x0, x1], [y, y], color=color, lw=lw, ls=ls, zorder=2, alpha=alpha)
    ax.text(xlab, y, txt, color=TXT, fontsize=fs, fontweight='bold', ha='left', va='center', zorder=9, clip_on=False,
            bbox=dict(boxstyle='round,pad=0.22', fc=BG, ec=color, lw=0.9))

def note(ax, x, y, txt, color=GOLD, fs=10, ha='left', va='center'):
    ax.text(x, y, txt, color=color, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=11,
            bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=color, lw=0.9))

def tag(ax, txt, xy, xytext, color=GOLD, fs=10, ha='center'):
    ax.annotate(txt, xy, xytext, color=color, fontsize=fs, fontweight='bold', ha=ha, va='center',
                arrowprops=dict(arrowstyle='-', color=color, lw=0.8, shrinkA=0, shrinkB=2), zorder=11,
                bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=color, lw=0.8))

def save(fig, path):
    fig.savefig(path, facecolor=BG); plt.close(fig)

def spread_labels(items, gap):
    """items: list of (y, ...) sorted; returns adjusted ys so labels don't collide (push up)."""
    ys = []
    for y in [t[0] for t in items]:
        ys.append(max(y, ys[-1] + gap) if ys else y)
    return ys

def wave_chart(sym, tf, a, b, pivots, labels, title, path, sub=None, sub_labels=None, margin_frac=0.2, fibs=None,
               lines=(), notes=(), color=GOLD, pad=0.12, connect=True, sub_color=BLUE, extra_y=(), fs=12, hl=(), circles=()):
    """Generic counted chart. pivots: list of (i,price,type) in df index space; labels same length (None to skip)."""
    df = load(sym, tf); d = df.iloc[a:b]; nb = len(d)
    vals = list(d.high) + list(d.low) + list(extra_y)
    lo, hi = min(vals), max(vals); r = hi - lo; ylo, yhi = lo - pad * r, hi + pad * r
    fig, ax = newfig(title); fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.08)
    candles(ax, d)
    margin = max(8, int(margin_frac * nb)); ax.set_xlim(-1, nb + margin); ax.set_ylim(ylo, yhi); style(ax); xticks(ax, d, tf)
    yr = yhi - ylo
    if sub:
        xs = [p[0] - a for p in sub]; ys = [p[1] for p in sub]
        ax.plot(xs, ys, color=sub_color, lw=1.0, alpha=0.8, zorder=5)
        for p, lab in zip(sub, sub_labels or []):
            if lab: wave_label(ax, p[0] - a, p[1], lab, p[2] == 'H', yr, color=sub_color, fs=9.5, off=0.035)
    if connect:
        ax.plot([p[0] - a for p in pivots], [p[1] for p in pivots], color=color, lw=1.6, alpha=0.9, zorder=6)
    for p, lab in zip(pivots, labels):
        if lab: wave_label(ax, p[0] - a, p[1], lab, p[2] == 'H', yr, color=color, fs=fs, off=0.06 if sub else 0.045)
    xl = nb + 0.4
    if fibs:
        items = sorted(fibs, key=lambda t: t[0]); ys = spread_labels(items, 0.045 * yr)
        for (y, txt, col, x0), yl in zip(items, ys):
            ax.plot([x0 - a, nb + 0.2], [y, y], color=col, lw=1.0, ls='--', zorder=2)
            ax.plot([nb + 0.2, xl], [y, yl], color=col, lw=0.8, zorder=2)
            ax.text(xl, yl, txt, color=TXT, fontsize=9, fontweight='bold', ha='left', va='center', zorder=9, clip_on=False,
                    bbox=dict(boxstyle='round,pad=0.22', fc=BG, ec=col, lw=0.9))
    for ln in lines:  # (x0,y0,x1,y1,color,ls)
        ax.plot([ln[0] - a, ln[2] - a], [ln[1], ln[3]], color=ln[4], ls=ln[5], lw=1.2, zorder=2)
    for (txt, xy, xyt, col) in notes:
        tag(ax, txt, (xy[0] - a, xy[1]), (xyt[0] - a, xyt[1]), color=col)
    for (x, y, col) in circles:
        ax.add_patch(matplotlib.patches.Ellipse((x - a, y), (nb + margin) * 0.022, yr * 0.04, fill=False, ec=col, lw=1.8, zorder=12))
    return fig, ax, d, yr

def find_sub(df, i0, i1, up, degrees=(0, 1)):
    """v2: valid 5-wave sub-count from pivot i0 to i1 at a LOWER degree of the same engine (D0, else D1 when the count is D2).
    Returns (pivots, degree) or None. No ATR-multiple fishing."""
    for k in degrees:
        pv = [p for p in zigzag(df, degree=k) if i0 < p[0] < i1]
        # force endpoints
        if not pv: continue
        want0 = 'L' if up else 'H'
        pv = [p for p in pv if p[0] != i0 and p[0] != i1]
        p0 = (i0, df.low.values[i0] if up else df.high.values[i0], want0)
        p1 = (i1, df.high.values[i1] if up else df.low.values[i1], 'H' if up else 'L')
        seq = [p0]
        for p in pv:
            if p[2] == seq[-1][2]:
                if (p[2] == 'H' and p[1] > seq[-1][1]) or (p[2] == 'L' and p[1] < seq[-1][1]): seq[-1] = p
            else: seq.append(p)
        if seq[-1][2] == p1[2]: seq[-1] = p1
        else: seq.append(p1)
        if len(seq) == 6:
            r = impulse_check(seq)
            if r['valid'] and r['new5']: return seq, k
    return None

def fib_ret(a, b, r): return b - (b - a) * r          # retracement of swing a->b
def fib_proj(a, b, c, r): return c + (b - a) * r      # project len(a->b) from c


def free_corner(ax, d, pts=(), wfrac=0.32, hfrac=0.30):
    """v2 layout helper: the chart corner with the fewest candle extremes and labelled points inside a box of the given size.
    Returns (x, y, ha, va) in data coordinates for a text box anchored in that corner."""
    x0, x1 = ax.get_xlim(); y0, y1 = ax.get_ylim(); W, H = x1 - x0, y1 - y0
    xs = np.arange(len(d)); hi = d.high.values; lo = d.low.values
    best = None
    for cx, cy in (('l', 't'), ('r', 't'), ('l', 'b'), ('r', 'b')):
        bx0, bx1 = (x0, x0 + wfrac * W) if cx == 'l' else (x1 - wfrac * W, x1)
        by0, by1 = (y1 - hfrac * H, y1) if cy == 't' else (y0, y0 + hfrac * H)
        m = (xs >= bx0) & (xs <= bx1)
        hit = int(np.sum(m & (hi >= by0) & (lo <= by1)))
        hit += 25 * sum(1 for (px, py) in pts if bx0 - 0.05 * W <= px <= bx1 + 0.05 * W and by0 - 0.08 * H <= py <= by1 + 0.08 * H)
        if best is None or hit < best[0]: best = (hit, cx, cy)
    _, cx, cy = best
    return (x0 + 0.01 * W if cx == 'l' else x1 - 0.01 * W, y1 - 0.02 * H if cy == 't' else y0 + 0.02 * H,
            'left' if cx == 'l' else 'right', 'top' if cy == 't' else 'bottom')
