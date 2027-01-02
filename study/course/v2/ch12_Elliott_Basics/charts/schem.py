# Schematic (idealised) wave drawings in the course chart style.
from ewlib import *

def sfig(title, h=6.2, ncols=1, nrows=1, **kw):
    fig, axs = plt.subplots(nrows, ncols, figsize=(11, h), dpi=170, **kw); fig.patch.set_facecolor(BG)
    for ax in np.atleast_1d(axs).ravel():
        ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_color(GRID)
    fig.suptitle(title, color=TXT, fontsize=12.5, fontweight='bold', x=0.012, ha='left', y=0.975)
    return fig, axs

def legs(ax, pts, lw=2.4, cols=None, alpha=1):
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        c = cols[k] if cols else (UP if y1 > y0 else DN)
        ax.plot([x0, x1], [y0, y1], color=c, lw=lw, solid_capstyle='round', zorder=5, alpha=alpha)

def labs(ax, pts, labels, color=GOLD, fs=12, off=None, circle=True):
    ys = [p[1] for p in pts]; yr = (max(ys) - min(ys)) or 1; off = off or 0.07 * yr
    for k, (p, t) in enumerate(zip(pts, labels)):
        if not t: continue
        prev = pts[k - 1][1] if k > 0 else None; nxt = pts[k + 1][1] if k + 1 < len(pts) else None
        ref = [v for v in (prev, nxt) if v is not None]
        top = all(p[1] >= v for v in ref)
        ax.text(p[0], p[1] + (off if top else -off), t, color=color, fontsize=fs, fontweight='bold', ha='center', va='center', zorder=9,
                bbox=dict(boxstyle='circle,pad=0.2' if circle else 'round,pad=0.25', fc=BG, ec=color, lw=1.0))

def subdivide(p0, p1, kind, amp=0.18):
    """Return points of an idealised 5-wave ('5') or 3-wave ('3') subdivision from p0 to p1."""
    (x0, y0), (x1, y1) = p0, p1; dx, dy = x1 - x0, y1 - y0
    if kind == '5':
        fr = [(0, 0), (0.18, 0.30), (0.28, 0.18), (0.62, 0.78), (0.74, 0.62), (1, 1)]
    else:
        fr = [(0, 0), (0.42, 0.62), (0.6, 0.38), (1, 1)]
    return [(x0 + a * dx, y0 + b * dy) for a, b in fr]

def txt(ax, x, y, s, color=TXT, fs=10.5, ha='center', va='center', bold=True, box=False, ec=None):
    kw = dict(color=color, fontsize=fs, ha=ha, va=va, fontweight='bold' if bold else 'normal', zorder=10)
    if box: kw['bbox'] = dict(boxstyle='round,pad=0.3', fc=BG, ec=ec or color, lw=0.9)
    ax.text(x, y, s, **kw)
