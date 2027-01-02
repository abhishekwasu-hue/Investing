"""Draw one detected chart pattern (dict from scan_patterns) as a course chart."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch08_Chart_Patterns/charts')
from pa_common import *

SYM = lambda ds: ds.split('_')[0]
TFN = {'D': 'Daily', 'W': 'Weekly', '15M': '15 Min', '5M': '5 Min', '1H': '1 Hour'}
TF = lambda ds: TFN[ds.split('_')[-1]]
NAME = {'bull_flag': 'Bull flag', 'bear_flag': 'Bear flag', 'abcd': 'ABCD', 'rev_abcd': 'Reverse ABCD', 'double_top': 'Double top',
        'double_bottom': 'Double bottom', 'hs_top': 'Head & shoulders', 'inv_hs': 'Inverse head & shoulders', 'triangle': 'Triangle',
        'cup_handle': 'Cup & handle', 'gap': 'Gap'}

def span(c):
    k = c['kind']
    if k in ('bull_flag', 'bear_flag'): s = c['i0']
    elif k in ('abcd', 'rev_abcd'): s = c['i0']
    elif k in ('double_top', 'double_bottom'): s = c['a']
    elif k in ('hs_top', 'inv_hs'): s = c['i1']
    elif k == 'triangle': s = c['x0']
    elif k == 'cup_handle': s = c['r0']
    else: s = c['i']
    e = c.get('kres') or c.get('bo') or c.get('i')
    return s, e

def window(c, df, pre=None, post=None, maxn=130):
    s, e = span(c)
    L = e - s
    pre = pre if pre is not None else max(6, int(0.35 * L))
    post = post if post is not None else max(4, int(0.12 * L))
    a = max(0, s - pre); b = min(len(df), e + post + 1)
    if b - a > maxn: a = max(0, b - maxn) if (b - maxn) <= s - 3 else max(0, s - 4); b = min(len(df), a + maxn)
    return a, b

def draw(c, path, what=None, pre=None, post=None, maxn=130, note=None, show_outcome=True, cut=None, extra_levels=None):
    df = load(c['ds']); a, b = window(c, df, pre, post, maxn)
    if cut is not None: b = min(b, cut + 1)
    d = df.iloc[a:b]; X = lambda i: i - a
    k = c['kind']; up = c.get('up', True)
    what = what or NAME[k]
    fig, ax = newfig(f"{SYM(c['ds'])} · {TF(c['ds'])} · {what}")
    candles(ax, d)
    n = len(d); lo, hi = d.low.min(), d.high.max()
    lv = [v for v in [c.get('target'), c.get('stop')] if v is not None]
    ylo = min([lo] + lv); yhi = max([hi] + lv); pad = (yhi - ylo) * 0.1
    ax.set_ylim(ylo - pad, yhi + pad); ax.set_xlim(-1, n + max(10, n * 0.18))
    xt(ax, d); finish(fig)
    pl = Placer(fig, ax, d)
    levels = []   # (y, text, col)
    col_t = UP if up else DN
    bo = c.get('bo')
    def P(i, y): return (X(i), y)
    if k in ('bull_flag', 'bear_flag'):
        i0, i1 = c['i0'], c['i1']
        p0 = df.low.iloc[i0] if up else df.high.iloc[i0]; p1 = df.high.iloc[i1] if up else df.low.iloc[i1]
        seg(ax, P(i0, p0), P(i1, p1), GOLD, 2.2)
        fl, fh = c['flag_lo'], c['flag_hi']
        ax.add_patch(Rectangle((X(i1) + 0.5, fl), bo - i1 - 1, fh - fl, fc=BLUE, alpha=0.16, ec=BLUE, lw=1.2, zorder=2))
        pl.block(X(i1) + 0.5, fl, X(bo) - 0.5, fh)
        pl.tag('Pole', ((X(i0) + X(i1)) / 2, (p0 + p1) / 2), prefer='up' if not up else 'up')
        pl.tag('Flag', (X(i1) + (bo - i1) / 2, fh), prefer='up')
        levels += [(c['target'], f"Target {c['target']:,.0f}", col_t), (c['stop'], f"Stop {c['stop']:,.0f}", MUTE)]
        hline(ax, X(bo), n + 1, c['target'], col_t, '--', 1.2); hline(ax, X(i1), n + 1, c['stop'], MUTE, ':', 1.2)
    elif k in ('abcd', 'rev_abcd'):
        A_, B_, C_ = P(c['i0'], c['p0']), P(c['i1'], c['p1']), P(c['i2'], c['p2'])
        seg(ax, A_, B_, GOLD, 1.8); seg(ax, B_, C_, GOLD, 1.8)
        D_ = (X(c['kres']) if c['outcome'] == 'held' and c.get('kres') else X(bo) + (c['i1'] - c['i0']), c['target']); seg(ax, C_, D_, GOLD, 1.4, '--')
        for lab, pt, pr in (('A', A_, 'down' if up else 'up'), ('B', B_, 'up' if up else 'down'), ('C', C_, 'down' if up else 'up')):
            pl.tag(lab, pt, prefer=pr, levels=(0.06, 0.09, 0.12, 0.16))
        hline(ax, X(c['i1']), n + 1, c['p1'], MUTE, ':', 1.1)
        hline(ax, X(bo), n + 1, c['target'], col_t, '--', 1.2)
        levels += [(c['target'], f"D target {c['target']:,.0f}", col_t), (c['p1'], f"B {c['p1']:,.0f}", MUTE), (c['stop'], f"C stop {c['stop']:,.0f}", MUTE)]
    elif k in ('double_top', 'double_bottom'):
        for i_, p_ in ((c['a'], c['pa']), (c['c'], c['pc'])): circle(ax, X(i_), p_)
        hline(ax, X(c['a']), n + 1, c['pb'], BLUE, '-', 1.5)
        pl.block(X(c['a']) - 0.6, min(c['pa'], c['pc']) - (yhi - ylo) * 0.03, X(c['a']) + 0.6, max(c['pa'], c['pc']) + (yhi - ylo) * 0.03)
        t1 = 'Top 1' if not up else 'Bottom 1'; t2 = 'Top 2' if not up else 'Bottom 2'
        pl.tag(t1, P(c['a'], c['pa']), prefer='down' if up else 'up'); pl.tag(t2, P(c['c'], c['pc']), prefer='down' if up else 'up')
        hline(ax, X(bo), n + 1, c['target'], col_t, '--', 1.2)
        levels += [(c['pb'], f"Neckline {c['pb']:,.0f}", BLUE), (c['target'], f"Target {c['target']:,.0f}", col_t)]
    elif k in ('hs_top', 'inv_hs'):
        top = k == 'hs_top'
        neck = lambda i: c['v1'] + c['slope'] * (i - c['n1'])
        x_end = min(len(df) - 1, a + n - 1)
        seg(ax, P(c['n1'] - 3, neck(c['n1'] - 3)), P(x_end, neck(x_end)), BLUE, 1.6)
        for lab, i_, p_ in (('LS', c['i1'], c['s1']), ('Head', c['i2'], c['hd']), ('RS', c['i3'], c['s2'])):
            pl.tag(lab, P(i_, p_), prefer='up' if top else 'down', levels=(0.06, 0.09, 0.12, 0.16, 0.2))
        ax.annotate('', P(c['i2'], neck(c['i2'])), P(c['i2'], c['hd']), arrowprops=dict(arrowstyle='<->', color=GOLD, lw=1.2), zorder=7)
        hline(ax, X(bo), n + 1, c['target'], col_t, '--', 1.2)
        levels += [(neck(x_end), 'Neckline', BLUE), (c['target'], f"Target {c['target']:,.0f}", col_t), (c['s2'], f"Stop (RS) {c['s2']:,.0f}", MUTE)]
        hline(ax, X(c['i3']), n + 1, c['s2'], MUTE, ':', 1.1)
    elif k == 'triangle':
        hu = lambda i: c['hav'] + (c['hbv'] - c['hav']) / (c['hb'] - c['ha']) * (i - c['ha'])
        lu = lambda i: c['lav'] + (c['lbv'] - c['lav']) / (c['lb'] - c['la']) * (i - c['la'])
        xe = min(bo + 2, c['apex'])
        seg(ax, P(c['x0'], hu(c['x0'])), P(xe, hu(xe)), BLUE, 1.6); seg(ax, P(c['x0'], lu(c['x0'])), P(xe, lu(xe)), BLUE, 1.6)
        ax.annotate('', P(c['x0'], lu(c['x0'])), P(c['x0'], hu(c['x0'])), arrowprops=dict(arrowstyle='<->', color=GOLD, lw=1.2), zorder=7)
        pl.tag('Width', (X(c['x0']), (hu(c['x0']) + lu(c['x0'])) / 2), prefer='up')
        for q, lab in zip(c['piv'], 'abcd'):
            circle(ax, X(q[0]), q[1], 7)
        hline(ax, X(bo), n + 1, c['target'], col_t, '--', 1.2)
        levels += [(c['target'], f"Target {c['target']:,.0f}", col_t)]
    elif k == 'cup_handle':
        hline(ax, X(c['r0']), n + 1, max(c['R0'], c['R1']), BLUE, '-', 1.5)
        xs = np.linspace(c['r0'], c['r1'], 40); xm = c['b0']
        ys = [c['B0'] + (max(c['R0'], c['R1']) - c['B0']) * ((x - xm) / ((c['r1'] - xm) if x > xm else (xm - c['r0']))) ** 2 for x in xs]
        ax.plot([X(x) for x in xs], ys, color=GOLD, lw=1.6, ls='--', zorder=6)
        pl.tag('Cup', P(c['b0'], c['B0']), prefer='down')
        ax.add_patch(Rectangle((X(c['r1']), c['HL']), max(1, c['bo'] - c['r1']) - 0.5, c['R1'] - c['HL'], fc=BLUE, alpha=0.16, ec=BLUE, lw=1.2, zorder=2))
        pl.block(X(c['r1']), c['HL'], X(c['bo']) - 0.5, c['R1'])
        pl.tag('Handle', (X(c['r1']) + (c['bo'] - c['r1']) / 2, c['HL']), prefer='down')
        hline(ax, X(bo), n + 1, c['target'], col_t, '--', 1.2)
        levels += [(max(c['R0'], c['R1']), f"Rim {max(c['R0'], c['R1']):,.0f}", BLUE), (c['target'], f"Target {c['target']:,.0f}", col_t)]
    elif k == 'gap':
        i = c['i']; e_ = c['fill'] if c['fill'] else n + a
        ax.add_patch(Rectangle((X(i) - 0.5, c['gap_lo']), min(X(e_), n) - X(i) + 0.5, c['gap_hi'] - c['gap_lo'], fc=GOLD, alpha=0.22, ec=GOLD, lw=1.0, zorder=1))
        pl.block(X(i) - 0.5, c['gap_lo'], min(X(e_), n), c['gap_hi'])
        if c.get('island'):
            j = c['island']; ax.add_patch(Rectangle((X(j) - 0.5, df.low.iloc[j:j+1].min()), 1, 0, ec=GOLD))
    # breakout marker
    if bo is not None and k != 'gap':
        circle(ax, X(bo), df.close.iloc[bo]); pl.tag('Breakout' if k not in ('double_top', 'double_bottom', 'hs_top', 'inv_hs') else 'Neckline break',
                                                  P(bo, df.close.iloc[bo]), prefer='down' if up else 'up')
    if show_outcome and c.get('kres') is not None and c['kres'] - a < n:
        kr = c['kres']; ok = c['outcome'] == 'held'
        yv = (df.high.iloc[kr] if up else df.low.iloc[kr]) if ok else df.close.iloc[kr]
        pl.tag('Target reached' if ok else 'Failed: stop closed', P(kr, yv), color=UP if ok else DN, prefer=('up' if up else 'down') if ok else ('down' if up else 'up'))
    if note:
        for (txt, anchor, pr) in note: pl.tag(txt, (X(anchor[0]), anchor[1]), prefer=pr)
    if extra_levels:
        for (y, t, col) in extra_levels:
            hline(ax, X(bo), n + 1, y, col, '-', 1.0); levels.append((y, t, col))
    # right-side level labels, de-overlapped
    if levels:
        y0, y1 = ax.get_ylim(); gap = 0.065 * (y1 - y0)
        levels.sort(key=lambda t: t[0]); ys = []
        for (y, _, _) in levels: ys.append(max(y, ys[-1] + gap) if ys else y)
        over = ys[-1] - (y1 - 0.04 * (y1 - y0))
        if over > 0: ys = [v - over for v in ys]
        for (y, t, col), yl in zip(levels, ys):
            ax.text(ax.get_xlim()[1] - 0.3, yl, t, color=TXT, fontsize=10, fontweight='bold', ha='right', va='center', zorder=10,
                    bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9))
    save(fig, path)
    return pl.warn
