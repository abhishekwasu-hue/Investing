"""Ch05 renderer: candles + levels / zones / touches / trend lines / moving averages."""
from detect5 import *
OUTD = '/home/claude/trade-data/research/course/v2/ch07_Price_Action_Patterns/charts/'
LV = (0.07, 0.11, 0.15, 0.19, 0.24, 0.29)
DX = (0, -2, 2, -4, 4, -6, 6, -8, 8, -11, 11)


def level_chart(sym, tf, a, b, title, fname, items=(), pad=0.14, right=0.80, ylim=None, outd=None):
    df = load(sym, tf); d = df.iloc[a:b]; nb = len(d)
    fig, ax = base(d, f"{sym} · {TFN[tf]} · {title}", pad=pad, tf=tf, right=right, ylim=ylim)
    pl = Placer(fig, ax, d, 0); rx = []
    for it in items:
        k = it[0]
        if k == 'lvl':      # ('lvl', y, x0abs, x1abs, label, col, tol)
            _, y, x0, x1, lab, col, tol = it
            x0 = max(-1, x0 - a); x1 = min(nb + 0.5, x1 - a)
            if tol: band(ax, x0, x1, y - tol, y + tol, col, 0.15)
            hline(ax, x0, x1, y, col, lw=1.5)
            if lab: rx.append((y, lab, col))
        elif k == 'dash':
            _, y, x0, x1, col = it; hline(ax, max(-1, x0 - a), min(nb + 0.5, x1 - a), y, col, ls='--', lw=1.2)
        elif k == 'touch':  # ('touch', iabs, y, col)
            _, i, y, col = it; circle(ax, i - a, y, col, s=200); pl.add_box(i - a - 0.5, y, 18, 18)
        elif k == 'tag':    # ('tag', iabs, y, text, prefer, col)
            _, i, y, s, pref, col = it
            pl.tag(s, (i - a, y), pref, color=col, fs=FS, levels=LV, dxs=DX)
        elif k == 'line':   # ('line', i0abs, y0, i1abs, y1, col, label)
            _, i0, y0, i1, y1, col, lab = it
            ax.plot([i0 - a, i1 - a], [y0, y1], color=col, lw=1.7, zorder=6)
            yl0, yl1 = ax.get_ylim(); yy = min(max(y1, yl0 + 0.05 * (yl1 - yl0)), yl1 - 0.05 * (yl1 - yl0))
            if lab: rx.append((yy, lab, col))
        elif k == 'sma':    # ('sma', n, col, label)
            _, n, col, lab = it
            s = df.close.rolling(n).mean().iloc[a:b].values
            ax.plot(range(nb), s, color=col, lw=1.8, zorder=5)
            if lab: rx.append((s[-1], lab, col))
        elif k == 'rect':   # ('rect', i0abs, i1abs, y0, y1, col, label)
            _, i0, i1, y0, y1, col, lab = it
            band(ax, i0 - a - 0.5, i1 - a + 0.5, y0, y1, col, 0.20)
            ax.add_patch(Rectangle((i0 - a - 0.5, min(y0, y1)), i1 - i0 + 1, abs(y1 - y0), fill=False, ec=col, lw=1.2, zorder=2))
            if lab: rx.append(((y0 + y1) / 2, lab, col))
        elif k == 'path':   # ('path', [(iabs, y), ...], col)
            _, pts, col = it
            ax.plot([p[0] - a for p in pts], [p[1] for p in pts], color=col, lw=1.1, alpha=0.6, zorder=5)
        elif k == 'plab':   # ('plab', iabs, y, text, up, col)
            _, i, y, s, up, col = it
            pl.reg(plab(ax, i - a, y, s, up, col))
        elif k == 'hband':  # ('hband', y0, y1, col, label)
            _, y0, y1, col, lab = it; band(ax, -1, nb + 0.5, y0, y1, col, 0.12)
            if lab: rx.append(((y0 + y1) / 2, lab, col))
    if rx: margin_labels(ax, nb - 0.2, nb + 1.2, rx, fs=FS, gapf=0.085, pl=pl)
    if pl.warn: print('WARN', fname, pl.warn)
    save_to(fig, (outd or OUTD) + fname)
