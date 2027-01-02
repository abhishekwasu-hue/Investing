"""Build every chart of chapter 09 (VSA): schematics, concept charts from futures data, stats chart, gallery + manifest."""
import sys, json, collections
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch09_VSA/charts')
from draw_vsa import *

OUT = '/home/claude/trade-data/research/course/v2/ch09_VSA/charts/'
GAL = OUT + 'gallery/'
ALL = []
for nm in ['NIFTY_FUT_D', 'NIFTY_FUT_5M', 'BANKNIFTY_FUT_5M_v']: ALL += scan(nm)
def pick(sig, ds, date):
    r = [c for c in ALL if c['sig'] == sig and c['ds'] == ds and c['date'].startswith(date)]
    assert r, (sig, ds, date); return r[0]
def idx(ds, date):
    d = data(ds); return d.index.get_loc(pd.Timestamp(date))

# ---------- schematic: reading one bar ----------
def chart_anatomy():
    fig, (ax, av) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(height_ratios=[3, 1], hspace=0.05), sharex=True)
    fig.patch.set_facecolor(BG)
    for a in (ax, av):
        a.set_facecolor(BG); a.set_xticks([]); a.set_yticks([])
        for s in a.spines.values(): s.set_color(GRID)
    ax.set_title('Reading one bar: spread, close position, volume (all relative to recent bars)', color=TXT, fontsize=12.5, loc='left', fontweight='bold')
    bars = [(10, 10.6, 9.8, 10.4, 1.0), (10.4, 10.9, 10.2, 10.6, 0.9), (10.6, 10.9, 10.3, 10.5, 1.1), (10.5, 11.0, 10.4, 10.8, 1.0), (10.8, 11.1, 10.5, 10.7, 0.9),
            (10.7, 12.6, 10.6, 12.5, 2.3), (12.5, 12.8, 12.3, 12.7, 0.45)]
    for i, (o, h, l, c, v) in enumerate(bars):
        col = UP if c >= o else DN
        ax.plot([i, i], [l, h], color=col, lw=2.2); ax.add_patch(Rectangle((i - 0.28, min(o, c)), 0.56, abs(c - o), color=col))
        av.bar([i], [v], width=0.56, color=GOLD if i >= 5 else MUTE)
    av.plot([-0.5, 4.5], [0.98, 0.98], color=TXT, ls='--', lw=1); av.text(-0.4, 1.15, 'average volume', color=MUTE, fontsize=10)
    # annotations on the wide bar
    x = 5
    ax.annotate('', (x + 0.45, 12.6), (x + 0.45, 10.6), arrowprops=dict(arrowstyle='<->', color=GOLD, lw=1.4))
    ax.text(x + 0.6, 11.6, 'Spread = high - low\nWIDE vs recent bars', color=GOLD, fontsize=11, fontweight='bold', va='center')
    for k in (1, 2):
        yy = 10.6 + k * (12.6 - 10.6) / 3; ax.plot([x - 0.5, x + 0.4], [yy, yy], color=MUTE, lw=1.0, ls=':', zorder=6)
    ax.annotate('Close in the top third\n= close HIGH', (x - 0.3, 12.5), (x - 2.6, 12.75), color=TXT, fontsize=11, fontweight='bold', va='center',
                arrowprops=dict(arrowstyle='->', color=TXT, lw=1.0))
    ax.text(6.35, 12.2, 'NARROW spread\nup-bar', color=TXT, fontsize=11, fontweight='bold', va='center')
    ax.text(0, 11.6, 'Normal bars set the "average"\nfor spread and volume', color=MUTE, fontsize=11, va='center')
    av.text(x + 0.35, 2.05, 'HIGH volume (2.3x avg)', color=GOLD, fontsize=10.5, fontweight='bold')
    av.text(6.35, 0.6, 'LOW volume:\nless than the previous two bars', color=GOLD, fontsize=10.5, fontweight='bold')
    ax.set_xlim(-0.8, 8.4); ax.set_ylim(9.5, 13.1); av.set_ylim(0, 2.6)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.03)
    save(fig, OUT + 'chart_anatomy.png')

# ---------- schematic: signal map ----------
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
    av.plot([-0.5, 9.0], [1, 1], color=TXT, ls='--', lw=1); av.text(-0.45, 1.12, 'avg', color=MUTE, fontsize=9.5)
    ax.text(1.2, 1.9, 'weakness (supply)', color=DN, fontsize=11.5, fontweight='bold', ha='center')
    ax.text(6.0, 1.9, 'strength (demand)', color=UP, fontsize=11.5, fontweight='bold', ha='center')
    ax.plot([3.0, 3.0], [1.6, 8.6], color=GRID, lw=1.5)
    ax.set_xlim(-0.7, 9.1); ax.set_ylim(1.4, 8.7); av.set_ylim(0, 3.1)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.03)
    save(fig, OUT + 'chart_signal_map.png')

def chart_stats():
    d = [c for c in ALL if c['ds'] == 'NIFTY_FUT_D' and c['outcome'] != 'open']
    cnt = collections.Counter((c['sig'], c['outcome']) for c in d)
    sigs = sorted({c['sig'] for c in d}, key=lambda s: -(cnt[(s, 'held')] + cnt[(s, 'failed')]))
    fig, ax = newfig('NIFTY FUT · Daily 2018-2024 · How often a single signal bar was confirmed within 10 bars')
    y = np.arange(len(sigs))
    h = [cnt[(s, 'held')] for s in sigs]; f = [cnt[(s, 'failed')] for s in sigs]
    ax.barh(y, h, color=UP, height=0.6, label='Confirmed (1 ATR move first)'); ax.barh(y, f, left=h, color=DN, height=0.6, alpha=0.85, label='Failed (close beyond signal bar first)')
    ax.set_yticks(y); ax.set_yticklabels(sigs, color=TXT, fontsize=10.5); ax.yaxis.tick_left(); ax.invert_yaxis()
    for i, (a_, b_) in enumerate(zip(h, f)):
        ax.text(a_ + b_ + 0.8, i, f'{a_}/{a_ + b_}', color=TXT, fontsize=10.5, va='center', fontweight='bold')
    ax.set_xlim(0, max(np.array(h) + np.array(f)) * 1.12)
    leg = ax.legend(loc='lower right', facecolor=BG, edgecolor=GRID, fontsize=10); [t.set_color(TXT) for t in leg.get_texts()]
    ax.set_xlabel('number of signal bars', color=TXT); fig.subplots_adjust(left=0.2, right=0.97, top=0.92, bottom=0.1)
    save(fig, OUT + 'chart_stats.png')
    return {s: (cnt[(s, 'held')], cnt[(s, 'failed')]) for s in sigs}

if __name__ == '__main__':
    W = {}
    chart_anatomy(); chart_signal_map(); ST = chart_stats(); print('stats', ST)
    D = 'NIFTY_FUT_D'; M5 = 'NIFTY_FUT_5M'; B5 = 'BANKNIFTY_FUT_5M_v'
    # concept charts
    nd = pick('No demand', D, '2022-01-17'); ut = pick('Up-thrust', D, '2022-01-18')
    W['nd'] = draw(nd, OUT + 'chart_no_demand.png', 'No demand at the top of a rally', pre=30, post=12)
    W['bg'] = draw(ut, OUT + 'chart_background.png', 'Background: no demand, then up-thrust, then a lower close', pre=30, post=12,
                   marks=[(idx(D, '2022-01-17'), 'No demand', GOLD, 'up'), (idx(D, '2022-01-19'), 'Confirmation: lower close', DN, 'down')], show_outcome=False)
    W['ns'] = draw(pick('No supply', D, '2021-09-09'), OUT + 'chart_no_supply.png', 'No supply in a pullback of an uptrend')
    W['test'] = draw(pick('Test', D, '2019-02-04'), OUT + 'chart_test.png', 'Test: low-volume dip into a high-volume area, closing high')
    W['ut'] = draw(ut, OUT + 'chart_upthrust.png', 'Up-thrust: new high, closes on the low, high volume')
    W['rut'] = draw(pick('Reverse up-thrust', D, '2021-06-18'), OUT + 'chart_rev_upthrust.png', 'Reverse up-thrust: new low, closes on the high')
    W['sv'] = draw(pick('Stopping volume', M5, '2026-10-01 12:55'), OUT + 'chart_stopping.png', 'Stopping volume in a falling move')
    sc = pick('Selling climax', D, '2020-03-13')
    W['sc'] = draw(sc, OUT + 'chart_selling_climax.png', 'Selling climax, then a lower low on lower volume', pre=28, post=22, show_outcome=False,
                   marks=[(idx(D, '2020-03-19'), 'Stopping volume', GOLD, 'down'), (idx(D, '2020-03-23'), 'Lower low, volume below avg', UP, 'down')])
    W['bc'] = draw(pick('Buying climax', D, '2021-09-17'), OUT + 'chart_buying_climax.png', 'Buying climax after a long rise')
    W['so'] = draw(pick('Shake-out', D, '2021-02-26'), OUT + 'chart_shakeout.png', 'Shake-out inside an uptrend')
    W['fp'] = draw(pick('Falling pressure', M5, '2026-10-09 11:55'), OUT + 'chart_falling_pressure.png', 'Falling pressure: wide down-bar on low volume')
    W['abs'] = draw(pick('Absorption', D, '2019-09-20'), OUT + 'chart_absorption.png', 'Absorption: ultra volume up through resistance')
    W['evr'] = draw(pick('Effort no result (up)', M5, '2026-10-06 11:45'), OUT + 'chart_effort.png', 'Effort vs result: big volume, small progress')
    # gallery
    G = [
        ('No demand', pick('No demand', D, '2020-07-13')), ('No demand', pick('No demand', D, '2019-03-14')),
        ('No supply', pick('No supply', M5, '2026-10-06 10:55')), ('No supply', pick('No supply', D, '2023-04-18')),
        ('Test', pick('Test', D, '2019-02-04')), ('Test', pick('Test', D, '2019-07-15')),
        ('Up-thrust', pick('Up-thrust', D, '2020-01-20')), ('Up-thrust', pick('Up-thrust', D, '2023-07-13')),
        ('Reverse up-thrust', pick('Reverse up-thrust', D, '2022-01-25')), ('Reverse up-thrust', pick('Reverse up-thrust', B5, '2026-10-01 12:30')),
        ('Stopping volume', pick('Stopping volume', M5, '2026-10-07 10:00')),
        ('Selling climax', pick('Selling climax', M5, '2026-10-01 12:55')),
        ('Buying climax', pick('Buying climax', D, '2023-12-20')),
        ('Shake-out', pick('Shake-out', D, '2021-02-26')),
        ('Falling pressure', pick('Falling pressure', D, '2019-02-18')),
        ('Absorption', pick('Absorption', D, '2019-05-20')), ('Absorption', pick('Absorption', M5, '2026-10-13 14:30')),
        ('Effort vs result', pick('Effort no result (up)', M5, '2026-10-06 09:35')), ('Effort vs result', pick('Effort no result (down)', B5, '2026-10-01 13:55')),
    ]
    MRS = {'No demand': 'मागणी नाही', 'No supply': 'पुरवठा नाही', 'Test': 'टेस्ट', 'Up-thrust': 'अप-थ्रस्ट', 'Reverse up-thrust': 'रिव्हर्स अप-थ्रस्ट',
           'Stopping volume': 'स्टॉपिंग व्हॉल्यूम', 'Selling climax': 'सेलिंग क्लायमॅक्स', 'Buying climax': 'बायिंग क्लायमॅक्स', 'Shake-out': 'शेक-आउट',
           'Falling pressure': 'घटता दबाव', 'Absorption': 'ॲब्सॉर्प्शन', 'Effort vs result': 'प्रयत्न विरुद्ध परिणाम'}
    man = []
    for lab, c in G:
        d = data(c['ds']); r = d.iloc[c['i']]
        f = f"{lab.replace(' ', '_').replace('-', '')}_{c['ds']}_{c['outcome']}_{c['date'][:16].replace('-', '').replace(' ', '_').replace(':', '')}.png"
        W[f] = draw(c, GAL + f)
        sym, tf = TFN[c['ds']]; dt = pd.Timestamp(c['date']).strftime('%d %b %Y' + (' %H:%M' if tf != 'Daily' else ''))
        bars = c['kres'] - c['i'] if c.get('kres') else None
        txt = (f"{bars} कँडलमध्ये संकेताच्या दिशेने 1 ATR चाल: पुष्टी (Confirmed)" if c['outcome'] == 'held'
               else f"{bars} कँडलमध्ये संकेत-कँडलच्या पलीकडे क्लोज: संकेत अयशस्वी (Failed)")
        cap = f"{sym} · {dt} · स्प्रेड {r.rs:.1f}x, व्हॉल्यूम {r.rv:.1f}x · {txt}"
        man.append(dict(file=f, label=lab, tf=tf, date=c['date'][:16], symbol=sym, signal=c['sig'], outcome=c['outcome'],
                        badge_mr='पुष्टी (Confirmed)' if c['outcome'] == 'held' else 'अयशस्वी (Failed)', caption_mr=cap,
                        spread_x=round(float(r.rs), 2), volume_x=round(float(r.rv), 2), close_pos=round(float(r.cp), 2), bars_to_result=bars))
    json.dump(man, open(GAL + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
    cm = []
    for f, c in [('chart_no_demand.png', nd), ('chart_upthrust.png', ut), ('chart_selling_climax.png', sc)]:
        r = data(c['ds']).iloc[c['i']]
        cm.append(dict(file=f, signal=c['sig'], date=c['date'][:16], spread_x=round(float(r.rs), 2), volume_x=round(float(r.rv), 2), close_pos=round(float(r.cp), 2), outcome=c['outcome']))
    json.dump(dict(concept=cm, stats_nifty_fut_daily={k: dict(confirmed=v[0], failed=v[1]) for k, v in ST.items()}), open(OUT + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
    print({k: v for k, v in W.items() if v}); print(len(man), 'gallery')
