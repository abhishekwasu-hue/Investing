# Ch12 data check: wave ratios of every rule-valid impulse found by the detector, and how often a 0-1-2-3 start completes.
from ewlib import *
import json
OUT = '/home/claude/trade-data/research/course/v2/ch12_Elliott_Basics/charts/'
TFS = ('W', 'D', '1H', '15M')   # v2: swings2 D1 / D2 calibration, both degrees (CRM s.3); no ATR multiples
imps = []; starts = 0; done = 0; overlap = 0
for sym in ('NIFTY', 'BANKNIFTY'):
   for tf in TFS:
    seen = set()
    for deg in DEG:
        df = load(sym, tf); pv = zigzag(df, degree=deg)[:-1]      # drop the last unconfirmed pivot
        for j in range(len(pv) - 5):
            if tuple(p[0] for p in pv[j:j + 6]) in seen: continue
            seen.add(tuple(p[0] for p in pv[j:j + 6]))
            P = pv[j:j + 6]; s = 1 if P[0][2] == 'L' else -1; p = [x[1] * s for x in P]
            # a "start": wave 2 held above 0 and wave 3 went beyond wave 1 by at least wave 1's size
            if p[2] > p[0] and p[3] > p[1] and (p[3] - p[2]) >= (p[1] - p[0]):
                starts += 1
                r = impulse_check(P)
                if p[4] <= p[1]: overlap += 1
                if r['valid'] and r['new5']: done += 1
            r = impulse_check(P)
            if r['valid'] and r['new5']: imps.append(dict(sym=sym, tf=tf, deg=deg, r2=r['r2'], r4=r['r4'], x3=r['x3']))
n = len(imps)
r2 = np.array([x['r2'] for x in imps]); r4 = np.array([x['r4'] for x in imps]); x3 = np.array([x['x3'] for x in imps])
fig, axs = plt.subplots(1, 3, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
fig.suptitle(f'NIFTY + BANKNIFTY · W / D / 1H / 15M · {n} rule-valid impulses found by code: how deep / how long', color=TXT,
             fontsize=12.5, fontweight='bold', x=0.012, ha='left', y=0.975)
for ax, v, bins, t, ref, col in [(axs[0], r2 * 100, np.arange(0, 105, 10), 'Wave 2 depth (% of wave 1)', (50, 61.8, 78.6), DN),
                                 (axs[1], r4 * 100, np.arange(0, 105, 10), 'Wave 4 depth (% of wave 3)', (23.6, 38.2, 50), BLUE),
                                 (axs[2], x3, np.arange(0.5, 4.01, 0.25), 'Wave 3 length (x wave 1)', (1.0, 1.618, 2.618), UP)]:
    ax.set_facecolor(BG); ax.hist(v, bins=bins, color=col, alpha=0.85, ec=BG)
    ax.grid(color=GRID, lw=0.6, axis='y'); ax.tick_params(colors=TXT, labelsize=9)
    for sp in ax.spines.values(): sp.set_color(GRID)
    for rr in ref: ax.axvline(rr, color=GOLD, ls='--', lw=1)
    ax.set_title(t, color=TXT, fontsize=11, fontweight='bold')
    med = np.median(v)
    ax.text(0.97, 0.95, f'median {med:.0f}%' if v is not x3 else f'median {med:.2f}x', transform=ax.transAxes, color=TXT, fontsize=10.5,
            fontweight='bold', ha='right', va='top', bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=GOLD, lw=0.9))
axs[0].set_ylabel('count', color=TXT)
fig.text(0.012, 0.02, 'Gold dashed lines = common Fibonacci reference values. Counts by code; swings = swings2 D1 / D2 calibration (own normal movement).', color=MUTED, fontsize=9.5)
fig.subplots_adjust(left=0.06, right=0.99, top=0.84, bottom=0.12, wspace=0.18)
fig.savefig(OUT + 'chart_stats.png', facecolor=BG); plt.close(fig)
st = dict(n_impulses=n, r2_median=round(float(np.median(r2)), 3), r4_median=round(float(np.median(r4)), 3), x3_median=round(float(np.median(x3)), 3),
          r2_in_50_786=round(float(np.mean((r2 >= 0.5) & (r2 <= 0.786))), 3), r4_in_236_50=round(float(np.mean((r4 >= 0.236) & (r4 <= 0.5))), 3),
          r4_in_236_382=round(float(np.mean((r4 >= 0.236) & (r4 <= 0.382))), 3), r4_in_382_618=round(float(np.mean((r4 >= 0.382) & (r4 <= 0.618))), 3),
          starts=starts, completed=done, overlap=overlap, completed_pct=round(done / starts, 3), overlap_pct=round(overlap / starts, 3), swing_source='swings2 D1/D2 calibration (k from swings2/settings.py, sigma = own median bar range)',
          by_degree={str(d): sum(1 for x in imps if x['deg'] == d) for d in DEG})
json.dump(st, open(OUT + 'stats.json', 'w'), indent=1); print(st)
