"""Shared chart style + option maths for course chapters 18-20 (same look as research/course/lib.py)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np, pandas as pd
from math import log, sqrt, exp
from scipy.stats import norm

BG = '#0F1B2D'; GRID = '#22324A'; UP = '#2EC4A6'; DN = '#F2545B'; TXT = '#DCE6F2'; GOLD = '#F4B942'
BLUE = '#3D7BFD'; VIO = '#9B87FF'; SLATE = '#8A94A6'
BHAV = '/home/claude/trade-data/nse_fo_bhavcopy/NIFTY/'
PACK = '/home/claude/trade-data/research/course/data_pack/'
SCR = '/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/b2_D/'  # v2 agent D cache (own scratchpad)
plt.rcParams.update({'font.size': 11, 'axes.labelcolor': TXT, 'xtick.color': TXT, 'ytick.color': TXT})


def newfig(title, h=6.2, ncols=1, nrows=1, **kw):
    fig, ax = plt.subplots(nrows, ncols, figsize=(11, h), dpi=170, **kw)
    fig.patch.set_facecolor(BG)
    axs = np.atleast_1d(ax).ravel()
    for a in axs:
        a.set_facecolor(BG)
    fig.suptitle(title, color=TXT, fontsize=13, fontweight='bold', x=0.012, ha='left', y=0.985)
    return fig, ax


def style(ax, right=True, fs=10):
    ax.grid(color=GRID, lw=0.6); ax.tick_params(colors=TXT, labelsize=fs)
    for s in ax.spines.values():
        s.set_color(GRID)
    if right:
        ax.yaxis.tick_right(); ax.yaxis.set_label_position('right')


def box(ax, x, y, txt, color=GOLD, fs=11, ha='center', va='center', tc=None, **kw):
    return ax.text(x, y, txt, color=tc or color, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=10,
                   bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=color, lw=0.9), **kw)


def tag(ax, txt, xy, xytext, color=GOLD, fs=11, ha='center'):
    return ax.annotate(txt, xy, xytext, color=color, fontsize=fs, fontweight='bold', ha=ha, va='center',
                       arrowprops=dict(arrowstyle='-', color=color, lw=0.9, shrinkA=0, shrinkB=2), zorder=10,
                       bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=color, lw=0.9))


def candles(ax, d, x0=0, w=0.66, lw=1.0):
    for i, (o, h, l, c) in enumerate(d[['open', 'high', 'low', 'close']].values):
        col = UP if c >= o else DN; x = x0 + i
        ax.plot([x, x], [l, h], color=col, lw=lw, zorder=3)
        ax.add_patch(Rectangle((x - w / 2, min(o, c)), w, max(abs(c - o), (h - l) * 0.012), color=col, zorder=4))


def xt(ax, idx, n=7, fmt='%d %b %y'):
    ticks = list(range(0, len(idx), max(1, len(idx) // n)))
    ax.set_xticks(ticks); ax.set_xticklabels([pd.Timestamp(idx[i]).strftime(fmt) for i in ticks])


def save(fig, path, tight=True):
    if tight:
        fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(path, facecolor=BG); plt.close(fig)


# ---------- option maths (Black-76 on the forward; r used only for discounting) ----------
R = 0.065

def b76(F, K, T, vol, cp):
    if T <= 0 or vol <= 0:
        return max(F - K, 0) if cp == 'CE' else max(K - F, 0)
    d1 = (log(F / K) + 0.5 * vol * vol * T) / (vol * sqrt(T)); d2 = d1 - vol * sqrt(T); df = exp(-R * T)
    return df * (F * norm.cdf(d1) - K * norm.cdf(d2)) if cp == 'CE' else df * (K * norm.cdf(-d2) - F * norm.cdf(-d1))


def greeks(F, K, T, vol, cp):
    d1 = (log(F / K) + 0.5 * vol * vol * T) / (vol * sqrt(T)); df = exp(-R * T)
    delta = df * (norm.cdf(d1) if cp == 'CE' else norm.cdf(d1) - 1)
    gamma = df * norm.pdf(d1) / (F * vol * sqrt(T))
    vega = df * F * norm.pdf(d1) * sqrt(T) / 100           # per 1 vol point
    theta = -(df * F * norm.pdf(d1) * vol / (2 * sqrt(T))) / 365  # per calendar day (approx)
    return delta, gamma, theta, vega


def iv(price, F, K, T, cp):
    intr = max(F - K, 0) if cp == 'CE' else max(K - F, 0)
    if T <= 0 or price <= intr * exp(-R * T) + 0.05:
        return np.nan
    lo, hi = 0.01, 3.0
    for _ in range(80):
        m = 0.5 * (lo + hi)
        if b76(F, K, T, m, cp) > price: hi = m
        else: lo = m
    return 0.5 * (lo + hi)


_B = None
def bhav():
    global _B
    if _B is None:
        import glob, os
        if os.path.exists(SCR + 'bhav_all.pkl'):
            d = pd.read_pickle(SCR + 'bhav_all.pkl')
        else:
            d = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(BHAV + '*.parquet'))])
            os.makedirs(SCR, exist_ok=True); d.to_pickle(SCR + 'bhav_all.pkl')
        d['date'] = pd.to_datetime(d.date); d['expiry'] = pd.to_datetime(d.expiry)
        _B = d
    return _B


def spot():
    return pd.read_csv(PACK + 'NIFTY_D.csv', parse_dates=['timestamp']).set_index('timestamp')


# ---------- v2 (agent D) helpers ----------
import json as _json, os as _os
GEN_MR = 'सर्वसामान्य माहिती (आपल्या ग्रंथालयाबाहेरची)'


def gen_tag(fig, txt='general information (outside our library)'):
    """Small grey tag at the bottom-right of a chart for MARK-GENERAL content."""
    fig.text(0.995, 0.006, txt, color=SLATE, fontsize=9, ha='right', va='bottom', style='italic')


def model_tag(fig, txt):
    fig.text(0.005, 0.006, txt, color=SLATE, fontsize=9, ha='left', va='bottom', style='italic')


class Facts:
    """Collects every number a v2 slide uses; written to charts/facts_v2.json."""
    def __init__(self, path):
        self.path = path
        self.d = _json.load(open(path)) if _os.path.exists(path) else {}

    def put(self, key, val, src):
        conv = lambda v: v.item() if isinstance(v, (np.floating, np.integer)) else (str(v) if isinstance(v, pd.Timestamp) else v)
        val = [conv(v) for v in val] if isinstance(val, (list, tuple, np.ndarray)) else conv(val)
        self.d[key] = {'value': val, 'source': src}

    def save(self):
        _json.dump(self.d, open(self.path, 'w'), ensure_ascii=False, indent=1, sort_keys=True, default=str)
