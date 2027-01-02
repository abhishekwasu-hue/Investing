"""Shared helpers for chapter 10 (Wyckoff) charts. Style = research/course/lib.py."""
import sys, os
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from place import *          # lib + Placer + margin_labels
import pandas as pd, numpy as np
from matplotlib.patches import Rectangle, Circle

DP = '/home/claude/trade-data/research/course/data_pack/'
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
BLUE = '#5B8CFF'; SLATE = '#8A94A6'


import b_pa  # noqa  (v2 data path)
import pa as _pa
from b_rules import leg_bars, rel
VW = {'largest': 'leg max', 'above': '> leg', 'below': '< leg', 'smallest': '< leg', 'na': ''}


def vol_words(d, k=2.0):
    """v2: each bar's futures volume compared with the earlier candles of its own leg (T5V / CRM §3, no N-bar average)."""
    if 'volume' not in d: return d
    P = _pa.zigzag(d, k); v = d.volume.values.astype(float)
    d['vw'] = [VW[rel(v, i, leg_bars(P, i))] if i > 2 else '' for i in range(len(d))]
    return d


def load_csv(name):
    d = pd.read_csv(DP + name, parse_dates=['timestamp'], index_col=0)
    d['rr'] = (d.high - d.low) / (d.high - d.low).rolling(20).mean().shift(1)
    return vol_words(d)


def weekly(d):
    agg = dict(open='first', high='max', low='min', close='last')
    if 'volume' in d: agg['volume'] = 'sum'
    w = d.resample('W-FRI').agg(agg).dropna()
    w['rr'] = (w.high - w.low) / (w.high - w.low).rolling(20).mean().shift(1)
    return vol_words(w)


def snap(d, date, kind, win=3):
    """Return index position of the bar whose high (H) / low (L) is the extreme within +-win bars of date."""
    i = d.index.get_indexer([pd.Timestamp(date)], method='nearest')[0]
    a, b = max(0, i - win), min(len(d), i + win + 1)
    seg = d.iloc[a:b]
    j = seg.high.values.argmax() if kind == 'H' else seg.low.values.argmin()
    return a + j


def fmt(v):
    return f"{v:,.0f}"


def wchart(fname, d, a, b, title, events=(), levels=(), phases=(), vol=True, out=None, boxes=(), arrows=(),
           tagfs=9, pad=0.10, margin=4, xfmt='%d %b %y', badge=None, note=None, snapwin=3, show_vr=True):
    """events: (label, date, 'H'|'L', dict(gold=bool, color=..., exact=bool))
       levels: (price, date_from, date_to, color, text)
       phases: (letter, date_from, date_to)
       boxes:  (date_from, date_to, lo, hi, color, alpha)"""
    ia = d.index.get_indexer([pd.Timestamp(a)], method='bfill')[0]
    ib = d.index.get_indexer([pd.Timestamp(b)], method='ffill')[0] + 1
    x = d.iloc[ia:ib]
    nb = len(x)
    margin = max(margin, int(0.14 * nb) + 2)
    pos = lambda t: d.index.get_indexer([pd.Timestamp(t)], method='nearest')[0] - ia
    hv = vol and 'volume' in x and x.volume.sum() > 0
    if hv:
        fig, (ax, av) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, sharex=True,
                                     gridspec_kw=dict(height_ratios=[3.3, 1], hspace=0.04))
    else:
        fig, ax = plt.subplots(figsize=(11, 6.2), dpi=170); av = None
    fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12, loc='left', fontweight='bold')
    lo, hi = x.low.min(), x.high.max(); r = hi - lo
    ylo, yhi = lo - (pad + 0.13) * r, hi + (pad + 0.13) * r
    if phases: ylo -= 0.07 * r
    ax.set_ylim(ylo, yhi); ax.set_xlim(-1, nb + margin)
    style(ax)
    for (t0, t1, l0, h0, col, al) in boxes:
        ax.add_patch(Rectangle((pos(t0) - 0.5, l0), pos(t1) - pos(t0) + 1, h0 - l0, color=col, alpha=al, zorder=1))
    candles(ax, x, 0)
    # phases strip
    for (ph, t0, t1) in phases:
        p0, p1 = pos(t0) - 0.5, pos(t1) + 0.5
        ax.add_patch(Rectangle((p0, ylo), p1 - p0, 0.055 * r, color=BLUE, alpha=0.25, zorder=2))
        ax.plot([p0, p0], [ylo, yhi], color=SLATE, lw=0.7, ls=':', zorder=1)
        ax.text((p0 + p1) / 2, ylo + 0.0275 * r, f'Phase {ph}' if p1 - p0 > 4 else ph, color=TXT, fontsize=8.5,
                fontweight='bold', ha='center', va='center', zorder=9)
    # level lines
    for (y, t0, t1, col, txt) in levels:
        p0 = pos(t0) - 0.5 if t0 else -0.5
        p1 = pos(t1) + 0.5 if t1 else nb - 0.5
        ax.plot([p0, p1], [y, y], color=col, lw=1.3, ls='--', zorder=2)
    pl = Placer(fig, ax, x, 0)
    if levels:
        margin_labels(ax, nb - 0.5, nb + 0.3, [(y, txt, col) for (y, t0, t1, col, txt) in levels], fs=8.5, gapf=0.07, pl=pl)
    # volume panel
    if hv:
        av.set_facecolor(BG); style(av)
        av.bar(range(nb), x.volume.values, color=[UP if c >= o else DN for o, c in zip(x.open, x.close)], width=0.7, alpha=0.85)
        av.set_ylim(0, x.volume.max() * 1.25)
        av.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v/1e3:.0f}k'))
        av.text(0.005, 0.93, 'Volume (futures) · vol words compare the bar with the earlier candles of its own leg', transform=av.transAxes,
                color=SLATE, fontsize=7.5, va='top')
    # events
    evpos = []
    for ev in events:
        lab, t, k = ev[:3]; o = ev[3] if len(ev) > 3 else {}
        i = (pos(t) if o.get('exact') else snap(d, t, k, snapwin) - ia)
        if i < 0 or i >= nb: continue
        y = x.high.iloc[i] if k == 'H' else x.low.iloc[i]
        txt = lab
        if hv and show_vr and o.get('vr', True) and x.vw.iloc[i]:
            txt = f"{lab}  vol {x.vw.iloc[i]}"
        col = o.get('color', GOLD)
        pl.tag(txt, (i, y), prefer='up' if k == 'H' else 'down', color=col, fs=tagfs)
        if o.get('gold'):
            ax.add_patch(matplotlib.patches.Ellipse((i, y), 1.6, 0.045 * r, fill=False, ec=GOLD, lw=1.6, zorder=8))
        if hv:
            av.bar([i], [x.volume.iloc[i]], color='none', edgecolor=col, lw=1.3, width=0.9)
        evpos.append((lab, x.index[i], round(float(y), 1), x.vw.iloc[i] if hv else None))
    for (t0, y0, t1, y1, col, txt) in arrows:
        ax.annotate('', (pos(t1), y1), (pos(t0), y0), arrowprops=dict(arrowstyle='->', color=col, lw=1.6), zorder=8)
        if txt:
            pl.tag(txt, ((pos(t0) + pos(t1)) / 2, (y0 + y1) / 2), prefer='up', color=col, fs=tagfs)
    if badge:
        ax.text(0.985, 0.95, badge[0], transform=ax.transAxes, color=badge[1], fontsize=11, fontweight='bold', ha='right',
                va='top', bbox=dict(boxstyle='round,pad=0.35', fc=BG, ec=badge[1], lw=1.2), zorder=10)
    if note:
        ax.text(0.005, 0.965, note, transform=ax.transAxes, color=SLATE, fontsize=8, va='top', ha='left', zorder=10)
    # x ticks
    tgt = av if hv else ax
    n = 7; ticks = list(range(0, nb, max(1, nb // n)))
    tgt.set_xticks(ticks); tgt.set_xticklabels([x.index[i].strftime(xfmt) for i in ticks])
    fig.subplots_adjust(left=0.02, right=0.93, top=0.94, bottom=0.06)
    fig.savefig((out or HERE) + fname, facecolor=BG); plt.close(fig)
    if pl.warn: print('WARN overlap', fname, pl.warn)
    return evpos
