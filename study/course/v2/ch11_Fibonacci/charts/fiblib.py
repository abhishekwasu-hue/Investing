"""Shared helpers for chapter 11 (Fibonacci) charts. Style = research/course/lib.py."""
import sys, os
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from place import *
import pandas as pd, numpy as np
from matplotlib.patches import Rectangle

DP = '/home/claude/trade-data/research/course/data_pack/'
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
BLUE = '#5B8CFF'; SLATE = '#8A94A6'; PURP = '#B48CFF'
Placer.tag.__defaults__ = ('up', GOLD, 9, (0.05, 0.08, 0.12, 0.17, 0.22, 0.27, 0.33), (0, -2, 2, -4, 4, -7, 7, -10, 10, -14, 14))
RET = [0.382, 0.5, 0.618, 0.786]
EXT = [1.272, 1.618, 2.618]
LCOL = {0.0: SLATE, 0.236: SLATE, 0.382: '#5BC0EB', 0.5: TXT, 0.618: GOLD, 0.786: '#FF9F43', 1.0: SLATE,
        1.272: '#5BC0EB', 1.618: GOLD, 2.0: TXT, 2.618: '#FF9F43'}


def load_csv(name):
    d = pd.read_csv(DP + name, parse_dates=['timestamp'], index_col=0)
    return d[['open', 'high', 'low', 'close']]


def atr(d, n=14):
    pc = d.close.shift(1)
    tr = pd.concat([d.high - d.low, (d.high - pc).abs(), (d.low - pc).abs()], axis=1).max(axis=1)
    return tr.rolling(n, min_periods=1).mean()


def zigzag(d, k=3.0, n=14):
    """ATR zig-zag on highs/lows. Returns list of (pos, price, 'H'|'L')."""
    a = atr(d, n).values; h = d.high.values; l = d.low.values
    piv = []; mode = None; ext_i = 0; ext_p = None
    for i in range(len(d)):
        if mode is None:
            if h[i] - l[0] > k * a[i]: mode = 'up'; piv.append((int(np.argmin(l[:i + 1])), float(l[:i + 1].min()), 'L')); ext_i, ext_p = i, h[i]
            elif h[0] - l[i] > k * a[i]: mode = 'dn'; piv.append((int(np.argmax(h[:i + 1])), float(h[:i + 1].max()), 'H')); ext_i, ext_p = i, l[i]
            continue
        if mode == 'up':
            if h[i] > ext_p: ext_i, ext_p = i, h[i]
            elif ext_p - l[i] > k * a[i]:
                piv.append((ext_i, float(ext_p), 'H')); mode = 'dn'; ext_i, ext_p = i, l[i]
        else:
            if l[i] < ext_p: ext_i, ext_p = i, l[i]
            elif h[i] - ext_p > k * a[i]:
                piv.append((ext_i, float(ext_p), 'L')); mode = 'up'; ext_i, ext_p = i, h[i]
    piv.append((ext_i, float(ext_p), 'H' if mode == 'up' else 'L'))
    return piv


def lvl(a, b, r):
    """retracement / extension level of swing a->b measured from b (r=1 -> a)."""
    return b - (b - a) * r


def fib_lines(ax, x0, x1, a, b, ratios, label_x=None, fs=8.5, pl=None, prefix='', side='right', alpha=1.0, lw=1.0, cols=None):
    items = []
    for r in ratios:
        y = lvl(a, b, r); c = (cols or LCOL).get(r, TXT)
        ax.plot([x0, x1], [y, y], color=c, lw=lw if r not in (0.0, 1.0) else 0.8, ls='-' if r not in (0.0, 1.0) else ':', alpha=alpha, zorder=2)
        items.append((y, f'{prefix}{r*100:.1f}%  {y:,.0f}', c))
    return items


def figax(title, h=6.2):
    fig, ax = plt.subplots(figsize=(11, h), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12, loc='left', fontweight='bold')
    return fig, ax


def window(d, a, b):
    ia = d.index.get_indexer([pd.Timestamp(a)], method='bfill')[0]
    ib = d.index.get_indexer([pd.Timestamp(b)], method='ffill')[0] + 1
    return ia, d.iloc[ia:ib]


def pos(d, ia, t):
    return d.index.get_indexer([pd.Timestamp(t)], method='nearest')[0] - ia


def xticks(ax, x, fmt, n=7):
    t = list(range(0, len(x), max(1, len(x) // n))); ax.set_xticks(t); ax.set_xticklabels([x.index[i].strftime(fmt) for i in t])


def save(fig, path):
    fig.savefig(path, facecolor=BG); plt.close(fig)
