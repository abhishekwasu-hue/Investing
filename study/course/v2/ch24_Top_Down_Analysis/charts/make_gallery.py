"""Ch24 gallery: complete top-down setups found by scan_gallery.py (zone) and scan_fib.py (Fibonacci) on daily data,
each with its weekly context; plus one intraday failure (BANKNIFTY Oct 2026, 1H zone traded before the daily area)."""
import sys, json; sys.path.insert(0, '.')
from tdlib import *
from matplotlib.gridspec import GridSpec
G = '/home/claude/trade-data/research/course/v2/ch24_Top_Down_Analysis/charts/gallery/'
Z = {(x['sym'], x['trig']): x for x in json.load(open('gallery_candidates.json'))}
F = {(x['sym'], x['trig']): x for x in json.load(open('fib_candidates.json'))}
pick = [('NIFTY', '2016-02-23', 'zf'), ('NIFTY', '2016-08-05', 'z'), ('NIFTY', '2024-03-21', 'z'), ('NIFTY', '2024-09-10', 'f'),
        ('BANKNIFTY', '2024-12-30', 'z'), ('BANKNIFTY', '2018-05-24', 'f'), ('BANKNIFTY', '2019-04-12', 'f'), ('BANKNIFTY', '2016-01-28', 'f'),
        ('BANKNIFTY', '2020-10-14', 'z'), ('NIFTY', '2020-05-22', 'zf'), ('NIFTY', '2022-05-24', 'f')]
def weekly(ax, sym, t, hi_lo, up=True):
    W = load(sym, 'W'); t = pd.Timestamp(t); w = W[W.index <= t + pd.Timedelta(days=6)].iloc[-70:]
    style(ax); candles(ax, w, w=0.6, lw=0.7); xt(ax, w, fmt='%b %y', n=3); ax.set_xlim(-1, len(w)+1)
    Hs, Ls = pivots(w.iloc[:-2], 2); pts = sorted([(i, w.high.iloc[i], 'H') for i in Hs[-3:]] + [(i, w.low.iloc[i], 'L') for i in Ls[-3:]])
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=GREY, lw=1, ls=':')
    ring(ax, len(w)-1, hi_lo); ax.set_title('Weekly context', color=GOLD, fontsize=11, loc='left', fontweight='bold')
    r = w.high.max()-w.low.min(); ax.set_ylim(w.low.min()-0.06*r, w.high.max()+0.16*r)
    ax.text(0.03, 0.96, 'Weekly trend: UP' if up else 'Weekly trend: DOWN', transform=ax.transAxes, color=UP if up else DN, fontsize=11, fontweight='bold', va='top',
            bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=UP if up else DN))
man = []
for sym, trig, kind in pick:
    z = Z.get((sym, trig)); f = F.get((sym, trig)); x = z if 'z' in kind else f
    D = load(sym, 'D'); j = x['j']; xk = x['xk']; long_ = x['entry'] > x['sl']
    a0 = max(0, j-60); a1 = min(len(D)-1, xk+6); d = D.iloc[a0:a1+1]
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    gs = GridSpec(1, 2, width_ratios=[1, 2.3], wspace=0.12, figure=fig); aw = fig.add_subplot(gs[0]); ad = fig.add_subplot(gs[1])
    for a in (aw, ad): a.set_facecolor(BG)
    weekly(aw, sym, D.index[j], D.close.iloc[j], long_)
    spec = dict(data=d, sym=sym, tf='D', title='Daily: area → trigger close → plan', tfs=11, fmt='%d %b %y', nt=5, mfs=9.5, fig_ax=(fig, ad),
                levels=[dict(y=x['entry'], col=GOLD, label=f"Entry {fmtp(x['entry'])}", t0=j-a0), dict(y=x['sl'], col=DN, ls='--', label=f"SL {fmtp(x['sl'])}", t0=j-a0),
                        dict(y=x['tgt'], col=UP, ls='--', label=f"Target {fmtp(x['tgt'])}", t0=j-a0)],
                rings=[(j-a0, x['entry'])], tags=[])
    lo_ = min(d.low.min(), x['sl'], x['tgt']); hi_ = max(d.high.max(), x['sl'], x['tgt']); rr_ = hi_-lo_; spec['ylim'] = (lo_-0.13*rr_, hi_+0.13*rr_)
    tools = []
    if z and 'z' in kind:
        spec['zones'] = [dict(t0=z['lo']-a0-1, t1=j-a0, lo=min(z['prox'], z['dist']), hi=max(z['prox'], z['dist']), col=UP if long_ else DN, label=f"{z['form']} zone")]
        tools.append(f"{z['form']} zone")
    if f and 'f' in kind:
        spec['fib'] = dict(ta=f['leg0']-a0, a=f['a'], tb=f['leg1']-a0, b=f['b'], lv=[0.382, 0.618], leg=True) if f['leg0'] >= a0 else dict(ta=0, a=f['a'], tb=f['leg1']-a0, b=f['b'], lv=[0.382, 0.618], leg=False)
        tools.append('Fib retracement')
    ok = x['outcome'] == 'held'
    spec['tags'].append(dict(t=xk-a0, y=x['tgt'] if ok else x['sl'], text='Target hit' if ok else 'Stop hit', col=UP if ok else DN, prefer='up' if (ok == long_) else 'down'))
    spec['tags'].append(dict(t=j-a0, y=x['entry'], text='Trigger close', prefer='down' if long_ else 'up'))
    draw(spec, None)
    fig.suptitle(f"{sym} · Weekly → Daily · {'long' if long_ else 'short'} at {' + '.join(tools)}", color=TXT, fontsize=12, fontweight='bold', x=0.01, ha='left')
    fig.text(0.01, 0.015, 'Example detector, parameters ours. Entry conditions of our method: chapter 26.', color=GREY, fontsize=9.5)
    fig.subplots_adjust(left=0.02, right=0.95, top=0.88, bottom=0.08)
    fn = f"{sym}_{'L' if long_ else 'S'}_{x['outcome']}_{trig.replace('-', '')}.png"; fig.savefig(G+fn, facecolor=BG); plt.close(fig)
    risk = abs(x['entry']-x['sl']); res = abs(x['tgt']-x['entry']) if ok else -risk
    wt = 'वर' if long_ else 'खाली'
    tl = ' + '.join({'Fib retracement': 'फिबोनाची (मोजपट्टी)'}.get(t_, t_) for t_ in tools)
    cap = (f"साप्ताहिक कल {wt}; दैनिक {tl} क्षेत्रात परतावा; ट्रिगर कँडल बंद झाल्यावर एंट्री (उदाहरण detector, parameters आपले); "
           + (f"टार्गेट गाठले, {res:+,} पॉइंट्स ({res/risk:+.1f}R)" if ok else f"स्टॉप लागला, {res:+,} पॉइंट्स (−1R): नियोजित तोटा"))
    man.append(dict(file=fn, label='Long (खरेदी)' if long_ else 'Short (विक्री)', tf='Weekly → Daily', date=trig, outcome=x['outcome'], caption_mr=cap,
                    entry=x['entry'], sl=x['sl'], target=x['tgt'], tools=tools))
    print(fn)
# intraday failure numbers from data: entry = close of the trigger bar, best move, stop fill
_m = load('BANKNIFTY', '15M').loc['2026-10-05 09:45':'2026-10-07 12:00']; FE = round(_m.close.iloc[0]); FSL = 55230; FT = 54100
FMV = round(FE - _m.low.min()); _h = _m[_m.high >= FSL].iloc[0]; FX = round(max(_h.open, FSL)); FL = FE - FX
# intraday failure: BANKNIFTY Oct 2026 (daily area 55,374-55,763 not yet reached; 1H zone traded early)
fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
gs = GridSpec(1, 2, width_ratios=[1, 2.3], wspace=0.12, figure=fig); aw = fig.add_subplot(gs[0]); ad = fig.add_subplot(gs[1])
for a in (aw, ad): a.set_facecolor(BG)
draw(dict(sym='BANKNIFTY', tf='D', start='2026-08-20', end='2026-10-07', title='Daily: area not reached yet', tfs=11, fmt='%d %b', nt=3, mfs=9, fig_ax=(fig, aw),
          zones=[dict(t0='2026-09-24', lo=55374, hi=55763, col=DN, label='Daily supply')], rings=[('2026-10-05', 55193)], pad=9), None)
draw(dict(sym='BANKNIFTY', tf='15M', start='2026-10-01 09:15', end='2026-10-07 12:00', title='15 Min: early short at a 1H zone', tfs=11, fmt='%d %b', nt=5, mfs=9.5, fig_ax=(fig, ad),
          zones=[dict(t0='2026-10-01 10:30', lo=54844, hi=55091, col=DN, label='1H supply')],
          levels=[dict(y=FE, col=GOLD, label=f'Entry {fmtp(FE)}', t0='2026-10-05 09:45'), dict(y=55230, col=DN, ls='--', label='SL 55,230', t0='2026-10-05 09:45'),
                  dict(y=54100, col=UP, ls='--', label='Target 54,100', t0='2026-10-05 09:45')],
          rings=[('2026-10-05 09:45', 54928)],
          tags=[dict(t='2026-10-07 10:15', y=55276, text='Stop hit', col=DN), dict(t='2026-10-05 12:00', y=54371, text=f'+{FMV} then reversal', prefer='down')]), None)
fig.suptitle('BANKNIFTY · Daily → 15 Min · short taken before price reached the daily area', color=TXT, fontsize=12, fontweight='bold', x=0.01, ha='left')
fig.subplots_adjust(left=0.02, right=0.95, top=0.88, bottom=0.08); fn = 'BANKNIFTY_S_failed_20261005.png'; fig.savefig(G+fn, facecolor=BG); plt.close(fig)
man.append(dict(file=fn, label='Short (विक्री)', tf='Daily → 15M', date='2026-10-05', outcome='failed', badge_mr='मोडले: घाईची एंट्री',
                caption_mr=f'दैनिक क्षेत्राआधीच 1H झोनवर विक्री; +{FMV} नंतर भाव उलटला, स्टॉप लागला ({FL:+,}, −1R). धडा: आधी HTF क्षेत्र, मग LTF ट्रिगर'.replace('-', '−'),
                entry=FE, move=FMV, loss=FL, sl=55230, target=54100, tools=['1H zone only']))
json.dump(man, open(G+'manifest.json', 'w'), ensure_ascii=False, indent=1)
print(len(man))
