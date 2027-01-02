# Ch13 data check: how often each pattern "worked" on NIFTY + BANKNIFTY (one swing size per timeframe, detector-defined).
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch13_Elliott_Advanced/charts')
from detect13 import *
import json
OUT = '/home/claude/trade-data/research/course/v2/ch13_Elliott_Advanced/charts/'
# v2: swings = swings2 D0 / D1 / D2 (CRM s.3), detection = stored rules only, success = the book's own target per pattern.
DEGS = (0, 1, 2)
res = {'diag': [0, 0], 'tri': [0, 0], 'zz': [0, 0], 'flat': [0, 0], 'zz_noentry': 0, 'flat_noentry': 0, 'tri_noentry': 0}
for sym in ('NIFTY', 'BANKNIFTY'):
    for tf in ('W', 'D', '1H', '15M'):
        df = load(sym, tf); seen = set()
        for deg in DEGS:
            pv = zigzag(df, degree=deg)[:-1]
            for j in range(len(pv) - 5):
                P = pv[j:j + 6]; key = ('d',) + tuple(p[0] for p in P)
                if key in seen or not diagonal(P): continue
                seen.add(key); o, _ = diag_outcome(df, P)
                if o: res['diag'][0 if o == 'held' else 1] += 1
            for j in range(1, len(pv) - 3):
                P = pv[j:j + 4]; prev = pv[j - 1]
                if abs(P[0][1] - prev[1]) <= abs(P[3][1] - P[0][1]): continue   # must correct a larger prior leg (comparison)
                for key_, fn in (('zz', zz_rules), ('flat', flat_abc)):
                    key = (key_,) + tuple(p[0] for p in P)
                    if key in seen or not fn(P): continue
                    seen.add(key); t = corr_trade(df, prev, P, deg)
                    if t['result'] == 'noentry': res[key_ + '_noentry'] += 1
                    elif t['result']: res[key_][0 if t['result'] == 'held' else 1] += 1
            for j in range(len(pv) - 6):
                P = pv[j:j + 7]; key = ('t',) + tuple(p[0] for p in P)
                if key in seen: continue
                t = tri_rules(P)
                if not t: continue
                seen.add(key); tr = tri_trade(df, P, t['s'])
                if tr['result'] == 'noentry': res['tri_noentry'] += 1
                elif tr['result']: res['tri'][0 if tr['result'] == 'held' else 1] += 1
lab = {'diag': 'Ending-diagonal shape:\nback to its origin before new extreme', 'tri': "Triangle, book's entry (close beyond D):\nthrust width from E before E broke",
       'zz': "Zigzag, book's entry ([iv] of C or B):\nnext projected zone before C broke",
       'flat': "Flat, book's entry ([iv] of C or B):\nnext projected zone before C broke"}
fig, ax = plt.subplots(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
keys = ['zz', 'flat', 'tri', 'diag']
for k_, key in enumerate(keys):
    w, f = res[key]; n = w + f; p = w / n if n else 0
    ax.barh(k_, p * 100, color=UP, height=0.55); ax.barh(k_, (1 - p) * 100, left=p * 100, color=DN, height=0.55, alpha=0.85)
    ax.text(p * 100 / 2, k_, f'{w} worked ({p*100:.0f}%)', color=BG, fontsize=10.5, fontweight='bold', ha='center', va='center')
    ax.text(p * 100 + (1 - p) * 100 / 2, k_, f'{f} failed', color=TXT, fontsize=10.5, fontweight='bold', ha='center', va='center')
ax.set_yticks(range(len(keys))); ax.set_yticklabels([lab[k] for k in keys], color=TXT, fontsize=10)
ax.set_xlim(0, 100); ax.invert_yaxis(); ax.tick_params(colors=TXT, labelsize=9)
for sp in ax.spines.values(): sp.set_color(GRID)
ax.set_xlabel('% of detected cases', color=TXT)
fig.suptitle("NIFTY + BANKNIFTY · W / D / 1H / 15M · Did the book's target come before the book's stop?",
             color=TXT, fontsize=12, fontweight='bold', x=0.012, ha='left', y=0.97)
fig.subplots_adjust(left=0.33, right=0.98, top=0.9, bottom=0.16)
fig.text(0.012, 0.025, f"No trade (stop level traded before the entry close): zigzag {res['zz_noentry']}, flat {res['flat_noentry']}, triangle {res['tri_noentry']}. Swings D0/D1/D2; small samples; no costs.", color=GOLD, fontsize=10, fontweight='bold')
fig.savefig(OUT + 'chart_stats13.png', facecolor=BG); plt.close(fig)
json.dump(res, open(OUT + 'stats13.json', 'w')); print(res)
