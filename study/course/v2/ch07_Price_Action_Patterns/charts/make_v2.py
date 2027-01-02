"""Ch07 v2 charts: re-runs every changed rule (detect7.py v2) on the real NIFTY / BANKNIFTY data, re-renders the changed
slide charts and the whole gallery, and writes every number used on a slide to facts_v2.json.
Run: python3 make_v2.py"""
import json
from make_ch07 import *          # v1 helpers (schematics, LC, path_items) from this v2 copy
from make_ch07 import _axes3
from collections import Counter

FACTS = {}
SYMS = [('NIFTY', 'W'), ('BANKNIFTY', 'W'), ('NIFTY', 'D'), ('BANKNIFTY', 'D'), ('NIFTY', '15M'), ('BANKNIFTY', '15M')]


def F(k, v):
    FACTS[k] = v
    return v


def d_(df, i, tf):
    return None if i is None else df.index[i].strftime('%Y-%m-%d' if tf in ('W', 'D') else '%Y-%m-%d %H:%M')


# ============================================================ schematic of the four endings (flip anchors per TFX A-26/27)
def sch_extremes_v2():
    fig, axs = _axes3(4, 'Schematic · Four ways an expansion ends (uptrend; mirror for downtrend)')
    data = [('Climax', [(0, 1), (1, 6), (1.6, 5.0), (2.2, 9), (2.9, 1.2)], 'Push beyond the last high,\ngiven back as fast'),
            ('Fault', [(0, 1), (1, 8), (1.8, 4.5), (2.6, 6.8), (3.6, 2.0)], 'Next push falls short\nof the last high'),
            ('Double top', [(0, 1), (1, 8), (1.8, 4.5), (2.6, 8.0), (3.6, 2.0)], 'Next push reaches the\nlast high, not beyond'),
            ('Trap', [(0, 1), (1, 8), (1.8, 4.5), (2.6, 9.0), (3.6, 2.0)], 'Closes beyond the high,\nthen closes back inside')]
    for ax, (t, pts, note) in zip(axs, data):
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=WHITE, lw=2.4)
        if t == 'Climax':
            ax.plot([0.6, 3.9], [6, 6], color=GOLD, lw=1.6); txt(ax, 3.85, 6.45, 'Flip (at the\nlast high)', GOLD, 9.5, ha='right')
            ax.plot([1.6, 3.9], [5.0, 5.0], color=GREY, lw=1.1, ls='--'); txt(ax, 3.85, 4.55, 'inner swing', GREY, 9.5, ha='right')
        elif t == 'Fault':
            ax.plot([1, 3.9], [8, 8 - (8 - 6.8) / 1.6 * 2.9], color=GOLD, lw=1.6); txt(ax, 1.05, 8.75, 'Flip (from the last high)', GOLD, 9.5, ha='left')
            ax.plot([1.4, 3.9], [4.5, 4.5], color=GREY, lw=1.1, ls='--'); txt(ax, 3.85, 4.05, 'middle low', GREY, 9.5, ha='right')
        else:
            y = 8.0 if t == 'Double top' else 9.0
            ax.plot([2.2, 3.9], [y, y], color=GOLD, lw=1.6); txt(ax, 3.85, y + 0.45, 'Flip (from the end)', GOLD, 9.5, ha='right')
            ax.plot([0.6, 3.9], [8, 8], color=GREY if t == 'Double top' else BLUE, lw=1.1, ls='--')
            if t == 'Trap': txt(ax, 0.55, 8.4, 'pool (last high)', BLUE, 9.5, ha='left')
            ax.plot([1.4, 3.9], [4.5, 4.5], color=GREY, lw=1.1, ls='--'); txt(ax, 3.85, 4.05, 'middle low', GREY, 9.5, ha='right')
        ax.set_title(t, color=DN, fontsize=12.5, fontweight='bold')
        txt(ax, 1.9, -0.9, note, TXT, 10.5)
        ax.set_xlim(-0.3, 4.1); ax.set_ylim(-2.2, 10.2)
    fig.tight_layout(rect=(0, 0, 1, 0.93)); save_to(fig, OUTD + 'chart_extremes.png')


def sch_missing_link_v2():
    fig, ax = sch_fig('Schematic · Missing link: the last move of a trend before it turns')
    pts = [(0, 1), (1.0, 4.2), (1.7, 3.0), (2.8, 6.4), (3.4, 4.05), (4.5, 8.2), (5.2, 5.15), (5.9, 7.6), (6.7, 4.6), (7.4, 6.5),
           (8.4, 3.6), (9.0, 4.4), (10.4, 1.8)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=WHITE, lw=2.4)
    f = lambda x: 3.0 + 0.63 * (x - 1.7)
    ax.plot([1.0, 7.55], [f(1.0), f(7.55)], color=UP, lw=1.6)
    for x in (1.7, 3.4, 5.2): ax.scatter([x], [f(x)], s=120, facecolors='none', edgecolors=GOLD, lw=2, zorder=7)
    for x, y, n, s, dx, dy in [(5.9, 7.6, 1, 'Last push fails (fault)', 0.3, 0.55), (6.35, 5.93, 2, '2: close below the line\n+ a swing formed below', -2.6, -3.0),
                               (7.4, 6.5, 3, 'Retest of the broken line', 0.35, 0.6), (8.4, 3.6, 4, 'First push of the new trend', 0.3, -0.6)]:
        ax.scatter([x], [y], s=380, color=GOLD, zorder=8); txt(ax, x, y, str(n), BG, 11); txt(ax, x + dx, y + dy, s, TXT, 11, ha='left')
    txt(ax, 0.3, 8.9, 'Trend with 3+ pushes and 3+ pullbacks', UP, 11.5, ha='left')
    ax.set_xlim(-0.3, 11.3); ax.set_ylim(0.3, 10.0)
    save_to(fig, OUTD + 'chart_missing_link_sch.png')


# ============================================================ extremes (real)
KW = {'fault': 'Fault: falls short of the last extreme', 'double': 'Double: reaches the last extreme, not beyond',
      'trap': 'Trap: closes beyond, closes back inside', 'climax': 'Climax: push given back as fast'}
_EX = {}


def EX(sym, tf):
    if (sym, tf) not in _EX: _EX[(sym, tf)] = extremes(load(sym, tf))
    return _EX[(sym, tf)]


def ex_chart2(sym, tf, e, fname, title):
    df = load(sym, tf); c, h, l = df.close.values, df.high.values, df.low.values; up = e['up']
    kn = [x for x in (e['st'].get('known') if e['st']['state'] == 'broken' else None,
                      e['acc'].get('known') if e['acc']['state'] == 'broken' else None) if x is not None]
    a = max(0, e['E1']['i'] - 25)
    end = min(kn) if kn else e['nxt']['i']
    b = min(len(df), max(e['nxt']['i'] + 6, min(end + 8, e['E2']['i'] + 160)))
    it = path_items(e['piv'], a, b)
    E1, E2, S = e['E1'], e['E2'], e['S']
    hi = 'high' if up else 'low'
    it += [('dash', S['p'], S['i'], b, GREY), ('tag', S['i'], S['p'], ('Impulse origin ' if e['kind'] == 'climax' else 'Middle swing S ') + fm(S['p']), 'down' if up else 'up', GREY)]
    if e['kind'] == 'fault':
        m = (E2['p'] - E1['p']) / max(1, E2['i'] - E1['i'])
        it += [('line', E1['i'], E1['p'], b - 1, E1['p'] + m * (b - 1 - E1['i']), GOLD, 'Flip (TFX)')]
    elif e['kind'] == 'climax':
        it += [('lvl', E1['p'], E1['i'], b, 'Flip (TFX) ' + fm(E1['p']), GOLD, 0)]
    else:
        it += [('lvl', E2['p'], E2['i'], b, 'Flip (TFX) ' + fm(E2['p']), GOLD, 0)]
        if e['kind'] == 'trap':
            it += [('lvl', E1['p'], E1['i'], b, 'Pool (KB) ' + fm(E1['p']), BLUE, 0)]
    if e['kind'] != 'trap': it.append(('dash', E1['p'], E1['i'], E2['i'] + 3, GREY))
    it += [('touch', E2['i'], E2['p'], GOLD), ('tag', E2['i'], E2['p'], KW[e['kind']], 'up' if up else 'down', GOLD)]
    it += [('tag', E1['i'], E1['p'], 'Last ' + hi, 'up' if up else 'down', GREY)]
    if e['kind'] == 'trap' and e['trap_named'] is not None:
        j = e['trap_named']; it += [('touch', j, c[j], BLUE), ('tag', j, c[j], 'Named: close back inside', 'down' if up else 'up', BLUE)]
    if e['kind'] == 'climax' and e['inner'] is not None:
        q = e['inner']; it += [('dash', q['p'], q['i'], b, WHITE), ('tag', q['i'], q['p'], 'Last inner swing', 'down' if up else 'up', WHITE)]
    if e['named'] is not None and e['named'] < b and e['kind'] != 'climax':
        j = e['named']; it += [('touch', j, c[j], WHITE), ('tag', j, c[j], 'Close beyond S: named', 'down' if up else 'up', WHITE)]
    if e['kind'] == 'climax' and e['named'] is not None and e['named'] < b:
        j = e['named']; it += [('touch', j, c[j], WHITE), ('tag', j, c[j], 'Inner swing broken: named', 'down' if up else 'up', WHITE)]
    if e['res'] == 'held':
        q = e['st']['swing']; k = e['st']['known']
        if k < b: it += [('touch', q['i'], q['p'], DN if up else UP), ('tag', q['i'], q['p'], 'S broken: swing formed beyond', 'up' if up else 'down', DN if up else UP)]
    elif e['res'] == 'failed':
        q = e['acc']['swing']; k = e['acc']['known']
        if k < b: it += [('touch', q['i'], q['p'], UP if up else DN), ('tag', q['i'], q['p'], 'Accepted beyond: failed', 'down' if up else 'up', UP if up else DN)]
    LC(sym, tf, a, b, title, fname, it)
    return a, b


def ex_facts(key, sym, tf, e):
    df = load(sym, tf)
    F(key, dict(sym=sym, tf=tf, kind=e['kind'], date=d_(df, e['E2']['i'], tf), E1=round(e['E1']['p']), E2=round(e['E2']['p']), S=round(e['S']['p']),
                named=d_(df, e['named'], tf), named_close=None if e['named'] is None else round(df.close.values[e['named']]),
                s_state=e['st']['state'], s_broken_known=d_(df, e['st'].get('known'), tf) if e['st']['state'] == 'broken' else None,
                s_fakeouts=len(e['st']['fakeouts']), acc_known=d_(df, e['acc'].get('known'), tf) if e['acc']['state'] == 'broken' else None,
                result=e['res'], inner=None if e['inner'] is None else round(e['inner']['p']), push=round(e['L']),
                trap_named=d_(df, e['trap_named'], tf)))


def main_extremes():
    for key, sym, tf, i2, fn, title in [('fault', 'NIFTY', 'W', 367, 'chart_fault.png', 'Fault at the top'),
                                        ('double', 'BANKNIFTY', 'D', 2760, 'chart_double.png', 'Double top'),
                                        ('climax', 'NIFTY', 'W', 160, 'chart_climax.png', 'Climax at the top')]:
        e = next(x for x in EX(sym, tf) if x['E2']['i'] == i2)
        ex_chart2(sym, tf, e, fn, title); ex_facts('c_' + key, sym, tf, e)
    # C7_08: the v1 trap low; read with the KB words (pool event on the 21,965 low)
    df = load('NIFTY', 'D'); piv = zigzag(df, 2.0); c = df.close.values; l = df.low.values
    E1 = next(p for p in piv if p['i'] == 2512); H = next(p for p in piv if p['i'] == 2526); E2 = next(p for p in piv if p['i'] == 2534)
    pe = pool_event(df, piv, E1['p'], False, H['i'] + 1)
    st = break_state(df, piv, H['p'], True, E2['i'] + 1, retry=True)
    exp_leg = H['p'] - E2['p']; over = E1['p'] - E2['p']
    a, b = E1['i'] - 25, min(len(df), (st.get('known') or E2['i'] + 40) + 8)
    it = path_items(piv, a, b) + [('lvl', E1['p'], E1['i'], b, 'Pool: prior low ' + fm(E1['p']), BLUE, 0),
          ('lvl', E2['p'], E2['i'], b, 'Flip (TFX) ' + fm(E2['p']), GOLD, 0),
          ('dash', H['p'], H['i'], b, GREY), ('tag', H['i'], H['p'], 'Swing high ' + fm(H['p']), 'up', GREY),
          ('touch', E2['i'], E2['p'], GOLD), ('tag', E2['i'], E2['p'], 'Low ' + fm(E2['p']) + ': same candle closed back inside', 'down', GOLD)]
    if st['state'] == 'broken':
        q = st['swing']; it += [('touch', st['close'], c[st['close']], UP), ('tag', st['close'], c[st['close']], 'Close above the swing high', 'up', UP)]
    LC('NIFTY', 'D', a, b, 'Trap at the low: the book view and the KB view', 'chart_trap.png', it)
    F('c_trap', dict(sym='NIFTY', tf='D', pool=round(E1['p']), low=round(E2['p']), low_date=d_(df, E2['i'], 'D'), close_back=round(c[E2['i']]),
                     event=pe['kind'], swing_high=round(H['p']), overshoot_pct_of_leg=round(100 * over / exp_leg), leg=round(exp_leg),
                     swing_high_close=d_(df, st.get('close'), 'D'), swing_high_broken=st['state']))


# ============================================================ missing link, baston, pause, entry types, staircase
def ml_chart2(sym, tf, m, fname, title):
    df = load(sym, tf); t = m['t']; c, h, l = df.close.values, df.high.values, df.low.values; side = m['side']
    endk = max([x for x in (m.get('known'), m['nxt']['i'] if m.get('nxt') else None, m.get('back'), m.get('retest')) if x is not None] + [m['brk'] or t['brk']])
    a = max(0, t['p1']['i'] - 8); b = min(len(df), endk + 10)
    col = UP if side == 'L' else DN; opp = DN if side == 'L' else UP
    it = [('line', t['p1']['i'], t['f'](t['p1']['i']), b - 1, t['f'](b - 1), col, 'Trend line')]
    it += [('touch', q['i'], q['p'], GOLD) for q in t['touches']]
    bk = m['brk']
    it += [('touch', bk, c[bk], WHITE), ('tag', bk, c[bk], 'Close beyond the line', 'down' if side == 'L' else 'up', WHITE)]
    if m['state'] == 'broken':
        q = m['swing']; it += [('touch', q['i'], q['p'], opp), ('tag', q['i'], q['p'], 'Swing formed beyond: broken', 'up' if side == 'L' else 'down', opp)]
        if m['retest'] is not None:
            r = m['retest']; y = h[r] if side == 'L' else l[r]
            it += [('touch', r, y, GOLD), ('tag', r, y, 'Retest from the broken side', 'up' if side == 'L' else 'down', GOLD)]
        if m['nxt']: it += [('tag', m['nxt']['i'], m['nxt']['p'], 'New trend: first push', 'down' if side == 'L' else 'up', opp)]
        if not m['ok'] and m['fail']['state'] == 'broken':
            k = m['fail']['close']; it += [('touch', k, c[k], col), ('tag', k, c[k], 'Back inside + swing inside: failed', 'up' if side == 'L' else 'down', col)]
    else:
        k = m['back']; it += [('touch', k, c[k], GREY), ('tag', k, c[k], 'Closed back inside: fakeout', 'up' if side == 'L' else 'down', GREY)]
    LC(sym, tf, a, b, title, fname, it)


def bas_chart2(sym, tf, x, fname, title):
    df = load(sym, tf); up = x['up']; c, h, l = df.close.values, df.high.values, df.low.values
    a = max(0, x['L0']['i'] - 18); b = min(len(df), x['ret'] + 16)
    col = UP if up else DN
    it = [('lvl', x['A'], max(a, x['A_i']), b, 'Level A ' + fm(x['A']), GOLD, 0),
          ('rect', x['H1']['i'], min(b - 1, x['ret'] + 4), x['A'], x['L1']['p'], col, ('Buy zone' if up else 'Sell zone')),
          ('touch', x['cross'], c[x['cross']], WHITE), ('tag', x['cross'], c[x['cross']], '1 Breaks A', 'down' if up else 'up', WHITE),
          ('touch', x['L1']['i'], x['L1']['p'], WHITE), ('tag', x['L1']['i'], x['L1']['p'], '2 Small hook', 'down' if up else 'up', WHITE),
          ('touch', x['H2']['i'], x['H2']['p'], WHITE), ('tag', x['H2']['i'], x['H2']['p'], '3 Strong move', 'up' if up else 'down', WHITE),
          ('touch', x['ret'], l[x['ret']] if up else h[x['ret']], GOLD), ('tag', x['ret'], l[x['ret']] if up else h[x['ret']], '4 Back to zone', 'down' if up else 'up', GOLD)]
    if x['sweep'] is not None:
        s = x['sweep']; it += [('touch', s, c[s], BLUE), ('tag', s, c[s], 'Sweep: back inside', 'down' if up else 'up', BLUE)]
    if x['res'] == 'failed':
        fl = x['fail_close']; b = min(len(df), max(b, fl + 12))
        it += [('touch', fl, c[fl], DN if up else UP), ('tag', fl, c[fl], 'A broken: failed', 'down' if up else 'up', DN if up else UP)]
    LC(sym, tf, a, b, title, fname, it)


def vp_chart2(sym, tf, v, fname, title):
    df = load(sym, tf); h, l = df.high.values, df.low.values; up = v['up']
    a = max(0, v['i'] - 30); b = min(len(df), v['m'] + 16)
    it = [('lvl', v['A'], max(a, v['A_i']), b, 'Level ' + fm(v['A']), GOLD, 0),
          ('tag', v['i'], l[v['i']] if up else h[v['i']], 'Largest candle of the leg breaks the level', 'down' if up else 'up', WHITE),
          ('touch', v['j'], h[v['j']] if up else l[v['j']], GOLD), ('tag', v['j'], h[v['j']] if up else l[v['j']], 'Pause: back < 1/3, above the level', 'up' if up else 'down', GOLD),
          ('tag', v['m'], h[v['m']] if up else l[v['m']], 'Continues', 'up' if up else 'down', UP if up else DN)]
    LC(sym, tf, a, b, title, fname, it)


def et_chart2(sym, tf, e, fname, title):
    df = load(sym, tf)
    a = max(0, e['lh']['i'] - 15); b = min(len(df), (e['L4']['i'] if e['L4'] else e['L3']['i']) + 10)
    it = [('lvl', e['lh']['p'], e['lh']['i'], b, 'Last high ' + fm(e['lh']['p']), GOLD, 0),
          ('touch', e['brk'], df.close.values[e['brk']], WHITE), ('tag', e['brk'], df.close.values[e['brk']], 'Close above last high', 'up', WHITE)]
    if e['trap']: it += [('lvl', e['prevlow']['p'], e['prevlow']['i'], e['lo']['i'] + 3, 'Pool ' + fm(e['prevlow']['p']), BLUE, 0)]
    it += [('touch', e['lo']['i'], e['lo']['p'], GOLD), ('tag', e['lo']['i'], e['lo']['p'], 'Type 1: trap at the low' if e['trap'] else 'Final low', 'down', GOLD),
           ('touch', e['l2']['i'], e['l2']['p'], UP), ('tag', e['l2']['i'], e['l2']['p'], 'Type 2', 'down', UP),
           ('touch', e['L3']['i'], e['L3']['p'], UP), ('tag', e['L3']['i'], e['L3']['p'], 'Type 3', 'down', UP)]
    if e['L4']: it += [('touch', e['L4']['i'], e['L4']['p'], UP), ('tag', e['L4']['i'], e['L4']['p'], 'Type 4', 'down', UP)]
    LC(sym, tf, a, b, title, fname, it)


def main_rest():
    # missing link (C7_12): re-select with close + swing beyond
    MLc = []
    for sym, tf in [('BANKNIFTY', 'D'), ('NIFTY', 'D')]:
        for m in missing_links(load(sym, tf)):
            if m['state'] == 'broken' and m['ok'] and m['retest'] is not None: MLc.append((sym, tf, m))
    sym, tf, m = min(MLc, key=lambda z: abs(z[2]['t']['p1']['i'] - 2226) if z[0] == 'BANKNIFTY' else 9e9)
    ml_chart2(sym, tf, m, 'chart_missing_link.png', 'Missing link: line broken, retest, first push')
    df = load(sym, tf)
    F('c_ml', dict(sym=sym, tf=tf, touches=len(m['t']['touches']), close=d_(df, m['brk'], tf), broken_known=d_(df, m['known'], tf),
                   retest=d_(df, m['retest'], tf), first_push=d_(df, m['nxt']['i'], tf), up=m['side'] == 'H'))
    # baston (C7_14 keep, re-run) and failed baston (C7_16)
    for key, sym, tf, near, res, fn, title in [('c_baston', 'NIFTY', 'D', 1038, 'held', 'chart_baston.png', 'Baston: break, hook, strong move, return'),
                                               ('c_baston_fail', 'BANKNIFTY', 'D', 1682, 'failed', 'chart_baston_fail.png', 'Failed baston: level A broken (close + swing beyond)')]:
        df = load(sym, tf); x = min((x for x in bastons(df) if x['res'] == res), key=lambda x: abs(x['L0']['i'] - near))
        bas_chart2(sym, tf, x, fn, title)
        F(key, dict(sym=sym, tf=tf, A=round(x['A']), hook_pct=round(100 * abs(x['H1']['p'] - x['L1']['p']) / x['acc']), H2=round(x['H2']['p']),
                    ret=d_(df, x['ret'], tf), sweep=d_(df, x['sweep'], tf), fail_close=d_(df, x['fail_close'], tf), date=d_(df, x['H1']['i'], tf)))
    # pause candle (C7_15)
    df = load('BANKNIFTY', 'D'); P = pause_candles(df)
    v = min(P, key=lambda v: abs(v['i'] - 1033)); vp_chart2('BANKNIFTY', 'D', v, 'chart_pause.png', 'One-candle pause after a level break')
    F('c_pause', dict(sym='BANKNIFTY', tf='D', A=round(v['A']), date=d_(df, v['i'], 'D'), pb_pct=round(100 * v['pb']), n_all={f'{s}_{t}': len(pause_candles(load(s, t))) for s, t in SYMS}))
    # entry types (C7_20): trap = K11.16
    df = load('BANKNIFTY', 'D'); E = [e for e in entry_types(df) if e['trap'] and e['L4']]
    e = min(E, key=lambda e: abs(e['lo']['i'] - 1847)); et_chart2('BANKNIFTY', 'D', e, 'chart_entry_types.png', 'Entry types 1-4 on a real turn')
    F('c_et', dict(sym='BANKNIFTY', tf='D', last_high=round(e['lh']['p']), low=round(e['lo']['p']), pool=round(e['prevlow']['p']), date=d_(df, e['lo']['i'], 'D')))
    # staircase on 15M (TFX A-64: M1 / M5 / M15)
    best = None
    for sym, tf in [('BANKNIFTY', '15M'), ('NIFTY', '15M'), ('NIFTY', '5M')]:
        df = load(sym, tf); cons, st = staircases(df)
        for x in st:
            y = next((s for s in st if s['c1'] == x['c2'] and s['up'] == x['up']), None)
            if y and (best is None or x['mv'] > best[0]['mv']): best = (x, y, sym, tf)
    sym, tf = best[2], best[3]; df = load(sym, tf)
    nb = stair_chart(sym, tf, best[0]['c1'][0], 'chart_stairs.png', 'Acceleration and consolidation steps')
    F('c_stairs', dict(sym=sym, tf=tf, boxes=nb, date=d_(df, best[0]['c1'][0], tf), up=best[0]['up']))


# ============================================================ gallery
BADGE = {'Fault': 'फॉल्ट (Fault)', 'Double': 'डबल टॉप/बॉटम', 'Trap': 'सापळा (Trap)', 'Climax': 'क्लायमॅक्स', 'Missing link': 'मिसिंग लिंक',
         'Baston': 'बॅस्टन (Baston)', 'Pause candle': 'एक-कँडल विराम', 'Trigger': 'ट्रिगर कँडल', 'Entry types': 'एंट्री प्रकार', 'Failed': 'अयशस्वी (Failed)'}
KMR = {'fault': 'आधीच्या टोकापर्यंत नाही', 'double': 'आधीच्या टोकावर, पलीकडे नाही',
       'trap': 'पलीकडे क्लोज, मग परत आत', 'climax': 'टोकापलीकडची चाल वेगाने परत'}


def gallery2():
    M = []; used = set()
    def add(label, sym, tf, f, date, cap, oc):
        M.append(dict(file=f, label=label, tf=TFN[tf], sym=sym, date=date, outcome=oc, badge_mr=BADGE[label] if oc == 'held' else BADGE['Failed'], caption_mr=cap))
    # extremes: pick per (kind, result) across datasets, newest first, one per dataset
    want = [('fault', 'held', 2), ('fault', 'failed', 1), ('double', 'held', 2), ('double', 'failed', 1), ('trap', 'held', 2), ('trap', 'failed', 1),
            ('climax', 'held', 1), ('climax', 'failed', 1)]
    order = [('NIFTY', 'D'), ('BANKNIFTY', 'D'), ('NIFTY', '15M'), ('BANKNIFTY', '15M'), ('NIFTY', 'W'), ('BANKNIFTY', 'W')]
    for wi, (kind, res, nwant) in enumerate(want):
        got = 0
        for sym, tf in order[wi % len(order):] + order[:wi % len(order)]:
            if got >= nwant: break
            cand = [e for e in EX(sym, tf) if e['kind'] == kind and e['res'] == res and (sym, tf, e['E2']['i']) not in used]
            if kind == 'double': cand = [e for e in cand if abs(e['E2']['i'] - e['E1']['i']) >= 4]
            if not cand: continue
            e = cand[-1]; used.add((sym, tf, e['E2']['i'])); got += 1
            df = load(sym, tf); lab = kind.capitalize()
            f = f"{lab}_{sym}_{tf}_{df.index[e['E2']['i']]:%Y%m%d}.png"
            ex_chart2(sym, tf, e, G + f, KW[kind].split(':')[0] + (' at the top' if e['up'] else ' at the low'))
            where = 'शिखरावर' if e['up'] else 'तळाशी'
            if res == 'held':
                tail = f"मधला स्विंग {fm(e['S']['p'])} मोडला (क्लोज + स्विंग)"
            else:
                tail = f"मधला स्विंग मोडण्याआधी टोकापलीकडे स्वीकार: अयशस्वी"
            cap = f"{sym} · {TFN[tf]} · {where} {KMR[kind]} ({fm(e['E2']['p'])}); {tail}"
            add(lab if lab != 'Double' else 'Double', sym, tf, f, d_(df, e['E2']['i'], tf), cap, res)
    # missing link: 2 that worked, 1 failure (fakeout or failed after the break)
    ok, bad = [], []
    for sym, tf in [('BANKNIFTY', 'D'), ('NIFTY', 'D'), ('NIFTY', '15M'), ('BANKNIFTY', '15M'), ('BANKNIFTY', 'W')]:
        for m in missing_links(load(sym, tf)):
            if m['state'] == 'broken' and m['ok'] and m['retest'] is not None and m['nxt']: ok.append((sym, tf, m))
            elif m['state'] == 'fakeout' and m['back'] is not None: bad.append((sym, tf, m))
    pick = []
    for sym, tf, m in ok[::-1]:
        if (sym, tf) not in [(p[0], p[1]) for p in pick]: pick.append((sym, tf, m, 'held'))
        if len(pick) == 2: break
    s_, t_, m_ = bad[-1]; pick.append((s_, t_, m_, 'failed'))
    for sym, tf, m, oc in pick:
        df = load(sym, tf); f = f"MissingLink_{sym}_{tf}_{df.index[m['t']['p1']['i']]:%Y%m%d}.png"
        ml_chart2(sym, tf, m, G + f, 'Missing link: trend line break, retest, first push' if oc == 'held' else 'Missing link? the close beyond came back inside')
        if oc == 'held':
            cap = f"{sym} · {TFN[tf]} · {len(m['t']['touches'])} स्पर्शांची रेषा क्लोज + स्विंगने मोडली, परत-चाचणी, नवी पहिली चाल"
        else:
            cap = f"{sym} · {TFN[tf]} · रेषेपलीकडे क्लोज, पण स्विंगआधी परत आत: फेकआउट, रेषा मोडली नाही"
        add('Missing link', sym, tf, f, d_(df, m['t']['p1']['i'], tf), cap, oc)
    # baston: 2 held + 2 failed
    for res, nwant in (('held', 2), ('failed', 2)):
        got = 0
        for sym, tf in [('BANKNIFTY', 'D'), ('NIFTY', '15M'), ('NIFTY', 'D'), ('BANKNIFTY', '15M'), ('NIFTY', 'W'), ('BANKNIFTY', 'W')]:
            if got >= nwant: break
            X = [x for x in bastons(load(sym, tf)) if x['res'] == res]
            if not X: continue
            x = X[-1]; got += 1; df = load(sym, tf)
            f = f"Baston_{sym}_{tf}_{df.index[x['H1']['i']]:%Y%m%d}.png"
            bas_chart2(sym, tf, x, G + f, 'Baston' + (': failed' if res == 'failed' else ': continuation'))
            if res == 'held':
                sw = ' (मधे स्वीप)' if x['sweep'] is not None else ''
                cap = f"{sym} · {TFN[tf]} · A {fm(x['A'])} मोडून हुक, जोरदार चाल; झोनमधून पुन्हा {'वर' if x['up'] else 'खाली'}{sw}"
            else:
                cap = f"{sym} · {TFN[tf]} · झोनमधून A ({fm(x['A'])}) पलीकडे क्लोज + स्विंग: A मोडली, अयशस्वी"
            add('Baston', sym, tf, f, d_(df, x['H1']['i'], tf), cap, res)
    # pause candle: 2
    got = 0
    for sym, tf in [('NIFTY', 'D'), ('BANKNIFTY', 'D'), ('NIFTY', 'W'), ('BANKNIFTY', 'W')]:
        P = pause_candles(load(sym, tf))
        if not P or got >= 2: continue
        v = P[-1] if sym != 'BANKNIFTY' or tf != 'D' else P[-2]; got += 1; df = load(sym, tf)
        f = f"Pause_{sym}_{tf}_{df.index[v['i']]:%Y%m%d}.png"
        vp_chart2(sym, tf, v, G + f, 'One-candle pause')
        cap = f"{sym} · {TFN[tf]} · लेगमधली सर्वात मोठी कँडल {fm(v['A'])} पार; एक कँडल {v['pb']*100:.0f}% माघार; मग विरामापलीकडे क्लोज"
        add('Pause candle', sym, tf, f, d_(df, v['i'], tf), cap, 'held')
    # triggers: rule unchanged in v2 (C7_18 KEEP) -> keep the v1 gallery items
    v1 = json.load(open('/home/claude/trade-data/research/course/ch07_Price_Action_Patterns/charts/gallery/manifest.json'))
    M += [x for x in v1 if x['label'] == 'Trigger']
    # entry types
    df = load('NIFTY', 'D'); E = [e for e in entry_types(df) if e['trap'] and e['L4']]
    if not E: E = [e for e in entry_types(load('BANKNIFTY', 'D')) if e['trap'] and e['L4'] and d_(load('BANKNIFTY','D'), e['lo']['i'], 'D') != FACTS['c_et']['date']]; sym = 'BANKNIFTY'
    else: sym = 'NIFTY'
    df = load(sym, 'D'); e = E[-1]; f = f"EntryTypes_{sym}_D_{df.index[e['lo']['i']]:%Y%m%d}.png"
    et_chart2(sym, 'D', e, G + f, 'Entry types on a turn from down to up')
    add('Entry types', sym, 'D', f, d_(df, e['lo']['i'], 'D'), f"{sym} · Daily · शेवटचे शिखर {fm(e['lh']['p'])}; प्रकार 1 सापळा, 2 शिखराआधी HL, 3 शिखरानंतरची पहिली माघार", 'held')
    json.dump(M, open(OUTD + G + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
    F('gallery', dict(n=len(M), failed=sum(m['outcome'] == 'failed' for m in M), by_label=dict(Counter(m['label'] for m in M))))
    # stale v1 gallery images (not in the v2 manifest) are listed for the report; files stay (no deletion outside scratchpad)
    import os
    F('gallery_unused_files', sorted(set(os.listdir(OUTD + G)) - {m['file'] for m in M} - {'manifest.json'}))


def stats():
    tab = {}
    for sym, tf in SYMS:
        cnt = Counter((e['kind'], str(e['res'])) for e in EX(sym, tf))
        tab[f'{sym}_{tf}'] = {f'{k}_{r}': v for (k, r), v in cnt.items()}
    tot = Counter()
    for v in tab.values():
        for k, n in v.items(): tot[k] += n
    F('endings_by_result', dict(per_set=tab, total=dict(tot)))


if __name__ == '__main__':
    sch_speed(); sch_extremes_v2(); sch_missing_link_v2()
    main_extremes(); main_rest(); stats(); gallery2()
    json.dump(FACTS, open(OUTD + 'facts_v2.json', 'w'), indent=1, ensure_ascii=False, default=str)
    print(json.dumps({k: v for k, v in FACTS.items() if k != 'endings_by_result'}, indent=1, ensure_ascii=False, default=str))
