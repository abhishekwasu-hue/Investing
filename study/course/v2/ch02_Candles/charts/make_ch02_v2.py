"""Chapter 02 v2 charts (candles). Run: python3 make_ch02_v2.py
v2 rules (SOURCE_AUDIT/v2/ch02_Candles.md, Data impact):
- forms by the T5C / MP 6 comparisons, no ratios: doji = body smaller than each wick; hammer / shooting star = the rejection
  wick longer than the rest of the candle (body and the other wick together); engulfing = body covers the previous opposite
  body; inside bar = high and low inside the previous candle; outside bar = beyond both sides, the close decides (nearer
  its high or its low); two-bar reversal = a red candle closing nearer its low, then a green candle closing nearer its high
  that takes back the red body (mirror);
- location: a form counts only at a level known BEFORE the candle - a calibrated swing's band (wick to body, D1) that is
  not broken; the form's range overlaps the band. No 20-bar extremes;
- outcome by structure (no bar count, no range multiple): held = a swing forms away in the form's direction before any
  real break of the form's extreme; failed = a close beyond the extreme AND a swing formed beyond it. A valid read can lose.
Charts whose rule did not change (anatomy, close position, story, intensity, shapes, build, multi / stack) stay v1."""
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'lib')))
import pa_v2 as P
from pa_v2 import *
OUTD = os.path.dirname(os.path.abspath(__file__)) + '/'
F = P.Facts(OUTD + 'facts_v2.json')
LV = (0.07, 0.11, 0.15, 0.2, 0.25, 0.3); DX = (0, -2, 2, -4, 4, -6, 6, -9, 9, -12, 12)
SETS = [('NIFTY', 'W'), ('NIFTY', 'D'), ('BANKNIFTY', 'W'), ('BANKNIFTY', 'D'), ('BANKNIFTY', '1H'), ('NIFTY', '15M'), ('BANKNIFTY', '15M')]
TWO = {'Bullish engulfing', 'Bearish engulfing', 'Inside bar', 'Outside bar', 'Two-bar reversal'}
_S = {}


def S_(sym, tf):
    if (sym, tf) not in _S:
        df = P.load(sym, tf); piv = P.swings(df, 1); piv0 = P.swings(df, 0)
        bands = []
        for p in piv:
            lo, hi = P.band_of(df, p['i'], p['t'])
            L = P.lifecycle(df, piv0, lo, hi, 'resistance' if p['t'] == 'H' else 'support', p['c'] + 1)
            bands.append(dict(p=p, lo=lo, hi=hi, role='resistance' if p['t'] == 'H' else 'support', known=p['c'], broken=L['broken']))
        _S[(sym, tf)] = (df, piv, piv0, bands)
    return _S[(sym, tf)]


def forms(df, i):
    o, h, l, c = [df[k].values for k in ('open', 'high', 'low', 'close')]
    b = abs(c[i] - o[i]); up = h[i] - max(o[i], c[i]); dn = min(o[i], c[i]) - l[i]
    out = []
    if b < up and b < dn: out.append(('Doji', 0))
    if dn > b + up: out.append(('Hammer', 1))
    if up > b + dn: out.append(('Shooting star', -1))
    j = i - 1
    if c[j] < o[j] and c[i] > o[i] and min(o[i], c[i]) <= c[j] and max(o[i], c[i]) >= o[j]: out.append(('Bullish engulfing', 1))
    if c[j] > o[j] and c[i] < o[i] and max(o[i], c[i]) >= c[j] and min(o[i], c[i]) <= o[j]: out.append(('Bearish engulfing', -1))
    if h[i] <= h[j] and l[i] >= l[j]: out.append(('Inside bar', 0))
    if h[i] > h[j] and l[i] < l[j]: out.append(('Outside bar', 1 if (c[i] - l[i]) > (h[i] - c[i]) else -1))
    if c[j] < o[j] and (c[j] - l[j]) < (h[j] - c[j]) and c[i] > o[i] and (c[i] - l[i]) > (h[i] - c[i]) and c[i] >= o[j]: out.append(('Two-bar reversal', 1))
    if c[j] > o[j] and (c[j] - l[j]) > (h[j] - c[j]) and c[i] < o[i] and (c[i] - l[i]) < (h[i] - c[i]) and c[i] <= o[j]: out.append(('Two-bar reversal', -1))
    return out


def location(df, bands, i, two):
    """Bands known before the candle and not broken by then, which the form's range overlaps."""
    lo_ = df.low.values[i - 1:i + 1].min() if two else df.low.values[i]; hi_ = df.high.values[i - 1:i + 1].max() if two else df.high.values[i]
    return [x for x in bands if x['known'] < (i - 1 if two else i) and (x['broken'] is None or x['broken'] >= i) and x['lo'] <= hi_ and x['hi'] >= lo_]


def outcome(df, piv0, i, d, two):
    """held: a swing forms away (in direction d) beyond the form's other extreme before a real break of its extreme;
    failed: a close beyond the extreme + a swing formed beyond. 'open' at the data end."""
    h, l, c = df.high.values, df.low.values, df.close.values
    ext = (l[i - 1:i + 1].min() if two else l[i]) if d > 0 else (h[i - 1:i + 1].max() if two else h[i])
    far = (h[i - 1:i + 1].max() if two else h[i]) if d > 0 else (l[i - 1:i + 1].min() if two else l[i])
    by_c = {}
    for p in piv0: by_c.setdefault(p['c'], []).append(p)
    pend = None
    for b in range(i + 1, len(df)):
        for p in by_c.get(b, []):
            if p['i'] > i - (1 if two else 0) and ((d > 0 and p['t'] == 'H' and p['p'] > far) or (d < 0 and p['t'] == 'L' and p['p'] < far)) and pend is None:
                return 'held', b, ext, p
            if pend is not None and p['i'] >= pend and ((p['p'] < ext) if d > 0 else (p['p'] > ext)):
                return 'failed', b, ext, p
        if pend is None and ((c[b] < ext) if d > 0 else (c[b] > ext)): pend = b
        elif pend is not None and ((c[b] >= ext) if d > 0 else (c[b] <= ext)): pend = None
    return 'open', None, ext, None


def scan(sym, tf):
    df, piv, piv0, bands = S_(sym, tf); out = []
    for i in range(25, len(df)):
        for nm, d in forms(df, i):
            two = nm in TWO
            locs = location(df, bands, i, two)
            if not locs: continue
            if d == 0:                                       # doji / inside bar: neutral, read both ways by the location side
                sides = {x['role'] for x in locs}
                d = 1 if sides == {'support'} else (-1 if sides == {'resistance'} else 0)
                if d == 0: continue
            rel = 'with' if any((x['role'] == 'support') == (d > 0) for x in locs) else 'against'
            oc, m, ext, p = outcome(df, piv0, i, d, two)
            out.append(dict(i=i, nm=nm, d=d, two=two, rel=rel, oc=oc, m=m, ext=ext, p=p, band=locs[0]))
    return out


def form_chart(sym, tf, x, path, title=None, pre=26, post=12):
    df, piv, piv0, bands = S_(sym, tf); i = x['i']; two = x['two']
    o, h, l, c = [df[k].values for k in ('open', 'high', 'low', 'close')]
    end = x['m'] if x['m'] else i + post
    a = max(0, i - pre); b = min(len(df), max(end, i + 6) + 6); d = df.iloc[a:b]; xi = i - a; nb = len(d)
    fig, ax = P.base(d, title or f"{sym} · {TFN[tf]} · {x['nm']} at a swing band known before the candle", tf=tf, right=0.80, pad=0.24)
    bd = x['band']; col = UP if bd['role'] == 'support' else DN
    band(ax, max(-1, bd['p']['i'] - a - 0.5), nb, bd['lo'], bd['hi'], col, 0.22)
    x0 = xi - 1 if two else xi
    lo_, hi_ = (l[i - 1:i + 1].min(), h[i - 1:i + 1].max()) if two else (l[i], h[i]); yr = ax.get_ylim()[1] - ax.get_ylim()[0]
    ax.add_patch(Rectangle((x0 - 0.5, lo_ - 0.01 * yr), (xi - x0) + 1, hi_ - lo_ + 0.02 * yr, fill=False, ec=GOLD, lw=1.8, zorder=7))
    pl = Placer(fig, ax, d); pl.add_box(x0 - 0.6, lo_, 1, 1)
    margin_labels(ax, nb - 0.4, nb + 0.2, [(bd['hi'], f"Swing band {fm(bd['lo'])}-{fm(bd['hi'])}", col)], fs=10, pl=pl)
    pl.tag(x['nm'], (x0 if not two else xi - 0.5, lo_ if x['d'] > 0 else hi_), 'down' if x['d'] > 0 else 'up', fs=FS, levels=LV, dxs=DX)
    info = dict(sym=sym, tf=tf, date=str(df.index[i]), form=x['nm'], d=x['d'], rel=x['rel'], outcome=x['oc'], band=[round(bd['lo']), round(bd['hi'])])
    if x['oc'] == 'held':
        p = x['p']; mv = abs(p['p'] - c[i]); info['move'] = round(mv)
        pl.tag(f"Swing formed away: {mv:,.0f} pts", (p['i'] - a, p['p']), 'up' if x['d'] > 0 else 'down', color=col if x['rel'] == 'with' else GOLD, fs=FS, levels=LV, dxs=DX)
    elif x['oc'] == 'failed':
        p = x['p']; hline(ax, x0 - 0.5, p['i'] - a + 0.5, x['ext'], WHITE, ':', 0.9)
        pl.tag('Close beyond + swing beyond: failed', (p['i'] - a, p['p']), 'down' if x['d'] > 0 else 'up', color=WHITE, fs=FS, levels=LV, dxs=DX)
    if pl.warn: print('WARN', path, pl.warn)
    save_to(fig, path); return info


ALL = {}


def all_scans():
    for s in SETS: ALL[s] = scan(*s)


def pick(sym, tf, nm, oc, year=None, k=0, rel='with'):
    xs = [x for x in ALL[(sym, tf)] if x['nm'] == nm and x['oc'] == oc and x['rel'] == rel and (x['m'] is None or x['m'] - x['i'] <= 40)]
    df = S_(sym, tf)[0]
    if year: xs = [x for x in xs if df.index[x['i']].year >= year]
    return xs[min(k, len(xs) - 1)] if xs else None


def real_patterns():
    R = [('chart_hammer.png', 'Hammer', [('BANKNIFTY', 'D', 2023), ('NIFTY', 'D', 2021)]),
         ('chart_star.png', 'Shooting star', [('NIFTY', 'D', 2024), ('BANKNIFTY', 'D', 2022)]),
         ('chart_engulf.png', 'Bullish engulfing', [('NIFTY', 'D', 2022), ('BANKNIFTY', 'D', 2020)]),
         ('chart_inside.png', 'Inside bar', [('BANKNIFTY', '1H', None), ('BANKNIFTY', 'D', 2023)]),
         ('chart_outside.png', 'Outside bar', [('BANKNIFTY', 'W', 2016), ('NIFTY', 'W', 2016)]),
         ('chart_twobar.png', 'Two-bar reversal', [('BANKNIFTY', 'D', 2024), ('NIFTY', 'D', 2023)]),
         ('chart_doji.png', 'Doji', [('NIFTY', 'D', 2025), ('BANKNIFTY', 'D', 2023)])]
    info = {}
    for fn, nm, prefs in R:
        x = None
        for sym, tf, yr in prefs:
            x = pick(sym, tf, nm, 'held', year=yr)
            if x: break
        info[fn] = form_chart(sym, tf, x, OUTD + fn)
    x = None
    for sym, tf in (('NIFTY', 'D'), ('BANKNIFTY', 'D')):
        x = pick(sym, tf, 'Hammer', 'failed', year=2022)
        if x: break
    info['chart_failure.png'] = form_chart(sym, tf, x, OUTD + 'chart_failure.png', title=f"{sym} · {TFN[tf]} · Hammer at a band that failed: close below + swing below")
    F.put('real_patterns', info)


def context():
    """Left: a form at a swing band (location). Right: the same form away from every band = not evidence."""
    df, piv, piv0, bands = S_('NIFTY', 'D')
    at = pick('NIFTY', 'D', 'Hammer', 'held', year=2022)
    off = None
    for i in range(len(df) - 30, 30, -1):
        if any(nm == 'Hammer' for nm, d in forms(df, i)) and not location(df, bands, i, False):
            off = i; break
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · Daily · same form, different place: at a swing band vs away from every band', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    for ax, i, ttl in zip(axs, (at['i'], off), ('Hammer at a swing band: evidence', 'Hammer away from every band: not evidence')):
        ax.set_facecolor(BG); a = i - 18; b = min(len(df), i + 12); d = df.iloc[a:b]
        candles(ax, d, w=0.6); lo, hi = d.low.min(), d.high.max(); r = hi - lo; ax.set_ylim(lo - 0.12 * r, hi + 0.12 * r); style(ax)
        ax.set_title(ttl, color=GOLD, fontsize=11, loc='left', fontweight='bold')
        ticks = list(range(0, len(d), 6)); ax.set_xticks(ticks); ax.set_xticklabels([d.index[k].strftime('%d %b %y') for k in ticks], fontsize=8)
        circle(ax, i - a, df.low.values[i])
        if i == at['i']:
            bd = at['band']; band(ax, bd['p']['i'] - a - 0.5 if bd['p']['i'] >= a else -1, len(d), bd['lo'], bd['hi'], UP, 0.25)
    fig.subplots_adjust(left=0.03, right=0.95, top=0.86, bottom=0.08, wspace=0.18); save_to(fig, OUTD + 'chart_context.png')
    F.put('context', dict(at=str(df.index[at['i']].date()), off=str(df.index[off].date())))


def stats():
    """Our test (structure outcome) of single forms at a swing band, all sets. Shown as data beside the stored studies."""
    from collections import Counter
    cnt = Counter()
    for s, xs in ALL.items():
        for x in xs:
            if x['rel'] != 'with' or x['oc'] == 'open': continue
            cnt[(x['nm'], x['oc'])] += 1
    names = ['Hammer', 'Shooting star', 'Doji', 'Bullish engulfing', 'Bearish engulfing', 'Inside bar', 'Outside bar', 'Two-bar reversal']
    rows = []
    for nm in names:
        hld, fl = cnt[(nm, 'held')], cnt[(nm, 'failed')]
        if hld + fl: rows.append((nm, hld, fl, round(100 * hld / (hld + fl))))
    fig, ax = newfig('NIFTY + BANKNIFTY · W, D, 1H, 15M · forms at a swing band: held (swing away) vs failed (close + swing beyond)')
    y = np.arange(len(rows)); ax.barh(y, [r[1] for r in rows], color=UP, label='held'); ax.barh(y, [r[2] for r in rows], left=[r[1] for r in rows], color=DN, label='failed')
    for k, r in enumerate(rows): ax.text(r[1] + r[2] + 2, k, f"{r[3]}% held  ({r[1]} / {r[1]+r[2]})", color=TXT, va='center', fontsize=10.5, fontweight='bold')
    ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows], color=TXT, fontsize=10.5); style(ax); ax.yaxis.tick_left(); ax.invert_yaxis()
    ax.set_xlim(0, max(r[1] + r[2] for r in rows) * 1.35); ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, loc='lower right')
    fig.tight_layout(); save_to(fig, OUTD + 'chart_stats.png')
    F.put('stats', [dict(form=r[0], held=r[1], failed=r[2], held_pct=r[3]) for r in rows])
    tot_h = sum(r[1] for r in rows); tot_f = sum(r[2] for r in rows)
    F.put('stats_total', dict(held=tot_h, failed=tot_f, held_pct=round(100 * tot_h / (tot_h + tot_f))))


def gallery():
    os.makedirs(OUTD + 'gallery', exist_ok=True)
    plan = [('Hammer', 'BANKNIFTY', 'D', 'held', 1), ('Hammer', 'BANKNIFTY', '1H', 'held', 0), ('Hammer', 'NIFTY', 'D', 'failed', 0),
            ('Shooting star', 'NIFTY', 'D', 'held', 1), ('Shooting star', 'BANKNIFTY', 'D', 'held', 0), ('Shooting star', 'NIFTY', 'D', 'failed', 0),
            ('Bullish engulfing', 'NIFTY', 'D', 'held', 1), ('Bullish engulfing', 'BANKNIFTY', 'D', 'failed', 0), ('Bearish engulfing', 'BANKNIFTY', 'W', 'held', 0),
            ('Inside bar', 'NIFTY', 'W', 'held', 0), ('Inside bar', 'NIFTY', 'D', 'failed', 0), ('Outside bar', 'BANKNIFTY', 'W', 'held', 0),
            ('Two-bar reversal', 'BANKNIFTY', 'D', 'held', 0), ('Two-bar reversal', 'NIFTY', 'D', 'held', 1), ('Doji', 'NIFTY', 'D', 'held', 2),
            ('Doji', 'BANKNIFTY', 'D', 'held', 1), ('Bearish engulfing', 'NIFTY', '15M', 'held', 0)]
    MF = []; used = set()
    for nm, sym, tf, oc, k in plan:
        x = None
        for kk in range(k, k + 6):
            x = pick(sym, tf, nm, oc, year=2016, k=kk)
            if x is None: break
            if (sym, tf, x['i']) not in used: break
        if x is None:
            for s2 in SETS:
                x = pick(s2[0], s2[1], nm, oc)
                if x and (s2[0], s2[1], x['i']) not in used: sym, tf = s2; break
        if x is None: continue
        used.add((sym, tf, x['i'])); df = S_(sym, tf)[0]
        t = df.index[x['i']]; fn = f"{nm.replace(' ', '')}_{sym}_{tf}_{oc}_{t:%Y%m%d%H%M}.png"
        inf = form_chart(sym, tf, x, OUTD + 'gallery/' + fn)
        where = 'आधारावर' if x['band']['role'] == 'support' else 'अडथळ्यावर'
        cap = f"{sym} · आधी ओळखलेल्या स्विंग पट्ट्यावर ({where}); " + (f"नंतर दिशेने नवा स्विंग, {inf['move']:,} पॉइंट्स" if oc == 'held' else 'नंतर टोकापलीकडे क्लोज आणि स्विंग: अपयशी')
        MF.append(dict(file=fn, label=nm, tf=TFN[tf], date=str(t)[:16], outcome=oc, badge_mr=('चालले (Worked)' if oc == 'held' else 'अपयशी (Failed)'), caption_mr=cap, symbol=sym))
    json.dump(MF, open(OUTD + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)
    F.put('gallery', dict(n=len(MF), failed=sum(1 for m in MF if m['outcome'] == 'failed')))


def kb_facts():
    h, d1, d2 = P.kb_pick(r'hammer (\d+)%, doji (\d+)–(\d+)%')
    hm, ih = P.kb_pick(r'hanging man = (\d+)%')[0], P.kb_pick(r'inverted hammer = (\d+)%')[0]
    be, ms, es = P.kb_pick(r'bearish engulfing (\d+)%, morning star (\d+)%, evening star (\d+)%')
    bu = P.kb_pick(r'bullish engulfing (\d+)%')[0]
    ha = P.kb_pick(r'Harami कुटुंब:\*\* (\d+–\d+)%')[0]
    cl = P.kb_pick(r'net (\d\.\d+–\d\.\d+)%')[0]
    pbo = P.kb_pick(r'Candle merge.*\(PBO (\d\.\d+)\)')[0]
    F.put('kb_bulkowski', dict(hammer=int(h), doji=f'{d1}–{d2}', hanging_man_cont=int(hm), inverted_hammer_cont=int(ih), bearish_engulfing=int(be),
                               morning_star=int(ms), evening_star=int(es), bullish_engulfing=int(bu), harami=ha, src='KB K9, US daily, reference only'))
    hold = P.kb_pick(r'~(\d) दिवस hold')[0]
    F.put('kb_studies', dict(caginalp_net=cl, nifty_merge_pbo=pbo, hold_days=hold, src='KB K9'))


if __name__ == '__main__':
    W = sys.argv[1:] or ['kb_facts', 'all_scans', 'real_patterns', 'context', 'stats', 'gallery']
    for w in W: globals()[w]()
    F.dump()
