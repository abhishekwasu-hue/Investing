"""Ch04 chart renderer: candles + swing path + HH/HL labels + BOS / CHoCH / failed-break / range marks."""
from detect4 import *
OUTD = '/home/claude/trade-data/research/course/ch04_Market_Structure/charts/'
LABCOL = {'HH': UP, 'HL': UP, 'LH': DN, 'LL': DN, 'EH': GOLD, 'EL': GOLD, 'H': TXT, 'L': TXT}


def kfor(tf): return 2.0 if tf in ('W', 'D') else 2.5


def struct_chart(sym, tf, a, b, title, fname, marks=(), k=None, path=True, labels=True, pad=0.16, right=0.82,
                 piv=None, ev=None, show_ev=None, labmap=None, extra=None):
    df = load(sym, tf); k = k or kfor(tf)
    if piv is None: piv, ev = events(df, k)
    d = df.iloc[a:b]; nb = len(d)
    fig, ax = base(d, f"{sym} · {TFN[tf]} · {title}", pad=pad, tf=tf, right=right)
    P = [p for p in piv if a <= p['i'] < b]
    pl = Placer(fig, ax, d, 0)
    if path and len(P) > 1:
        ax.plot([p['i'] - a for p in P], [p['p'] for p in P], color=WHITE, lw=1.0, alpha=0.55, zorder=5)
    if labels:
        for p in P:
            lb = labmap(p) if labmap else p['lab']
            if not lb: continue
            t = plab(ax, p['i'] - a, p['p'], lb, p['t'] == 'H', LABCOL.get(p['lab'], TXT) if not labmap else (UP if p['t'] == 'L' else DN))
            pl.reg(t)
    rx = []
    for m in marks:
        kind = m[0]
        if kind in ('bos', 'choch', 'fail'):
            e = m[1]; txt = m[2] if len(m) > 2 else None
            lv = e['lvl']; x0 = lv['i'] - a; xb = e['i'] - a
            col = GOLD if kind == 'bos' else (VIOLET if kind == 'choch' else WHITE)
            hline(ax, x0, xb + 0.4, lv['p'], col, ls='--', lw=1.4)
            yb = df.close.values[e['i']]
            circle(ax, xb, yb, col)
            pl.add_box(xb - 0.6, yb, 20, 20)
            up = e['kind'].endswith('_up')
            pl.tag(txt or kind.upper(), (xb, yb), 'up' if up else 'down', color=col, fs=FS,
                   levels=(0.08, 0.12, 0.16, 0.2, 0.25, 0.3), dxs=(0, -2, 2, -4, 4, -6, 6, -8, 8))
        elif kind == 'range':
            r = m[1]; x0, x1 = r['s'] - a - 0.5, r['e'] - a + 0.5
            band(ax, x0, x1, r['bot'], r['top'], GOLD, 0.10)
            hline(ax, x0, x1, r['top'], DN, lw=1.5); hline(ax, x0, x1, r['bot'], UP, lw=1.5)
            rx.append((r['top'], f"Range top {fm(r['top'])}", DN)); rx.append((r['bot'], f"Range bottom {fm(r['bot'])}", UP))
        elif kind == 'level':           # ('level', x0, x1, y, label, col)
            _, x0, x1, y, lab, col = m
            hline(ax, x0 - a, x1 - a, y, col, ls='--'); rx.append((y, lab, col))
        elif kind == 'tag':             # ('tag', i, y, text, prefer, col)
            _, i, y, s, pref, col = m
            circle(ax, i - a, y, col) if len(m) < 7 or m[6] else None
            pl.add_box(i - a - 0.6, y, 20, 20)
            pl.tag(s, (i - a, y), pref, color=col, fs=FS, levels=(0.08, 0.12, 0.16, 0.2, 0.25, 0.3),
                   dxs=(0, -2, 2, -4, 4, -6, 6, -8, 8, -10, 10))
        elif kind == 'seg':             # ('seg', i0, y0, i1, y1, col, label)
            _, i0, y0, i1, y1, col, lab = m
            ax.plot([i0 - a, i1 - a], [y0, y1], color=col, lw=1.8, zorder=6)
            if lab: rx.append((y1, lab, col))
        elif kind == 'bandy':           # ('bandy', y0, y1, col, label)
            _, y0, y1, col, lab = m
            band(ax, -1, nb + 0.5, y0, y1, col, 0.13)
            if lab: rx.append(((y0 + y1) / 2, lab, col))
    if extra: extra(fig, ax, pl, P)
    if rx: margin_labels(ax, nb - 0.2, nb + 1.2, rx, fs=FS, gapf=0.085, pl=pl)
    if pl.warn: print('WARN', fname, pl.warn)
    save_to(fig, OUTD + fname)
    return P
