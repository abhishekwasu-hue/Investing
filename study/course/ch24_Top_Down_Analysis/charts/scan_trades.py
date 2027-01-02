"""Detector for worked-trade candidates: daily trend (pivot structure, no look-ahead) -> fresh 1H zone first touch
-> 15M trigger candle inside/at the zone -> SL beyond zone distal -> target = nearest opposing 1H pivot; outcome on 15M."""
import sys; sys.path.insert(0,'.')
from tdlib import *
def dtrend(D, t, k=3):
    d = D[D.index < t.normalize()]
    H, L = pivots(d, k); H = [i for i in H if i+k < len(d)]; L = [i for i in L if i+k < len(d)]
    if len(H)<2 or len(L)<2: return '?'
    hh = d.high.values[H[-1]] > d.high.values[H[-2]]; hl = d.low.values[L[-1]] > d.low.values[L[-2]]
    return 'up' if hh and hl else 'down' if (not hh and not hl) else 'mixed'
for sym in ['NIFTY','BANKNIFTY']:
    D = load(sym,'D'); H1 = load(sym,'1H'); M = load(sym,'15M')
    Z = zones(H1)
    for z in Z:
        if z['first'] is None: continue
        t = H1.index[z['first']]
        tr = dtrend(D, t)
        want = 'supply' if tr=='down' else 'demand' if tr=='up' else None
        if z['side'] != want: continue
        # 15M bars of the touch hour and next 6 hours
        seg = M[(M.index >= t) & (M.index < t + pd.Timedelta(days=2))]
        lo, hi = sorted([z['prox'], z['dist']])
        for i in range(1, min(len(seg), 20)):
            r = seg.iloc[i]; p = seg.iloc[i-1]
            if z['side']=='supply':
                if r.close > z['dist']: break
                trig = r.close < r.open and r.close < p.low and r.high >= lo - (hi-lo)*0.5
            else:
                if r.close < z['dist']: break
                trig = r.close > r.open and r.close > p.high and r.low <= hi + (hi-lo)*0.5
            if trig:
                e = r.close; sl = z['dist'] + (0.0005*e if z['side']=='supply' else -0.0005*e)
                fut = M[M.index > seg.index[i]]
                res='open'; mfe=0
                for tt, f in fut.iterrows():
                    if z['side']=='supply':
                        if f.high >= sl: res='SL'; break
                        mfe = max(mfe, e - f.low)
                    else:
                        if f.low <= sl: res='SL'; break
                        mfe = max(mfe, f.high - e)
                    if (tt - seg.index[i]).days > 6: res='T6d'; break
                print(sym, z['form'], z['side'], str(z['t'])[:16], 'touch', str(t)[:16], 'trig', str(seg.index[i])[:16], f"E{e:.0f} SL{sl:.0f} risk{abs(sl-e):.0f} mfe{mfe:.0f} {res} ->{str(tt)[:16]}", tr)
                break
