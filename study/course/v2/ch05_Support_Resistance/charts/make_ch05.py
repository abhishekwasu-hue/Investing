"""Ch05 Support & Resistance: slide charts + gallery (python3 make_ch05.py [sch|main|gal])."""
from s5lib import *
G = OUTD + 'gallery/'
_L = {}


def LV_of(sym, tf):
    if (sym, tf) not in _L: _L[(sym, tf)] = levels(load(sym, tf))
    return _L[(sym, tf)]


def lvl_at(sym, tf, i):
    return next(x for x in LV_of(sym, tf) if x['p']['i'] == i)


def tl_at(sym, tf, i, side, ntouch=None):
    T = [t for t in trendlines(load(sym, tf), side=side) if t['p1']['i'] == i and t['touches'][-1]['i'] - i <= 88]
    T.sort(key=lambda t: -len(t['touches']))
    return T[0]


def channel(df, t):
    s = t['touches'][0]['i']; e = t['touches'][-1]['i']; opp = 'H' if t['side'] == 'L' else 'L'
    P = [p for p in zigzag(df, 1.5) if p['t'] == opp and s <= p['i'] <= e]
    off = [p['p'] - t['f'](p['i']) for p in P]
    j = max(range(len(P)), key=lambda k: off[k]) if t['side'] == 'L' else min(range(len(P)), key=lambda k: off[k])
    a = atr(df); o = off[j]
    return o, [p for p in P if abs(p['p'] - t['f'](p['i']) - o) <= 0.5 * a[p['i']]]


def T(df, i, tf): return df.index[i].strftime('%Y-%m-%d' if tf in ('W', 'D') else '%Y-%m-%d %H:%M')


# ------------------------------------------------------------- level-based charts
def level_items(x, b, label=None, col=None, touchcol=GOLD):
    col = col or (DN if x['res'] else UP)
    lab = label or (('Resistance ' if x['res'] else 'Support ') + fm(x['L']) + f" · {len(x['touches'])}x")
    return [('lvl', x['L'], x['touches'][0]['i'], b, lab, col, x['tol'])] + [('touch', t['i'], t['p'], touchcol) for t in x['touches']]


def lv_chart(sym, tf, i, fname, title, extra_b=12, maxlen=95, tags=False, brk_tag=False):
    df = load(sym, tf); x = lvl_at(sym, tf, i); s = x['touches'][0]['i']; e = x['touches'][-1]['i']
    a = max(0, s - 10); b = min(len(df), (x['brk'] if brk_tag and x['brk'] else e) + extra_b); b = min(b, a + maxlen)
    it = level_items(x, b)
    if tags:
        it.append(('tag', x['touches'][0]['i'], x['touches'][0]['p'], 'Touch 1', 'down' if not x['res'] else 'up', GOLD))
        it.append(('tag', e, x['touches'][-1]['p'], f"Touch {len(x['touches'])}", 'down' if not x['res'] else 'up', GOLD))
    if brk_tag and x['brk']:
        it.append(('touch', x['brk'], df.close.values[x['brk']], WHITE))
        it.append(('tag', x['brk'], df.close.values[x['brk']], 'Close through: level broken', 'up' if x['res'] else 'down', WHITE))
    level_chart(sym, tf, a, b, title, fname, it)
    return x, a, b


def flip_chart(sym, tf, i, fname, title):
    df = load(sym, tf); x = lvl_at(sym, tf, i); s = x['touches'][0]['i']; f = x['flip']
    a = max(0, s - 10); b = min(len(df), f['i'] + 14)
    c1 = DN if x['res'] else UP; c2 = UP if x['res'] else DN
    it = [('lvl', x['L'], s, b, 'Flip level ' + fm(x['L']), GOLD, x['tol'])]
    it += [('touch', t['i'], t['p'], c1) for t in x['touches']]
    it += [('touch', x['brk'], df.close.values[x['brk']], WHITE), ('tag', x['brk'], df.close.values[x['brk']], 'Break: close through', 'up' if x['res'] else 'down', WHITE),
           ('touch', f['i'], f['p'], c2), ('tag', f['i'], f['p'], 'Retest from the other side holds', 'down' if x['res'] else 'up', c2)]
    it.append(('tag', s, x['touches'][0]['p'], 'Acted as ' + ('resistance' if x['res'] else 'support'), 'up' if x['res'] else 'down', c1))
    level_chart(sym, tf, a, b, title, fname, it)
    return x, a, b


def round_chart(sym, tf, step, s0, fname, title):
    df = load(sym, tf); r = next(r for r in round_hits(df, step) if r['s'] == s0)
    a = max(0, r['s'] - 12); b = min(len(df), r['e'] + 14)
    it = [('lvl', r['R'], a, b, 'Round number ' + fm(r['R']), GOLD, r['tol'])] + [('touch', q['i'], q['p'], WHITE) for q in r['hits']]
    level_chart(sym, tf, a, b, title, fname, it)
    return r, a, b


def tl_chart(sym, tf, i, side, fname, title, chan=False, brk=False, maxlen=100):
    df = load(sym, tf); t = tl_at(sym, tf, i, side); s = t['p1']['i']; e = t['touches'][-1]['i']
    a = max(0, s - 8); b = min(len(df), ((t['brk'] if (brk and t['brk']) else e) + 12)); b = min(b, a + maxlen)
    col = UP if side == 'L' else DN
    it = [('line', s, t['f'](s), b - 1, t['f'](b - 1), col, ('Up trend line' if side == 'L' else 'Down trend line'))]
    it += [('touch', q['i'], q['p'], GOLD) for q in t['touches']]
    it.append(('tag', t['touches'][2]['i'], t['touches'][2]['p'], '3rd touch confirms the line', 'down' if side == 'L' else 'up', GOLD))
    nc = 0
    if chan:
        o, tch = channel(df, t); nc = len(tch)
        it.append(('line', s, t['f'](s) + o, b - 1, t['f'](b - 1) + o, GREY, 'Channel line'))
        it += [('touch', q['i'], q['p'], WHITE) for q in tch]
    if brk and t['brk']:
        it += [('touch', t['brk'], df.close.values[t['brk']], WHITE), ('tag', t['brk'], df.close.values[t['brk']], 'Close through the line', 'down' if side == 'L' else 'up', WHITE)]
    level_chart(sym, tf, a, b, title, fname, it)
    return t, a, b, nc


# ------------------------------------------------------------- schematic
def sch_outcomes():
    fig, axs = plt.subplots(1, 3, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Three things price can do at a level', color=TXT, fontsize=12, fontweight='bold', x=0.01, ha='left', y=0.97)
    cases = [('1. Rejected (bounce)', [(0, 8), (1.5, 5.6), (2.2, 6.6), (3.2, 4.1), (3.9, 5.2), (4.6, 4.05), (6, 8.4)], UP, 'Buyers defend the level:\nbuy signal near it,\nstop below the zone'),
             ('2. Broken, then retested', [(0, 8), (1.5, 5.2), (2.2, 6.3), (3.0, 4.1), (3.8, 2.2), (4.5, 3.95), (6, 0.8)], DN, 'Close through, pull back\nto the level from below:\nold support now resists'),
             ('3. False break (trap)', [(0, 8), (1.5, 5.4), (2.3, 6.6), (3.1, 4.1), (3.6, 3.1), (4.0, 4.6), (6, 8.6)], GOLD, 'Pokes below, closes back\nabove: sellers trapped,\nfast move the other way')]
    for ax, (t, pts, c, note) in zip(axs, cases):
        ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_color(GRID)
        ax.add_patch(Rectangle((-0.3, 3.7), 6.6, 0.8, color=UP, alpha=0.18))
        ax.plot([-0.3, 6.3], [4.1, 4.1], color=UP, lw=1.4, ls='--')
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=WHITE, lw=2.4)
        ax.set_title(t, color=c, fontsize=12.5, fontweight='bold')
        txt(ax, 3.0, -1.2, note, TXT, 11)
        txt(ax, 0.2, 3.35, 'Support zone', UP, 10.5, ha='left')
        ax.set_xlim(-0.4, 6.4); ax.set_ylim(-2.6, 9.6)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save_to(fig, OUTD + 'chart_outcomes.png')


# ------------------------------------------------------------- special real charts
def prev_candle_chart():
    sym = 'NIFTY'; m = load(sym, '15M'); D = load(sym, 'D')
    days = [pd.Timestamp('2026-07-28'), pd.Timestamp('2026-07-29'), pd.Timestamp('2026-07-30')]
    sel = m[(m.index.normalize() >= days[0]) & (m.index.normalize() <= days[-1])]
    a = m.index.get_loc(sel.index[0]); b = m.index.get_loc(sel.index[-1]) + 1
    d = m.iloc[a:b]; nb = len(d)
    fig, ax = base(d, f"NIFTY · 15 Min · Previous daily candle high / low / close as levels", pad=0.18, tf='15M', right=0.80)
    pl = Placer(fig, ax, d, 0); rx = []
    for k, day in enumerate(days):
        prev = D.loc[D.index < day].iloc[-1]
        xs = [i for i in range(nb) if d.index[i].normalize() == day]; x0, x1 = xs[0] - 0.5, xs[-1] + 0.5
        for y, nm, c in [(prev.high, 'PH', DN), (prev.low, 'PL', UP), (prev.close, 'PC', GOLD)]:
            hline(ax, x0, x1, y, c, ls='-' if nm != 'PC' else '--', lw=1.4)
        if k: ax.plot([x0, x0], list(ax.get_ylim()), color=GRID, lw=1, ls=':')
        if k == len(days) - 1:
            rx += [(prev.high, f'Prev. high {fm(prev.high)}', DN), (prev.low, f'Prev. low {fm(prev.low)}', UP), (prev.close, f'Prev. close {fm(prev.close)}', GOLD)]
        # reactions: bars touching the levels and closing back
        tol = 0.35 * np.median(atr(m)[a:b])
        for i in xs:
            o, h, l, c = d.iloc[i][['open', 'high', 'low', 'close']]
            if abs(h - prev.high) <= tol and c < prev.high: circle(ax, i, h, DN, 150); pl.add_box(i - 0.5, h, 14, 14)
            if abs(l - prev.low) <= tol and c > prev.low: circle(ax, i, l, UP, 150); pl.add_box(i - 0.5, l, 14, 14)
    margin_labels(ax, nb - 0.2, nb + 1.2, rx, fs=FS, gapf=0.085, pl=pl)
    save_to(fig, OUTD + 'chart_prev_candle.png')


def ma_chart():
    sym = 'NIFTY'; df = load(sym, 'D'); a = df.index.get_loc(pd.Timestamp('2018-11-01')); b = df.index.get_loc(pd.Timestamp('2019-03-08')) + 1
    s200 = df.close.rolling(200).mean().values; at = atr(df)
    hits = [i for i in range(a, b) if abs(df.low.values[i] - s200[i]) <= 0.3 * at[i] and df.close.values[i] > s200[i]]
    keep = []
    for i in hits:
        if not keep or i - keep[-1] > 4: keep.append(i)
    it = [('sma', 200, GOLD, '200-day average'), ('sma', 50, BLUE, '50-day average')] + [('touch', i, df.low.values[i], WHITE) for i in keep]
    it.append(('tag', keep[1], df.low.values[keep[1]], 'Low tests the 200-day average, close stays above', 'down', WHITE))
    level_chart(sym, 'D', a, b, 'Moving average as a moving level', 'chart_ma.png', it, pad=0.18)
    return len(keep)


def zone_chart():
    sym, tf, i = 'BANKNIFTY', '15M', 1161
    df = load(sym, tf); x = lvl_at(sym, tf, i); t = x['touches']
    lo = min(q['p'] for q in t); hi = max(df.iloc[q['i']][['open', 'close']].min() for q in t)
    s = t[0]['i']; e = t[-1]['i']; a = max(0, s - 10); b = min(len(df), e + 12)
    it = [('hband', lo, hi, UP, f'Zone {fm(lo)}-{fm(hi)}'), ('dash', x['L'], s, b, GREY)]
    it += [('touch', q['i'], q['p'], GOLD) for q in t]
    lowest = min(t, key=lambda q: q['p'])
    it.append(('tag', lowest['i'], lowest['p'], 'Wick pokes below the line, zone holds', 'down', GOLD))
    level_chart(sym, tf, a, b, 'A level is a zone, not a single line', 'chart_zone.png', it, pad=0.2)


def wick_chart():
    sym, tf, i = 'NIFTY', 'D', 1588
    df = load(sym, tf); x = lvl_at(sym, tf, i); s = x['touches'][0]['i']; e = x['touches'][-1]['i']
    a = max(0, s - 12); b = min(len(df), e + 14)
    it = level_items(x, b, label='Wick level ' + fm(x['L']), touchcol=WHITE)
    it.append(('tag', x['touches'][1]['i'], x['touches'][1]['p'], 'Long lower wicks: buyers pushed back', 'down', WHITE))
    level_chart(sym, tf, a, b, 'Daily wick extremes build a level', 'chart_wicks.png', it)
    return x


def grade_chart():
    sym, tf = 'NIFTY', 'D'; df = load(sym, tf); a, e = 2520, 2610
    at = atr(df); c = df.close.values
    cand = []
    for x in LV_of(sym, tf):
        p = x['p']
        if not (a <= p['i'] <= e - 5): continue
        if x['brk'] is not None and x['brk'] <= e: continue
        t = [q for q in x['touches'] if q['i'] <= e]
        react = max(abs(df.close.values[min(len(df) - 1, q['i'] + 8)] - x['L']) / at[q['i']] for q in t)
        score = len(t) * 2 + (2 if e - t[-1]['i'] < 25 else 0) + (2 if react > 4 else 1 if react > 2 else 0)
        cand.append((score, x, t, react))
    cand.sort(key=lambda z: -z[0]); pick = []
    for z in cand:
        if all(abs(z[1]['L'] - y[1]['L']) > 2.5 * at[e] for y in pick): pick.append(z)
        if len(pick) == 3: break
    it = []; info = []
    for k, (sc, x, t, rc) in enumerate(pick):
        col = [GOLD, BLUE, GREY][k]
        lab = f"{'ABC'[k]}: {len(t)} touch{'es' if len(t) > 1 else ''} · score {sc}"
        it.append(('lvl', x['L'], t[0]['i'], e + 1, lab, col, x['tol'])); it += [('touch', q['i'], q['p'], col) for q in t]
        info.append(dict(L=round(x['L']), touches=len(t), score=sc, react=round(rc, 1), last=e - t[-1]['i']))
    level_chart(sym, tf, a, e + 1, 'Grading levels: touches, recency, reaction', 'chart_grade.png', it)
    return info


def confluence_chart():
    sym, tf = 'BANKNIFTY', 'D'; df = load(sym, tf)
    x = lvl_at(sym, tf, 582); t = [t for t in trendlines(df, side='L') if t['p1']['i'] == 549][0]
    q = next(q for q in t['touches'] if q['i'] == 617)
    a, b = 540, 632
    it = [('lvl', x['L'], x['touches'][0]['i'], b, 'Flip level ' + fm(x['L']), GOLD, x['tol']),
          ('line', t['p1']['i'], t['f'](t['p1']['i']), b - 1, t['f'](b - 1), UP, 'Up trend line')]
    it += [('touch', p['i'], p['p'], UP) for p in t['touches'] if p['i'] <= b]
    it += [('touch', q['i'], q['p'], GOLD), ('tag', q['i'], q['p'], 'Trend line meets the flip level: confluence', 'down', GOLD)]
    level_chart(sym, tf, a, b, 'Confluence: trend line + horizontal level', 'chart_confluence.png', it, pad=0.18)


def quarters_chart():
    sym, tf = 'BANKNIFTY', 'D'; df = load(sym, tf)
    piv = zigzag(df, 2.0); r = next(r for r in ranges(df, label_struct(piv), 0.3, 6) if r['s'] == 640)
    a, b = max(0, r['s'] - 10), min(len(df), r['e'] + 14); top, bot = r['top'], r['bot']; q = (top - bot) / 4
    it = [('hband', top - q, top, DN, 'Top quarter: sell side'), ('hband', bot, bot + q, UP, 'Bottom quarter: buy side'),
          ('lvl', bot + 2 * q, r['s'], r['e'], 'Middle: no edge', GREY, 0), ('lvl', top, r['s'], r['e'], '', DN, 0), ('lvl', bot, r['s'], r['e'], '', UP, 0)]
    for p in r['piv']: it.append(('touch', p['i'], p['p'], WHITE))
    level_chart(sym, tf, a, b, 'Range quarters: act only near the edges', 'chart_quarters.png', it, pad=0.12)
    return r


def main_charts():
    info = {}
    lv_chart('NIFTY', 'D', 2563, 'chart_support.png', 'Support: buyers defend the same price again and again')
    lv_chart('NIFTY', '15M', 623, 'chart_resistance.png', 'Resistance: sellers defend the same price')
    prev_candle_chart()
    x = lvl_at('BANKNIFTY', 'D', 2475); df = load('BANKNIFTY', 'D'); s = x['touches'][0]['i']; e = x['touches'][-1]['i']
    it = level_items(x, min(len(df), e + 30), label='Old swing high ' + fm(x['L']))
    it += [('tag', s, x['touches'][0]['p'], 'Swing high', 'up', GOLD), ('tag', e, x['touches'][-1]['p'], 'Same price stops it again', 'up', GOLD)]
    level_chart('BANKNIFTY', 'D', max(0, s - 8), min(len(df), e + 30), 'Prior swing high becomes a level', 'chart_prior_swing.png', it)
    info['wick'] = wick_chart()['L']
    round_chart('BANKNIFTY', 'W', 1000, 487, 'chart_round.png', 'Round number 50,000 attracts reactions')
    info['ma_touches'] = ma_chart()
    zone_chart()
    info['grade'] = grade_chart()
    flip_chart('NIFTY', 'D', 313, 'chart_flip.png', 'Role reversal: resistance becomes support')
    tl_chart('BANKNIFTY', 'D', 366, 'L', 'chart_trendline.png', 'Trend line: three or more touches')
    tl_chart('NIFTY', 'W', 103, 'L', 'chart_channel.png', 'Channel: trend line + parallel line', chan=True)
    confluence_chart()
    info['quarters'] = quarters_chart()['top']
    print(info)


# ------------------------------------------------------------- gallery
BADGE = {'Support': 'आधार टिकला', 'Resistance': 'अडथळा टिकला', 'Role reversal': 'भूमिका बदलली', 'Round number': 'गोल आकडा',
         'Trend line': 'ट्रेंड लाइन टिकली', 'Failed level': 'पातळी मोडली'}


def gallery():
    M = []
    def add(label, sym, tf, file, date, cap, oc='held'):
        M.append(dict(file=file, label=label, tf=TFN[tf], sym=sym, date=date, outcome=oc, badge_mr=BADGE[label] if oc == 'held' else 'मोडले (Failed)', caption_mr=cap))
    for label, sym, tf, i in [('Support', 'BANKNIFTY', '15M', 1161), ('Support', 'NIFTY', 'W', 480), ('Support', 'NIFTY', '15M', 229),
                              ('Resistance', 'BANKNIFTY', 'D', 69), ('Resistance', 'BANKNIFTY', '1H', 396), ('Resistance', 'NIFTY', '15M', 178)]:
        df = load(sym, tf); f = f"{label}_{sym}_{tf}_{df.index[i]:%Y%m%d}.png"
        x, a, b = lv_chart(sym, tf, i, 'gallery/' + f, f"{label}: repeated touches of one price")
        n = len(x['touches'])
        cap = f"{sym} · {TFN[tf]} · {x['L']:,.0f} जवळ {n} वेळा {'विक्रेत्यांनी भाव रोखला' if x['res'] else 'खरेदीदारांनी भाव सावरला'}; प्रत्येक स्पर्शानंतर उलट प्रतिक्रिया"
        add(label, sym, tf, f, T(df, i, tf), cap)
    for sym, tf, i in [('BANKNIFTY', 'D', 381), ('NIFTY', 'D', 135), ('BANKNIFTY', 'W', 508), ('NIFTY', '15M', 379)]:
        df = load(sym, tf); f = f"Flip_{sym}_{tf}_{df.index[i]:%Y%m%d}.png"
        x, a, b = flip_chart(sym, tf, i, 'gallery/' + f, 'Role reversal after a break')
        cap = f"{sym} · {TFN[tf]} · {x['L']:,.0f}: आधी {'अडथळा' if x['res'] else 'आधार'}, क्लोजने मोडला, नंतर उलट बाजूने परत आल्यावर {'आधार' if x['res'] else 'अडथळा'} बनला"
        add('Role reversal', sym, tf, f, T(df, i, tf), cap)
    for sym, tf, step, s0 in [('NIFTY', 'W', 500, 552), ('BANKNIFTY', '1H', 500, 119), ('NIFTY', 'D', 500, 2571)]:
        df = load(sym, tf); f = f"Round_{sym}_{tf}_{df.index[s0]:%Y%m%d}.png"
        r, a, b = round_chart(sym, tf, step, s0, 'gallery/' + f, 'Round number as a level')
        cap = f"{sym} · {TFN[tf]} · गोल आकडा {r['R']:,.0f} जवळ {len(r['hits'])} स्विंग टोके; भाव या आकड्याभोवती वारंवार थांबला"
        add('Round number', sym, tf, f, T(df, s0, tf), cap)
    for sym, tf, i, side, ch in [('BANKNIFTY', 'W', 460, 'L', True), ('BANKNIFTY', '15M', 991, 'H', False), ('NIFTY', '15M', 1321, 'L', True), ('NIFTY', 'D', 419, 'H', False)]:
        df = load(sym, tf); f = f"Trendline_{sym}_{tf}_{df.index[i]:%Y%m%d}.png"
        t, a, b, nc = tl_chart(sym, tf, i, side, 'gallery/' + f, ('Up' if side == 'L' else 'Down') + ' trend line' + (' and channel' if ch else ''), chan=ch)
        cap = f"{sym} · {TFN[tf]} · {'चढती' if side == 'L' else 'उतरती'} ट्रेंड लाइन, {len(t['touches'])} स्पर्श" + (f"; समांतर चॅनेल रेषेला {nc} स्पर्श" if ch else "")
        add('Trend line', sym, tf, f, T(df, i, tf), cap)
    # failures
    for sym, tf, i in [('NIFTY', 'D', 387), ('BANKNIFTY', 'W', 213)]:
        df = load(sym, tf); f = f"Failed_{sym}_{tf}_{df.index[i]:%Y%m%d}.png"
        x, a, b = lv_chart(sym, tf, i, 'gallery/' + f, 'Level fails: close through after many touches', brk_tag=True, tags=False)
        cap = f"{sym} · {TFN[tf]} · {x['L']:,.0f} ला {len(x['touches'])} स्पर्श झाले; प्रत्येक स्पर्शाने ऑर्डर्स संपल्या आणि शेवटी क्लोजने पातळी मोडली"
        add('Failed level', sym, tf, f, T(df, i, tf), cap, 'failed')
    df = load('BANKNIFTY', 'W'); i = 197; f = f"Failed_BANKNIFTY_W_TL_{df.index[i]:%Y%m%d}.png"
    t, a, b, nc = tl_chart('BANKNIFTY', 'W', 197, 'L', 'gallery/' + f, 'Trend line fails: close through the line', brk=True)
    add('Failed level', 'BANKNIFTY', 'W', f, T(df, i, 'W'), f"BANKNIFTY · Weekly · {len(t['touches'])} स्पर्शांची चढती ट्रेंड लाइन क्लोजने मोडली; त्यानंतर मोठी घसरण", 'failed')
    json.dump(M, open(G + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
    print(len(M), 'gallery')


if __name__ == '__main__':
    import sys
    w = sys.argv[1:] or ['sch', 'main', 'gal']
    if 'sch' in w: sch_outcomes()
    if 'main' in w: main_charts()
    if 'gal' in w: gallery()
