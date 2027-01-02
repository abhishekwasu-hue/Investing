# Ch14 data check, no look-ahead: levels/time marks are built from pivots known when the leg starts.
# Question: does the leg end (next swing pivot) land near Fibonacci levels / clusters / time counts more often than chance?
# Chance = share of the leg's own price span (or bar span) that the level bands cover.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts')
from clus import *
import json
OUT = '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts/'
R = dict(n=0, nofib=0, lvl_hit=0, lvl_cov=0.0, cl_n=0, cl_hit=0, cl_cov=0.0, depth=[], t_hit={t: 0 for t in TIME_TOL}, t_cov={t: 0.0 for t in TIME_TOL}, tn=0)
def cover(intervals, lo, hi):
    if hi <= lo: return 0.0
    iv = sorted((max(lo, a), min(hi, b)) for a, b in intervals if b > lo and a < hi)
    tot = 0; cur = None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: tot += cur[1] - cur[0]
            cur = [a, b]
        else: cur[1] = max(cur[1], b)
    if cur: tot += cur[1] - cur[0]
    return tot / (hi - lo)
for sym in ('NIFTY', 'BANKNIFTY'):
  for tf in ('W', 'D', '1H', '15M'):
    df = load(sym, tf); mrv = mr(df)
    for deg in DEGS:
        pv = zigzag(df, degree=deg)[:-1]
        for j in range(6, len(pv)):
            st, en = pv[j - 1], pv[j]
            # time marks (book) on every leg
            tm = time_marks(pv, j); bars = range(st[0] + 1, en[0] + 1); R['tn'] += 1
            for tt in TIME_TOL:
                R['t_hit'][tt] += any(abs(en[0] - t[0]) <= tt for t in tm)
                R['t_cov'][tt] += (sum(any(abs(b_ - t[0]) <= tt for t in tm) for b_ in bars) / len(bars)) if len(bars) else 0
            prev = abs(pv[j - 1][1] - pv[j - 2][1]); R['depth'].append(abs(en[1] - st[1]) / prev)
            lv = levels_v2(pv, j, mrv)
            if not lv: R['nofib'] += 1; continue
            band = BAND_MR * mrv[st[0]]
            lo, hi = sorted((st[1], en[1]))
            R['n'] += 1
            R['lvl_hit'] += any(abs(en[1] - L[0]) <= band for L in lv)
            R['lvl_cov'] += cover([(L[0] - band, L[0] + band) for L in lv], lo, hi)
            cl = cluster_v2(lv, band, st[1], st[2] == 'H')
            if cl:
                R['cl_n'] += 1
                R['cl_hit'] += (cl[0] - band <= en[1] <= cl[1] + band)
                R['cl_cov'] += cover([(cl[0] - band, cl[1] + band)], lo, hi)
res = dict(n=R['n'], nofib=R['nofib'], lvl_hit=R['lvl_hit'] / R['n'], lvl_chance=R['lvl_cov'] / R['n'], cl_n=R['cl_n'], cl_hit=R['cl_hit'] / R['cl_n'],
           cl_chance=R['cl_cov'] / R['cl_n'], tn=R['tn'], t_hit=R['t_hit'][TIME_TOL_DEFAULT] / R['tn'], t_chance=R['t_cov'][TIME_TOL_DEFAULT] / R['tn'],
           t_sens={str(t): [round(R['t_hit'][t] / R['tn'], 3), round(R['t_cov'][t] / R['tn'], 3)] for t in TIME_TOL},
           band='+-0.25 MR', anchor='last confirmed BOS impulse >= 4 MR', cluster='2+ levels, 2+ measures', swings='D1/D2')
dep_all = np.array(R['depth']); res['n_depth'] = int(np.sum(dep_all < 2.0))
json.dump({k: (round(v, 3) if isinstance(v, float) else v) for k, v in res.items()}, open(OUT + 'stats14.json', 'w'), indent=1)
print(res)
# chart 1: hit vs chance
fig, ax = plt.subplots(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
groups = [(f"Any single Fibonacci level\n(band ±0.25 MR) · {res['n']} legs", res['lvl_hit'], res['lvl_chance']),
          (f"Price cluster (2+ levels,\n2+ measures) · {res['cl_n']} legs", res['cl_hit'], res['cl_chance']),
          (f"Fibonacci time mark\n{res['tn']} legs", res['t_hit'], res['t_chance'])]
x = np.arange(len(groups))
ax.bar(x - 0.18, [g[1] * 100 for g in groups], 0.34, color=GOLD, label='Swing end landed in the zone')
ax.bar(x + 0.18, [g[2] * 100 for g in groups], 0.34, color=MUTED, label='Random baseline (share of the leg the zones cover)')
for i, g in enumerate(groups):
    ax.text(i - 0.18, g[1] * 100 + 1.5, f'{g[1]*100:.0f}%', color=GOLD, ha='center', fontsize=12, fontweight='bold')
    ax.text(i + 0.18, g[2] * 100 + 1.5, f'{g[2]*100:.0f}%', color=TXT, ha='center', fontsize=12, fontweight='bold')
ax.set_xticks(x); ax.set_xticklabels([g[0] for g in groups], color=TXT, fontsize=9.5)
ax.set_ylim(0, 105); ax.grid(color=GRID, lw=0.6, axis='y'); ax.tick_params(colors=TXT)
for sp in ax.spines.values(): sp.set_color(GRID)
ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper right')
fig.text(0.012, 0.02, 'Time tolerance is a setting (0 / 1 / 2 bars); bars show 1. Hit vs baseline: ' + ' · '.join(f"{k} bar: {v[0]*100:.0f}% vs {v[1]*100:.0f}%" for k, v in res['t_sens'].items()) + '. Our test design.', color=MUTED, fontsize=9)
fig.suptitle(f"NIFTY + BANKNIFTY · W / D / 1H / 15M · swings D1/D2 · Fibonacci only after a confirmed BOS impulse ({res['nofib']} legs had none)",
             color=TXT, fontsize=12.5, fontweight='bold', x=0.012, ha='left', y=0.97)
fig.subplots_adjust(left=0.06, right=0.98, top=0.88, bottom=0.17)
fig.savefig(OUT + 'chart_stats14.png', facecolor=BG); plt.close(fig)
# chart 2: depth histogram
dep = dep_all[dep_all < 2.0]
fig, ax = plt.subplots(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
ax.hist(dep * 100, bins=np.arange(0, 201, 5), color=BLUE, ec=BG)
for r in (38.2, 50, 61.8, 78.6, 100, 161.8): ax.axvline(r, color=GOLD, ls='--', lw=1); ax.text(r, ax.get_ylim()[1] * 0.97, f'{r:g}', color=GOLD, ha='center', fontsize=9.5, fontweight='bold', bbox=dict(fc=BG, ec='none'))
ax.grid(color=GRID, lw=0.6, axis='y'); ax.tick_params(colors=TXT)
for sp in ax.spines.values(): sp.set_color(GRID)
ax.set_xlabel('Size of each swing as % of the swing before it', color=TXT); ax.set_ylabel('count', color=TXT)
fig.suptitle(f'NIFTY + BANKNIFTY · W / D / 1H / 15M · {len(dep)} swings: pullbacks end everywhere, with no sharp spikes at Fibonacci lines',
             color=TXT, fontsize=11.5, fontweight='bold', x=0.012, ha='left', y=0.97)
fig.subplots_adjust(left=0.06, right=0.98, top=0.9, bottom=0.1)
fig.savefig(OUT + 'chart_depth_hist.png', facecolor=BG); plt.close(fig)
