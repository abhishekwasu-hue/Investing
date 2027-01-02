"""Multi-timeframe test for chapter 03: does a lower-timeframe breakout work better when it agrees with the
higher-timeframe structure? All thresholds are reference values. No look-ahead: the higher-timeframe trend
uses only swing points confirmed by completed higher-timeframe bars before the signal."""
from cdet import *
ZZ = {'W': 0.06, 'D': 0.025, '1H': 0.008}
def zigzag_conf(d, pct):
    h, l = d.high.values, d.low.values; piv = []; tr = 0; hi, hi_i = h[0], 0; lo, lo_i = l[0], 0
    for i in range(1, len(d)):
        if tr >= 0:
            if h[i] > hi: hi, hi_i = h[i], i
            if l[i] < hi * (1 - pct): piv.append(('H', hi_i, hi, i)); tr = -1; lo, lo_i = l[i], i; continue
        if tr <= 0:
            if l[i] < lo: lo, lo_i = l[i], i
            if h[i] > lo * (1 + pct): piv.append(('L', lo_i, lo, i)); tr = 1; hi, hi_i = h[i], i
    return piv
def htf_state(piv, upto):
    """trend from swing points confirmed at or before bar index `upto`"""
    P = [p for p in piv if p[3] <= upto]; H = [p for p in P if p[0] == 'H'][-2:]; L = [p for p in P if p[0] == 'L'][-2:]
    if len(H) < 2 or len(L) < 2: return 'range'
    if H[1][2] > H[0][2] and L[1][2] > L[0][2]: return 'up'
    if H[1][2] < H[0][2] and L[1][2] < L[0][2]: return 'down'
    return 'range'
def ltf_signals(d, N=20, gap=10, horizon=15, k=2.0):
    o, h, l, c = [d[x].values for x in 'open high low close'.split()]
    rng = h - l; ar = pd.Series(rng).rolling(20).mean().shift(1).values
    hh = pd.Series(h).rolling(N).max().shift(1).values; ll = pd.Series(l).rolling(N).min().shift(1).values
    out = []; last = -999
    for i in range(N + 1, len(d) - 1):
        side = 'up' if c[i] > hh[i] else ('dn' if c[i] < ll[i] else None)
        if side is None or i - last < gap: continue
        last = i
        stop = min(l[i - 4:i + 1]) if side == 'up' else max(h[i - 4:i + 1])
        res, m = 'open', None
        for q in range(i + 1, min(len(d), i + horizon + 1)):
            if side == 'up':
                if c[q] < stop: res, m = 'failed', q; break
                if h[q] - c[i] >= k * ar[i]: res, m = 'held', q; break
            else:
                if c[q] > stop: res, m = 'failed', q; break
                if c[i] - l[q] >= k * ar[i]: res, m = 'held', q; break
        out.append(dict(i=i, t=d.index[i], side=side, stop=stop, res=res, m=m, ar=ar[i]))
    return out
def run(sym, H, L):
    dh = series(sym, H); dl = series(sym, L); piv = zigzag_conf(dh, ZZ[H]); R = []
    for s in ltf_signals(dl):
        t = s['t']; done = dh.index[dh.index < t.normalize()]
        if len(done) < 30: continue
        st = htf_state(piv, len(done) - 1)
        s['htf'] = st; s['align'] = 'with' if (st == 'up' and s['side'] == 'up') or (st == 'down' and s['side'] == 'dn') else ('against' if st in ('up', 'down') else 'range')
        s.update(sym=sym, H=H, L=L); R.append(s)
    return R
PAIRS = [('NIFTY', 'W', 'D'), ('BANKNIFTY', 'W', 'D'), ('NIFTY', 'D', '15M'), ('BANKNIFTY', 'D', '15M'), ('BANKNIFTY', 'D', '1H')]
if __name__ == '__main__':
    from collections import Counter
    tot = Counter()
    for p in PAIRS:
        R = run(*p); cnt = Counter((r['align'], r['res']) for r in R if r['res'] != 'open'); tot.update(cnt)
        print(p, sorted(cnt.items()))
    print('TOTAL', sorted(tot.items()))
    for a in ('with', 'against', 'range'):
        h_, f_ = tot[(a, 'held')], tot[(a, 'failed')]; print(a, h_, f_, round(h_ / (h_ + f_) * 100, 1) if h_ + f_ else None)
