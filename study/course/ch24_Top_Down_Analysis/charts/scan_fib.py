"""Gallery detector 2 (Fibonacci area): weekly + daily trend agree -> pullback of the last confirmed daily leg reaches
38.2-61.8% -> daily commitment candle (close beyond previous bar extreme) while the pullback holds above 78.6%
-> SL beyond the pullback extreme, target = leg extreme. Outcome on later daily bars."""
import sys, json; sys.path.insert(0,'.')
from tdlib import *
from scan_gallery import wtrend
k=3; out=[]
for sym in ['NIFTY','BANKNIFTY']:
    D=load(sym,'D'); W=load(sym,'W'); o,h,l,c=[D[x].values for x in ['open','high','low','close']]
    H,L=pivots(D,k); used=set()
    for j in range(60,len(D)-1):
        Hc=[i for i in H if i+k<=j-1]; Lc=[i for i in L if i+k<=j-1]
        if len(Hc)<2 or len(Lc)<2: continue
        up = h[Hc[-1]]>h[Hc[-2]] and l[Lc[-1]]>l[Lc[-2]] and Hc[-1]>Lc[-1]
        dn = h[Hc[-1]]<h[Hc[-2]] and l[Lc[-1]]<l[Lc[-2]] and Lc[-1]>Hc[-1]
        if not (up or dn): continue
        wt=wtrend(W,D.index[j])
        if (up and wt!='up') or (dn and wt!='down'): continue
        if up: a,b=l[Lc[-1]],h[Hc[-1]]; s=Hc[-1]
        else: a,b=h[Hc[-1]],l[Lc[-1]]; s=Lc[-1]
        key=(sym,s)
        if key in used: continue
        rng=b-a; f38=b-0.382*rng; f62=b-0.618*rng; f79=b-0.786*rng
        seg=range(s+1,j+1)
        if up:
            ext=min(l[i] for i in seg)
            if not (ext<=f38 and ext>=f79) or max(h[i] for i in seg)>b: continue
            if not (c[j]>o[j] and c[j]>h[j-1] and min(l[j-2:j+1])<=f38): continue
            e=c[j]; sl=ext-0.001*e; tgt=b
        else:
            ext=max(h[i] for i in seg)
            if not (ext>=f38 and ext<=f79) or min(l[i] for i in seg)<b: continue
            if not (c[j]<o[j] and c[j]<l[j-1] and max(h[j-2:j+1])>=f38): continue
            e=c[j]; sl=ext+0.001*e; tgt=b
        if abs(tgt-e)<0.5*abs(e-sl): continue
        used.add(key); res=None
        for q in range(j+1,min(j+60,len(D))):
            if (up and l[q]<=sl) or (dn and h[q]>=sl): res=('failed',q); break
            if (up and h[q]>=tgt) or (dn and l[q]<=tgt): res=('held',q); break
        if res is None: continue
        out.append(dict(sym=sym,side='long' if up else 'short',leg0=int(Lc[-1] if up else Hc[-1]),leg1=int(s),j=int(j),trig=str(D.index[j].date()),
            a=round(a),b=round(b),entry=round(e),sl=round(sl),tgt=round(tgt),ext=round(ext),outcome=res[0],xk=int(res[1]),exit=str(D.index[res[1]].date()),rr=round(abs(tgt-e)/abs(e-sl),2)))
json.dump(out,open('fib_candidates.json','w'),indent=0)
import collections; print(len(out),collections.Counter((x['sym'],x['side'],x['outcome']) for x in out))
for x in out: print(x['sym'],x['side'],x['trig'],x['entry'],x['sl'],x['tgt'],x['rr'],x['outcome'],x['exit'])
