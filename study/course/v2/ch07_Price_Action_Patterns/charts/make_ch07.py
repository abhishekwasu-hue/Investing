"""Ch07 Price-action patterns: schematics, slide charts and gallery (python3 make_ch07.py [sch|main|gal])."""
from detect7 import *
from s5lib import level_chart
OUTD = '/home/claude/trade-data/research/course/v2/ch07_Price_Action_Patterns/charts/'
G = 'gallery/'
_C = {}


def cached(key, fn):
    if key not in _C: _C[key] = fn()
    return _C[key]


def T(df, i, tf): return df.index[i].strftime('%Y-%m-%d' if tf in ('W', 'D') else '%Y-%m-%d %H:%M')


def LC(sym, tf, a, b, title, fname, items, **kw):
    level_chart(sym, tf, a, b, title, fname, items, outd=OUTD, **kw)


def path_items(piv, a, b): return [('path', [(p['i'], p['p']) for p in piv if a <= p['i'] < b], WHITE)]


# ============================================================ schematics
def _axes3(n, title):
    fig, axs = plt.subplots(1, n, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle(title, color=TXT, fontsize=12, fontweight='bold', x=0.01, ha='left', y=0.975)
    for ax in axs:
        ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_color(GRID)
    return fig, axs


def mini_candles(ax, bars, x0=0, w=0.6):
    for k, (o, h, l, c) in enumerate(bars):
        col = UP if c >= o else DN; x = x0 + k
        ax.plot([x, x], [l, h], color=col, lw=1.6, zorder=3)
        ax.add_patch(Rectangle((x - w / 2, min(o, c)), w, max(abs(c - o), 0.05), color=col, zorder=4))


def sch_speed():
    fig, axs = _axes3(4, 'Schematic · How an expansion moves: speed and pauses')
    data = [('No pause', [(0, 1), (1.2, 4.2), (2.4, 8.4)], 'Strong push, no\npullback: hard to join'),
            ('Baston (hook)', [(0, 1), (1.2, 5.6), (1.8, 4.5), (2.4, 5.0), (3.6, 9.2)], 'Push, small slow\nhook, push again'),
            ('One-candle pause', None, 'One small candle\ninside the move'),
            ('Consolidation', [(0, 1), (1.0, 5.0), (1.3, 4.3), (1.6, 5.0), (1.9, 4.3), (2.2, 5.0), (2.5, 4.3), (2.8, 5.0), (3.8, 9.0)], 'Push, sideways box,\nbreak the same way')]
    for ax, (t, pts, note) in zip(axs, data):
        if pts: ax.plot([p[0] for p in pts], [p[1] for p in pts], color=WHITE, lw=2.4)
        else: mini_candles(ax, [(1.0, 1.3, 0.8, 1.2), (1.3, 5.6, 1.2, 5.4), (5.3, 5.7, 4.9, 5.0), (5.1, 8.9, 4.9, 8.7)], x0=0.6)
        if t == 'Consolidation': ax.add_patch(Rectangle((0.95, 4.15), 1.95, 1.0, fill=False, ec=GOLD, lw=1.4))
        if t == 'Baston (hook)': ax.add_patch(Rectangle((1.1, 4.3), 1.4, 1.5, fill=False, ec=GOLD, lw=1.4))
        if t == 'One-candle pause': ax.add_patch(Rectangle((1.2, 4.7), 0.8, 1.2, fill=False, ec=GOLD, lw=1.4))
        ax.set_title(t, color=GOLD if t != 'No pause' else TXT, fontsize=12.5, fontweight='bold')
        txt(ax, 2.0, -0.9, note, TXT, 11)
        ax.set_xlim(-0.4, 4.4); ax.set_ylim(-2.2, 10)
    fig.tight_layout(rect=(0, 0, 1, 0.93)); save_to(fig, OUTD + 'chart_speed.png')


def sch_extremes():
    fig, axs = _axes3(4, 'Schematic · Four ways an expansion ends (uptrend; mirror for downtrend)')
    data = [('Climax', [(0, 1), (1, 6), (2.2, 9), (3.4, 1.2)], 'Strong push given\nback just as fast', 6.0),
            ('Fault', [(0, 1), (1, 8), (1.8, 4.5), (2.6, 6.8), (3.6, 2.0)], 'Next push falls short\nof the last high', 4.5),
            ('Double top', [(0, 1), (1, 8), (1.8, 4.5), (2.6, 8.0), (3.6, 2.0)], 'Next push stops at\nthe same high', 4.5),
            ('Trap', [(0, 1), (1, 8), (1.8, 4.5), (2.6, 9.0), (3.6, 2.0)], 'Pokes above the high\nby a little, then fails', 4.5)]
    for ax, (t, pts, note, flip) in zip(axs, data):
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=WHITE, lw=2.4)
        if t != 'Climax': ax.plot([0.6, 3.8], [8, 8], color=GREY, lw=1.2, ls='--')
        ax.plot([0.6, 3.8], [flip, flip], color=GOLD, lw=1.6)
        txt(ax, 3.75, flip + 0.45, 'Flip', GOLD, 10.5, ha='right')
        ax.set_title(t, color=DN, fontsize=12.5, fontweight='bold')
        txt(ax, 1.9, -0.9, note, TXT, 11)
        ax.set_xlim(-0.3, 4.1); ax.set_ylim(-2.2, 10.2)
    fig.tight_layout(rect=(0, 0, 1, 0.93)); save_to(fig, OUTD + 'chart_extremes.png')


def sch_baston():
    fig, ax = sch_fig('Schematic · Baston: break, small hook, strong move, return to the zone (long)')
    ax.plot([0, 11], [4, 4], color=GOLD, lw=1.6); txt(ax, 0.2, 3.6, 'Level A (broken)', GOLD, 11, ha='left')
    ax.add_patch(Rectangle((3.2, 4.0), 7.8, 1.6, color=UP, alpha=0.16)); txt(ax, 9.6, 4.8, 'Buy zone', UP, 12)
    pts = [(0.5, 1.0), (1.6, 3.2), (2.4, 6.6), (3.0, 5.6), (3.4, 6.2), (5.4, 9.2), (6.3, 7.4), (6.8, 8.0), (7.8, 4.8), (9.8, 9.8)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=WHITE, lw=2.4)
    for (x, y, n, s, dy) in [(1.95, 4.0, 1, 'Acceleration breaks A', -0.9), (3.0, 5.6, 2, 'Hook: at most 1/3\nof the push, stays above A', -1.3),
                             (5.4, 9.2, 3, 'Strong move to a new high', 0.6), (7.8, 4.8, 4, 'Return into the zone', -0.9), (8.6, 7.0, 5, 'Turn up = entry', 0)]:
        ax.scatter([x], [y], s=380, color=GOLD, zorder=7); txt(ax, x, y, str(n), BG, 11)
        txt(ax, x + (0.35 if n != 5 else 0.4), y + dy, s, TXT, 11, ha='left')
    ax.set_xlim(-0.2, 11.4); ax.set_ylim(0.2, 10.6)
    save_to(fig, OUTD + 'chart_baston_sch.png')


def sch_triggers():
    fig, axs = _axes3(3, 'Schematic · Trigger candles at a support level (long; mirror for short)')
    sets = [('Inside trigger', [(6.0, 6.2, 3.4, 4.0), (4.0, 4.9, 3.7, 4.6), (4.6, 6.4, 4.5, 6.2)], 'Arrival candle, then a\ncandle inside it; entry on\na close above the inside'),
            ('Outside trigger', [(6.0, 6.2, 3.6, 4.0), (3.9, 6.6, 3.5, 6.4), (6.4, 7.2, 6.0, 7.0)], 'Next candle engulfs the\narrival candle: buyers\ntook control'),
            ('Climax trigger', [(6.4, 6.6, 3.2, 3.6), (3.6, 6.6, 3.4, 6.4), (6.3, 6.8, 5.8, 6.2)], 'Fast drop into the level\nand fast rejection away\nfrom it')]
    for ax, (t, bars, note) in zip(axs, sets):
        ax.add_patch(Rectangle((-0.5, 3.3), 4.0, 0.6, color=UP, alpha=0.18)); ax.plot([-0.5, 3.5], [3.6, 3.6], color=UP, lw=1.4, ls='--')
        prev = [(8.6, 8.8, 7.6, 7.8), (7.8, 7.9, 6.6, 6.8), (6.8, 6.9, 5.8, 6.0)]
        mini_candles(ax, [(o, h, l, c) for (o, h, l, c) in [(p[0], p[1], p[2], p[3]) for p in prev]] + bars, x0=-0.2, w=0.55)
        ax.annotate('', (5.3 - 0.2, bars[-1][3] + 0.2), (5.3 - 0.2, bars[-1][3] + 1.6), arrowprops=dict(arrowstyle='->', color=GOLD, lw=1.8))
        txt(ax, 4.8, bars[-1][3] + 2.0, 'Entry', GOLD, 11)
        ax.set_title(t, color=GOLD, fontsize=12.5, fontweight='bold'); txt(ax, 2.6, 1.0, note, TXT, 11)
        txt(ax, -0.4, 2.9, 'Support zone', UP, 10.5, ha='left')
        ax.set_xlim(-0.8, 6.0); ax.set_ylim(-0.4, 10.4)
    fig.tight_layout(rect=(0, 0, 1, 0.93)); save_to(fig, OUTD + 'chart_triggers_sch.png')


def sch_entry_types():
    fig, ax = sch_fig('Schematic · Entry types 1-4 when a downtrend turns up (long)')
    pts = [(0, 9.5), (0.8, 7.0), (1.3, 8.2), (2.1, 5.4), (2.6, 6.6), (3.4, 3.6), (3.9, 5.0), (4.5, 2.4), (4.8, 2.9), (5.0, 2.2), (5.7, 4.4),
           (6.2, 3.4), (7.2, 5.9), (7.7, 4.9), (8.6, 7.6), (9.1, 6.5), (10.2, 9.4)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=WHITE, lw=2.4)
    ax.plot([0.1, 6.3], [9.9, 4.2], color=DN, lw=1.6); txt(ax, 0.9, 9.9, 'Down trend line', DN, 11, ha='left')
    ax.plot([3.4, 11], [5.0, 5.0], color=GOLD, lw=1.6, ls='--'); txt(ax, 3.5, 5.35, 'Last high', GOLD, 11, ha='left')
    for x, y, n, s in [(5.0, 2.2, 1, 'Type 1: trap at the low\n(early, high risk)'), (6.2, 3.4, 2, 'Type 2: line broken,\nhigher low before last high'),
                       (7.7, 4.9, 3, 'Type 3: first pullback\nafter last high breaks'), (9.1, 6.5, 4, 'Type 4: later pullbacks\n(continuation)')]:
        ax.scatter([x], [y], s=380, color=GOLD, zorder=7); txt(ax, x, y, str(n), BG, 11)
        txt(ax, x + 0.25, y - 1.05, s, TXT, 10.5, ha='left')
    ax.set_xlim(-0.3, 11.3); ax.set_ylim(0.0, 10.4)
    save_to(fig, OUTD + 'chart_entry_types_sch.png')


def sch_missing_link():
    fig, ax = sch_fig('Schematic · Missing link: the last move of a trend before it turns')
    pts = [(0, 1), (1.0, 4.2), (1.7, 3.0), (2.8, 6.4), (3.4, 4.05), (4.5, 8.2), (5.2, 5.15), (5.9, 7.6), (6.7, 4.6), (7.4, 6.5),
           (8.4, 3.6), (9.0, 4.4), (10.4, 1.8)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=WHITE, lw=2.4)
    f = lambda x: 3.0 + 0.63 * (x - 1.7)
    ax.plot([1.0, 7.55], [f(1.0), f(7.55)], color=UP, lw=1.6)
    for x in (1.7, 3.4, 5.2): ax.scatter([x], [f(x)], s=120, facecolors='none', edgecolors=GOLD, lw=2, zorder=7)
    for x, y, n, s, dx, dy in [(5.9, 7.6, 1, 'Last push fails (fault)', 0.3, 0.55), (6.35, 5.93, 2, '2: line with 3 touches breaks', -2.35, -2.9),
                               (7.4, 6.5, 3, 'Pullback to the broken line', 0.35, 0.6), (8.4, 3.6, 4, 'First push of the new trend', 0.3, -0.6)]:
        ax.scatter([x], [y], s=380, color=GOLD, zorder=8); txt(ax, x, y, str(n), BG, 11); txt(ax, x + dx, y + dy, s, TXT, 11, ha='left')
    txt(ax, 0.3, 8.9, 'Trend with 3+ pushes and 3+ pullbacks', UP, 11.5, ha='left')
    ax.set_xlim(-0.3, 11.3); ax.set_ylim(0.3, 10.0)
    save_to(fig, OUTD + 'chart_missing_link_sch.png')


# ============================================================ real charts
def ex_find(sym, tf, i2):
    return next(e for e in cached((sym, tf, 'ex'), lambda: extremes(load(sym, tf))) if e['E2']['i'] == i2)


EXT = {'fault': 'Fault: falls short of the last extreme', 'double': 'Double: stops at the same extreme',
       'trap': 'Trap: pokes beyond, closes back', 'climax': 'Climax: strong push given back'}


def ex_chart(sym, tf, i2, fname, title, failed=False):
    df = load(sym, tf); e = ex_find(sym, tf, i2); c = df.close.values; up = e['up']
    a = max(0, e['E1']['i'] - 30); b = min(len(df), (e['turn'] + 12) if e['turn'] else (e['E2']['i'] + 22))
    it = path_items(e['piv'], a, b)
    if e['kind'] != 'climax': it.append(('dash', e['E1']['p'], e['E1']['i'], e['E2']['i'] + 3, GREY))
    it += [('lvl', e['S']['p'], e['S']['i'], b, 'Flip ' + fm(e['S']['p']), GOLD, 0),
           ('touch', e['E2']['i'], e['E2']['p'], GOLD), ('tag', e['E2']['i'], e['E2']['p'], EXT[e['kind']], 'up' if up else 'down', GOLD)]
    if e['kind'] != 'climax': it += [('tag', e['E1']['i'], e['E1']['p'], 'Last ' + ('high' if up else 'low'), 'up' if up else 'down', GREY)]
    if e['turn'] and not failed:
        it += [('touch', e['turn'], c[e['turn']], WHITE), ('tag', e['turn'], c[e['turn']], 'Close through the flip', 'down' if up else 'up', WHITE)]
    LC(sym, tf, a, b, title, fname, it)
    return e


def bas_find(sym, tf, h1):
    return next(x for x in cached((sym, tf, 'bs'), lambda: bastons(load(sym, tf))) if x['H1']['i'] == h1 and x['res'])


def bas_chart(sym, tf, h1, fname, title):
    df = load(sym, tf); x = bas_find(sym, tf, h1); up = x['up']; c, h, l = df.close.values, df.high.values, df.low.values
    a = max(0, x['L0']['i'] - 18); b = min(len(df), x['ret'] + 16)
    col = UP if up else DN
    small = zigzag(df, 1.2)
    it = [('lvl', x['A'], max(a, x['A_i']), b, 'Level A ' + fm(x['A']), GOLD, 0),
          ('rect', x['H1']['i'], min(b - 1, x['ret'] + 4), x['A'], x['L1']['p'], col, ('Buy zone' if up else 'Sell zone')),
          ('touch', x['cross'], c[x['cross']], WHITE), ('tag', x['cross'], c[x['cross']], '1 Breaks A', 'down' if up else 'up', WHITE),
          ('touch', x['L1']['i'], x['L1']['p'], WHITE), ('tag', x['L1']['i'], x['L1']['p'], '2 Small hook', 'down' if up else 'up', WHITE),
          ('touch', x['H2']['i'], x['H2']['p'], WHITE), ('tag', x['H2']['i'], x['H2']['p'], '3 Strong move', 'up' if up else 'down', WHITE),
          ('touch', x['ret'], l[x['ret']] if up else h[x['ret']], GOLD), ('tag', x['ret'], l[x['ret']] if up else h[x['ret']], '4 Back to zone', 'down' if up else 'up', GOLD)]
    if x['res'] == 'failed':
        fl = next(m for m in range(x['ret'], len(df)) if ((c[m] < x['A']) if up else (c[m] > x['A'])))
        b = min(len(df), max(b, fl + 8))
        it += [('touch', fl, c[fl], DN if up else UP), ('tag', fl, c[fl], 'Back past A: failed', 'down' if up else 'up', DN if up else UP)]
    LC(sym, tf, a, b, title, fname, it)
    return x


def vp_chart(sym, tf, i, fname, title):
    df = load(sym, tf); v = next(v for v in cached((sym, tf, 'vp'), lambda: pause_candles(load(sym, tf))) if v['i'] == i)
    h, l = df.high.values, df.low.values; up = v['up']
    a = max(0, v['i'] - 30); b = min(len(df), v['m'] + 16)
    it = [('lvl', v['A'], max(a, v['A_i']), b, 'Level ' + fm(v['A']), GOLD, 0),
          ('tag', v['i'], l[v['i']] if up else h[v['i']], 'Big candle breaks level', 'down' if up else 'up', WHITE),
          ('touch', v['j'], h[v['j']] if up else l[v['j']], GOLD), ('tag', v['j'], h[v['j']] if up else l[v['j']], 'One-candle pause', 'up' if up else 'down', GOLD),
          ('tag', v['m'], h[v['m']] if up else l[v['m']], 'Pause broken: continues', 'up' if up else 'down', UP if up else DN)]
    LC(sym, tf, a, b, title, fname, it)
    return v


def tg_chart(sym, tf, m, fname, title):
    df = load(sym, tf); t = next(t for t in cached((sym, tf, 'tg'), lambda: triggers(load(sym, tf))) if t['m'] == m)
    x = t['lv']; c, h, l = df.close.values, df.high.values, df.low.values; sup = t['sup']
    a = max(0, x['touches'][0]['i'] - 8); b = min(len(df), t['m'] + 14); a = max(a, b - 95)
    it = [('lvl', x['L'], max(a, x['touches'][0]['i']), b, ('Support ' if sup else 'Resistance ') + fm(x['L']), UP if sup else DN, x['tol'])]
    it += [('touch', q['i'], q['p'], WHITE) for q in x['touches'] if q['i'] >= a]
    lab = 'Inside candle' if t['kind'] == 'inside' else 'Engulfing candle'
    it += [('touch', t['j'], h[t['j']] if not sup else l[t['j']], GOLD), ('tag', t['j'], (l[t['j']] if sup else h[t['j']]), lab, 'down' if sup else 'up', GOLD)]
    if t['kind'] == 'inside':
        it += [('tag', t['m'], c[t['m']], 'Entry: close beyond', 'up' if sup else 'down', UP if sup else DN)]
    LC(sym, tf, a, b, title, fname, it)
    return t


def ml_chart(sym, tf, p1, fname, title):
    df = load(sym, tf); m = next(m for m in cached((sym, tf, 'ml'), lambda: missing_links(load(sym, tf))) if m['t']['p1']['i'] == p1 and m['ok'])
    t = m['t']; c = df.close.values; side = m['side']
    a = max(0, t['p1']['i'] - 8); b = min(len(df), (m['nxt']['i'] if m['nxt'] else m['pull']['i']) + 10)
    col = UP if side == 'L' else DN; opp = DN if side == 'L' else UP
    it = [('line', t['p1']['i'], t['f'](t['p1']['i']), b - 1, t['f'](b - 1), col, 'Trend line')]
    it += [('touch', q['i'], q['p'], GOLD) for q in t['touches']]
    it += [('touch', m['brk'], c[m['brk']], WHITE), ('tag', m['brk'], c[m['brk']], 'Line broken', 'down' if side == 'L' else 'up', WHITE),
           ('touch', m['pull']['i'], m['pull']['p'], opp), ('tag', m['pull']['i'], m['pull']['p'], 'Pullback to the line', 'up' if side == 'L' else 'down', opp)]
    if m['nxt']: it += [('tag', m['nxt']['i'], m['nxt']['p'], 'New trend: first push', 'down' if side == 'L' else 'up', opp)]
    LC(sym, tf, a, b, title, fname, it)
    return m


def et_chart(sym, tf, lo, fname, title):
    df = load(sym, tf); e = next(e for e in cached((sym, tf, 'et'), lambda: entry_types(load(sym, tf))) if e['lo']['i'] == lo)
    a = max(0, e['lh']['i'] - 15); b = min(len(df), (e['L4']['i'] if e['L4'] else e['L3']['i']) + 10)
    it = [('lvl', e['lh']['p'], e['lh']['i'], b, 'Last high ' + fm(e['lh']['p']), GOLD, 0),
          ('touch', e['brk'], df.close.values[e['brk']], WHITE), ('tag', e['brk'], df.close.values[e['brk']], 'Close above last high', 'up', WHITE)]
    if e['trap']: it += [('dash', e['prevlow']['p'], e['prevlow']['i'], e['lo']['i'] + 3, GREY)]
    it += [('touch', e['lo']['i'], e['lo']['p'], GOLD), ('tag', e['lo']['i'], e['lo']['p'], 'Type 1: trap at the low' if e['trap'] else 'Final low', 'down', GOLD),
           ('touch', e['l2']['i'], e['l2']['p'], UP), ('tag', e['l2']['i'], e['l2']['p'], 'Type 2', 'down', UP),
           ('touch', e['L3']['i'], e['L3']['p'], UP), ('tag', e['L3']['i'], e['L3']['p'], 'Type 3', 'down', UP)]
    if e['L4']: it += [('touch', e['L4']['i'], e['L4']['p'], UP), ('tag', e['L4']['i'], e['L4']['p'], 'Type 4', 'down', UP)]
    LC(sym, tf, a, b, title, fname, it)
    return e


def stair_chart(sym, tf, s0, fname, title):
    df = load(sym, tf); cons, st = staircases(df)
    x = next(s for s in st if s['c1'][0] == s0); y = next((s for s in st if s['c1'] == x['c2'] and s['up'] == x['up']), None)
    boxes = [x['c1'], x['c2']] + ([y['c2']] if y else [])
    a = max(0, boxes[0][0] - 14); b = min(len(df), boxes[-1][1] + 14)
    it = []
    for k, (s_, e_, hi, lo) in enumerate(boxes):
        it.append(('rect', s_, e_, lo, hi, GOLD, None))
    for k, (s_, e_, hi, lo) in enumerate(boxes):
        it.append(('tag', (s_ + e_) // 2, hi if not x['up'] else lo, f'C{k + 1}: pause', 'up' if not x['up'] else 'down', GOLD))
    col = UP if x['up'] else DN
    for k in range(1, len(boxes)):
        p0 = boxes[k - 1]; p1 = boxes[k]
        y0 = (p0[2] + p0[3]) / 2; y1 = (p1[2] + p1[3]) / 2
        it.append(('line', p0[1], y0, p1[0], y1, col, None))
        it.append(('tag', (p0[1] + p1[0]) // 2, (y0 + y1) / 2, f'A{k + 1}: push', 'down' if not x['up'] else 'up', col))
    LC(sym, tf, a, b, title, fname, it, pad=0.18)
    return len(boxes)


def main_charts():
    ex_chart('NIFTY', 'W', 367, 'chart_fault.png', 'Fault at the top')
    ex_chart('BANKNIFTY', 'D', 2760, 'chart_double.png', 'Double top')
    ex_chart('NIFTY', 'D', 2534, 'chart_trap.png', 'Trap at the low')
    ex_chart('NIFTY', 'W', 160, 'chart_climax.png', 'Climax at the top')
    ml_chart('BANKNIFTY', 'D', 2226, 'chart_missing_link.png', 'Missing link: line break and pullback')
    bas_chart('NIFTY', 'D', next(x['H1']['i'] for x in bastons(load('NIFTY', 'D')) if x['res'] == 'held' and abs(x['L0']['i'] - 1038) < 20), 'chart_baston.png', 'Baston: break, hook, strong move, return')
    bas_chart('BANKNIFTY', 'D', next(x['H1']['i'] for x in bastons(load('BANKNIFTY', 'D')) if x['res'] == 'failed' and abs(x['L0']['i'] - 1682) < 20), 'chart_baston_fail.png', 'Failed baston: back through level A')
    vp_chart('BANKNIFTY', 'D', 1033, 'chart_pause.png', 'One-candle pause after a level break')
    tg_chart('BANKNIFTY', 'D', next(t['m'] for t in triggers(load('BANKNIFTY', 'D')) if t['kind'] == 'inside' and abs(t['m'] - 908) < 6), 'chart_trigger.png', 'Inside trigger at resistance')
    et_chart('BANKNIFTY', 'D', 1847, 'chart_entry_types.png', 'Entry types 1-4 on a real turn')
    print('stairs boxes', stair_chart('BANKNIFTY', '1H', 358, 'chart_stairs.png', 'Acceleration and consolidation steps'))


# ============================================================ gallery
BADGE = {'Fault': 'फॉल्ट (Fault)', 'Double': 'डबल टॉप/बॉटम', 'Trap': 'सापळा (Trap)', 'Climax': 'क्लायमॅक्स', 'Missing link': 'मिसिंग लिंक',
         'Baston': 'बॅस्टन (Baston)', 'Pause candle': 'एक-कँडल विराम', 'Trigger': 'ट्रिगर कँडल', 'Entry types': 'एंट्री प्रकार', 'Failed': 'अयशस्वी (Failed)'}
KMR = {'fault': 'आधीचे टोक गाठता आले नाही', 'double': 'आधीच्या टोकावरच थांबला', 'trap': 'आधीच्या टोकापलीकडे थोडा जाऊन परत आला',
       'climax': 'जोरदार चाल तितक्याच वेगाने परत गेली'}


def ix(sym, tf, find, key):
    return find(sym, tf, key)


def gallery():
    M = []
    def add(label, sym, tf, f, date, cap, oc='held'):
        M.append(dict(file=f, label=label, tf=TFN[tf], sym=sym, date=date, outcome=oc, badge_mr=BADGE[label] if oc == 'held' else BADGE['Failed'], caption_mr=cap))
    for label, sym, tf, i2 in [('Fault', 'NIFTY', 'D', 1748), ('Fault', 'BANKNIFTY', 'W', 299), ('Double', 'BANKNIFTY', 'W', 168), ('Double', 'NIFTY', '15M', 707),
                               ('Trap', 'NIFTY', 'W', 263), ('Trap', 'BANKNIFTY', '15M', 1098), ('Climax', 'NIFTY', 'D', 2364), ('Climax', 'BANKNIFTY', '15M', 42)]:
        df = load(sym, tf); f = f"{label}_{sym}_{tf}_{df.index[i2]:%Y%m%d}.png"
        e = ex_chart(sym, tf, i2, G + f, EXT[label.lower()].split(':')[0] + (' at the top' if label != 'Climax' and ex_find(sym, tf, i2)['up'] else (' at the low' if label != 'Climax' else '')))
        mv = abs(df.close.values[e['turn']] - e['E2']['p']) if e['turn'] else 0
        cap = f"{sym} · {TFN[tf]} · {'शिखरावर' if e['up'] else 'तळाशी'} {KMR[e['kind']]} ({e['E2']['p']:,.0f}); फ्लिप {e['S']['p']:,.0f} क्लोजने मोडला, टोकापासून {mv:,.0f} पॉइंट्स"
        add(label, sym, tf, f, T(df, i2, tf), cap)
    for sym, tf, p1 in [('BANKNIFTY', '15M', 822), ('BANKNIFTY', 'D', 27)]:
        df = load(sym, tf); f = f"MissingLink_{sym}_{tf}_{df.index[p1]:%Y%m%d}.png"
        m = ml_chart(sym, tf, p1, G + f, 'Missing link: trend line break and pullback')
        cap = f"{sym} · {TFN[tf]} · {len(m['t']['touches'])} स्पर्शांची ट्रेंड लाइन मोडली, भाव परत रेषेपर्यंत आला आणि नव्या दिशेने पहिली चाल सुरू झाली"
        add('Missing link', sym, tf, f, T(df, p1, tf), cap)
    for sym, tf, near, res in [('BANKNIFTY', 'D', 2771, 'held'), ('NIFTY', 'W', 445, 'held'), ('NIFTY', '15M', 1223, 'held'), ('NIFTY', 'D', 186, 'failed'), ('NIFTY', 'D', 1729, 'failed')]:
        df = load(sym, tf)
        h1 = min((x for x in bastons(df) if x['res'] == res), key=lambda x: abs(x['H1']['i'] - near))['H1']['i']
        f = f"Baston_{sym}_{tf}_{df.index[h1]:%Y%m%d}.png"
        x = bas_chart(sym, tf, h1, G + f, 'Baston' + (': failed' if res == 'failed' else ': continuation'))
        if res == 'held':
            cap = f"{sym} · {TFN[tf]} · पातळी A {x['A']:,.0f} मोडून लहान हुक, मग जोरदार चाल; भाव झोनमध्ये परत आला आणि पुन्हा {'वर' if x['up'] else 'खाली'} गेला"
            add('Baston', sym, tf, f, T(df, h1, tf), cap)
        else:
            cap = f"{sym} · {TFN[tf]} · बॅस्टन तयार झाला, पण झोनमध्ये परतल्यावर क्लोज पातळी A ({x['A']:,.0f}) च्या पलीकडे गेला: पॅटर्न अयशस्वी"
            add('Baston', sym, tf, f, T(df, h1, tf), cap, 'failed')
    for sym, tf, i in [('NIFTY', 'D', 1265), ('BANKNIFTY', 'D', 1869)]:
        df = load(sym, tf); f = f"Pause_{sym}_{tf}_{df.index[i]:%Y%m%d}.png"
        v = vp_chart(sym, tf, i, G + f, 'One-candle pause')
        cap = f"{sym} · {TFN[tf]} · मोठी कँडल {v['A']:,.0f} {'वर' if v['up'] else 'खाली'} बंद, एका लहान कँडलचा विराम, मग विराम मोडून चाल पुढे"
        add('Pause candle', sym, tf, f, T(df, i, tf), cap)
    for sym, tf, near, kind in [('NIFTY', 'W', 103, 'outside'), ('BANKNIFTY', 'W', 170, 'inside'), ('NIFTY', '15M', 1460, 'outside')]:
        df = load(sym, tf)
        mm = min((t for t in triggers(df) if t['kind'] == kind), key=lambda t: abs(t['lv']['p']['i'] - near) + abs(t['m'] - near) * 0)['m']
        f = f"Trigger_{sym}_{tf}_{df.index[mm]:%Y%m%d}.png"
        t = tg_chart(sym, tf, mm, G + f, ('Inside' if kind == 'inside' else 'Outside') + ' trigger at a level')
        cap = f"{sym} · {TFN[tf]} · {len(t['lv']['touches'])} वेळा तपासलेल्या {'आधारावर' if t['sup'] else 'अडथळ्यावर'} {'इनसाइड' if kind == 'inside' else 'एंगल्फिंग'} कँडल: ट्रिगर"
        add('Trigger', sym, tf, f, T(df, mm, tf), cap)
    df = load('BANKNIFTY', 'D'); f = f"EntryTypes_BANKNIFTY_D_{df.index[679]:%Y%m%d}.png"
    e = et_chart('BANKNIFTY', 'D', 679, G + f, 'Entry types on a turn from down to up')
    add('Entry types', 'BANKNIFTY', 'D', f, T(df, 679, 'D'), f"BANKNIFTY · Daily · शेवटचे शिखर {e['lh']['p']:,.0f}; प्रकार 1 तळावरचा सापळा, 2 शिखर मोडण्यापूर्वीचा HL, 3 शिखर मोडल्यानंतरची पहिली माघार")
    # an extreme that did NOT turn: trap with no close through the flip
    df = load('NIFTY', 'D'); P = label_struct(zigzag(df, 2.0)); lab = {p['i']: p['lab'] for p in P}
    cand = [e for e in extremes(df) if e['kind'] == 'trap' and e['turn'] is None and lab.get(e['E1']['i']) in ('HH', 'LL') and e['E2']['i'] > 1500]
    e = cand[-1]; f = f"TrapFailed_NIFTY_D_{df.index[e['E2']['i']]:%Y%m%d}.png"
    ex_chart('NIFTY', 'D', e['E2']['i'], G + f, 'Trap shape, but no close through the flip', failed=True)
    add('Trap', 'NIFTY', 'D', f, T(df, e['E2']['i'], 'D'), f"NIFTY · Daily · टोकापलीकडे सापळ्यासारखी चाल, पण फ्लिप {e['S']['p']:,.0f} कधीच क्लोजने मोडला नाही: ट्रेंड चालू राहिला", 'failed')
    json.dump(M, open(OUTD + G + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
    print(len(M), 'gallery')


if __name__ == '__main__':
    w = sys.argv[1:] or ['sch', 'main', 'gal']
    if 'sch' in w: sch_speed(); sch_extremes(); sch_baston(); sch_triggers(); sch_entry_types(); sch_missing_link()
    if 'main' in w: main_charts()
    if 'gal' in w: gallery()
