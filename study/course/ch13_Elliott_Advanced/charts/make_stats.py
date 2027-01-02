# Ch13 data check: how often each pattern "worked" on NIFTY + BANKNIFTY (one swing size per timeframe, detector-defined).
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/ch13_Elliott_Advanced/charts')
from detect13 import *
import json
OUT = '/home/claude/trade-data/research/course/ch13_Elliott_Advanced/charts/'
KS = {'W': 2.5, 'D': 2.5, '1H': 2.5, '15M': 2.5}
TRI_KS = {'W': 2.0, 'D': 1.5, '1H': 1.5, '15M': 1.5}
res = {'diag': [0, 0], 'tri': [0, 0], 'zz': [0, 0], 'flat': [0, 0], 'zz_noentry': 0}
for sym in ('NIFTY', 'BANKNIFTY'):
    for tf in KS:
        df = load(sym, tf); h, l, c = df.high.values, df.low.values, df.close.values
        pv = zigzag(df, k=KS[tf])[:-1]
        for j in range(len(pv) - 6):
            P = pv[j:j + 6]
            if diagonal(P):
                o, _ = diag_outcome(df, P)
                if o: res['diag'][0 if o == 'held' else 1] += 1
        for j in range(1, len(pv) - 4):
            P = pv[j:j + 4]
            if abs(P[0][1] - pv[j - 1][1]) < 1.5 * abs(P[1][1] - P[0][1]): continue   # must correct a larger prior leg
            for key, fn in (('zz', zigzag_abc),):   # flats left out: their B ends beyond 0, so this target is trivially hit
                if not fn(P): continue
                s = 1 if P[1][1] < P[0][1] else -1     # correction down -> trade long
                stopC, B, tgt = P[3][1], P[2][1], P[0][1]
                ent = None
                for i in range(P[3][0] + 1, len(df)):
                    if (l[i] < stopC if s > 0 else h[i] > stopC): break
                    if (c[i] - B) * s > 0: ent = i; break
                if ent is None: res['zz_noentry'] += 1; continue
                for i in range(ent + 1, len(df)):
                    if (l[i] <= stopC if s > 0 else h[i] >= stopC): res[key][1] += 1; break
                    if (h[i] >= tgt if s > 0 else l[i] <= tgt): res[key][0] += 1; break
        pt = zigzag(df, k=TRI_KS[tf])[:-1]
        for j in range(len(pt) - 7):
            P = pt[j:j + 7]; t = triangle7(P)
            if t:
                o, _ = tri_outcome(df, P, t['s'])
                if o: res['tri'][0 if o == 'held' else 1] += 1
lab = {'diag': 'Ending-diagonal shape:\nreached origin before new extreme', 'tri': 'Contracting triangle:\nthrust beyond D before E broke',
       'zz': 'Zigzag after a larger leg, entry on\nbreak of B: reached 0 before C broke',
       'flat': 'Flat end (break of B):\nreached start of correction before C broke'}
fig, ax = plt.subplots(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
keys = ['zz', 'tri', 'diag']
for k_, key in enumerate(keys):
    w, f = res[key]; n = w + f; p = w / n if n else 0
    ax.barh(k_, p * 100, color=UP, height=0.55); ax.barh(k_, (1 - p) * 100, left=p * 100, color=DN, height=0.55, alpha=0.85)
    ax.text(p * 100 / 2, k_, f'{w} worked ({p*100:.0f}%)', color=BG, fontsize=10.5, fontweight='bold', ha='center', va='center')
    ax.text(p * 100 + (1 - p) * 100 / 2, k_, f'{f} failed', color=TXT, fontsize=10.5, fontweight='bold', ha='center', va='center')
ax.set_yticks(range(len(keys))); ax.set_yticklabels([lab[k] for k in keys], color=TXT, fontsize=10)
ax.set_xlim(0, 100); ax.invert_yaxis(); ax.tick_params(colors=TXT, labelsize=9)
for sp in ax.spines.values(): sp.set_color(GRID)
ax.set_xlabel('% of detected cases', color=TXT)
fig.suptitle('NIFTY + BANKNIFTY · W / D / 1H / 15M · How often did the pattern play out? (detector-defined, no costs)',
             color=TXT, fontsize=12, fontweight='bold', x=0.012, ha='left', y=0.97)
fig.subplots_adjust(left=0.33, right=0.98, top=0.9, bottom=0.16)
fig.text(0.012, 0.025, f"Zigzag: {res['zz_noentry']} more cases went beyond C before B broke, so no trade was taken. Small samples; counts are hindsight-labelled.", color=GOLD, fontsize=10, fontweight='bold')
fig.savefig(OUT + 'chart_stats13.png', facecolor=BG); plt.close(fig)
json.dump(res, open(OUT + 'stats13.json', 'w')); print(res)
