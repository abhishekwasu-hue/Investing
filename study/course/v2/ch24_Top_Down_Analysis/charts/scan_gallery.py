"""Gallery detector: weekly trend (confirmed pivots, no look-ahead) -> daily zone in trend direction, first return
-> daily commitment candle within 3 bars of the touch -> SL beyond distal, target = last opposing daily swing.
Outcome = which of SL / target the later daily bars hit first."""
import sys, json; sys.path.insert(0,'.')
from tdlib import *
def wtrend(W, t, k=2):
    w = W[W.index <= t - pd.Timedelta(days=7)]
    H, L = pivots(w, k); H=[i for i in H if i+k<len(w)]; L=[i for i in L if i+k<len(w)]
    if len(H)<2 or len(L)<2: return '?'
    hh = w.high.values[H[-1]]>w.high.values[H[-2]]; hl = w.low.values[L[-1]]>w.low.values[L[-2]]
    return 'up' if hh and hl else 'down' if (not hh and not hl) else 'mixed'
out=[]
for sym in ['NIFTY','BANKNIFTY']:
    D=load(sym,'D'); W=load(sym,'W'); o,h,l,c=[D[x].values for x in ['open','high','low','close']]
    for z in zones(D, outK=1.15, outBody=0.5, legK=0.9, maxBase=5):
        f=z['first']
        if f is None or f-z['lo']<3: continue
        t=D.index[f]; tr=wtrend(W,t)
        if (tr,z['side']) not in [('up','demand'),('down','supply')]: continue
        dem = z['side']=='demand'
        for j in range(f, min(f+3, len(D)-1)):
            if dem and c[j] < z['dist']: break
            if not dem and c[j] > z['dist']: break
            trig = (c[j]>o[j] and c[j]>h[j-1]) if dem else (c[j]<o[j] and c[j]<l[j-1])
            if not trig: continue
            e=c[j]; buf=0.001*e; sl = z['dist']-buf if dem else z['dist']+buf
            # target: last opposing swing before the touch
            Hs,Ls=pivots(D.iloc[:f],3)
            if dem: cand=[h[i] for i in Hs if h[i]>e+abs(e-sl)*0.8]; tgt = cand[-1] if cand else None
            else: cand=[l[i] for i in Ls if l[i]<e-abs(e-sl)*0.8]; tgt = cand[-1] if cand else None
            if tgt is None: break
            res=None
            for k in range(j+1, min(j+60, len(D))):
                if (dem and l[k]<=sl) or ((not dem) and h[k]>=sl): res=('failed',k); break
                if (dem and h[k]>=tgt) or ((not dem) and l[k]<=tgt): res=('held',k); break
            if res is None: break
            out.append(dict(sym=sym,form=z['form'],side=z['side'],zone_t=str(z['t'].date()),lo=int(z['lo']),touch=str(t.date()),trig=str(D.index[j].date()),j=int(j),
                entry=round(e),sl=round(sl),tgt=round(tgt),prox=round(z['prox']),dist=round(z['dist']),outcome=res[0],exit=str(D.index[res[1]].date()),xk=int(res[1]),
                rr=round(abs(tgt-e)/abs(e-sl),2),wtrend=tr))
            break
json.dump(out,open('gallery_candidates.json','w'),indent=0)
import collections; print(len(out), collections.Counter((x['sym'],x['outcome']) for x in out))
for x in out: print(x['sym'],x['form'],x['zone_t'],x['trig'],x['entry'],x['sl'],x['tgt'],x['rr'],x['outcome'],x['exit'])
