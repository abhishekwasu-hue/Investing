"""Finders for the practical-test charts (Ch25): RSI divergence (1H), false break / spring (daily),
volume climax on NIFTY futures daily, zones with a clean first-return reaction (daily)."""
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch24_Top_Down_Analysis/charts')
from tdlib import *
# 1. bearish/bullish RSI divergence on 1H pivots (v2: k=3, KB conventions k 2-3)
for sym in ['NIFTY', 'BANKNIFTY']:
    H = load(sym, '1H'); r = rsi(H.close.values); Hs, Ls = pivots(H, 3)
    for a, b in zip(Hs, Hs[1:]):
        if 6 < b-a < 40 and H.high.iloc[b] > H.high.iloc[a] and r[b] < r[a]-6:
            fut = H.low.iloc[b+1:b+25].min()
            print('BEAR-DIV', sym, H.index[a], H.index[b], round(r[a]), round(r[b]), 'drop', round(H.high.iloc[b]-fut))
    for a, b in zip(Ls, Ls[1:]):
        if 6 < b-a < 40 and H.low.iloc[b] < H.low.iloc[a] and r[b] > r[a]+6:
            fut = H.high.iloc[b+1:b+25].max()
            print('BULL-DIV', sym, H.index[a], H.index[b], round(r[a]), round(r[b]), 'rise', round(fut-H.low.iloc[b]))
# 2. springs: daily low under 30-bar range low, close back above, then +3 ranges in 10 bars
for sym in ['NIFTY', 'BANKNIFTY']:
    D = load(sym, 'D'); l, c, h = D.low.values, D.close.values, D.high.values; rng = pd.Series(h-l).rolling(20).mean().values
    last = -99
    for i in range(40, len(D)-10):
        m = l[i-30:i].min(); mx = h[i-30:i].max()
        if l[i] < m and c[i] > m and (mx-m) < 8*rng[i] and h[i+1:i+11].max()-c[i] > 3*rng[i] and i-last > 30:
            print('SPRING', sym, D.index[i].date(), round(m), round(l[i]), round(c[i])); last = i
# 3. volume climax on NIFTY futures daily
F = load('NIFTY', 'FUT_D'); v = F.volume.values; o, h, l, c = [F[x].values for x in ['open', 'high', 'low', 'close']]
rngm = pd.Series(h-l).rolling(30).mean().values; vm = pd.Series(v).rolling(30).mean().values
for i in range(40, len(F)-15):
    if c[i] < c[i-10] and (h[i]-l[i]) > 1.6*rngm[i] and v[i] > 2.0*vm[i] and (c[i]-l[i]) > 0.5*(h[i]-l[i]):
        print('CLIMAX', F.index[i].date(), round(l[i]), round(c[i]), round(v[i]/vm[i], 1), 'next15 high', round(h[i+1:i+16].max()), 'low', round(l[i+1:i+16].min()))
