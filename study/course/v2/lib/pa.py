"""Shared helpers for price-action chapters (Ch04 / Ch05 / Ch07): data, swings, drawing.
Style follows lib.py / place.py (same colours, sizes, label placer)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from place import *          # newfig, style, candles, Placer, margin_labels, zonebox, colours
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

DP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data_pack')
TFN = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min', '5M': '5 Min'}
BLUE = '#3D7BFD'; WHITE = '#FFFFFF'; VIOLET = '#9B87FF'; GREY = '#8A94A6'
FS = 11
_cache = {}


def load(sym, tf):
    k = (sym, tf)
    if k not in _cache:
        if tf == '1H' and not os.path.exists(f'{DP}/{sym}_1H.csv'):   # build 1H from 15M (bars start 09:15)
            m = load(sym, '15M')
            df = m.resample('60min', origin='start_day', offset='15min').agg(
                {'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna()
            _cache[k] = df; return df
        df = pd.read_csv(f'{DP}/{sym}_{tf}.csv', parse_dates=['timestamp']).set_index('timestamp')
        df = df[['open', 'high', 'low', 'close']].astype(float)
        df = df[(df.high >= df.low)]
        _cache[k] = df
    return _cache[k]


def atr(df, n=14):
    h, l, c = df.high.values, df.low.values, df.close.values
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc)))
    return pd.Series(tr).rolling(n, min_periods=1).mean().values


def zigzag(df, k=2.0, n=14):
    """Swing pivots: a swing is confirmed when price reverses k x ATR from the running extreme.
    Returns list of dicts {i, p, t ('H'/'L'), c = bar where the swing became known}."""
    h, l = df.high.values, df.low.values; a = atr(df, n)
    piv = []; d = 0; hi_i = lo_i = 0
    for i in range(1, len(df)):
        thr = k * a[i]
        if d >= 0:
            if h[i] >= h[hi_i]: hi_i = i
        if d <= 0:
            if l[i] <= l[lo_i]: lo_i = i
        if d == 0:
            if h[hi_i] - l[i] >= thr and hi_i < i: piv.append(dict(i=hi_i, p=h[hi_i], t='H', c=i)); d = -1; lo_i = i
            elif h[i] - l[lo_i] >= thr and lo_i < i: piv.append(dict(i=lo_i, p=l[lo_i], t='L', c=i)); d = 1; hi_i = i
        elif d == 1:
            if h[hi_i] - l[i] >= thr and i > hi_i: piv.append(dict(i=hi_i, p=h[hi_i], t='H', c=i)); d = -1; lo_i = i
        else:
            if h[i] - l[lo_i] >= thr and i > lo_i: piv.append(dict(i=lo_i, p=l[lo_i], t='L', c=i)); d = 1; hi_i = i
    return piv


def label_struct(piv, tol=0.0):
    """Adds 'lab' HH/LH/EH (equal high) and HL/LL/EL to each pivot vs previous same-side pivot."""
    last = {'H': None, 'L': None}
    for p in piv:
        q = last[p['t']]
        if q is None: p['lab'] = 'H' if p['t'] == 'H' else 'L'
        else:
            if abs(p['p'] - q['p']) <= tol: p['lab'] = 'EH' if p['t'] == 'H' else 'EL'
            elif p['p'] > q['p']: p['lab'] = 'HH' if p['t'] == 'H' else 'HL'
            else: p['lab'] = 'LH' if p['t'] == 'H' else 'LL'
        last[p['t']] = p
    return piv


# ---------------- drawing ----------------
def base(d, title, pad=0.12, ylim=None, right=0.80, h=6.2, fmt=None, tf='D', ntick=6, w=None):
    fig, ax = newfig(title, h=h)
    fig.subplots_adjust(left=0.07, right=right, top=0.935, bottom=0.09)
    nb = len(d)
    candles(ax, d, 0, w=w or (0.66 if nb > 30 else 0.6), lw=1.0 if nb > 90 else 1.1)
    if ylim is None:
        lo, hi = d.low.min(), d.high.max(); r = hi - lo; ylim = (lo - pad * r, hi + pad * r)
    ax.set_ylim(*ylim); ax.set_xlim(-1, nb + 0.5)
    style(ax); ax.yaxis.tick_left(); ax.tick_params(labelsize=9.5)
    fmt = fmt or ('%d %b %y' if tf in ('W', 'D') else '%d %b %H:%M')
    ticks = list(range(0, nb, max(1, nb // ntick)))
    ax.set_xticks(ticks); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])
    return fig, ax


def circle(ax, x, y, col=GOLD, s=260):
    ax.scatter([x], [y], s=s, facecolors='none', edgecolors=col, lw=2.2, zorder=8)


def plab(ax, x, y, txt, up, col, fs=10.5, off=0.035):
    """Small structure label right at a pivot (HH/HL ...) without leader."""
    y0, y1 = ax.get_ylim(); dy = off * (y1 - y0)
    return ax.text(x, y + dy if up else y - dy, txt, color=col, fontsize=fs, fontweight='bold', ha='center',
                   va='bottom' if up else 'top', zorder=9)


def hline(ax, x0, x1, y, col, ls='-', lw=1.4, alpha=1.0):
    ax.plot([x0, x1], [y, y], color=col, lw=lw, ls=ls, zorder=2, alpha=alpha)


def band(ax, x0, x1, lo, hi, col, alpha=0.16):
    ax.add_patch(Rectangle((x0, min(lo, hi)), x1 - x0, abs(hi - lo), color=col, alpha=alpha, zorder=1))


def save_to(fig, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, facecolor=BG); plt.close(fig)


def fm(v): return f"{v:,.0f}"


def sch_fig(title, h=6.2):
    """Schematic (no data) figure in the same style."""
    fig, ax = newfig(title, h=h)
    fig.subplots_adjust(left=0.015, right=0.985, top=0.93, bottom=0.025)
    ax.grid(False); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color(GRID)
    return fig, ax


def txt(ax, x, y, s, col=TXT, fs=FS, ha='center', va='center', box=False, ec=None, bold=True):
    kw = dict(color=col, fontsize=fs, fontweight='bold' if bold else 'normal', ha=ha, va=va, zorder=9)
    if box: kw['bbox'] = dict(boxstyle='round,pad=0.3', fc=BG, ec=ec or col, lw=0.9)
    return ax.text(x, y, s, **kw)
