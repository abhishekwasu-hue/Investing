import sys; sys.path.insert(0,'.')
from ckit import *
def divs(name,k=5,gapmin=6,gapmax=45):
    d=load(name); r=rsi(d.close); a=atr(d); ph,pl=pivots(d,k); out=[]
    for side,P,price,cmp in (('bull',pl,d.low.values,-1),('bear',ph,d.high.values,1)):
        for p1,p2 in zip(P,P[1:]):
            if not gapmin<=p2-p1<=gapmax: continue
            if cmp*(price[p2]-price[p1])<=0: continue
            r1,r2=r.iloc[p1],r.iloc[p2]
            if side=='bull' and not (r2>r1+3 and r1<40): continue
            if side=='bear' and not (r2<r1-3 and r1>60): continue
            c=p2+k  # confirmation bar
            if c>=len(d)-2: continue
            A=a.iloc[c]; ext=price[p2]; res=None
            for j in range(c,min(len(d),c+60)):
                if side=='bull':
                    if d.close.iloc[j]<ext: res=('failed',j);break
                    if d.high.iloc[j]>=d.close.iloc[c]+2.5*A: res=('held',j);break
                else:
                    if d.close.iloc[j]>ext: res=('failed',j);break
                    if d.low.iloc[j]<=d.close.iloc[c]-2.5*A: res=('held',j);break
            out.append((name,side,str(d.index[p1])[:16],str(d.index[p2])[:16],round(r1,1),round(r2,1),res and res[0],res and res[1]-c))
    return out
import collections
for n in ['NIFTY_D','BANKNIFTY_D','NIFTY_W','BANKNIFTY_W','BANKNIFTY_1H','NIFTY_15M','BANKNIFTY_15M']:
    o=divs(n, k=3 if n.endswith('W') else 5)
    print(n,len(o),collections.Counter(x[6] for x in o))
    for x in o[-60:]: print('  ',x)
