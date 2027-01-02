"""Ch17 swing detectors (Daily / Weekly, data_pack). Outcome rule for every setup: entry = signal close,
stop = structural stop, 'held' if +2R is reached before the stop within 80 bars, 'failed' if stop first, None if neither."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ckit import *
def resolve(d, i, side, entry, stop, rr=2.0, maxb=80):
    R = abs(entry - stop); tgt = entry + side * rr * R
    for j in range(i + 1, min(len(d), i + maxb)):
        if side > 0:
            if d.low.iloc[j] <= stop: return 'failed', j, tgt
            if d.high.iloc[j] >= tgt: return 'held', j, tgt
        else:
            if d.high.iloc[j] >= stop: return 'failed', j, tgt
            if d.low.iloc[j] <= tgt: return 'held', j, tgt
    return None, min(len(d) - 1, i + maxb - 1), tgt
def zones(df, avgN=20, legK=1.3, legBody=0.6, baseBody=0.5, baseRangeK=1.0, maxBase=5, outK=1.5, outBody=0.6):
    o,h,l,c=[df[x].values for x in 'open high low close'.split()]
    rng=h-l; body=abs(c-o); avg=pd.Series(rng).rolling(avgN).mean().shift(1).values
    isleg=lambda i,k,bb: rng[i]>=k*avg[i] and body[i]>=bb*rng[i]
    isbase=lambda i: body[i]<=baseBody*rng[i]+1e-9 or rng[i]<=0.6*avg[i]
    out=[]
    for j in range(avgN+2,len(df)):           # j = leg-out candidate
        if not isleg(j,outK,outBody): continue
        for n in range(1,maxBase+1):
            b0=j-n; li=b0-1
            if li<avgN: break
            if not all(isbase(k) and rng[k]<=baseRangeK*avg[k] for k in range(b0,j)): continue
            if not isleg(li,legK,legBody): continue
            up_out=c[j]>o[j]; up_in=c[li]>o[li]
            form=('R' if up_in else 'D')+'B'+('R' if up_out else 'D')
            side='demand' if up_out else 'supply'
            bh=max(max(o[k],c[k]) for k in range(b0,j)); bl=min(min(o[k],c[k]) for k in range(b0,j))
            if side=='demand':
                prox=max(h[k] for k in range(b0,j)); dist=min(min(l[k] for k in range(b0,j)), l[j] if not up_in else 1e18, l[li] if not up_in else 1e18)
            else:
                prox=min(l[k] for k in range(b0,j)); dist=max(max(h[k] for k in range(b0,j)), h[j] if up_in else -1e18, h[li] if up_in else -1e18)
            # state after leg-out
            state='fresh'; tests=0; end=None
            for k in range(j+1,len(df)):
                if side=='demand':
                    if c[k]<dist: state='violated'; end=k; break
                    if l[k]<=prox: tests+=1
                else:
                    if c[k]>dist: state='violated'; end=k; break
                    if h[k]>=prox: tests+=1
            if state!='violated' and tests: state='tested'
            out.append(dict(li=li,b0=b0,lo=j,form=form,side=side,prox=prox,dist=dist,state=state,tests=tests,end=end,t=df.index[j]))
            break
    return out

PR = dict(legK=1.0, legBody=0.5, outK=1.3, outBody=0.55, baseBody=0.55, baseRangeK=1.0, maxBase=4)
def sd_entries(name):
    """first return to a fresh zone in the direction of the 50-SMA slope; entry at proximal, stop beyond distal."""
    d = load(name); s50 = sma(d.close, 50); out = []
    for z in zones(d, **PR):
        side = 1 if z['side'] == 'demand' else -1
        lo = z['lo']
        if lo < 60: continue
        trend_ok = (s50.iloc[lo] > s50.iloc[lo - 10]) if side > 0 else (s50.iloc[lo] < s50.iloc[lo - 10])
        if not trend_ok: continue
        for k in range(lo + 2, min(len(d), lo + 120)):
            touched = d.low.iloc[k] <= z['prox'] if side > 0 else d.high.iloc[k] >= z['prox']
            if touched:
                if (side > 0 and d.low.iloc[k] < z['dist']) and d.open.iloc[k] < z['dist']: break  # gapped through
                entry = z['prox']; stop = z['dist'] - side * 0.1 * atr(d).iloc[k]
                o, j, t = resolve(d, k, side, entry, stop)
                # if the entry bar itself closed beyond the stop => failed same bar
                if (side > 0 and d.low.iloc[k] <= stop) or (side < 0 and d.high.iloc[k] >= stop): o, j = 'failed', k
                out.append(dict(z=z, k=k, side=side, entry=entry, stop=stop, tgt=t, res=o, j=j, t=d.index[k], form=z['form']))
                break
    return out

def ranges_springs(name, look=(25, 90), width_k=(3.0, 9.0)):
    """trading range = last N bars whose high-low span is 3-9 ATR and that follows a decline (close N bars ago
    above range mid... relaxed: any range). Spring: a bar breaks below the range low and the same or next bar closes
    back inside. Entry = that close; stop = spring low - 0.1 ATR."""
    d = load(name); A = atr(d); out = []; last = -999
    for i in range(look[1] + 5, len(d) - 2):
        if i - last < 30: continue
        for N in range(look[0], look[1] + 1, 5):
            w = d.iloc[i - N:i]; lo, hi = w.low.min(), w.high.max(); a = A.iloc[i]
            if not (width_k[0] * a <= hi - lo <= width_k[1] * a): continue
            # range must be touched at least twice near both edges
            nlo = (w.low <= lo + 0.4 * a).sum(); nhi = (w.high >= hi - 0.4 * a).sum()
            if nlo < 2 or nhi < 2: continue
            if d.low.iloc[i] < lo:
                for c in (i, i + 1):
                    if c < len(d) and d.close.iloc[c] > lo:
                        sl = min(d.low.iloc[i], d.low.iloc[c]) - 0.1 * a
                        o, j, t = resolve(d, c, 1, d.close.iloc[c], sl)
                        out.append(dict(t=d.index[c], c=c, i=i, N=N, lo=lo, hi=hi, entry=d.close.iloc[c], stop=sl, tgt=t, res=o, j=j)); last = i
                        break
                break
    return out

def wave3(name, k=1.0):
    """zigzag (k*ATR*3): L0 - H1 - L2 with L2 > L0 and retrace 38-79% of wave 1; entry = first close above H1;
    stop = L2. Mirror for shorts."""
    d = load(name); A = atr(d); zz = zigzag(d, (3 * k * A).bfill().values); out = []
    for (i0, p0, t0), (i1, p1, t1), (i2, p2, t2) in zip(zz, zz[1:], zz[2:]):
        side = 1 if t0 == 'L' else -1; w1 = abs(p1 - p0); ret = abs(p1 - p2) / w1
        if not 0.38 <= ret <= 0.79: continue
        for c in range(i2 + 1, min(len(d), i2 + 60)):
            if (side > 0 and d.low.iloc[c] < p2) or (side < 0 and d.high.iloc[c] > p2): c = None; break
            if (side > 0 and d.close.iloc[c] > p1) or (side < 0 and d.close.iloc[c] < p1): break
        else: c = None
        if c is None: continue
        o, j, t = resolve(d, c, side, d.close.iloc[c], p2)
        out.append(dict(t=d.index[c], c=c, i0=i0, i1=i1, i2=i2, p0=p0, p1=p1, p2=p2, side=side, ret=ret, entry=d.close.iloc[c], stop=p2, tgt=t, res=o, j=j))
    return out

def cwave(name, k=1.0):
    """in an uptrend (close > 200 SMA at A start): zigzag H0 - A low - B high (< H0) - C low with C/A length 0.8-1.4
    and C below A low. Entry = first bar after C (pivot confirmed by zigzag turn) that closes above the prior bar high;
    stop = C low. Mirror for downtrends."""
    d = load(name); A = atr(d); s200 = sma(d.close, 200); zz = zigzag(d, (3 * k * A).bfill().values); out = []
    for (i0, p0, t0), (ia, pa, ta), (ib, pb, tb), (ic, pc, tc) in zip(zz, zz[1:], zz[2:], zz[3:]):
        side = 1 if t0 == 'H' else -1
        if np.isnan(s200.iloc[i0]) or (side > 0) != (d.close.iloc[i0] > s200.iloc[i0]): continue
        la, lc = abs(p0 - pa), abs(pb - pc)
        if not (0.8 <= lc / la <= 1.4): continue
        if side > 0 and not (pb < p0 and pc < pa): continue
        if side < 0 and not (pb > p0 and pc > pa): continue
        e = None
        for c in range(ic + 1, min(len(d), ic + 15)):
            if (side > 0 and d.low.iloc[c] < pc) or (side < 0 and d.high.iloc[c] > pc): break
            if (side > 0 and d.close.iloc[c] > d.high.iloc[c - 1]) or (side < 0 and d.close.iloc[c] < d.low.iloc[c - 1]): e = c; break
        if e is None: continue
        o, j, t = resolve(d, e, side, d.close.iloc[e], pc)
        out.append(dict(t=d.index[e], c=e, i0=i0, ia=ia, ib=ib, ic=ic, p0=p0, pa=pa, pb=pb, pc=pc, side=side, ratio=lc / la, entry=d.close.iloc[e], stop=pc, tgt=t, res=o, j=j))
    return out

def pullback_commit(name):
    """trend: 50 SMA rising and price above it 20 bars before; area: an earlier swing high (pivot k=5, 20-150 bars back)
    that price broke above, now retested: pullback low within 0.5 ATR of it; correction: >= 3 bars of lower highs into
    the area; commitment candle: bullish, close in top third of its range and above prior bar high, on the retest or
    within 3 bars. Stop = pullback low - 0.1 ATR. Mirror for shorts."""
    d = load(name); A = atr(d); s50 = sma(d.close, 50); ph, pl = pivots(d, 5); out = []; last = -99
    hs = d.high.values; ls = d.low.values; cs = d.close.values; os_ = d.open.values
    for c in range(160, len(d) - 1):
        if c - last < 15: continue
        a = A.iloc[c]
        for side in (1, -1):
            up = s50.iloc[c] > s50.iloc[c - 20] and cs[c - 20] > s50.iloc[c - 20] if side > 0 else s50.iloc[c] < s50.iloc[c - 20] and cs[c - 20] < s50.iloc[c - 20]
            if not up: continue
            rng = hs[c] - ls[c]
            if rng <= 0: continue
            commit = (cs[c] > os_[c] and cs[c] >= ls[c] + 0.66 * rng and cs[c] > hs[c - 1]) if side > 0 else (cs[c] < os_[c] and cs[c] <= hs[c] - 0.66 * rng and cs[c] < ls[c - 1])
            if not commit: continue
            pb = c - 3 + int(np.argmin(ls[c - 3:c + 1])) if side > 0 else c - 3 + int(np.argmax(hs[c - 3:c + 1]))
            ext = ls[pb] if side > 0 else hs[pb]
            # correction: lower highs into pb (long)
            if side > 0 and not (hs[pb - 3] > hs[pb - 1] or hs[pb - 2] > hs[pb]): continue
            if side < 0 and not (ls[pb - 3] < ls[pb - 1] or ls[pb - 2] < ls[pb]): continue
            P = ph if side > 0 else pl
            lv = [q for q in P if c - 150 <= q <= c - 20 and abs((hs[q] if side > 0 else ls[q]) - ext) <= 0.5 * a]
            lv = [q for q in lv if (max(cs[q + 1:pb]) > hs[q] + 0.3 * a if side > 0 else min(cs[q + 1:pb]) < ls[q] - 0.3 * a)]
            if not lv: continue
            q = lv[-1]; area = hs[q] if side > 0 else ls[q]
            stop = ext - side * 0.1 * a; o, j, t = resolve(d, c, side, cs[c], stop)
            out.append(dict(t=d.index[c], c=c, pb=pb, q=q, area=area, side=side, entry=cs[c], stop=stop, tgt=t, res=o, j=j)); last = c
            break
    return out

if __name__ == '__main__':
    import collections
    for n in ['NIFTY_D', 'BANKNIFTY_D', 'NIFTY_W', 'BANKNIFTY_W']:
        for f in (sd_entries, ranges_springs, wave3, cwave, pullback_commit):
            o = f(n); print(f.__name__, n, len(o), dict(collections.Counter(x['res'] for x in o)))
