"""Generic real-data Fibonacci chart: swing A->B, retracement levels, pullback C, optional extension levels and outcome."""
from fiblib import *
import json

TFN = {'D': 'Daily', 'W': 'Weekly', '15M': '15 Min', '5M': '5 Min', '1H': '1 Hour'}
FILES = {('NIFTY', 'D'): 'NIFTY_D.csv', ('NIFTY', 'W'): 'NIFTY_W.csv', ('NIFTY', '15M'): 'NIFTY_15M.csv', ('NIFTY', '5M'): 'NIFTY_5M.csv',
         ('BANKNIFTY', 'D'): 'BANKNIFTY_D.csv', ('BANKNIFTY', 'W'): 'BANKNIFTY_W.csv', ('BANKNIFTY', '1H'): 'BANKNIFTY_1H.csv', ('BANKNIFTY', '15M'): 'BANKNIFTY_15M.csv'}
SW = json.load(open(HERE + 'swings.json'))
_cache = {}


def data(sym, tf):
    k = (sym, tf)
    if k not in _cache: _cache[k] = load_csv(FILES[k])
    return _cache[k]


def find(sym, tf, A):
    for x in SW:
        if x['sym'] == sym and x['tf'] == tf and x['A'].startswith(A): return x
    raise KeyError((sym, tf, A))


def fmtx(tf):
    return {'D': '%d %b %y', 'W': '%b %y', '15M': '%d %b %H:%M', '5M': '%d %b %H:%M', '1H': '%d %b %H:%M'}[tf]


def fibchart(path, sw, title, ext=True, pre=12, post=None, show_c=True, c_text=None, extra=None, ret=(0.0, 0.382, 0.5, 0.618, 0.786, 1.0),
             exts=(1.272, 1.618), outcome_text=None, end_pos=None, fs=8.5):
    d = data(sw['sym'], sw['tf']); a, b, c = sw['a'], sw['b'], sw['c']; ia, ib, ic = sw['ia'], sw['ib'], sw['ic']
    up = b > a
    ie = d.index.get_indexer([pd.Timestamp(sw['end'])])[0] if sw['end'] else ic + 10
    if end_pos is None:
        # extend to where the extension was reached or the swing broke, plus a little
        stop = ie
        if ext and sw['res'] == 'resumed':
            tgt = a + max(exts) * (b - a)
            for m in range(ic + 1, min(len(d), ic + 6 * (ic - ia + 5))):
                if (up and d.high.iloc[m] >= tgt) or (not up and d.low.iloc[m] <= tgt) or (up and d.low.iloc[m] < c) or (not up and d.high.iloc[m] > c):
                    stop = m; break
            else:
                stop = max(ie, ic + (ib - ia))
        end_pos = min(len(d) - 1, stop + max(4, (ib - ia) // 3) if post is None else stop + post)
    s0 = max(0, ia - pre); x = d.iloc[s0:end_pos + 1]; nb = len(x)
    fig, ax = figax(title)
    candles(ax, x, 0, w=0.62 if nb < 120 else 0.5, lw=1.0 if nb < 120 else 0.7)
    style(ax)
    lv = list(ret) + (list(exts) if ext else [])
    ys = [a + (b - a) * (1 - r) if r <= 1 else a + r * (b - a) for r in ret] + ([a + r * (b - a) for r in exts] if ext else [])
    lo = min(list(x.low) + ys); hi = max(list(x.high) + ys); r_ = hi - lo
    ax.set_ylim(lo - 0.08 * r_, hi + 0.08 * r_)
    margin = max(6, int(0.2 * nb) + 3); ax.set_xlim(-1, nb + margin)
    pa, pb, pc = ia - s0, ib - s0, ic - s0
    items = []
    for r in ret:
        y = b - (b - a) * r; col = LCOL.get(r, TXT)
        ax.plot([pa, nb - 0.5], [y, y], color=col, lw=1.0 if r not in (0.0, 1.0) else 0.8, ls='-' if r not in (0.0, 1.0) else ':', zorder=2, alpha=0.95)
        items.append((y, f'{r*100:.1f}%  {y:,.0f}', col))
    if ext:
        for r in exts:
            y = a + r * (b - a); col = LCOL.get(r, TXT)
            ax.plot([pc, nb - 0.5], [y, y], color=col, lw=1.0, ls='--', zorder=2)
            items.append((y, f'Ext {r*100:.1f}%  {y:,.0f}', col))
    ax.plot([pa, pb], [a, b], color=BLUE, lw=1.4, ls='-', alpha=0.8, zorder=5)
    pl = Placer(fig, ax, x, 0)
    margin_labels(ax, nb - 0.5, nb + 0.4, items, fs=fs, gapf=0.055, pl=pl)
    WL = dict(levels=(0.05, 0.08, 0.12, 0.17, 0.22, 0.27), dxs=(0, -2, 2, -4, 4, -7, 7, -10, 10))
    pl.tag(f'A {a:,.0f}', (pa, a), prefer='down' if up else 'up', color=BLUE, fs=9, **WL)
    pl.tag(f'B {b:,.0f}', (pb, b), prefer='up' if up else 'down', color=BLUE, fs=9, **WL)
    if show_c:
        dep = sw['depth'] * 100
        pl.tag(c_text or f'C: pullback ended at {dep:.0f}% depth', (pc, c), prefer='down' if up else 'up', color=GOLD, fs=9)
        ax.add_patch(matplotlib.patches.Ellipse((pc, c), 1.8 if nb < 120 else 3, 0.035 * r_, fill=False, ec=GOLD, lw=1.6, zorder=8))
    if outcome_text:
        k = min(nb - 1, outcome_text[0] - s0); yk = x.high.iloc[k] if outcome_text[2] == 'H' else x.low.iloc[k]
        col_ = outcome_text[3] if len(outcome_text) > 3 else UP
        nw = len(pl.warn)
        t_ = pl.tag(outcome_text[1], (k, yk), prefer='up' if outcome_text[2] == 'H' else 'down', color=col_, fs=9,
                    levels=(0.07, 0.12, 0.17, 0.22, 0.27, 0.33, 0.4), dxs=(0, -2, 2, -4, 4, -7, 7, -10, 10, -14, 14))
        if len(pl.warn) > nw:   # no free spot: put it in the margin area to the right
            t_.remove(); pl.warn.pop()
            y0_, y1_ = ax.get_ylim(); yy = y0_ + 0.06 * (y1_ - y0_) if outcome_text[2] == 'L' else y1_ - 0.06 * (y1_ - y0_)
            ax.annotate(outcome_text[1], (k, yk), (nb + 0.4, yy), color=col_, fontsize=9, fontweight='bold', ha='left', va='center', zorder=9,
                        arrowprops=dict(arrowstyle='-', color=col_, lw=0.8), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col_, lw=0.8), annotation_clip=False)
    if extra: extra(fig, ax, x, s0, pl)
    xticks(ax, x, fmtx(sw['tf']), 6)
    fig.subplots_adjust(left=0.02, right=0.93, top=0.94, bottom=0.06)
    save(fig, path)
    if pl.warn: print('WARN', path, pl.warn)
    return dict(stop=str(d.index[min(end_pos, len(d) - 1)]))
