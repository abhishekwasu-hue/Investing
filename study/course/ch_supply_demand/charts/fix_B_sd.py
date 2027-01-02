"""Supply & Demand charts re-made for audit B (Part 2). Zone lines = base candles only (wick convention):
demand proximal = highest high of the base, distal = lowest low of the base; supply the mirror. Legs and base are
labelled with their body % (MK: leg / ERC body >= 75%, base / NRC body <= 50%). Every label is placed on the real bar;
the asserts below re-check the numbers against the data pack. Run: python3 fix_B_sd.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixb_common import *

OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
T = pd.Timestamp


def idx(df, t): return df.index.get_loc(T(t))


def zone_of(df, bases, side):
    b = df.loc[[T(x) for x in bases]]
    return (b.high.max(), b.low.min()) if side == 'demand' else (b.low.min(), b.high.max())   # (proximal, distal)


def zchart(sym, tf, start, end, li, bases, lo, title, fn, extra=(), foot_txt=None, zone_to=None, margin=(), zone_name=None,
           tick_fmt=None, legin_note='', ntick=7, base_rect=True, base_pos=None, lines=(), markers=()):
    df = load(sym, tf); d = df.loc[T(start):T(end)]; a = idx(df, d.index[0]); nb = len(d)
    side = 'demand' if df.loc[T(lo), 'close'] > df.loc[T(lo), 'open'] else 'supply'
    prox, dist = zone_of(df, bases, side)
    col = UP if side == 'demand' else DN
    fig, ax = base_fig(d, title, tf, right=0.80, pad=0.12, extra_y=(prox, dist), ntick=ntick)
    if tick_fmt:
        ticks = ax.get_xticks(); ax.set_xticklabels([d.index[int(i)].strftime(tick_fmt) for i in ticks if 0 <= i < nb])
    X = lambda t: idx(df, t) - a
    x0 = X(bases[0]) - 0.5; x1 = (X(zone_to) + 0.5) if zone_to else nb + 0.5
    lo_, hi_ = sorted([prox, dist])
    band(ax, x0, x1, lo_, hi_, col, 0.2)
    hl(ax, x0, x1, prox, col, '-', 1.4); hl(ax, x0, x1, dist, col, '--', 1.1)
    for (yv, tfrom, lcol, lls) in lines: hl(ax, X(tfrom), nb + 0.5, yv, lcol, lls, 1.3)
    for (tm, yv, mk, mcol) in markers: ax.scatter([X(tm)], [yv], marker=mk, s=90, color=mcol, zorder=11)
    pl = Placer(fig, ax, d)
    q = ax.transData.transform([(x0, lo_), (x1, hi_)]); pl.zones.append((q[0][0], q[0][1], q[1][0], q[1][1]))
    r = df.loc[T(li)]
    pl.tag(f"Leg-in{legin_note} (body {body_pct(r)}%)", (X(li), r.high if side == 'supply' and r.close > r.open or r.close > r.open else r.low),
           'up' if r.close > r.open else 'down', GOLD, 9.5)
    bp = ', '.join(f"{body_pct(df.loc[T(x)])}%" for x in bases)
    mid = (X(bases[0]) + X(bases[-1])) / 2
    btxt = f"Base{' (' + str(len(bases)) + ')' if len(bases) > 1 else ''}: body {bp}"
    if base_pos:
        t = ax.annotate(btxt, (mid, hi_ if side == 'supply' else lo_), (X(base_pos[0]), base_pos[1]), color=GOLD, fontsize=9.5, fontweight='bold',
                        ha='center', va='center', arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.9, shrinkA=0, shrinkB=2), zorder=12,
                        bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD, lw=0.9)); pl.reg(t)
    else:
        pl.tag(btxt, (mid, hi_ if side == 'supply' else lo_), 'up' if side == 'supply' else 'down', GOLD, 9.5)
    r = df.loc[T(lo)]
    pl.tag(f"Leg-out (body {body_pct(r)}%)", (X(lo), r.high if side == 'demand' else r.low), 'up' if side == 'demand' else 'down', GOLD, 9.5)
    for e in extra:
        txt, t, fld, pref, c = e[:5]
        y = float(df.loc[T(t), fld]) if isinstance(fld, str) else (fld if fld is not None else 0)
        if len(e) > 5 and e[5]: ring(ax, X(t), y, c, 200)
        if not txt: continue             # ring only
        if fld is None:                  # plain note at a fixed spot, no leader
            ax.text(X(pref[0]), pref[1], txt, color=c, fontsize=9.5, fontweight='bold', ha='center', va='center', zorder=12,
                    bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=c, lw=0.9)); continue
        if isinstance(pref, tuple):      # fixed text position (x date, y price) chosen by eye in empty space
            ax.annotate(txt, (X(t), y), (X(pref[0]), pref[1]), color=c, fontsize=9.5, fontweight='bold', ha='center', va='center',
                        arrowprops=dict(arrowstyle='-', color=c, lw=0.9, shrinkA=0, shrinkB=2), zorder=12,
                        bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=c, lw=0.9))
        else:
            pl.tag(txt, (X(t), y), pref, c, 9.5)
    items = [(prox, f"Proximal {fm(prox)}", col), (dist, f"Distal {fm(dist)}", col)] + list(margin)
    margin_labels(ax, x1 if zone_to else nb + 0.5, nb + 1.6, items, fs=9.5, gapf=0.06, pl=pl)
    if zone_name:
        ax.text(nb + 1.6, max(prox, dist) + 0.13 * (ax.get_ylim()[1] - ax.get_ylim()[0]), zone_name, color=col, fontsize=9.5,
                fontweight='bold', ha='left', va='center', clip_on=False)
    if foot_txt: foot(ax, foot_txt)
    if pl.warn: print('WARN', fn, pl.warn)
    save(fig, OUT + fn)
    return df, prox, dist


# ---------------------------------------------------------------- p70: ERC and NRC (finding 7, 25)
def erc_nrc():
    df = load('BANKNIFTY', 'D'); d = df.loc['2025-08-06':'2025-09-05']; a = idx(df, d.index[0]); nb = len(d)
    fig, ax = base_fig(d, 'BANKNIFTY · Daily · Leg candles (ERC) and base candle (NRC)', 'D', right=0.93, pad=0.18)
    pl = Placer(fig, ax, d)
    spec = [('2025-08-22', 'ERC (leg-in)', GOLD, '#3A3320'), ('2025-08-25', 'NRC (base)', BLUE, '#1B2A4A'), ('2025-08-26', 'ERC (leg-out)', GOLD, '#3A3320')]
    for t, name, c, shade in spec:
        x = idx(df, t) - a; r = df.loc[T(t)]
        ax.axvspan(x - 0.5, x + 0.5, color=shade, alpha=0.9, zorder=0)
        b, k = body_pct(r), xavg(df, T(t))
        if name.startswith('ERC'): assert b >= 75
        else: assert b <= 50
        pl.tag(f"{name}\nbody {b}% of range\nrange {k:.2f}x avg", (x, r.high), 'up', c, 9.5)
    foot(ax, 'ERC = Expanded Range Candle: range clearly bigger than its neighbours, body ≥ 75% of the range.\nNRC = Narrow Range Candle: small range, body ≤ 50% of the range.   avg = mean range of the previous 20 candles.')
    if pl.warn: print('WARN erc', pl.warn)
    save(fig, OUT + 'chart_erc_nrc.png')


# ---------------------------------------------------------------- p75: RBR (findings 8, 29) -> NIFTY Jan 2024
def rbr():
    df, prox, dist = zchart('NIFTY', 'D', '2024-01-10', '2024-02-09', '2024-01-24', ['2024-01-25'], '2024-01-29',
        'NIFTY · Daily · RBR (Rally-Base-Rally) demand zone · held on first return', 'chart_RBR.png',
        extra=[('First return 31 Jan: held\n(no wick below distal)', '2024-01-31', 'low', 'down', GOLD, True),
               ('Reaction: +668 pts (3.2x zone)', '2024-02-02', 'high', 'up', UP)], zone_name='Demand zone (RBR)')
    s = df.loc['2024-01-30':'2024-02-09']
    assert abs(prox - 21459.0) < 0.01 and abs(dist - 21247.05) < 0.01 and s.low.min() > dist
    assert df.loc['2024-01-30', 'low'] > prox >= df.loc['2024-01-31', 'low']
    assert abs(df.loc['2024-01-31':'2024-02-09'].high.max() - df.loc['2024-02-02', 'high']) < 0.01
    print('RBR reaction', round(df.loc['2024-02-02', 'high'] - prox), round((df.loc['2024-02-02', 'high'] - prox) / (prox - dist), 1))


# ---------------------------------------------------------------- p76: RBD (finding 30)
def rbd():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2021-02-04', '2021-04-06', '2021-02-24', ['2021-02-25'], '2021-02-26',
        'BANKNIFTY · Daily · RBD (Rally-Base-Drop) supply zone · held on first return', 'chart_RBD.png',
        extra=[('First return 12 Mar: zone holds', '2021-03-12', 'high', 'up', GOLD, True),
               ('Reaction: 4,164 pts (5.6x zone)', '2021-04-05', 'low', 'down', DN)], zone_name='Supply zone (RBD)')
    assert df.loc['2021-02-27':'2021-03-11'].high.max() < prox <= df.loc['2021-03-12', 'high']
    assert df.loc['2021-03-12':'2021-04-06'].high.max() < dist
    print('RBD', prox, dist, round(prox - df.loc['2021-03-12':'2021-04-06'].low.min()))


# ---------------------------------------------------------------- p76: DBD (finding 9) -> BANKNIFTY Mar 2026
def dbd():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2026-02-24', '2026-03-25', '2026-03-11', ['2026-03-12'], '2026-03-13',
        'BANKNIFTY · Daily · DBD (Drop-Base-Drop) supply zone · held on first return', 'chart_DBD.png',
        extra=[('First return 17 Mar\n(18 Mar again; both below distal)', '2026-03-17', 'high', 'up', GOLD, True),
               ('Reaction: 3,437 pts (3.9x zone)', '2026-03-23', 'low', 'down', DN)], zone_name='Supply zone (DBD)')
    assert df.loc['2026-03-16', 'high'] < prox <= df.loc['2026-03-17', 'high']
    assert df.loc['2026-03-16':'2026-03-25'].high.max() < dist
    rx = prox - df.loc['2026-03-17':'2026-03-25'].low.min()
    print('DBD', prox, dist, round(rx), round(rx / (dist - prox), 1))


# ---------------------------------------------------------------- p77: weekly DBD (findings 10, 14) -> NIFTY weekly 2024
def dbd_w():
    df, prox, dist = zchart('NIFTY', 'W', '2024-08-02', '2025-02-07', '2024-10-04', ['2024-10-11', '2024-10-18'], '2024-10-25',
        'NIFTY · Weekly · DBD (Drop-Base-Drop) supply zone · held on first return', 'gallery/DBD_W_held_20241025.png',
        extra=[('First return: week to 6 Dec\n(13 and 20 Dec weeks again; all below distal)', '2024-12-06', 'high', 'up', GOLD, True),
               ('Reaction: 1,781 pts (2.7x zone)', '2025-01-31', 'low', 'down', DN)], zone_name='Supply zone (DBD)',
        tick_fmt='%d %b %y')
    assert df.loc['2024-11-01':'2024-11-29'].high.max() < prox <= df.loc['2024-12-06', 'high']
    assert df.loc['2024-11-01':'2025-02-07'].high.max() < dist
    assert abs(df.loc['2024-08-02':'2025-02-07'].low.min() - df.loc['2025-01-31', 'low']) < 0.01
    assert abs(df.loc['2024-12-06':'2025-01-31'].low.min() - df.loc['2025-01-31', 'low']) < 0.01
    print('DBD W', prox, dist, round(prox - df.loc['2025-01-31', 'low']), round((prox - df.loc['2025-01-31', 'low']) / (dist - prox), 1))


# ---------------------------------------------------------------- p80: proximal / distal (finding 28)
def prox_dist():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2024-02-21', '2024-03-22', '2024-02-28', ['2024-02-29'], '2024-03-01',
        'BANKNIFTY · Daily · Proximal and distal lines of a demand zone', 'chart_prox_dist.png',
        extra=[('Highest high of the base = Proximal', '2024-02-29', 'high', ('2024-03-06', 46700), UP),
               ('Lowest low of the base = Distal', '2024-02-29', 'low', ('2024-03-06', 45560), UP),
               ('Price returns: first touch 15 Mar', '2024-03-15', 'low', ('2024-03-19', 47300), GOLD, True)],
        margin=[], zone_name='Zone height 668 pts')
    assert abs(prox - 46329.65) < 0.01 and abs(dist - 45661.75) < 0.01
    assert df.loc['2024-03-02':'2024-03-14'].low.min() > prox >= df.loc['2024-03-15', 'low']


# ---------------------------------------------------------------- p83: fresh (finding 11) -> BANKNIFTY 2015
def fresh():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2015-06-17', '2015-08-06', '2015-06-29', ['2015-06-30'], '2015-07-01',
        'BANKNIFTY · Daily · Fresh zone and its first return', 'chart_fresh.png',
        extra=[('FRESH: 17 candles (2-24 Jul)\nnever came back to the zone', '2015-07-14', 'low', 'down', UP),
               ('First return 27 Jul (fresh zone)', '2015-07-27', 'low', 'down', GOLD, True),
               ('Reaction: +761 pts', '2015-08-05', 'high', 'up', UP)], zone_name='Demand zone (RBR)')
    s = df.loc['2015-07-02':'2015-07-24']
    assert len(s) == 17 and s.low.min() > prox >= df.loc['2015-07-27', 'low'] and df.loc['2015-07-27':'2015-08-06'].low.min() > dist
    print('fresh', prox, dist, round(df.loc['2015-08-05', 'high'] - prox))


# ---------------------------------------------------------------- p83: tested (finding 12) -> BANKNIFTY Oct 2019
def tested():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2019-09-20', '2019-11-01', '2019-10-04', ['2019-10-07'], '2019-10-09',
        'BANKNIFTY · Daily · Tested zone (price came back and held)', 'chart_tested.png',
        extra=[('', '2019-10-10', 'low', ('2019-10-10', 27914.15), GOLD, True), ('', '2019-10-14', 'low', ('2019-10-14', 28043.25), GOLD, True),
               ('Touches: 10, 11, 14 Oct', '2019-10-11', 'low', ('2019-10-22', 27250), GOLD, True),
               ('TESTED (3 touches): orders used up at each touch', '2019-10-23', None, ('2019-10-11', 29900), GOLD)], zone_name='Demand zone (DBR)')
    for t in ('2019-10-10', '2019-10-11', '2019-10-14'): assert df.loc[t, 'low'] <= prox
    assert df.loc['2019-10-15':'2019-11-01'].low.min() > prox and df.loc['2019-10-10':'2019-11-01'].low.min() > dist
    print('tested', prox, dist)


# ---------------------------------------------------------------- p87: swap (findings 12, 13) -> NIFTY Jul-Aug 2020
def swap():
    df = load('NIFTY', 'D'); d = df.loc['2020-06-24':'2020-08-20']; a = idx(df, d.index[0]); nb = len(d)
    zlo, zhi = zone_of(df, ['2020-07-10', '2020-07-13'], 'supply')
    fig, ax = base_fig(d, 'NIFTY · Daily · Swap level: broken supply becomes support', 'D', right=0.80, pad=0.12)
    X = lambda t: idx(df, t) - a
    x0 = X('2020-07-10') - 0.5; xb = X('2020-07-17')
    band(ax, x0, xb + 0.5, zlo, zhi, DN, 0.22); band(ax, xb + 0.5, nb + 0.5, zlo, zhi, UP, 0.18)
    hl(ax, x0, nb + 0.5, zhi, UP, '-', 1.2); hl(ax, x0, nb + 0.5, zlo, UP, '--', 1.0)
    pl = Placer(fig, ax, d)
    q = ax.transData.transform([(x0, zlo), (nb + 0.5, zhi)]); pl.zones.append((q[0][0], q[0][1], q[1][0], q[1][1]))
    li, lo = df.loc[T('2020-07-09')], df.loc[T('2020-07-14')]
    pl.tag(f"Leg-in (body {body_pct(li)}%)", (X('2020-07-09'), li.low), 'down', GOLD, 9.5)
    pl.tag(f"Base (2): body {body_pct(df.loc[T('2020-07-10')])}%, {body_pct(df.loc[T('2020-07-13')])}%", (X('2020-07-10') + 0.5, zhi), 'up', GOLD, 9.5)
    pl.tag(f"Leg-out (body {body_pct(lo)}%)", (X('2020-07-14'), lo.low), 'down', GOLD, 9.5)
    ring(ax, xb, df.loc[T('2020-07-17'), 'close'], WHITE, 200)
    pl.tag('Close above zone: broken (17 Jul)', (xb, df.loc[T('2020-07-17'), 'close']), 'up', WHITE, 9.5)
    ring(ax, X('2020-08-03'), df.loc[T('2020-08-03'), 'low'], GOLD, 200)
    pl.tag('Retest from above 3 Aug:\nold supply holds as support', (X('2020-08-03'), df.loc[T('2020-08-03'), 'low']), 'down', GOLD, 9.5)
    margin_labels(ax, nb + 0.5, nb + 1.6, [(zhi, f"Zone top {fm(zhi)}", UP), (zlo, f"Zone bottom {fm(zlo)}", UP)], fs=9.5, pl=pl)
    ax.text(nb + 1.6, zhi + 0.12 * (ax.get_ylim()[1] - ax.get_ylim()[0]), 'Old supply (RBD)\nnow support', color=UP, fontsize=9.5, fontweight='bold', ha='left', va='center', clip_on=False)
    foot(ax, 'Rally to 11,459 (19 Aug) without any close below the zone bottom.')
    if pl.warn: print('WARN swap', pl.warn)
    save(fig, OUT + 'chart_swap.png')
    assert df.loc['2020-07-14':'2020-07-16'].close.max() < zhi < df.loc['2020-07-17', 'close']
    assert df.loc['2020-07-20':'2020-07-31'].low.min() > zhi >= df.loc['2020-08-03', 'low']
    assert df.loc['2020-08-03':'2020-08-20'].close.min() > zlo
    print('swap', zlo, zhi, body_pct(lo), df.loc['2020-08-03':'2020-08-20'].high.max())


# ---------------------------------------------------------------- p88: MTF (findings 12, 31)
def mtf():
    dfd = load('BANKNIFTY', 'D'); prox, dist = zone_of(dfd, ['2026-09-25'], 'supply')
    df = load('BANKNIFTY', '1H'); d = df.loc['2026-09-22':'2026-10-09 15:15']; a = idx(df, d.index[0]); nb = len(d)
    fig, ax = base_fig(d, 'BANKNIFTY · 1 Hour chart (Sep-Oct 2026) with a Daily supply zone', '1H', right=0.80, pad=0.12, extra_y=(prox, dist))
    X = lambda t: idx(df, t) - a
    xk = X('2026-09-28 15:15')
    band(ax, xk + 0.5, nb + 0.5, prox, dist, DN, 0.2); hl(ax, xk + 0.5, nb + 0.5, prox, DN, '-', 1.4); hl(ax, xk + 0.5, nb + 0.5, dist, DN, '--', 1.1)
    pl = Placer(fig, ax, d)
    q = ax.transData.transform([(xk + 0.5, prox), (nb + 0.5, dist)]); pl.zones.append((q[0][0], q[0][1], q[1][0], q[1][1]))
    pl.tag('Daily leg-out bar (28 Sep) closes here: zone is now known', (xk, df.loc[T('2026-09-28 15:15'), 'low']), 'down', GOLD, 9.5)
    t9 = T('2026-10-09 14:15'); ring(ax, X(t9), df.loc[t9, 'high'], GOLD, 200)
    pl.tag('1H price returns into the Daily zone', (X(t9), df.loc[t9, 'high']), 'up', GOLD, 9.5)
    margin_labels(ax, nb + 0.5, nb + 1.6, [(prox, f"Proximal {fm(prox)}", DN), (dist, f"Distal {fm(dist)}", DN)], fs=9.5, pl=pl)
    b = dfd.loc[T('2026-09-25')]; lo = dfd.loc[T('2026-09-28')]; li = dfd.loc[T('2026-09-24')]
    foot(ax, f"Daily DBD: leg-in 24 Sep 2026 (gap-down day, body {body_pct(li)}%, MK ideal ≥ 75%), base 25 Sep (body {body_pct(b)}%, MK ideal ≤ 50%), leg-out 28 Sep (body {body_pct(lo)}%).\nThe zone does not meet MK's ideal candle rules; drawn from closed Daily bars only.")
    if pl.warn: print('WARN mtf', pl.warn)
    save(fig, OUT + 'chart_mtf.png')
    assert df.loc['2026-09-29':'2026-10-09 13:15'].high.max() < prox <= df.loc[t9, 'high'] < dist
    print('mtf', prox, dist)


# ---------------------------------------------------------------- p89: trade plan (findings 2, 15, 16)
def trade():
    """Model S&D trade plan (Part 2). Zone judged by the notes' MK standard (leg > 50%, base <= 50%, leg-out ideal ERC >= 75%):
    RBD 23 Nov 61% / 24-25 Nov 9%, 1% / 26 Nov 83% = valid. The base below (28 Jul-2 Aug 2021) is not a valid zone (the candle
    before it, 27 Jul, is 49% = a base candle, so the base would have 6+ candles), so the target is the booklet's TG1 =
    nearest decision point below = the 29 Nov swing low."""
    df = load('BANKNIFTY', 'D')
    sp, sd_ = zone_of(df, ['2021-11-24', '2021-11-25'], 'supply')
    sl = sd_ + 0.1 * (sd_ - sp); tg = float(df.loc[T('2021-11-29'), 'low'])
    rsk, rwd = sl - sp, sp - tg
    df, prox, dist = zchart('BANKNIFTY', 'D', '2021-11-01', '2021-12-28', '2021-11-23', ['2021-11-24', '2021-11-25'], '2021-11-26',
        'BANKNIFTY · Daily · Trade plan on a supply zone (S&D touch entry)', 'chart_trade.png',
        extra=[('Entry: first return to proximal (8 Dec)', '2021-12-08', 'high', 'up', GOLD),
               ('TG1: 29 Nov swing low\n(nearest decision point)', '2021-11-29', 'low', 'down', UP),
               ('Target reached 20 Dec', '2021-12-20', 'low', 'down', UP, True)],
        lines=[(sl, '2021-11-24', DN, '--'), (tg, '2021-11-29', UP, '--')], markers=[('2021-12-08', sp, 'v', GOLD)],
        margin=[(sl, f"SL {fm(sl)} (-1R)", DN), (tg, f"Target {fm(tg)} (+{rwd / rsk:.1f}R)", UP)], zone_name='Supply zone (RBD)',
        foot_txt=f"SL = distal {fm(sd_)} + 10% of zone height ({fm(sl - sd_)}).  Risk {fm(rsk)} · reward {fm(rwd)} pts (MK: R:R greater than 2:1).\nNo valid opposing demand zone below (the 28 Jul-2 Aug 2021 base fails the base rule), so TG1 = nearest decision point (booklet).")
    a27 = df.loc[T('2021-07-27')]; assert body_pct(a27) <= 50
    assert df.loc['2021-11-27':'2021-12-07'].high.max() < sp <= df.loc['2021-12-08', 'high']
    assert df.loc['2021-12-08':'2021-12-28'].high.max() < sl and df.loc['2021-12-17', 'low'] > tg >= df.loc['2021-12-20', 'low']
    assert df.loc['2021-11-26', 'low'] > tg and df.loc['2021-11-30', 'low'] > tg
    print('trade', sp, sd_, round(sl, 1), tg, round(rsk), round(rwd), round(rwd / rsk, 2))


# ---------------------------------------------------------------- p91: RBD failed 2021 (finding 12)
def rbd_failed():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2021-03-24', '2021-05-07', '2021-04-07', ['2021-04-08', '2021-04-09'], '2021-04-12',
        'BANKNIFTY · Daily · RBD (Rally-Base-Drop) supply zone · Failed: close beyond distal', 'gallery/RBD_D_failed_20210412.png',
        extra=[('First return 26 Apr', '2021-04-26', 'high', 'up', GOLD, True),
               ('Failed: close beyond distal (28 Apr)', '2021-04-28', 'close', 'up', WHITE, True)], zone_name='Supply zone (RBD)')
    assert df.loc['2021-04-13':'2021-04-23'].high.max() < prox <= df.loc['2021-04-26', 'high']
    assert df.loc['2021-04-27', 'close'] < dist < df.loc['2021-04-28', 'close']
    print('rbd failed', prox, dist)


# ---------------------------------------------------------------- round 2 (N1, N2): body % on the remaining zone charts
def dbr_2024():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2024-02-08', '2024-04-09', '2024-02-28', ['2024-02-29'], '2024-03-01',
        'BANKNIFTY · Daily · DBR (Drop-Base-Rally) demand zone · held on first return', 'chart_DBR.png',
        extra=[('First return 15 Mar: zone holds', '2024-03-15', 'low', ('2024-04-02', 45300), GOLD, True),
               ('Reaction: 2,631 pts (3.9x zone)', '2024-04-09', 'high', 'up', UP)], zone_name='Demand zone (DBR)')
    assert df.loc['2024-03-02':'2024-03-14'].low.min() > prox >= df.loc['2024-03-15', 'low']
    assert df.loc['2024-03-15':'2024-04-09'].low.min() > dist
    assert abs(df.loc['2024-03-15':'2024-04-09'].high.max() - df.loc['2024-04-09', 'high']) < 0.01
    print('DBR 2024', prox, dist, round(df.loc['2024-04-09', 'high'] - prox))


def violated_2022():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2022-08-22', '2022-09-30', '2022-09-08', ['2022-09-09', '2022-09-12', '2022-09-13'], '2022-09-14',
        'BANKNIFTY · Daily · Violated zone (close beyond distal)', 'chart_violated.png', base_pos=('2022-09-06', 41700),
        extra=[('First return 16 Sep', '2022-09-16', 'low', ('2022-09-16', 39350), GOLD, True),
               ('Close beyond distal\n23 Sep: violated', '2022-09-23', 'close', ('2022-09-28', 41450), WHITE, True)], zone_name='Demand zone (RBR)')
    assert df.loc['2022-09-15', 'low'] > prox >= df.loc['2022-09-16', 'low']
    assert df.loc['2022-09-16':'2022-09-22'].close.min() > dist > df.loc['2022-09-23', 'close']
    print('violated', prox, dist)


def dbr_2023_failed():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2023-07-03', '2023-08-14', '2023-07-13', ['2023-07-14'], '2023-07-17',
        'BANKNIFTY · Daily · DBR (Drop-Base-Rally) demand zone · Failed: close beyond distal', 'gallery/DBR_D_failed_20230717.png',
        extra=[('First return 2 Aug', '2023-08-02', 'low', 'up', GOLD, True),
               ('Failed: close beyond distal (3 Aug)', '2023-08-03', 'close', 'down', WHITE, True)], zone_name='Demand zone (DBR)',
        foot_txt='Leg-in 13 Jul body 73%, base 14 Jul 11%, leg-out 17 Jul body 58% (< 75%, not an ERC): a weaker zone.')
    assert df.loc['2023-07-18':'2023-08-01'].low.min() > prox >= df.loc['2023-08-02', 'low']
    assert df.loc['2023-08-02', 'close'] > dist > df.loc['2023-08-03', 'close']
    print('DBR 2023', prox, dist, body_pct(df.loc[T('2023-07-17')]))


def rbr_2022():
    df, prox, dist = zchart('BANKNIFTY', 'D', '2022-07-07', '2022-08-26', '2022-07-19', ['2022-07-20', '2022-07-21'], '2022-07-22',
        'BANKNIFTY · Daily · RBR (Rally-Base-Rally) demand zone · held on first return', 'gallery/RBR_D_held_20220722.png',
        extra=[('First return 27 Jul', '2022-07-27', 'low', 'down', GOLD, True),
               ('Reaction: 3,427 pts (7.5x zone)', '2022-08-19', 'high', 'up', UP)], zone_name='Demand zone (RBR)')
    assert df.loc['2022-07-25':'2022-07-26'].low.min() > prox >= df.loc['2022-07-27', 'low']
    assert df.loc['2022-07-27':'2022-08-26'].low.min() > dist
    assert abs(df.loc['2022-07-27':'2022-08-26'].high.max() - df.loc['2022-08-19', 'high']) < 0.01
    print('RBR 2022', prox, dist, round(df.loc['2022-08-19', 'high'] - prox), round((df.loc['2022-08-19', 'high'] - prox) / (prox - dist), 1))


if __name__ == '__main__':
    for f in (erc_nrc, rbr, rbd, dbd, dbd_w, prox_dist, fresh, tested, swap, mtf, trade, rbd_failed, dbr_2024, violated_2022, dbr_2023_failed, rbr_2022): f()
