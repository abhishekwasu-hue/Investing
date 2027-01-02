"""v2: profit take at 60% and 80% of the credit (KB A1.4 [Abhi] target 60-80% of premium) replaces the v1 50% test.
Daily value path of every scanned spread (bhavcopy close) + three exit styles compared (hold / structure exit / 50% profit take)."""
import sys
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from d_optstyle import *
d = bhav(); OPT = d[d.instrument == 'OPT']; S = spot()
R = pd.read_pickle(SCR + 'spreads.pkl')
def path(r):
    days = S.index[(S.index >= r.entry) & (S.index <= r.exp)]
    val = pd.Series(0.0, index=days)
    for l in r.legs:
        for k, sgn in [(l['short'], 1), (l['long'], -1)]:
            q = OPT[(OPT.expiry == r.exp) & (OPT.strike == k) & (OPT.opt_type == l['cp'])].set_index('date').close.reindex(days).ffill()
            val += sgn * q
    # expiry day: settle at intrinsic on index close
    ec = S.close[r.exp]; v = 0
    for l in r.legs:
        v += (max(l['short'] - ec, 0) - max(l['long'] - ec, 0)) if l['cp'] == 'PE' else (max(ec - l['short'], 0) - max(ec - l['long'], 0))
    val.iloc[-1] = v
    return val
out = []
paths = {}
for i, r in R.iterrows():
    p = path(r); paths[i] = p; cr = r.credit; sp = S.close.reindex(p.index)
    hold = cr - p.iloc[-1]
    # structure exit: first close beyond the short strike of a threatened side
    st = hold
    for t in p.index[1:]:
        brk = any((l['cp'] == 'PE' and sp[t] < l['short']) or (l['cp'] == 'CE' and sp[t] > l['short']) for l in r.legs)
        if brk: st = cr - p[t]; break
    tps = {}
    for q in (0.6, 0.8):
        tp = hold
        for t in p.index[1:]:
            if p[t] <= (1 - q) * cr: tp = cr - p[t]; break
        tps[f'tp{int(q*100)}'] = tp
    out.append(dict(i=i, kind=r.kind, credit=cr, hold=hold, struct=st, **tps))
O = pd.DataFrame(out); O.to_pickle(SCR + 'spread_exits.pkl'); pd.to_pickle(paths, SCR + 'spread_paths.pkl')
print(O.groupby('kind')[['hold', 'struct', 'tp60', 'tp80']].agg(['mean', lambda x: (x > 0).mean(), 'min']).round(2).to_string())
print(O[['hold', 'struct', 'tp60', 'tp80']].agg(['mean', 'min', 'sum']).round(1))
