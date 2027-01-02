"""Shared chart kit for chapters 15-17 (indicators, intraday, swing).
Data: research/course/data_pack only. Style = course spec (dark navy, teal/coral candles, gold labels)."""
import os, json
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib import gridspec

DP = '/home/claude/trade-data/research/course/data_pack/'
BG = '#0F1B2D'; GRID = '#22324A'; UP = '#2EC4A6'; DN = '#F2545B'; TXT = '#DCE6F2'; GOLD = '#F4B942'
BLUE = '#4FA3FF'; PURP = '#B39DFF'; GREY = '#8A94A6'; CYAN = '#5FD3F3'; WHITE = '#FFFFFF'
FS = 11  # annotation font size (spec: >= 11 pt)

_cache = {}
def load(name):
    if name not in _cache:
        if name in ('NIFTY_FUT_5M', 'BANKNIFTY_FUT_5M_v'):
            # v2 re-run: near-month FUT 5M from the contract-labelled stored files (v2/lib/f_futclean.py), a superset of the
            # old data_pack files; the unlabelled v2/data/*_merged.csv mixes contracts and is not used
            import sys as _s; _s.path.insert(0, '/home/claude/trade-data/research/course/v2/lib'); import f_futclean
            d = f_futclean.near_month(name.split('_')[0])[0].copy()
        else:
            d = pd.read_csv(DP + name + '.csv', parse_dates=['timestamp']).set_index('timestamp')
        if d.index[0].hour != 0:  # intraday: regular session only
            t = d.index.time
            d = d[(t >= pd.Timestamp('09:15').time()) & (t <= pd.Timestamp('15:25').time())]
        _cache[name] = d
    return _cache[name].copy()

# ---------------- indicators ----------------
def ema(s, n): return s.ewm(span=n, adjust=False).mean()
def sma(s, n): return s.rolling(n).mean()
def rma(s, n): return s.ewm(alpha=1 / n, adjust=False).mean()
def rsi(c, n=14):
    d = c.diff(); up = rma(d.clip(lower=0), n); dn = rma((-d).clip(lower=0), n)
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))
def atr(df, n=14):
    pc = df.close.shift(1)
    tr = pd.concat([df.high - df.low, (df.high - pc).abs(), (df.low - pc).abs()], axis=1).max(axis=1)
    return rma(tr, n)
def macd(c, f=12, s=26, g=9):
    m = ema(c, f) - ema(c, s); sig = ema(m, g); return m, sig, m - sig
def boll(c, n=20, k=2):
    m = sma(c, n); sd = c.rolling(n).std(ddof=0); return m, m + k * sd, m - k * sd
def stoch(df, n=14, sk=3, sd=3):
    ll = df.low.rolling(n).min(); hh = df.high.rolling(n).max()
    k = 100 * (df.close - ll) / (hh - ll); k = k.rolling(sk).mean(); return k, k.rolling(sd).mean()
def adx(df, n=14):
    up = df.high.diff(); dn = -df.low.diff()
    pdm = np.where((up > dn) & (up > 0), up, 0.0); mdm = np.where((dn > up) & (dn > 0), dn, 0.0)
    pc = df.close.shift(1)
    tr = pd.concat([df.high - df.low, (df.high - pc).abs(), (df.low - pc).abs()], axis=1).max(axis=1)
    atr_ = rma(tr, n)
    pdi = 100 * rma(pd.Series(pdm, index=df.index), n) / atr_
    mdi = 100 * rma(pd.Series(mdm, index=df.index), n) / atr_
    dx = 100 * (pdi - mdi).abs() / (pdi + mdi)
    return pdi, mdi, rma(dx, n)
def vwap(df):
    tp = (df.high + df.low + df.close) / 3; day = df.index.date
    pv = (tp * df.volume).groupby(day).cumsum(); vv = df.volume.groupby(day).cumsum()
    return pv / vv

def pivots(df, k=3):
    """confirmed swing highs / lows: index positions (fractal with k bars each side)."""
    h, l = df.high.values, df.low.values; ph, pl = [], []
    for i in range(k, len(df) - k):
        if h[i] == max(h[i - k:i + k + 1]): ph.append(i)
        if l[i] == min(l[i - k:i + k + 1]): pl.append(i)
    return ph, pl

def zigzag(df, thr):
    """swing points where reversal >= thr (array or scalar in price units). returns list of (i, price, 'H'/'L')."""
    h, l = df.high.values, df.low.values; thr = np.broadcast_to(np.asarray(thr, float), (len(df),))
    pts = []; trend = 0; hi_i = lo_i = 0
    for i in range(1, len(df)):
        if trend >= 0:
            if h[i] >= h[hi_i]: hi_i = i
            if trend == 0 and l[i] <= l[lo_i]: lo_i = i
            if h[hi_i] - l[i] >= thr[i] and (trend == 1 or hi_i > lo_i):
                if trend == 0 and pts == []: pts.append((lo_i, l[lo_i], 'L'))
                pts.append((hi_i, h[hi_i], 'H')); trend = -1; lo_i = i; continue
        if trend <= 0:
            if l[i] <= l[lo_i]: lo_i = i
            if trend == 0 and h[i] >= h[hi_i]: hi_i = i
            if h[i] - l[lo_i] >= thr[i] and (trend == -1 or lo_i > hi_i):
                if trend == 0 and pts == []: pts.append((hi_i, h[hi_i], 'H'))
                pts.append((lo_i, l[lo_i], 'L')); trend = 1; hi_i = i
    return pts

# ---------------- drawing ----------------
def style(ax, right=True):
    ax.set_facecolor(BG); ax.grid(color=GRID, lw=0.6)
    ax.tick_params(colors=TXT, labelsize=8.5)
    for s in ax.spines.values(): s.set_color(GRID)
    if right: ax.yaxis.tick_right()

def newfig(title, panels=(), ratios=None, h=6.2):
    """panels: names of sub panels below the price panel. returns fig, ax, [sub axes]"""
    fig = plt.figure(figsize=(11, h), dpi=170); fig.patch.set_facecolor(BG)
    n = 1 + len(panels); ratios = ratios or ([3.2] + [1] * len(panels))
    gs = gridspec.GridSpec(n, 1, height_ratios=ratios, hspace=0.06, figure=fig)
    ax = fig.add_subplot(gs[0]); style(ax); subs = []
    for k in range(len(panels)):
        a = fig.add_subplot(gs[k + 1], sharex=ax); style(a); subs.append(a)
        a.text(0.004, 0.93, panels[k], transform=a.transAxes, color=TXT, fontsize=9.5, fontweight='bold', va='top', ha='left',
               bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=GRID, lw=0.6), zorder=20)
    ax.set_title(title, color=TXT, fontsize=12.5, loc='left', fontweight='bold')
    for a in ([ax] + subs[:-1] if subs else []): plt.setp(a.get_xticklabels(), visible=False)
    return fig, ax, subs

def candles(ax, d, x0=0, w=0.64, lw=1.0):
    for i, (o, h, l, c) in enumerate(d[['open', 'high', 'low', 'close']].values):
        col = UP if c >= o else DN; x = x0 + i
        ax.plot([x, x], [l, h], color=col, lw=lw, zorder=3)
        ax.add_patch(Rectangle((x - w / 2, min(o, c)), w, max(abs(c - o), (h - l) * 0.012 + 1e-9), color=col, zorder=4))
    ax.set_xlim(x0 - 1, x0 + len(d) + 0.5)

def xt(ax, d, fmt=None, n=7):
    if fmt is None:
        fmt = '%d %b %y' if d.index[0].hour == 0 else '%d %b %H:%M'
    ticks = list(range(0, len(d), max(1, len(d) // n)))
    ax.set_xticks(ticks); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])

def day_seps(ax, d, sub=()):
    """faint vertical line at each new session (intraday)."""
    days = pd.Series(d.index.date)
    for i in range(1, len(d)):
        if days[i] != days[i - 1]:
            for a in [ax, *sub]: a.axvline(i - 0.5, color='#3A4A66', lw=0.9, ls=':', zorder=1)

def yfit(ax, d, extra=(), pad=0.06):
    lo = min(d.low.min(), *[np.nanmin(e) for e in extra]) if extra else d.low.min()
    hi = max(d.high.max(), *[np.nanmax(e) for e in extra]) if extra else d.high.max()
    r = hi - lo; ax.set_ylim(lo - pad * r, hi + pad * r)

def tag(ax, txt, xy, xytext, color=GOLD, fs=FS, ha='center'):
    return ax.annotate(txt, xy, xytext, color=color, fontsize=fs, fontweight='bold', ha=ha, va='center',
                       arrowprops=dict(arrowstyle='-', color=color, lw=0.9, shrinkA=0, shrinkB=2), zorder=12,
                       bbox=dict(boxstyle='round,pad=0.28', fc=BG, ec=color, lw=0.9))

def note(ax, txt, x=0.012, y=0.04, color=TXT, fs=10, ha='left', va='bottom', ec=GRID):
    """corner info box in axes coords."""
    return ax.text(x, y, txt, transform=ax.transAxes, color=color, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=15,
                   bbox=dict(boxstyle='round,pad=0.35', fc=BG, ec=ec, lw=0.8))

def legend(ax, items, loc='upper left', fs=9.5):
    from matplotlib.lines import Line2D
    hs = [Line2D([0], [0], color=c, lw=2, ls=ls) for _, c, ls in items]
    lg = ax.legend(hs, [t for t, _, _ in items], loc=loc, fontsize=fs, facecolor=BG, edgecolor=GRID, labelcolor=TXT, framealpha=0.95)
    lg.set_zorder(16); return lg

def circle(ax, x, y, color=GOLD, s=260):
    ax.scatter([x], [y], s=s, facecolors='none', edgecolors=color, linewidths=2.0, zorder=11)

def hline(ax, y, x0, x1, color, ls='-', lw=1.3, alpha=1):
    ax.plot([x0, x1], [y, y], color=color, ls=ls, lw=lw, alpha=alpha, zorder=2)

def zonebox(ax, xs, xe, a, b, side, alpha=0.18, lines=True):
    col = UP if side == 'demand' else DN; lo, hi = sorted([a, b])
    ax.add_patch(Rectangle((xs, lo), xe - xs, hi - lo, color=col, alpha=alpha, zorder=1))
    if lines:
        ax.plot([xs, xe], [hi, hi], color=col, lw=1.2, zorder=2); ax.plot([xs, xe], [lo, lo], color=col, lw=1.0, ls='--', zorder=2)

def rsi_panel(a, r, lo=30, hi=70):
    a.plot(range(len(r)), r.values, color=GOLD, lw=1.3, zorder=3)
    for v in (lo, hi): a.axhline(v, color=GREY, lw=0.8, ls='--')
    a.set_ylim(5, 95); a.set_yticks([lo, hi])

def save(fig, path):
    fig.subplots_adjust(left=0.035, right=0.925, top=0.93, bottom=0.07)
    fig.savefig(path, facecolor=BG); plt.close(fig)

class Auto:
    """greedy label placer on the price axis: avoids candles and earlier labels."""
    def __init__(s, fig, ax, d):
        s.fig, s.ax = fig, ax; fig.canvas.draw(); s.r = fig.canvas.get_renderer(); s.boxes = []; s.cb = []
        for i, (h, l) in enumerate(d[['high', 'low']].values):
            p = ax.transData.transform([(i - 0.45, l), (i + 0.45, h)]); s.cb.append((p[0][0], p[0][1], p[1][0], p[1][1]))
        if hasattr(ax, '_ext'):
            y0, y1 = ax.get_ylim(); s.block(ax._ext, y0, ax.get_xlim()[1], y1)
    def block(s, x0, y0, x1, y1):
        p = s.ax.transData.transform([(x0, y0), (x1, y1)]); s.boxes.append((min(p[0][0], p[1][0]), min(p[0][1], p[1][1]), max(p[0][0], p[1][0]), max(p[0][1], p[1][1])))
    def _hit(s, bb):
        for a in s.cb + s.boxes:
            if not (bb[2] < a[0] or bb[0] > a[2] or bb[3] < a[1] or bb[1] > a[3]): return True
        return False
    def tag(s, txt, anchor, prefer='up', color=GOLD, fs=FS, levels=(0.08, 0.13, 0.18, 0.24, 0.30, 0.37), dxs=(0, -3, 3, -6, 6, -9, 9, -13, 13, -18, 18)):
        ax = s.ax; y0, y1 = ax.get_ylim(); yr = y1 - y0; x0, x1 = ax.get_xlim()
        for sd in ([1, -1] if prefer == 'up' else [-1, 1]):
            for lv in levels:
                for dx in dxs:
                    xy = (anchor[0] + dx, anchor[1] + sd * lv * yr)
                    if not (x0 < xy[0] < x1 and y0 < xy[1] < y1): continue
                    t = tag(ax, txt, anchor, xy, color, fs)
                    t.update_positions(s.r); bb = matplotlib.text.Text.get_window_extent(t, s.r); bb = (bb.x0 - 8, bb.y0 - 7, bb.x1 + 8, bb.y1 + 7)
                    ab = ax.get_window_extent()
                    inside = bb[0] > ab.x0 + 2 and bb[2] < ab.x1 - 2 and bb[1] > ab.y0 + 2 and bb[3] < ab.y1 - 2
                    if inside and not s._hit(bb):
                        s.boxes.append(bb); return t
                    t.remove()
        t = tag(ax, txt, anchor, (anchor[0], anchor[1] + (0.3 if prefer == 'up' else -0.3) * yr), color, fs)
        print('WARN label not placed cleanly:', txt); return t

def write_manifest(path, items):
    json.dump(items, open(path, 'w'), ensure_ascii=False, indent=1)
