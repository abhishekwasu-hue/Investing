"""Chapter 06 v2 charts (supply / demand). Run: python3 make_ch06_v2.py
Zones from v2/lib/sd_v2.py: comparison legs / bases, proximal on the body, distal = base wick extreme,
lifecycle sweep / broken / flipped / dead.
Outcome of a visit by structure only: held = a swing formed away from the zone before it broke; failed = broken
(close beyond + swing formed beyond) before any swing away. No bar counts, no ratios. Closed bars only."""
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'lib')))
import pa_v2 as P
import sd_v2 as S
from pa_v2 import *
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
F = P.Facts(OUT + 'facts_v2.json')
SYM = 'BANKNIFTY'
TFL = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min'}


def first_reaction(df, piv0, z):
    """After the first visit: the first swing formed away from the zone (demand: a swing high above the zone,
    supply: a swing low below), known before the zone broke. Returns (visit, pivot or None, outcome)."""
    L = z['life']
    if not L['visits']: return None, None, None
    v = L['visits'][0]
    brk = L['broken'] if L['broken'] is not None else 10 ** 9
    lo_, hi_ = sorted([z['prox'], z['dist']])
    for p in piv0:
        if p['i'] < v or p['c'] > brk: continue
        if z['side'] == 'demand' and p['t'] == 'H' and p['p'] > hi_: return v, p, 'held'
        if z['side'] == 'supply' and p['t'] == 'L' and p['p'] < lo_: return v, p, 'held'
    if L['broken'] is not None: return v, None, 'failed'
    return v, None, None


def candidates(tf, form=None):
    df = P.load(SYM, tf); piv = P.swings(df, 1); piv0 = P.swings(df, 0)
    Z = S.zones(df, piv, life_piv=piv0)
    out = []
    for z in Z:
        if form and z['form'] != form: continue
        v, rp, oc = first_reaction(df, piv0, z)
        if oc is None: continue
        end = rp['c'] if rp else z['life']['broken']
        z.update(v=v, rp=rp, oc=oc, end=end, span=end - z['li'])
        out.append(z)
    return df, piv, piv0, out


def zone_chart(df, piv, z, title, fn, tf, show_life=True, extra_right=8, pre=14, tags=True, label_prefix=''):
    a = max(0, z['li'] - pre); b = min(len(df), z['end'] + extra_right); d = df.iloc[a:b]; nb = len(d)
    col = UP if z['side'] == 'demand' else DN
    lo_, hi_ = sorted([z['prox'], z['dist']])
    yl = (min(d.low.min(), lo_), max(d.high.max(), hi_)); r = yl[1] - yl[0]
    fig, ax = P.base(d, title, tf=tf, ylim=(yl[0] - 0.14 * r, yl[1] + 0.14 * r), right=0.80)
    xb = z['b0'] - a - 0.5
    P.band(ax, xb, nb, lo_, hi_, col, 0.2)
    ax.plot([xb, nb], [z['prox'], z['prox']], color=col, lw=1.4, zorder=2)
    ax.plot([xb, nb], [z['dist'], z['dist']], color=col, lw=1.0, ls='--', zorder=2)
    pl = Placer(fig, ax, d)
    margin_labels(ax, nb - 0.3, nb + 0.6, [(z['prox'], f"Proximal {fm(z['prox'])}", col), (z['dist'], f"Distal {fm(z['dist'])}", col)], fs=9.5, pl=pl)
    if tags:
        pl.tag('Leg-in', (z['li'] - a, d.high.iloc[z['li'] - a] if z['form'][0] == 'R' else d.low.iloc[z['li'] - a]),
               'up' if z['form'][0] == 'R' else 'down', fs=10)
        mid = (z['b0'] + z['lo'] - 1) / 2 - a
        pl.tag('Base', (mid, lo_ if z['side'] == 'demand' else hi_), 'down' if z['side'] == 'demand' else 'up', fs=10)
        pl.tag('Leg-out', (z['lo'] - a, d.high.iloc[z['lo'] - a] if z['side'] == 'demand' else d.low.iloc[z['lo'] - a]),
               'up' if z['side'] == 'demand' else 'down', fs=10)
    if show_life and z.get('v') is not None:
        vx = z['v'] - a; vy = d.low.iloc[vx] if z['side'] == 'demand' else d.high.iloc[vx]
        P.circle(ax, vx, vy); pl.add_box(vx - 0.6, vy, 22, 22)
        pl.tag(label_prefix + 'First return', (vx, vy), 'down' if z['side'] == 'demand' else 'up', fs=10)
        if z['oc'] == 'held' and z['rp'] is not None:
            rx = z['rp']['i'] - a
            pl.tag(f"Swing away: {'+' if z['side']=='demand' else '-'}{fm(abs(z['rp']['p'] - z['prox']))} pts", (rx, z['rp']['p']),
                   'up' if z['side'] == 'demand' else 'down', color=col, fs=10)
        elif z['oc'] == 'failed':
            bx = z['life']['broken'] - a
            P.circle(ax, bx, d.close.iloc[bx], col=WHITE, s=220)
            pl.tag('Close beyond + swing beyond: broken', (bx, d.low.iloc[bx] if z['side'] == 'demand' else d.high.iloc[bx]),
                   'down' if z['side'] == 'demand' else 'up', color=WHITE, fs=10)
    if pl.warn: print('WARN', fn, pl.warn)
    P.save_to(fig, OUT + fn)
    return dict(form=z['form'], tf=tf, date=str(df.index[z['lo']]), prox=round(z['prox']), dist=round(z['dist']),
                nbase=z['nbase'],
                first_return=str(df.index[z['v']]) if z.get('v') is not None else None, outcome=z.get('oc'),
                reaction=round(abs(z['rp']['p'] - z['prox'])) if z.get('rp') else None,
                broken=str(df.index[z['life']['broken']]) if z['life']['broken'] is not None else None)


def pick(cands, oc="held", maxspan=70, minspan=6, key=None):
    c = [z for z in cands if z['oc'] == oc and minspan <= z['span'] <= maxspan]
    c.sort(key=key or (lambda z: -abs(z['rp']['p'] - z['prox']) / max(1, abs(z['prox'] - z['dist'])) if z.get('rp') else 0))
    return c


def formations():
    out = {}
    for form in ('DBR', 'RBR', 'RBD', 'DBD'):
        df, piv, piv0, C = candidates('D', form)
        allc = pick(C, key=lambda z: -abs(z['rp']['p'] - z['prox']))
        c = [z for z in allc if z['t'].year >= 2019 and 2 <= z['nbase'] <= 4 and z['span'] <= 45] or [z for z in allc if 2 <= z['nbase'] <= 4 and z['span'] <= 45] or [z for z in allc if z['t'].year >= 2017 and z['span'] <= 45] or allc
        z = c[0]
        nm = {'DBR': 'Drop-Base-Rally', 'RBR': 'Rally-Base-Rally', 'RBD': 'Rally-Base-Drop', 'DBD': 'Drop-Base-Drop'}[form]
        out[form] = zone_chart(df, piv, z, f"{SYM} · Daily · {form} ({nm}) {'demand' if form[-1]=='R' else 'supply'} zone", f'chart_{form}.png', 'D')
    F.put('formations', out)


def prox_dist():
    df, piv, piv0, C = candidates('D', 'DBR')
    c = [z for z in pick(C) if z['t'].year >= 2019 and z['nbase'] >= 2] or pick(C)
    z = c[0]
    a = max(0, z['li'] - 6); b = min(len(df), z['lo'] + 12); d = df.iloc[a:b]; nb = len(d)
    lo_, hi_ = sorted([z['prox'], z['dist']])
    fig, ax = P.base(d, f'{SYM} · Daily · proximal (body) and distal (wick) lines of a demand zone', tf='D', right=0.78)
    xb = z['b0'] - a - 0.5
    P.band(ax, xb, nb, lo_, hi_, UP, 0.2)
    ax.plot([xb, nb], [z['prox'], z['prox']], color=UP, lw=1.5); ax.plot([xb, nb], [z['dist'], z['dist']], color=UP, lw=1.1, ls='--')
    o, c_ = df.open.values, df.close.values
    base = list(range(z['b0'], z['lo']))
    kt = max(base, key=lambda k: max(o[k], c_[k])); kl = min(base, key=lambda k: df.low.values[k])
    pl = Placer(fig, ax, d)
    margin_labels(ax, nb - 0.3, nb + 0.6, [(z['prox'], f"Proximal {fm(z['prox'])}", UP), (z['dist'], f"Distal {fm(z['dist'])}", UP)], fs=9.5, pl=pl)
    pl.tag('Highest body top of the base = Proximal', (kt - a, max(o[kt], c_[kt])), 'up', fs=10)
    pl.tag('Lowest wick of the base = Distal', (kl - a, df.low.values[kl]), 'down', fs=10)
    pl.tag('Leg-in (not part of the zone)', (z['li'] - a, df.high.values[z['li']]), 'up', fs=10)
    pl.tag('Leg-out', (z['lo'] - a, df.high.values[z['lo']]), 'up', fs=10)
    if pl.warn: print('WARN prox', pl.warn)
    P.save_to(fig, OUT + 'chart_prox_dist.png')
    book_dist = min(df.low.values[z['li']], z['dist'])
    F.put('prox_dist', dict(date=str(df.index[z['lo']].date()), prox=round(z['prox']), dist=round(z['dist']),
                            height=round(z['prox'] - z['dist']), nbase=z['nbase'], book_distal_with_leg=round(book_dist)))


def erc_nrc():
    """Leg vs base by comparison with the neighbours (no % thresholds)."""
    df, piv, piv0, C = candidates('D')
    c = [z for z in pick(C) if z['t'].year >= 2023 and z['nbase'] >= 2] or [z for z in pick(C) if z['nbase'] >= 2]
    z = c[0]
    a = max(0, z['li'] - 10); b = min(len(df), z['lo'] + 8); d = df.iloc[a:b]; nb = len(d)
    fig, ax = P.base(d, f"{SYM} · Daily · leg candles (big, directional) vs base candles (small) - compared with neighbours", tf='D', right=0.95)
    o, h, l, c_ = [df[x].values for x in ('open', 'high', 'low', 'close')]
    for k, nm, col in [(z['li'], 'Leg-in: bigger than\nthe base candles', GOLD), (z['lo'], 'Leg-out: body bigger than\nits wicks and its leg', GOLD)]:
        ax.axvspan(k - a - 0.45, k - a + 0.45, color=col, alpha=0.10)
    ax.axvspan(z['b0'] - a - 0.45, z['lo'] - a - 0.55, color=BLUE, alpha=0.14)
    pl = Placer(fig, ax, d)
    pl.tag('Leg-in: bigger than the base candles', (z['li'] - a, h[z['li']] if c_[z['li']] > o[z['li']] else l[z['li']]), 'up' if c_[z['li']] > o[z['li']] else 'down', fs=10)
    pl.tag('Base: smaller than both legs', ((z['b0'] + z['lo'] - 1) / 2 - a, min(l[z['b0']:z['lo']])), 'down', color=BLUE, fs=10)
    pl.tag('Leg-out: body > both wicks, bigger than its leg', (z['lo'] - a, h[z['lo']] if c_[z['lo']] > o[z['lo']] else l[z['lo']]), 'up' if c_[z['lo']] > o[z['lo']] else 'down', fs=10)
    if pl.warn: print('WARN erc', pl.warn)
    P.save_to(fig, OUT + 'chart_erc_nrc.png')
    F.put('erc_nrc', dict(date=str(df.index[z['lo']].date()), form=z['form'], nbase=z['nbase']))


def book_states():
    """Book view (S13): fresh / tested / close beyond distal, on v2 zones."""
    df, piv, piv0, C = candidates('D')
    res = {}
    # fresh: born, no visit for a while (show only up to the right edge before the first visit)
    allz = S.zones(df, piv, life_piv=piv0)
    fr = [z for z in allz if z['t'].year >= 2021 and z['life']['visits'] and 20 <= z['life']['visits'][0] - z['lo'] <= 40]
    z = fr[-1]; z = dict(z); z['end'] = z['life']['visits'][0] - 2; z['v'] = None
    res['fresh'] = zone_chart(df, piv, z, f'{SYM} · Daily · fresh zone (price has not come back yet)', 'chart_fresh.png', 'D', show_life=False, extra_right=0)
    t = [z for z in pick(C) if z['t'].year >= 2021 and z['t'].year <= 2024][1]
    res['tested'] = zone_chart(df, piv, t, f'{SYM} · Daily · tested zone (price came back and left)', 'chart_tested.png', 'D')
    # book "violated": first close beyond the distal (book wording)
    f = [z for z in C if z['oc'] == 'failed' and z['t'].year >= 2021 and 15 <= z['span'] <= 60][0]
    res['violated'] = zone_chart(df, piv, f, f'{SYM} · Daily · close beyond the distal (book: violated)', 'chart_violated.png', 'D')
    F.put('book_states', res)


def life_states():
    """Method view (S13b): sweep / broken (not flipped) / flipped, each a real BANKNIFTY case."""
    df = P.load(SYM, 'D'); piv = P.swings(df, 1); piv0 = P.swings(df, 0)
    Z = S.zones(df, piv, life_piv=piv0)
    res = {}
    def win(z, last):
        return max(0, z['li'] - 8), min(len(df), last + 8)
    # sweep: a close beyond, back inside before a swing formed beyond, then a swing away
    sw = []
    for z in Z:
        L = z['life']
        if L['sweeps'] and z['t'].year >= 2019:
            s0 = L['sweeps'][0]; lo_, hi_ = sorted([z['prox'], z['dist']])
            nxt = [p for p in piv0 if p['i'] > s0 and ((z['side'] == 'demand' and p['t'] == 'H' and p['p'] > hi_) or (z['side'] == 'supply' and p['t'] == 'L' and p['p'] < lo_))]
            if nxt and (L['broken'] is None or nxt[0]['c'] < L['broken']) and nxt[0]['c'] - z['li'] <= 75:
                sw.append((z, s0, nxt[0]))
    z, s0, rp = sw[0]
    res['sweep'] = life_chart(df, z, s0, rp, 'sweep', 'chart_life_sweep.png', piv0)
    br = [z for z in Z if z['life']['broken'] is not None and z['life']['flipped'] is None and z['t'].year >= 2019 and z['life']['broken'] - z['li'] <= 70]
    z = br[0]
    res['broken'] = life_chart(df, z, z['life']['out'], None, 'broken', 'chart_life_broken.png', piv0)
    fl = [z for z in Z if z['life']['flipped'] is not None and z['t'].year >= 2019 and z['life']['flipped'] - z['li'] <= 60 and z['life']['visits_flip']]
    z = fl[0]
    res['flipped'] = life_chart(df, z, z['life']['out'], None, 'flipped', 'chart_life_flipped.png', piv0)
    dead = [z for z in Z if z['life']['dead'] is not None]
    F.put('life_states', res)
    F.put('life_counts_D', dict(zones=len(Z), sweep_any=sum(1 for z in Z if z['life']['sweeps']), broken=sum(1 for z in Z if z['life']['broken'] is not None),
                                flipped=sum(1 for z in Z if z['life']['flipped'] is not None), dead=len(dead)))


def life_chart(df, z, ev, rp, kind, fn, piv0):
    L = z['life']
    if kind == 'sweep': last = rp['c'] if rp else ev + 10
    elif kind == 'broken': last = L['broken'] + 12
    else: last = (L['visits_flip'][0] + 6) if L['visits_flip'] else L['flipped'] + 10
    a = max(0, z['li'] - 8); b = min(len(df), last + 4); d = df.iloc[a:b]; nb = len(d)
    col = UP if z['side'] == 'demand' else DN; lo_, hi_ = sorted([z['prox'], z['dist']])
    yl = (min(d.low.min(), lo_), max(d.high.max(), hi_)); r = yl[1] - yl[0]
    title = {'sweep': 'sweep: close beyond, back inside before a swing forms beyond - role kept',
             'broken': 'broken: close beyond AND a swing formed beyond - not a trade location yet',
             'flipped': 'flipped: beyond the zone AND beyond the far-side swing - role reverses'}[kind]
    fig, ax = P.base(d, f'{SYM} · Daily · {title}', tf='D', ylim=(yl[0] - 0.14 * r, yl[1] + 0.14 * r), right=0.80)
    xb = z['b0'] - a - 0.5
    P.band(ax, xb, nb, lo_, hi_, col, 0.2)
    ax.plot([xb, nb], [z['prox'], z['prox']], color=col, lw=1.3); ax.plot([xb, nb], [z['dist'], z['dist']], color=col, lw=1.0, ls='--')
    pl = Placer(fig, ax, d)
    margin_labels(ax, nb - 0.3, nb + 0.6, [(hi_, f"{fm(hi_)}", col), (lo_, f"{fm(lo_)}", col)], fs=9.5, pl=pl)
    pl.tag(f"{z['form']} {z['side']} zone", ((z['b0'] + z['lo'] - 1) / 2 - a, hi_ if z['side'] == 'supply' else lo_), 'up' if z['side'] == 'supply' else 'down', color=col, fs=10)
    c = df.close.values; h = df.high.values; l = df.low.values
    bd = 'down' if z['side'] == 'demand' else 'up'
    ex = ev - a; P.circle(ax, ex, c[ev], col=WHITE, s=200); pl.add_box(ex - 0.6, c[ev], 20, 20)
    pl.tag('Close beyond', (ex, l[ev] if z['side'] == 'demand' else h[ev]), bd, color=WHITE, fs=10)
    info = dict(form=z['form'], side=z['side'], date=str(df.index[z['lo']].date()), lo=round(lo_), hi=round(hi_), close_beyond=str(df.index[ev].date()))
    if kind == 'sweep':
        back = next(k for k in range(ev + 1, len(df)) if (c[k] >= lo_ if z['side'] == 'demand' else c[k] <= hi_))
        pl.tag('Back inside: no swing formed beyond', (back - a, c[back]), 'up' if z['side'] == 'demand' else 'down', color=GOLD, fs=10)
        pl.tag(f"Swing away: {fm(abs(rp['p'] - z['prox']))} pts", (rp['i'] - a, rp['p']), 'up' if z['side'] == 'demand' else 'down', color=col, fs=10)
        info.update(back_inside=str(df.index[back].date()), reaction=round(abs(rp['p'] - z['prox'])))
    if kind in ('broken', 'flipped'):
        fp = [p for p in piv0 if p['i'] >= L['out'] and p['c'] <= L['broken'] and ((p['p'] < lo_) if z['side'] == 'demand' else (p['p'] > hi_))]
        if fp:
            q = fp[0]; pl.tag('Swing formed beyond: broken', (q['i'] - a, q['p']), bd, color=WHITE, fs=10)
            info['swing_beyond'] = round(q['p'])
    if kind == 'flipped':
        f = L['far']; fx = f['i'] - a
        if fx >= 0:
            P.hline(ax, fx, nb, f['p'], GOLD, ':', 1.1); pl.tag('Far-side swing', (fx, f['p']), bd, color=GOLD, fs=10)
        fl = L['flipped'] - a; pl.tag('Beyond the far-side swing: flipped', (fl, l[L['flipped']] if z['side'] == 'demand' else h[L['flipped']]), bd, color=GOLD, fs=10)
        if L['visits_flip']:
            vv = L['visits_flip'][0]; P.circle(ax, vv - a, h[vv] if z['side'] == 'demand' else l[vv])
            pl.tag('Pullback into the flipped zone', (vv - a, h[vv] if z['side'] == 'demand' else l[vv]), 'up' if z['side'] == 'demand' else 'down', fs=10)
            info['flip_visit'] = str(df.index[vv].date())
        info.update(far=round(f['p']), flipped=str(df.index[L['flipped']].date()))
    if pl.warn: print('WARN', fn, pl.warn)
    P.save_to(fig, OUT + fn)
    return info


def mtf():
    """Daily zone shown on the 1H chart; the 1H zone inside it is the trade location, the Daily band = confluence label."""
    dd = P.load(SYM, 'D'); h1 = P.load(SYM, '1H')
    pd_ = P.swings(dd, 1); Zd = S.zones(dd, pd_)
    p1 = P.swings(h1, 1); p10 = P.swings(h1, 0); Z1 = S.zones(h1, p1, life_piv=p10)
    best = None
    for z1 in Z1:
        t1 = h1.index[z1['born']]
        lo1, hi1 = sorted([z1['prox'], z1['dist']])
        for zd in Zd:
            if dd.index[zd['born']] >= t1.normalize(): continue
            lod, hid = sorted([zd['prox'], zd['dist']])
            L = zd['life']; role = zd['side']; ok = True
            if L['broken'] is not None and dd.index[L['broken']] <= t1:
                if L['flipped'] is not None and dd.index[L['flipped']] <= t1 and (L['dead'] is None or dd.index[L['dead']] > t1):
                    role = 'supply' if zd['side'] == 'demand' else 'demand'
                else:
                    ok = False
            if ok and role == z1['side'] and lo1 <= hid and hi1 >= lod:
                best = (z1, zd); zd['role_at'] = role; break
        if best: break
    F.put('mtf_found', best is not None)
    if not best: print('no mtf pair'); return
    z1, zd = best
    a = max(0, z1['li'] - 30); end = z1['life']['visits'][0] + 25 if z1['life']['visits'] else z1['born'] + 30
    b = min(len(h1), end); d = h1.iloc[a:b]; nb = len(d)
    lod, hid = sorted([zd['prox'], zd['dist']]); lo1, hi1 = sorted([z1['prox'], z1['dist']])
    col = UP if z1['side'] == 'demand' else DN
    yl = (min(d.low.min(), lod), max(d.high.max(), hid)); r = yl[1] - yl[0]
    fig, ax = P.base(d, f'{SYM} · 1 Hour · Daily zone = context label; the narrower 1H zone = trade location', tf='1H', ylim=(yl[0] - 0.1 * r, yl[1] + 0.1 * r), right=0.78)
    P.band(ax, -1, nb, lod, hid, GOLD, 0.10)
    P.band(ax, z1['b0'] - a - 0.5, nb, lo1, hi1, col, 0.30)
    pl = Placer(fig, ax, d)
    margin_labels(ax, nb - 0.3, nb + 0.6, [(hid, f'Daily {fm(hid)}', GOLD), (lod, f'Daily {fm(lod)}', GOLD), (hi1, f'1H {fm(hi1)}', col), (lo1, f'1H {fm(lo1)}', col)], fs=9, pl=pl)
    pl.tag('1H zone inside the Daily band: Daily = label "confluence"', ((z1['b0'] + z1['lo'] - 1) / 2 - a, hi1 if z1['side'] == 'supply' else lo1), 'up' if z1['side'] == 'supply' else 'down', fs=10)
    if pl.warn: print('WARN mtf', pl.warn)
    P.save_to(fig, OUT + 'chart_mtf.png')
    F.put('mtf', dict(daily=dict(date=str(dd.index[zd['lo']].date()), lo=round(lod), hi=round(hid), born_as=zd['side'], role=zd['role_at'],
                                 flipped=str(dd.index[zd['life']['flipped']].date()) if zd['life']['flipped'] is not None else None), h1=dict(date=str(h1.index[z1['lo']]), lo=round(lo1), hi=round(hi1), side=z1['side'])))


def trade():
    """Book's entries on a held supply zone: entry at the proximal (touch) or on a confirmation candle, stop beyond the
    distal, target = the opposite (demand) zone below. Labelled as the book's plan; our entry is chapter 26."""
    df, piv, piv0, C = candidates('D', None)
    allz = S.zones(df, piv, life_piv=piv0)
    best = None
    for z in [z for z in pick(C) if z['side'] == 'supply' and 2 <= z['nbase'] <= 4 and z['span'] <= 45 and z['t'].year >= 2017]:
        v = z['v']
        dem = [y for y in allz if y['side'] == 'demand' and y['born'] < v and y['prox'] < z['prox'] and
               (y['life']['broken'] is None or y['life']['broken'] > v) and z['rp'] is not None and y['prox'] >= z['rp']['p']]
        if not dem: continue
        t_ = max(dem, key=lambda y: y['prox'])          # the nearest opposite zone (book target)
        if t_['lo'] < z['li'] - 60: continue             # display: keep both zones on one readable chart
        if best is None or z['prox'] - t_['prox'] > best[0]['prox'] - best[1]['prox']: best = (z, t_)
    z, tgt = best
    z = dict(z); z['end'] = max(z['end'], tgt['lo'] + 1)
    info = zone_chart(df, piv, z, f"{SYM} · Daily · the book's trade plan on a supply zone", 'chart_trade.png', 'D', tags=False, pre=max(14, z['li'] - tgt['b0'] + 4))
    # overlay plan lines (redraw on the saved figure is not possible) -> second pass with a dedicated figure
    a = max(0, min(z['li'] - 14, tgt['b0'] - 4)); b = min(len(df), z['end'] + 8); d = df.iloc[a:b]; nb = len(d)
    lo_, hi_ = sorted([z['prox'], z['dist']]); tlo, thi = sorted([tgt['prox'], tgt['dist']])
    yl = (min(d.low.min(), tlo), max(d.high.max(), hi_)); r = yl[1] - yl[0]
    fig, ax = P.base(d, f"{SYM} · Daily · the book's trade plan on a supply zone (entry, stop, target)", tf='D', ylim=(yl[0] - 0.1 * r, yl[1] + 0.12 * r), right=0.78)
    P.band(ax, z['b0'] - a - 0.5, nb, lo_, hi_, DN, 0.22); P.band(ax, tgt['b0'] - a - 0.5, nb, tlo, thi, UP, 0.22)
    pl = Placer(fig, ax, d)
    ex = z['v'] - a; P.circle(ax, ex, z['prox']); pl.add_box(ex - 0.6, z['prox'], 22, 22)
    P.txt(ax, ex, hi_ + 0.10 * r, 'Book entry 1:\ntouch of the proximal', GOLD, 10, box=True)
    ax.plot([ex, ex], [z['prox'], hi_ + 0.06 * r], color=GOLD, lw=0.8)
    P.txt(ax, (tgt['b0'] + tgt['lo'] - 1) / 2 - a + 6, tlo - 0.05 * r, 'Opposite demand zone = book target', UP, 10, box=True, ha='left')
    margin_labels(ax, nb - 0.3, nb + 0.6, [(z['dist'], f"Stop beyond distal {fm(z['dist'])}", DN), (z['prox'], f"Entry (proximal) {fm(z['prox'])}", GOLD),
                                         (tgt['prox'], f"Target {fm(tgt['prox'])}", UP)], fs=9.5, pl=pl)
    if pl.warn: print('WARN trade', pl.warn)
    P.save_to(fig, OUT + 'chart_trade.png')
    info.update(target=round(tgt['prox']), target_zone_date=str(df.index[tgt['lo']].date()), risk_pts=round(abs(z['dist'] - z['prox'])), reward_pts=round(abs(z['prox'] - tgt['prox'])))
    F.put('trade', info)


def gallery():
    os.makedirs(OUT + 'gallery', exist_ok=True)
    MF = []; used = set()
    plan = [('W', 'held', 3), ('D', 'held', 9), ('1H', 'held', 2), ('15M', 'held', 2), ('D', 'failed', 3), ('W', 'failed', 1), ('15M', 'failed', 1)]
    for tf, oc, nmax in plan:
        df, piv, piv0, C = candidates(tf)
        cs = [z for z in C if z['oc'] == oc and 10 <= z['span'] <= 80]
        forms_seen = {}
        cs.sort(key=lambda z: (-(abs(z['rp']['p'] - z['prox']) if z.get('rp') else 0)) if oc == 'held' else -z['lo'])
        k = 0
        for z in cs:
            if k >= nmax: break
            key = (tf, str(z['t']))
            if key in used: continue
            if forms_seen.get(z['form'], 0) >= (3 if tf == 'D' else 1): continue
            forms_seen[z['form']] = forms_seen.get(z['form'], 0) + 1; used.add(key); k += 1
            ts = z['t'].strftime('%Y%m%d%H%M' if tf in ('1H', '15M') else '%Y%m%d')
            fn = f"{z['form']}_{tf}_{oc}_{ts}.png"
            info = zone_chart(df, piv, z, f"{SYM} · {TFL[tf]} · {z['form']} {'demand' if z['side']=='demand' else 'supply'} zone · {'held' if oc=='held' else 'broken'}",
                              'gallery/' + fn, tf)
            if oc == 'held':
                cap = f"{z['form']} · {TFL[tf]} · पहिल्या परताव्यानंतर क्षेत्राबाहेर नवा स्विंग ({fm(info['reaction'])} पॉइंट्स)"
                badge = 'टिकले (Held)'
            else:
                cap = f"{z['form']} · {TFL[tf]} · पहिल्या परताव्यात क्लोज पलीकडे आणि पलीकडे स्विंग तयार: क्षेत्र मोडले (Broken)"
                badge = 'मोडले (Broken)'
            if z['life']['sweeps'] and z['life']['sweeps'][0] < (z['life']['broken'] or 10 ** 9) and oc == 'held':
                cap += '; मधे स्वीप (Sweep)'
            MF.append(dict(file=fn, label=z['form'], tf=TFL[tf], date=info['date'][:16], outcome=oc, badge_mr=badge, caption_mr=cap, **{k2: info[k2] for k2 in ('prox', 'dist', 'reaction', 'first_return', 'broken', 'nbase')}))
    json.dump(MF, open(OUT + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)
    F.put('gallery', dict(n=len(MF), failed=sum(1 for m in MF if m['outcome'] == 'failed'), tfs=sorted({m['tf'] for m in MF})))


def stats():
    """Counts quoted on slides: zones per form on BANKNIFTY Daily and how the first visit ended (structure)."""
    df, piv, piv0, C = candidates('D')
    allz = S.zones(df, piv, life_piv=piv0)
    import collections
    F.put('daily_counts', dict(zones=len(allz), with_visit=len(C), held=sum(1 for z in C if z['oc'] == 'held'), failed=sum(1 for z in C if z['oc'] == 'failed'),
                               by_form={f: dict(held=sum(1 for z in C if z['form'] == f and z['oc'] == 'held'), failed=sum(1 for z in C if z['form'] == f and z['oc'] == 'failed')) for f in ('DBR', 'RBR', 'RBD', 'DBD')},
                               nbase_max=max(z['nbase'] for z in allz), nbase_ge6=sum(1 for z in allz if z['nbase'] >= 6)))
    F.put('book_values', {'MK_leg_body_pct': 75, 'MK_base_body_pct': 50, 'MK_base_candles_lt': 6, 'MK_rr_gt': 2,
                          'example_capital': 500000, 'example_risk_pct': 1, 'example_stop_pts': 100, 'example_lot': 30,
                          'src': 'MK p.13-16, p.30-31, p.35-36; Aziz ch.7 (book values, not ours)'})


if __name__ == '__main__':
    W = sys.argv[1:] or ['formations', 'prox_dist', 'erc_nrc', 'book_states', 'life_states', 'mtf', 'trade', 'gallery', 'stats']
    for w in W: globals()[w]()
    F.dump(); print(json.dumps(F.d, indent=1, default=str)[:4000])
