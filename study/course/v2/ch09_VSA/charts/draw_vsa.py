"""Draw a VSA example: futures price candles + volume panel (signal bar gold), reason box, outcome tag."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch09_VSA/charts')
from scan_vsa import *

TFN = {'NIFTY_FUT_D': ('NIFTY FUT', 'Daily'), 'NIFTY_FUT_5M': ('NIFTY FUT', '5 Min'), 'BANKNIFTY_FUT_5M_v': ('BANKNIFTY FUT', '5 Min')}
_D = {}
def data(ds):
    if ds not in _D: _D[ds] = classify(load(ds))
    return _D[ds]

def reason(r):
    sp = 'narrow' if r.rs < 0.8 else ('wide' if r.rs >= 1.2 else 'average')
    vv = 'low' if r.rv < 0.8 else ('high' if r.rv >= 1.2 else 'average')
    cl = 'low' if r.cp < 0.34 else ('high' if r.cp > 0.66 else 'middle')
    return f"Spread {r.rs:.1f}x ({sp}) · Volume {r.rv:.1f}x ({vv}) · Close {cl}"

def draw(c, path, what=None, pre=30, post=14, marks=None, show_outcome=True, reason_box=True, title=None):
    """c: candidate dict (ds, i, sig, bull, outcome, kres). marks: extra [(i, label, color, prefer)]"""
    d = data(c['ds']); i = c['i']
    a = max(0, i - pre); b = min(len(d), i + post + 1)
    if c.get('kres') and c['kres'] + 3 > b: b = min(len(d), c['kres'] + 4)
    w = d.iloc[a:b]
    sym, tf = TFN[c['ds']]
    fig, ax, av = newfig(title or f"{sym} · {tf} · {what or c['sig']}", vol=True)
    candles(ax, w); hl = [i - a] + [m[0] - a for m in (marks or []) if m[0] - a >= 0 and m[0] - a < len(w)]
    volbars(av, w, hi=hl)
    lo, hi = w.low.min(), w.high.max(); pad = (hi - lo) * 0.12
    ax.set_ylim(lo - pad * 1.6, hi + pad * 1.4); ax.set_xlim(-1, len(w) + 1)
    xt(av, w); fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.07)
    pl = Placer(fig, ax, w)
    x = i - a; r = d.iloc[i]
    col = UP if c['bull'] else DN
    circle(ax, x, r.high if not c['bull'] else r.low, 9)
    pl.tag(c['sig'], (x, r.high if not c['bull'] else r.low), prefer='up' if not c['bull'] else 'down', color=GOLD, fs=10.5)
    for (j, lab, cc, pr) in (marks or []):
        if a <= j < b:
            rj = d.iloc[j]; y = rj.high if pr == 'up' else rj.low
            circle(ax, j - a, y, 8); pl.tag(lab, (j - a, y), prefer=pr, color=cc)
    if show_outcome and c.get('kres') and a <= c['kres'] < b:
        k = c['kres']; ok = c['outcome'] == 'held'; rk = d.iloc[k]
        if ok: txt = 'Confirmed: price moved 1 ATR' ; yv = rk.high if c['bull'] else rk.low; pr = 'up' if c['bull'] else 'down'; cc = UP if c['bull'] else DN
        else: txt = 'Failed: close beyond signal bar'; yv = rk.close; pr = 'down' if c['bull'] else 'up'; cc = DN if c['bull'] else UP
        pl.tag(txt, (k - a, yv), prefer=pr, color=GOLD if ok else MUTE)
    if reason_box:
        ax.text(0.01, 0.035, reason(r), transform=ax.transAxes, color=TXT, fontsize=9.5, fontweight='bold', va='bottom', ha='left', zorder=11,
                bbox=dict(boxstyle='round,pad=0.35', fc=BG, ec=GOLD, lw=0.9))
    save(fig, path)
    return pl.warn
