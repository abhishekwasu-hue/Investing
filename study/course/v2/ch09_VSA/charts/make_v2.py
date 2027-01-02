"""Ch09 v2 charts: VSA signals re-detected by comparison (scan_v2.py), concept charts, stats chart, gallery + manifest,
facts_v2.json. Run: python3 make_v2.py"""
import sys, json, collections
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch09_VSA/charts')
from pa_common import *
import scan_v2 as SC

OUT = '/home/claude/trade-data/research/course/v2/ch09_VSA/charts/'
GAL = OUT + 'gallery/'
FACTS = {}
TFN = {'NIFTY_FUT_D': ('NIFTY FUT', 'Daily'), 'NIFTY_FUT_5M': ('NIFTY FUT', '5 Min'), 'BANKNIFTY_FUT_5M_v': ('BANKNIFTY FUT', '5 Min')}
ALL, D = [], {}
for nm in SC.K:
    r, d = SC.scan(nm); ALL += r; D[nm] = d
SPW = {'ultra': 'ultra-wide (widest of its leg)', 'wide': 'wide (above its leg)', 'narrow': 'narrow (below its leg)'}
VOW = {'ultra': 'ultra-high (largest of its leg)', 'high': 'high (above its leg)', 'low': 'low (below its leg)'}


def F(k, v):
    FACTS[k] = v; return v


def pick(sig, ds, date=None, outcome=None, last=True):
    r = [c for c in ALL if c['sig'] == sig and c['ds'] == ds and (date is None or c['date'].startswith(date)) and (outcome is None or c['outcome'] == outcome)]
    return (r[-1] if last else r[0]) if r else None


def idx(ds, date): return D[ds].index.get_loc(pd.Timestamp(date))


def reason(r):
    return f"Spread {SPW.get(r.sw, r.sw)} · Volume {VOW.get(r.vw, r.vw)} · Close {r.cw}"


def draw(c, path, what=None, pre=30, post=14, marks=None, show_outcome=True, reason_box=True, title=None, note=None):
    d = D[c['ds']]; i = c['i']
    a = max(0, i - pre); b = min(len(d), i + post + 1)
    if c.get('kres') and c['kres'] + 3 > b: b = min(len(d), c['kres'] + 4)
    w = d.iloc[a:b]; sym, tf = TFN[c['ds']]
    fig, ax, av = newfig(title or f"{sym} · {tf} · {what or c['sig']}", vol=True)
    candles(ax, w); hl = [i - a] + [m[0] - a for m in (marks or []) if 0 <= m[0] - a < len(w)]
    volbars(av, w, hi=hl, show_avg=False)
    av.texts[-1].set_text('Futures volume · gold = the signal bar (read against the earlier candles of its own leg)')
    lo, hi = w.low.min(), w.high.max(); pad = (hi - lo) * 0.12
    ax.set_ylim(lo - pad * 1.6, hi + pad * 1.4); ax.set_xlim(-1, len(w) + 1)
    xt(av, w); fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.07)
    pl = Placer(fig, ax, w); x = i - a; r = d.iloc[i]
    circle(ax, x, r.high if not c['bull'] else r.low, 9)
    pl.tag(c['sig'], (x, r.high if not c['bull'] else r.low), prefer='up' if not c['bull'] else 'down', color=GOLD, fs=10.5)
    for (j, lab, cc, pr) in (marks or []):
        if a <= j < b:
            rj = d.iloc[j]; y = rj.high if pr == 'up' else rj.low
            circle(ax, j - a, y, 8); pl.tag(lab, (j - a, y), prefer=pr, color=cc)
    if show_outcome and c.get('kres') and a <= c['kres'] < b:
        k = c['kres']; ok = c['outcome'] == 'held'; rk = d.iloc[k]
        if ok: txt = 'Confirmed: 1 ATR move'; yv = rk.high if c['bull'] else rk.low; pr = 'up' if c['bull'] else 'down'
        else: txt = 'Failed: close beyond signal bar'; yv = rk.close; pr = 'down' if c['bull'] else 'up'
        pl.tag(txt, (k - a, yv), prefer=pr, color=GOLD if ok else MUTE)
    if reason_box:
        ax.text(0.01, 0.035, reason(r), transform=ax.transAxes, color=TXT, fontsize=9.5, fontweight='bold', va='bottom', ha='left', zorder=11,
                bbox=dict(boxstyle='round,pad=0.35', fc=BG, ec=GOLD, lw=0.9))
    if note:
        ax.text(0.99, 0.965, note, transform=ax.transAxes, color=TXT, fontsize=9, fontweight='bold', va='top', ha='right', zorder=11,
                bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=MUTE, lw=0.9))
    save(fig, path); return pl.warn


def facts_of(c):
    d = D[c['ds']]; r = d.iloc[c['i']]
    return dict(sig=c['sig'], ds=c['ds'], date=c['date'][:16], outcome=c['outcome'], bars=None if c.get('kres') is None else int(c['kres'] - c['known']),
                spread=r.sw, volume=r.vw, close=r.cw, cl=round(float(r.cl), 2), high=round(float(r.high)), low=round(float(r.low)), close_px=round(float(r.close)),
                vol=int(r.volume), lowv2=bool(r.volume < r.v1 and r.volume < r.v2))


def chart_anatomy():
    fig, (ax, av) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(height_ratios=[3, 1], hspace=0.05), sharex=True)
    fig.patch.set_facecolor(BG)
    for a in (ax, av):
        a.set_facecolor(BG); a.set_xticks([]); a.set_yticks([])
        for s in a.spines.values(): s.set_color(GRID)
    ax.set_title('Reading one bar: spread, close, volume (each compared with the earlier candles of its leg)', color=TXT, fontsize=12.5, loc='left', fontweight='bold')
    bars = [(10, 10.6, 9.8, 10.4, 1.0), (10.4, 10.9, 10.2, 10.6, 0.9), (10.6, 10.9, 10.3, 10.5, 1.1), (10.5, 11.0, 10.4, 10.8, 1.0), (10.8, 11.1, 10.5, 10.7, 0.9),
            (10.7, 12.6, 10.6, 12.5, 2.3), (12.5, 12.8, 12.3, 12.7, 0.45)]
    for i, (o, h, l, c, v) in enumerate(bars):
        col = UP if c >= o else DN
        ax.plot([i, i], [l, h], color=col, lw=2.2); ax.add_patch(Rectangle((i - 0.28, min(o, c)), 0.56, abs(c - o), color=col))
        av.bar([i], [v], width=0.56, color=GOLD if i >= 5 else MUTE)
    x = 5
    ax.annotate('', (x + 0.45, 12.6), (x + 0.45, 10.6), arrowprops=dict(arrowstyle='<->', color=GOLD, lw=1.4))
    ax.text(x + 0.6, 11.6, 'Spread = high - low\nWIDER than every earlier bar\nof the leg', color=GOLD, fontsize=11, fontweight='bold', va='center')
    ax.annotate('Close near the high\n= close HIGH', (x - 0.3, 12.5), (x - 2.6, 12.75), color=TXT, fontsize=11, fontweight='bold', va='center',
                arrowprops=dict(arrowstyle='->', color=TXT, lw=1.0))
    ax.text(6.35, 12.2, 'NARROW spread\nup-bar', color=TXT, fontsize=11, fontweight='bold', va='center')
    ax.text(0, 11.6, 'The earlier candles of the leg\nare the comparison', color=MUTE, fontsize=11, va='center')
    av.text(x + 0.35, 2.05, 'Largest volume of the leg', color=GOLD, fontsize=10.5, fontweight='bold')
    av.text(6.35, 0.6, 'LOW volume:\nless than the previous two bars', color=GOLD, fontsize=10.5, fontweight='bold')
    ax.set_xlim(-0.8, 8.4); ax.set_ylim(9.5, 13.1); av.set_ylim(0, 2.6)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.03); save(fig, OUT + 'chart_anatomy.png')


def chart_signal_map():
    fig, (ax, av) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(height_ratios=[3, 1], hspace=0.05), sharex=True)
    fig.patch.set_facecolor(BG)
    for a in (ax, av):
        a.set_facecolor(BG); a.set_xticks([]); a.set_yticks([])
        for s in a.spines.values(): s.set_color(GRID)
    ax.set_title('Signal map: the bar shape and its volume (schematic)', color=TXT, fontsize=12.5, loc='left', fontweight='bold')
    S = [('No demand', (5, 5.5, 4.9, 5.4), 0.5, DN), ('Up-thrust', (5, 7.0, 4.8, 5.0), 1.9, DN), ('Buying\nclimax', (5, 7.4, 4.9, 6.6), 2.6, DN),
         ('No supply', (5.4, 5.5, 4.9, 5.1), 0.5, UP), ('Reverse\nup-thrust', (5, 5.2, 3.0, 5.0), 1.9, UP), ('Stopping\nvolume', (5.4, 5.6, 3.6, 5.0), 2.4, UP),
         ('Selling\nclimax', (5.6, 5.9, 2.4, 5.2), 2.8, UP), ('Falling\npressure', (5.6, 5.7, 3.8, 3.9), 0.6, UP)]
    for i, (n, (o, h, l, c), v, sc) in enumerate(S):
        x = i * 1.2; col = UP if c >= o else DN
        ax.plot([x, x], [l, h], color=col, lw=2.4); ax.add_patch(Rectangle((x - 0.25, min(o, c)), 0.5, max(abs(c - o), 0.04), color=col))
        ax.text(x, 8.0, n, color=sc, fontsize=11, fontweight='bold', ha='center', va='center')
        av.bar([x], [v], width=0.5, color=GOLD if v > 1.3 else MUTE)
    av.text(-0.45, 2.6, 'gold = larger than the neighbouring bars of the leg', color=MUTE, fontsize=9.5)
    ax.text(1.2, 1.9, 'weakness (supply)', color=DN, fontsize=11.5, fontweight='bold', ha='center')
    ax.text(6.0, 1.9, 'strength (demand)', color=UP, fontsize=11.5, fontweight='bold', ha='center')
    ax.plot([3.0, 3.0], [1.6, 8.6], color=GRID, lw=1.5)
    ax.set_xlim(-0.7, 9.1); ax.set_ylim(1.4, 8.7); av.set_ylim(0, 3.1)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.03); save(fig, OUT + 'chart_signal_map.png')


def chart_stats():
    d = [c for c in ALL if c['ds'] == 'NIFTY_FUT_D' and c['outcome'] != 'open']
    cnt = collections.Counter((c['sig'], c['outcome']) for c in d)
    sigs = sorted({c['sig'] for c in d}, key=lambda s: -(cnt[(s, 'held')] + cnt[(s, 'failed')]))
    d0, d1 = D['NIFTY_FUT_D'].index[0], D['NIFTY_FUT_D'].index[-1]
    fig, ax = newfig(f'NIFTY FUT · Daily {d0:%Y}-{d1:%Y} · Single signal bars: confirmed within 10 bars? (our measurement setting)')
    y = np.arange(len(sigs)); h = [cnt[(s, 'held')] for s in sigs]; f = [cnt[(s, 'failed')] for s in sigs]
    ax.barh(y, h, color=UP, height=0.6, label='Confirmed (1 ATR move first)'); ax.barh(y, f, left=h, color=DN, height=0.6, alpha=0.85, label='Failed (close beyond signal bar first)')
    ax.set_yticks(y); ax.set_yticklabels(sigs, color=TXT, fontsize=10.5); ax.yaxis.tick_left(); ax.invert_yaxis()
    for i, (a_, b_) in enumerate(zip(h, f)): ax.text(a_ + b_ + 0.8, i, f'{a_}/{a_ + b_}', color=TXT, fontsize=10.5, va='center', fontweight='bold')
    ax.set_xlim(0, max(np.array(h) + np.array(f)) * 1.12)
    leg = ax.legend(loc='lower right', facecolor=BG, edgecolor=GRID, fontsize=10); [t.set_color(TXT) for t in leg.get_texts()]
    ax.set_xlabel('number of signal bars', color=TXT); fig.subplots_adjust(left=0.2, right=0.97, top=0.92, bottom=0.1)
    save(fig, OUT + 'chart_stats.png')
    return {s: dict(confirmed=cnt[(s, 'held')], failed=cnt[(s, 'failed')]) for s in sigs}, (str(d0.date()), str(d1.date()))


if __name__ == '__main__':
    W = {}
    chart_anatomy(); chart_signal_map(); ST, rng = chart_stats(); F('stats_nifty_fut_daily', ST); F('stats_range', rng)
    F('setting', dict(swing_scale=SC.K, outcome_bars=SC.OUT_K, outcome_atr=SC.OUT_ATR))
    raw = load('NIFTY_FUT_D'); F('muhurat_dropped', [str(t.date()) for t in raw.index[raw.index.dayofweek >= 5]])
    Dd, M5, B5 = 'NIFTY_FUT_D', 'NIFTY_FUT_5M', 'BANKNIFTY_FUT_5M_v'
    con = {}
    # background sequence (v1 window Jan 2022) if the v2 rules still mark it, else the latest no demand -> up-thrust pair
    ut = pick('Up-thrust', Dd, '2022-01-18') or pick('Up-thrust', Dd, outcome='held')
    nd_prev = [c for c in ALL if c['sig'] == 'No demand' and c['ds'] == Dd and 0 < ut['i'] - c['i'] <= 3]
    nd = nd_prev[-1] if nd_prev else pick('No demand', Dd, outcome='held')
    marks = ([(nd['i'], 'No demand', GOLD, 'up')] if nd_prev else []) + ([(ut['kres'], 'Lower close', DN, 'down')] if ut.get('kres') else [])
    W['bg'] = draw(ut, OUT + 'chart_background.png', 'Background: weakness signals in a row', marks=marks, show_outcome=False)
    con['background'] = dict(facts_of(ut), no_demand_before=nd_prev[-1]['date'][:10] if nd_prev else None)
    spec = [('nd', 'No demand', Dd, None, 'No demand after a rise'), ('ns', 'No supply', Dd, None, 'No supply in a pullback of an uptrend'),
            ('test', 'Test', Dd, None, 'Test: low volume down into an earlier high-volume bar'), ('ut', 'Up-thrust', Dd, None, 'Up-thrust: beyond the swing high, closes low'),
            ('rut', 'Reverse up-thrust', Dd, None, 'Reverse up-thrust: beyond the swing low, closes high'), ('sv', 'Stopping volume', M5, None, 'Stopping volume: largest volume of the down leg, close high'),
            ('bc', 'Buying climax', Dd, None, 'Buying climax after a rise'), ('so', 'Shake-out', Dd, None, 'Shake-out: below the swing low, back inside'),
            ('fp', 'Falling pressure', M5, None, 'Falling pressure: wide down-bar, low volume'), ('abs', 'Absorption', Dd, None, 'Absorption (book reading): up through resistance'),
            ('evr', 'Effort no result (up)', M5, None, 'Effort vs result: high volume, narrow spread')]
    fname = dict(nd='chart_no_demand.png', ns='chart_no_supply.png', test='chart_test.png', ut='chart_upthrust.png', rut='chart_rev_upthrust.png', sv='chart_stopping.png',
                 bc='chart_buying_climax.png', so='chart_shakeout.png', fp='chart_falling_pressure.png', abs='chart_absorption.png', evr='chart_effort.png')
    for key, sig, ds, date, title in spec:
        c = pick(sig, ds, outcome='held') or pick(sig, Dd, outcome='held') or pick(sig, ds) or pick(sig, Dd)
        if key == 'ut': c = ut
        W[key] = draw(c, OUT + fname[key], title); con[key] = facts_of(c)
    # selling climax concept: v1 bar 2020-03-13 (cross-reference with ch10, owner default 8)
    sc = pick('Selling climax', Dd, '2020-03-13')
    i13 = idx(Dd, '2020-03-13'); r13 = D[Dd].iloc[i13]
    if sc is None: sc = dict(sig='Selling climax (2020-03-13 bar)', bull=True, ds=Dd, i=i13, known=i13, date='2020-03-13', outcome=None, kres=None)
    i23, i24 = idx(Dd, '2020-03-23'), idx(Dd, '2020-03-24')
    W['sc'] = draw(sc, OUT + 'chart_selling_climax.png', title='NIFTY FUT · Daily · Selling climax area, then a lower low on lower volume', pre=28, post=22, show_outcome=False,
                   marks=[(i23, 'Lower low', UP, 'down')], note='Same bar in Chapter 10 (Wyckoff): PS; there the SC is 24 Mar')
    rr = D[Dd]
    con['sc'] = dict(bar='2020-03-13', detected=pick('Selling climax', Dd, '2020-03-13') is not None, spread=r13.sw, volume=r13.vw, close=r13.cw, cl=round(float(r13.cl), 2),
                     low=round(float(r13.low)), close_px=round(float(r13.close)), vol=int(r13.volume), vol_max_all=bool(r13.volume == rr.volume.max()),
                     low_0323=round(float(rr.low.iloc[i23])), vol_0323_vs_0313=('lower' if rr.volume.iloc[i23] < r13.volume else 'higher'), low_0324=round(float(rr.low.iloc[i24])),
                     vw_0323=rr.vw.iloc[i23])
    F('concept', con)
    # gallery: per signal one held + one failed where they exist (Daily and 5 Min)
    order = ['No demand', 'No supply', 'Test', 'Up-thrust', 'Reverse up-thrust', 'Stopping volume', 'Selling climax', 'Buying climax', 'Shake-out', 'Falling pressure',
             'Absorption', 'Effort no result (up)', 'Effort no result (down)']
    used = set((v['ds'], v['date']) for v in con.values() if isinstance(v, dict) and 'ds' in v)
    G = []
    for sig in order:
        for oc in ('held', 'failed'):
            for ds in ([Dd, M5, B5] if oc == 'held' else [M5, B5, Dd]):
                r = [c for c in ALL if c['sig'] == sig and c['ds'] == ds and c['outcome'] == oc and (ds, c['date'][:16]) not in used]
                if r: c = r[-1]; used.add((ds, c['date'][:16])); G.append((sig if not sig.startswith('Effort') else 'Effort vs result', c)); break
    MRS = {'No demand': 'मागणी नाही', 'No supply': 'पुरवठा नाही'}
    WM = dict(ultra='लेगमध्ये सर्वात', wide='लेगपेक्षा रुंद', narrow='लेगपेक्षा अरुंद', high='लेगपेक्षा जास्त', low='लेगपेक्षा कमी')
    CW = dict(high='वर', middle='मध्यात', low='खाली')
    man = []
    for lab, c in G:
        d = D[c['ds']]; r = d.iloc[c['i']]
        f = f"{lab.replace(' ', '_').replace('-', '')}_{c['ds']}_{c['outcome']}_{c['date'][:16].replace('-', '').replace(' ', '_').replace(':', '')}.png"
        W[f] = draw(c, GAL + f)
        sym, tf = TFN[c['ds']]; dt = pd.Timestamp(c['date']).strftime('%d %b %Y' + (' %H:%M' if tf != 'Daily' else ''))
        bars = c['kres'] - c['known'] if c.get('kres') else None
        txt = (f"{bars} कँडलमध्ये संकेताच्या दिशेने 1 ATR चाल: पुष्टी" if c['outcome'] == 'held' else f"{bars} कँडलमध्ये संकेत-कँडलच्या पलीकडे क्लोज: अयशस्वी")
        sp = ('लेगमध्ये सर्वात रुंद' if r.sw == 'ultra' else WM[r.sw]); vv = ('लेगमध्ये सर्वात जास्त' if r.vw == 'ultra' else WM[r.vw])
        cap = f"{sym} · {dt} · स्प्रेड {sp}, व्हॉल्यूम {vv}, क्लोज {CW[r.cw]} · {txt}"
        man.append(dict(file=f, label=lab, tf=tf, date=c['date'][:16], symbol=sym, signal=c['sig'], outcome=c['outcome'],
                        badge_mr='पुष्टी (Confirmed)' if c['outcome'] == 'held' else 'अयशस्वी (Failed)', caption_mr=cap, facts=facts_of(c)))
    json.dump(man, open(GAL + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
    F('gallery', dict(n=len(man), failed=sum(m['outcome'] == 'failed' for m in man), by_label=dict(collections.Counter(m['label'] for m in man))))
    json.dump(FACTS, open(OUT + 'facts_v2.json', 'w'), indent=1, ensure_ascii=False, default=str)
    print({k: v for k, v in W.items() if v}); print(json.dumps(FACTS, indent=0, ensure_ascii=False, default=str)[:5000])
