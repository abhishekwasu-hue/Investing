"""Ch08 v2 charts: patterns re-detected with scan_v2.py (v2 rules), concept charts, measured-target sketch (H&S + triangle only),
trade-plan chart, gaps, gallery + manifest, facts_v2.json. Run: python3 make_v2.py"""
import sys, json, os
OUT = '/home/claude/trade-data/research/course/v2/ch08_Chart_Patterns/charts/'
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch08_Chart_Patterns/charts')
from draw_patterns import load, newfig, candles, xt, finish, Placer, circle, hline, seg, save, SYM, TF, TFN, GOLD, UP, DN, BLUE, MUTE, TXT, BG, GRID
from draw_patterns import plt, np, pd, Rectangle, zigzag, matplotlib
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'make_ch08.py')).read()
exec(_src[_src.index('# ---------- swing structure chart'):_src.index('def chart_measured')])   # v1 swing + schematic charts (OUT set below)
import scan_v2 as SC
from collections import Counter

OUT = '/home/claude/trade-data/research/course/v2/ch08_Chart_Patterns/charts/'
GAL = OUT + 'gallery/'
FACTS = {}
NAME = {'bull_flag': 'Bull flag', 'bear_flag': 'Bear flag', 'abcd': 'ABCD', 'rev_abcd': 'Reverse ABCD', 'double_top': 'Double top',
        'double_bottom': 'Double bottom', 'hs_top': 'Head & shoulders', 'inv_hs': 'Inverse H&S', 'triangle': 'Triangle',
        'cup_handle': 'Cup & handle', 'gap': 'Gap'}


def F(k, v):
    FACTS[k] = v; return v


# ---------------------------------------------------------------- candidates at the set's swing scale and two neighbours
ALL = []
for nm, k in SC.DS.items():
    for kk, tag in ((k, 'base'), (k - 0.5, 'minus'), (k + 0.5, 'plus')):
        for x in SC.scan(nm, kk):
            x['scale'] = kk; x['scale_tag'] = tag; ALL.append(x)
BASE = [x for x in ALL if x['scale_tag'] == 'base']


def span(c):
    k = c['kind']
    s = {'bull_flag': 'i0', 'bear_flag': 'i0', 'abcd': 'i0', 'rev_abcd': 'i0', 'double_top': 'l0', 'double_bottom': 'l0', 'hs_top': 'i1',
         'inv_hs': 'i1', 'triangle': 'x0', 'cup_handle': 'r0'}[k]
    return c[s], (c.get('kres') or c['bo'])


def draw(c, path, title=None, extra_levels=None, maxn=140):
    df = load(c['ds']); s, e = span(c); L = e - s
    a = max(0, s - max(6, int(0.3 * L))); b = min(len(df), e + max(5, int(0.15 * L)) + 1)
    if b - a > maxn: a = max(0, min(s - 4, b - maxn)); b = min(len(df), max(e + 4, a + maxn))
    vol = SC.fut_volume(c['ds'], df)[a:b]
    hasv = np.isfinite(vol).sum() > 0.8 * (b - a) and c['kind'] in ('bull_flag', 'bear_flag', 'cup_handle')
    d = df.iloc[a:b]; X = lambda i: i - a; k = c['kind']; up = c.get('up', True)
    if hasv: fig, ax, av = newfig(f"{SYM(c['ds'])} · {TF(c['ds'])} · {title or NAME[k]}", vol=True)
    else: fig, ax = newfig(f"{SYM(c['ds'])} · {TF(c['ds'])} · {title or NAME[k]}")
    candles(ax, d); n = len(d); lo, hi = d.low.min(), d.high.max()
    lv = [v for v in [c.get('target') if k in ('hs_top', 'inv_hs', 'triangle') else None, c.get('stop')] if v is not None]
    ylo = min([lo] + lv); yhi = max([hi] + lv); pad = (yhi - ylo) * 0.1
    ax.set_ylim(ylo - pad, yhi + pad); ax.set_xlim(-1, n + max(10, n * 0.2))
    if hasv:
        cols = [GOLD if (a + i) == c['bo'] else (BLUE if k in ('bull_flag', 'bear_flag') and c['i1'] < a + i < c['bo'] else MUTE) for i in range(n)]
        av.bar(range(n), np.nan_to_num(vol), color=cols, width=0.7, zorder=3); av.set_xlim(-1, n + max(10, n * 0.2))
        av.text(0.005, 0.93, 'Futures volume (gold = break candle, blue = flag candles)', transform=av.transAxes, color=MUTE, fontsize=8.5, va='top', fontweight='bold')
        av.set_yticks([]); xt(av, d)
        fig.subplots_adjust(left=0.035, right=0.93, top=0.93, bottom=0.07)
    else:
        xt(ax, d); finish(fig)
    pl = Placer(fig, ax, d); levels = []; P = lambda i, y: (X(i), y); col_t = UP if up else DN; bo = c['bo']
    if k in ('bull_flag', 'bear_flag'):
        i0, i1 = c['i0'], c['i1']; p0 = df.low.iloc[i0] if up else df.high.iloc[i0]; p1 = c['top']
        seg(ax, P(i0, p0), P(i1, p1), GOLD, 2.2)
        ax.add_patch(Rectangle((X(i1) + 0.5, c['flag_lo']), bo - i1 - 1, c['flag_hi'] - c['flag_lo'], fc=BLUE, alpha=0.16, ec=BLUE, lw=1.2, zorder=2))
        pl.block(X(i1) + 0.5, c['flag_lo'], X(bo) - 0.5, c['flag_hi'])
        pl.tag('Pole (broke structure)', ((X(i0) + X(i1)) / 2, (p0 + p1) / 2), prefer='up')
        pl.tag(f"Flag: {c['flag_bars']} bars, {c['depth']*100:.0f}% back", (X(i1) + (bo - i1) / 2, c['flag_lo'] if up else c['flag_hi']), prefer='down' if up else 'up')
        levels += [(c['top'], f"Flag extreme {c['top']:,.0f}", col_t), (c['stop'], f"Stop {c['stop']:,.0f}", MUTE)]
        hline(ax, X(i1), n + 1, c['stop'], MUTE, ':', 1.2); hline(ax, X(i1), n + 1, c['top'], col_t, '--', 1.0)
    elif k in ('abcd', 'rev_abcd'):
        A_, B_, C_ = P(c['i0'], c['p0']), P(c['i1'], c['p1']), P(c['i2'], c['p2'])
        seg(ax, A_, B_, GOLD, 1.8); seg(ax, B_, C_, GOLD, 1.8)
        for lab, pt, pr in (('A', A_, 'down' if up else 'up'), ('B', B_, 'up' if up else 'down'), ('C', C_, 'down' if up else 'up')):
            pl.tag(lab, pt, prefer=pr, levels=(0.06, 0.09, 0.12, 0.16))
        circle(ax, X(bo), df.close.iloc[bo]); pl.tag('Book entry: C holds', P(bo, df.close.iloc[bo]), prefer='down' if up else 'up')
        hline(ax, X(c['i1']), n + 1, c['p1'], MUTE, ':', 1.1); hline(ax, X(c['i2']), n + 1, c['stop'], MUTE, ':', 1.1)
        levels += [(c['p1'], f"B {c['p1']:,.0f}", MUTE), (c['stop'], f"Stop (C) {c['stop']:,.0f}", MUTE)]
    elif k in ('double_top', 'double_bottom'):
        for i_, p_ in ((c['a'], c['pa']), (c['c'], c['pc'])): circle(ax, X(i_), p_)
        hline(ax, X(c['a']), n + 1, c['pb'], BLUE, '-', 1.5)
        t1, t2 = ('Bottom 1', 'Bottom 2') if up else ('Top 1', 'Top 2')
        pl.tag(t1, P(c['a'], c['pa']), prefer='down' if up else 'up'); pl.tag(t2 + ' (equal)', P(c['c'], c['pc']), prefer='down' if up else 'up')
        levels += [(c['pb'], f"Neckline {c['pb']:,.0f}", BLUE)]
    elif k in ('hs_top', 'inv_hs'):
        top = k == 'hs_top'; neck = lambda i: c['v1'] + c['slope'] * (i - c['n1']); x_end = a + n - 1
        seg(ax, P(c['n1'] - 3, neck(c['n1'] - 3)), P(x_end, neck(x_end)), BLUE, 1.6)
        for lab, i_, p_ in (('LS', c['i1'], c['s1']), ('Head', c['i2'], c['hd']), ('RS', c['i3'], c['s2'])):
            pl.tag(lab, P(i_, p_), prefer='up' if top else 'down', levels=(0.06, 0.09, 0.12, 0.16, 0.2))
        ax.annotate('', P(c['i2'], neck(c['i2'])), P(c['i2'], c['hd']), arrowprops=dict(arrowstyle='<->', color=GOLD, lw=1.2), zorder=7)
        hline(ax, X(bo), n + 1, c['target'], col_t, '--', 1.2)
        levels += [(neck(x_end), 'Neckline', BLUE), (c['target'], f"Book target {c['target']:,.0f}", col_t)]
    elif k == 'triangle':
        pv = c['piv']; xs = [X(q[0]) for q in pv]; ys = [q[1] for q in pv]
        ax.plot(xs, ys, color=GOLD, lw=1.6, zorder=6)
        for q, lab in zip(pv, ['0', 'A', 'B', 'C', 'D', 'E']):
            pl.tag(lab, P(q[0], q[1]), prefer='up' if q[2] == 'H' else 'down', levels=(0.05, 0.08, 0.11, 0.15))
        hline(ax, X(pv[4][0]), n + 1, c['dlev'], col_t, '--', 1.1); hline(ax, X(pv[5][0]), n + 1, c['stop'], MUTE, ':', 1.1)
        hline(ax, X(bo), n + 1, c['target'], col_t, '--', 1.2)
        levels += [(c['dlev'], f"D extreme {c['dlev']:,.0f}", col_t), (c['stop'], f"Stop (E) {c['stop']:,.0f}", MUTE),
                   (c['target'], f"Width (minimum) {c['target']:,.0f}", col_t)]
    elif k == 'cup_handle':
        rim = max(c['R0'], c['R1']); hline(ax, X(c['r0']), n + 1, rim, BLUE, '-', 1.5)
        for lab, i_, p_, pr in (('Rim', c['r0'], c['R0'], 'up'), ('Cup low', c['b0'], c['B0'], 'down'), ('Back to rim', c['r1'], c['R1'], 'up'), ('Handle', c['hl'], c['HL'], 'down')):
            circle(ax, X(i_), p_); pl.tag(lab, P(i_, p_), prefer=pr)
        levels += [(rim, f"Rim {rim:,.0f}", BLUE), (c['stop'], f"Stop (handle) {c['stop']:,.0f}", MUTE)]
    if k not in ('abcd', 'rev_abcd'):
        circle(ax, X(bo), df.close.iloc[bo])
        pl.tag('Neckline close' if k in ('double_top', 'double_bottom', 'hs_top', 'inv_hs') else ('Close beyond D' if k == 'triangle' else 'Break close'),
               P(bo, df.close.iloc[bo]), prefer='down' if up else 'up')
    if c.get('kres') is not None and c['kres'] - a < n:
        kr = c['kres']; ok = c['outcome'] == 'held'
        if k in ('abcd', 'rev_abcd'): txt = 'Beyond B: held' if ok else 'Close beyond C: failed'
        else: txt = 'Swing formed beyond: real break' if ok else 'Back inside / stop: failed'
        yv = (df.high.iloc[kr] if up else df.low.iloc[kr]) if ok else df.close.iloc[kr]
        pl.tag(txt, P(kr, yv), color=UP if ok else DN, prefer=('up' if up else 'down') if ok else ('down' if up else 'up'))
    if extra_levels:
        for (y, t, col) in extra_levels: hline(ax, X(bo), n + 1, y, col, '-', 1.0); levels.append((y, t, col))
    if levels:
        y0, y1 = ax.get_ylim(); gap = 0.065 * (y1 - y0); levels.sort(key=lambda t: t[0]); ys = []
        for (y, _, _) in levels: ys.append(max(y, ys[-1] + gap) if ys else y)
        over = ys[-1] - (y1 - 0.04 * (y1 - y0))
        if over > 0: ys = [v - over for v in ys]
        for (y, t, col), yl in zip(levels, ys):
            ax.text(ax.get_xlim()[1] - 0.3, yl, t, color=TXT, fontsize=10, fontweight='bold', ha='right', va='center', zorder=10,
                    bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9))
    save(fig, path); return pl.warn


def fx(c):
    df = load(c['ds']); d = dict(kind=c['kind'], sym=SYM(c['ds']), tf=TF(c['ds']), date=c['date'][:16], outcome=c['outcome'],
                                result_date=None if c.get('kres') is None else str(df.index[c['kres']])[:16], entry=round(float(c['entry'])),
                                scale=c['scale'])
    for key in ('stop', 'target', 'pole', 'depth', 'flag_bars', 'vol_ok', 'p0', 'p1', 'p2', 'pa', 'pb', 'pc', 's1', 'hd', 's2', 'width', 'dlev', 'R0', 'B0', 'R1', 'HL',
                'tgt_res', 'height', 'top'):
        if key in c and c[key] is not None:
            v = c[key]; d[key] = round(float(v), 3 if key == 'depth' else 0) if not isinstance(v, (bool, str, np.bool_)) else (bool(v) if not isinstance(v, str) else v)
    if c.get('tgt_bar') is not None: d['tgt_bars'] = int(c['tgt_bar'] - c['bo'])
    if c['kind'] == 'cup_handle': d['vol'] = {k_: (None if not np.isfinite(v) else round(float(v))) for k_, v in c['vol'].items()}
    return d


def pick(kind, outcome, prefer=(), exclude=(), scale='base', need=None):
    pool = [x for x in ALL if x['kind'] == kind and x['outcome'] == outcome and (scale is None or x['scale_tag'] == scale)
            and (x['ds'], x['date']) not in exclude and (need is None or need(x))]
    for ds in prefer:
        r = [x for x in pool if x['ds'] == ds]
        if r: return r[-1]
    return pool[-1] if pool else None


def measured_sketch():
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Book targets: only H&S (head to neckline) and triangle (width, a minimum)', color=TXT, fontsize=12.5, fontweight='bold', x=0.02, ha='left')
    L = lambda ax, xs, ys, c=TXT, ls='-', lw=2.0: ax.plot(xs, ys, color=c, ls=ls, lw=lw)
    def arr(ax, x, y0, y1, t, col=GOLD):
        ax.annotate('', (x, y1), (x, y0), arrowprops=dict(arrowstyle='<->', color=col, lw=1.4)); ax.text(x + 0.2, (y0 + y1) / 2, t, color=col, fontsize=11, fontweight='bold', va='center')
    ax = axs[0]; _sch_ax(ax, 'H&S: head to neckline, from the break')
    L(ax, [0, 1, 1.8, 3, 4, 5, 5.8, 7.5], [3, 6, 4.5, 8.5, 4.5, 6, 4.5, 0.6]); L(ax, [0.6, 7.5], [4.5, 4.5], BLUE, '-', 1.4)
    arr(ax, 3, 4.5, 8.5, 'h'); arr(ax, 6.4, 0.5, 4.5, 'h'); L(ax, [5.6, 7.6], [0.5, 0.5], DN, '--', 1.2); ax.text(4.0, 0.05, 'Book target', color=DN, fontsize=11, fontweight='bold')
    ax = axs[1]; _sch_ax(ax, 'Triangle: width of leg A, from the end of E (minimum)')
    L(ax, [0, 1.2, 2.4, 3.4, 4.4, 5.2, 7.2], [2, 7, 2.8, 6, 3.8, 5.0, 9.0])
    for x, y, t in ((0, 2, '0'), (1.2, 7, 'A'), (2.4, 2.8, 'B'), (3.4, 6, 'C'), (4.4, 3.8, 'D'), (5.2, 5.0, 'E')): ax.text(x, y + (0.45 if t in 'AC0E' and t != '0' else -0.75), t, color=GOLD, fontsize=11, fontweight='bold', ha='center')
    arr(ax, 0.6, 2.0, 7.0, 'w'); arr(ax, 6.3, 5.0, 10.0, 'w (min)'); L(ax, [5.2, 7.6], [10.0, 10.0], UP, '--', 1.2)
    for a_ in axs: a_.set_ylim(-0.4, 10.8); a_.set_xlim(-0.4, 7.9)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.03, wspace=0.06)
    save(fig, OUT + 'chart_measured.png')


def chart_gap2(nm, s, e, labels, path, what):
    df = load(nm); G = {str(x['date'])[:10]: x for x in SC.scan_gaps(nm, df, None)}
    a = df.index.get_indexer([pd.Timestamp(s)], method='bfill')[0]; b = df.index.get_indexer([pd.Timestamp(e)], method='ffill')[0] + 1
    d = df.iloc[a:b]; fig, ax = newfig(f'{nm.split("_")[0]} · Daily · {what}'); candles(ax, d); xt(ax, d)
    lo, hi = d.low.min(), d.high.max(); pad = (hi - lo) * 0.1
    ax.set_ylim(lo - pad, hi + pad); ax.set_xlim(-1, len(d) + max(10, len(d) * 0.18)); finish(fig); pl = Placer(fig, ax, d)
    info = []
    for dt, txt, col, pr in labels:
        g = G[dt]; x0 = g['i'] - a; x1 = (g['fill'] - a) if g['fill'] and g['fill'] < b else len(d)
        ax.add_patch(Rectangle((x0 - 0.5, g['gap_lo']), x1 - x0 + 0.5, g['gap_hi'] - g['gap_lo'], fc=col, alpha=0.25, ec=col, lw=0.8, zorder=1))
        pl.block(x0 - 0.5, g['gap_lo'], x0 + 1.5, g['gap_hi'])
        acc = 'accepted' if g['fill'] != g['i'] + 0 and (g['fill'] is None or g['fill'] > g['i']) else 'rejected'
        pl.tag(txt, (x0 - 0.5, (g['gap_lo'] + g['gap_hi']) / 2), prefer=pr, color=col, levels=(0.08, 0.12, 0.16, 0.2, 0.25, 0.3, 0.36, 0.42, 0.5, 0.58))
        info.append(dict(date=dt, kind=txt, fill=None if g['fill'] is None else str(df.index[g['fill']].date()), fill_bars=None if g['fill'] is None else int(g['fill'] - g['i']),
                         island=None if g['island'] is None else str(df.index[g['island']].date())))
    save(fig, path); return info


if __name__ == '__main__':
    W = {}
    chart_swings(); chart_schematics(); measured_sketch()
    # ---------- concept charts (v1 slots; v2 detection) ----------
    C = {}
    C['bull_flag'] = pick('bull_flag', 'held', ('NIFTY_D', 'BANKNIFTY_15M', 'NIFTY_15M'), need=lambda x: x['vol_ok'] is not None) or pick('bull_flag', 'held', ('NIFTY_D',))
    C['bear_flag'] = pick('bear_flag', 'held', ('NIFTY_D', 'NIFTY_15M', 'BANKNIFTY_15M', 'BANKNIFTY_1H'))
    C['abcd'] = pick('abcd', 'held', ('BANKNIFTY_D', 'NIFTY_D'))
    C['rev_abcd'] = pick('rev_abcd', 'held', ('NIFTY_D', 'BANKNIFTY_D'))
    C['hs'] = pick('hs_top', 'held', ('NIFTY_D', 'BANKNIFTY_D'))
    C['inv_hs'] = pick('inv_hs', 'held', ('BANKNIFTY_D', 'NIFTY_D'))
    C['double_top'] = pick('double_top', 'held', ('BANKNIFTY_D', 'NIFTY_15M', 'NIFTY_5M'))
    C['double_bottom'] = pick('double_bottom', 'held', ('BANKNIFTY_D', 'NIFTY_D'))
    C['cup'] = pick('cup_handle', 'held', ('NIFTY_W', 'NIFTY_D'), scale=None, need=lambda x: x['vol']['brk'] == x['vol']['brk'])
    C['triangle'] = pick('triangle', 'held', ('NIFTY_D', 'BANKNIFTY_D', 'NIFTY_15M', 'NIFTY_5M'), scale=None) or pick('triangle', 'failed', (), scale=None)
    C['failure'] = pick('triangle', 'failed', ('NIFTY_D', 'NIFTY_15M', 'NIFTY_5M'), scale=None, exclude=[(C['triangle']['ds'], C['triangle']['date'])])
    T = dict(bull_flag='Bull flag: pole, flag, break close', bear_flag='Bear flag: pole, flag, break close', abcd='ABCD: the book enters near C',
             rev_abcd='Reverse ABCD: the book enters near C', hs='Head & shoulders top', inv_hs='Inverse head & shoulders', double_top='Double top (structure view)',
             double_bottom='Double bottom (structure view)', cup='Cup & handle', triangle='Triangle: five legs A-E', failure='Failed triangle: back inside before a swing formed')
    for k, c in C.items():
        if c is None: print('MISSING concept', k); continue
        W[k] = draw(c, OUT + f'chart_{k}.png', T[k]); F('c_' + k, fx(c))
    # trade plan on a daily bull flag (book's entry and stop; no flag target: AZ prior high)
    def _ph(x):
        d_ = load(x['ds']); P_ = SC.piv(d_, x['scale']); e_ = float(d_.close.iloc[x['bo']])
        return [p for p in P_ if p['t'] == ('H' if x['up'] else 'L') and p['c'] <= x['bo'] and ((p['p'] > e_) if x['up'] else (p['p'] < e_))]
    tp = pick('bull_flag', 'held', ('BANKNIFTY_D', 'NIFTY_D'), need=lambda x: len(_ph(x)) > 0)
    df = load(tp['ds']); ent = float(df.close.iloc[tp['bo']])
    prior = _ph(tp)
    ph = prior[-1]['p'] if prior else None
    ex = [(ent, f'Entry {ent:,.0f}', GOLD)] + ([(ph, f'Prior high {ph:,.0f}', UP)] if ph else [])
    W['trade'] = draw(tp, OUT + 'chart_trade.png', 'Trade plan on a bull flag: the book entry and stop', extra_levels=ex)
    F('c_trade', dict(fx(tp), prior_high=None if ph is None else round(ph), risk=round(ent - tp['stop'])))
    # gaps concept (v1 window; K13 acceptance words)
    F('c_gaps', chart_gap2('NIFTY_D', '2025-03-10', '2025-05-02', [('2025-04-07', 'Exhaustion gap', DN, 'down'), ('2025-04-11', 'Breakaway gap', UP, 'up'), ('2025-04-15', 'Runaway / measuring gap', UP, 'up')],
                           OUT + 'chart_gaps.png', 'Three kinds of gaps'))
    # ---------- gallery ----------
    used = set((c['ds'], c['date']) for c in C.values() if c)
    used.add((tp['ds'], tp['date']))
    plan = [('Bull flag', 'bull_flag', 'held', ('NIFTY_D', 'BANKNIFTY_D', 'NIFTY_15M')), ('Bull flag', 'bull_flag', 'failed', ('NIFTY_D', 'BANKNIFTY_D')),
            ('Bull flag', 'bull_flag', 'failed', ('BANKNIFTY_15M', 'NIFTY_5M', 'BANKNIFTY_W')),
            ('Bear flag', 'bear_flag', 'held', ('BANKNIFTY_15M', 'BANKNIFTY_1H', 'NIFTY_15M')), ('Bear flag', 'bear_flag', 'failed', ('BANKNIFTY_D', 'NIFTY_D')),
            ('ABCD', 'abcd', 'held', ('NIFTY_D', 'NIFTY_15M')), ('ABCD', 'abcd', 'failed', ('BANKNIFTY_D', 'NIFTY_5M')),
            ('Reverse ABCD', 'rev_abcd', 'held', ('BANKNIFTY_1H', 'BANKNIFTY_15M')), ('Reverse ABCD', 'rev_abcd', 'failed', ('NIFTY_D', 'NIFTY_15M')),
            ('Head & shoulders', 'hs_top', 'held', ('BANKNIFTY_W', 'BANKNIFTY_15M', 'NIFTY_5M')), ('Head & shoulders', 'hs_top', 'failed', ('NIFTY_D', 'BANKNIFTY_D')),
            ('Inverse H&S', 'inv_hs', 'held', ('NIFTY_D', 'NIFTY_15M')), ('Inverse H&S', 'inv_hs', 'failed', ('NIFTY_W', 'BANKNIFTY_D')),
            ('Double top', 'double_top', 'held', ('NIFTY_15M', 'NIFTY_5M', 'BANKNIFTY_1H')), ('Double top', 'double_top', 'failed', ('NIFTY_D', 'BANKNIFTY_D', 'BANKNIFTY_W')),
            ('Double bottom', 'double_bottom', 'held', ('NIFTY_D', 'NIFTY_15M', 'BANKNIFTY_15M')), ('Double bottom', 'double_bottom', 'failed', ('BANKNIFTY_D', 'NIFTY_5M')),
            ('Triangle', 'triangle', 'held', ('NIFTY_D', 'BANKNIFTY_D', 'NIFTY_15M', 'NIFTY_5M', 'BANKNIFTY_15M')),
            ('Triangle', 'triangle', 'failed', ('NIFTY_5M', 'NIFTY_15M', 'NIFTY_D')),
            ('Cup & handle', 'cup_handle', 'failed', ('NIFTY_D',)), ('Bull flag', 'bull_flag', 'held', ('BANKNIFTY_D', 'BANKNIFTY_15M', 'NIFTY_15M'))]
    man = []
    for lab, kind, oc, pref in plan:
        nd = (lambda x: x['vol']['brk'] == x['vol']['brk']) if kind == 'cup_handle' else None
        c = pick(kind, oc, pref, exclude=used, need=nd) or pick(kind, oc, pref, exclude=used, scale=None, need=nd)
        if c is None: print('NO gallery', lab, oc); continue
        used.add((c['ds'], c['date']))
        f = f"{lab.replace(' & ', '_').replace(' ', '_')}_{c['ds']}_{oc}_{c['date'][:10].replace('-', '')}.png"
        W[f] = draw(c, GAL + f)
        dt = pd.Timestamp(c['date']).strftime('%d %b %Y')
        if kind in ('abcd', 'rev_abcd'):
            body = f"C {c['p2']:,.0f} टिकल्यावर पुस्तकाची एंट्री; पुढे भाव B {c['p1']:,.0f} च्या पलीकडे गेला" if oc == 'held' else f"C {c['p2']:,.0f} टिकल्यावर पुस्तकाची एंट्री; पण भाव B आधी C पलीकडे बंद झाला: अयशस्वी"
        elif oc == 'held':
            body = 'ब्रेकनंतर पलीकडे स्विंग बनला, आधी आत परत क्लोज नाही: खरा ब्रेक (Real break)'
            if kind in ('hs_top', 'inv_hs', 'triangle') and c.get('tgt_res') == 'reached': body += f"; पुस्तकाचे टार्गेट {c['target']:,.0f} {c['tgt_bar'] - c['bo']} कँडलमध्ये"
        else:
            body = 'ब्रेकनंतर पलीकडे स्विंग बनण्याआधीच भाव परत आत / स्टॉपपलीकडे बंद: अयशस्वी (Failure)'
        if kind in ('bull_flag', 'bear_flag'):
            body = f"पोलच्या {c['depth']*100:.0f}% माघार, {c['flag_bars']} कँडलचा फ्लॅग; " + body + ('' if c['vol_ok'] is None else ('; ब्रेक कँडलचा फ्युचर्स व्हॉल्यूम फ्लॅगपेक्षा जास्त' if c['vol_ok'] else '; ब्रेक कँडलचा व्हॉल्यूम फ्लॅगपेक्षा जास्त नव्हता'))
        if kind == 'cup_handle':
            v = c['vol']; body += '; ब्रेक कँडलचा फ्युचर्स व्हॉल्यूम हँडलच्या सरासरीपेक्षा ' + ('जास्त' if v['brk'] > v['handle'] else 'कमी') + ' (पुस्तकाची व्हॉल्यूम अट ' + ('पूर्ण' if v['brk'] > v['handle'] else 'अपूर्ण') + ')'
        cap = f"{SYM(c['ds'])} · {dt} · {body}"
        man.append(dict(file=f, label=lab, tf=TF(c['ds']), date=c['date'][:16], symbol=SYM(c['ds']), outcome=oc,
                        badge_mr=('टिकला (Held)' if oc == 'held' else 'अयशस्वी (Failed)'), caption_mr=cap, facts=fx(c)))
    gspecs = [
        ('BANKNIFTY_D', '2020-02-12', '2020-04-03', [('2020-02-28', 'Breakaway gap', DN, 'down'), ('2020-03-06', 'Runaway gap', DN, 'down'), ('2020-03-12', 'Runaway gap', DN, 'down')],
         'Gap_BANKNIFTY_D_held_20200228.png', 'Down-trend gaps', 'held'),
        ('NIFTY_D', '2024-05-15', '2024-06-20', [('2024-06-03', 'Gap up, filled', DN, 'up')], 'Gap_NIFTY_D_failed_20240603.png', 'Gap that failed', 'failed'),
        ('BANKNIFTY_D', '2023-11-10', '2024-01-05', [('2023-12-04', 'Breakaway gap', UP, 'up')], 'Gap_BANKNIFTY_D_held_20231204.png', 'Breakaway gap from a range', 'held')]
    for nm, s, e, labs, f, what, oc in gspecs:
        info = chart_gap2(nm, s, e, labs, GAL + f, what)
        g0 = info[0]
        if oc == 'held':
            cap = f"{nm.split('_')[0]} · {pd.Timestamp(g0['date']).strftime('%d %b %Y')} · गॅपच्या कँडलने गॅप भरला नाही: स्वीकार (Acceptance)" + (f"; गॅप {g0['fill_bars']} कँडलनंतर भरला" if g0['fill_bars'] else '; चार्टनंतरही भरला नाही')
        else:
            cap = f"{nm.split('_')[0]} · {pd.Timestamp(g0['date']).strftime('%d %b %Y')} · मोठा गॅप {g0['fill_bars']} कँडलमध्ये पूर्ण भरला: नकार (Rejection)"
        man.append(dict(file=f, label='Gap', tf='Daily', date=s, symbol=nm.split('_')[0], outcome=oc, badge_mr='स्वीकार (Held)' if oc == 'held' else 'नकार (Failed)',
                        caption_mr=cap, facts=info))
    json.dump(man, open(GAL + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
    # ---------- counts for the record ----------
    cnt = Counter((x['kind'], x['outcome']) for x in BASE if x['kind'] != 'gap')
    F('counts_base_scale', {f'{k}_{o}': v for (k, o), v in sorted(cnt.items())})
    fl = [x for x in BASE if x['kind'] in ('bull_flag', 'bear_flag')]
    F('flags_volume', dict(with_volume=sum(x['vol_ok'] is not None for x in fl), vol_higher=sum(bool(x['vol_ok']) for x in fl),
                           held_vol_higher=sum(1 for x in fl if x['vol_ok'] and x['outcome'] == 'held'), held_vol_lower=sum(1 for x in fl if x['vol_ok'] is False and x['outcome'] == 'held'),
                           n_vol_lower=sum(1 for x in fl if x['vol_ok'] is False)))
    F('gallery', dict(n=len(man), failed=sum(m['outcome'] == 'failed' for m in man), by_label=dict(Counter(m['label'] for m in man))))
    F('target_bars_setting', SC.TARGET_BARS)
    json.dump(FACTS, open(OUT + 'facts_v2.json', 'w'), indent=1, ensure_ascii=False, default=str)
    print({k: v for k, v in W.items() if v}); print(json.dumps(FACTS, indent=0, ensure_ascii=False, default=str)[:6000])
