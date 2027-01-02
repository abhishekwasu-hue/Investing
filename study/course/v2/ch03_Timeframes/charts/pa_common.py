"""Shared chart helpers for course chapters 01-03 (same style as research/course/lib.py + place.py)."""
import sys, os
sys.path.insert(0, '/home/claude/trade-data/research/course')
from place import *          # newfig, style, candles, tag, Placer, margin_labels, colours
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch
DP = '/home/claude/trade-data/research/course/data_pack/'
BLUE = '#3D7BFD'; MUTED = '#8A94A6'; PURPLE = '#7B61FF'
TFN = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min', '5M': '5 Min'}
_cache = {}
def ld(name):
    if name not in _cache:
        _cache[name] = pd.read_csv(DP + name + '.csv', parse_dates=['timestamp']).set_index('timestamp')
    return _cache[name]
def resample(df, rule):
    """Intraday resample within each trading day (bars anchored at 09:15)."""
    out = []
    for day, g in df.groupby(df.index.date):
        r = g.resample(rule, origin=g.index[0]).agg({'open': 'first', 'high': 'max', 'low': 'min', 'close': 'last'}).dropna()
        out.append(r)
    return pd.concat(out)
def save_to(fig, path):
    fig.savefig(path, facecolor=BG); plt.close(fig)
def setx(ax, d, n=7, fmt=None, x0=0):
    if fmt is None:
        intr = (d.index[1] - d.index[0]) < pd.Timedelta('1D') if len(d) > 1 else False
        fmt = '%d %b %H:%M' if intr else '%d %b %y'
    nb = len(d); ticks = list(range(0, nb, max(1, nb // n)))
    ax.set_xticks([x0 + t for t in ticks]); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])
def ylim_for(ax, d, pad=0.12, extra=()):
    v = list(d.high) + list(d.low) + list(extra); lo, hi = min(v), max(v); r = hi - lo
    ax.set_ylim(lo - pad * r, hi + pad * r); return lo - pad * r, hi + pad * r
def note(ax, x, y, txt, color=TXT, fs=11, ha='left', va='center', ec=None, transform=None):
    kw = dict(color=color, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=10,
              bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=ec or color, lw=0.9))
    if transform is not None: kw['transform'] = transform
    return ax.text(x, y, txt, **kw)
def vol_fig(title, ratio=(3, 1)):
    fig, (ax, av) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, sharex=True, gridspec_kw=dict(height_ratios=ratio, hspace=0.04))
    fig.patch.set_facecolor(BG)
    for a in (ax, av): a.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12, loc='left', fontweight='bold')
    return fig, ax, av
def vol_bars(av, d, avgN=20, full=None, a0=0):
    """Volume bars coloured by candle; dashed line = average of previous avgN bars (computed on full series if given)."""
    cols = [UP if c >= o else DN for o, c in zip(d.open, d.close)]
    av.bar(range(len(d)), d.volume.values, color=cols, width=0.7, alpha=0.85)
    src = full if full is not None else d
    avg = src.volume.rolling(avgN).mean().shift(1)
    avg = avg.reindex(d.index)
    av.plot(range(len(d)), avg.values, color=GOLD, lw=1.1, ls='--')
    style(av); av.set_ylabel('Volume', color=TXT, fontsize=9)
    av.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f'{v/1e5:.0f}L' if v >= 1e5 else f'{v:,.0f}'))
