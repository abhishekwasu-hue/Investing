import sys; sys.path.insert(0,'.')
from make_ch15 import *
for n in ['NIFTY_D','BANKNIFTY_D','NIFTY_W','BANKNIFTY_W','BANKNIFTY_1H','NIFTY_15M','BANKNIFTY_15M']:
    k=3 if n.endswith('W') else 5
    D=load(n); R=rsi(D.close); A=atr(D); ph,pl=pivots(D,k)
    for side,P,price in ((1,pl,D.low.values),(-1,ph,D.high.values)):
        for p1,p2 in zip(P,P[1:]):
            if not 6<=p2-p1<=45 or side*(price[p1]-price[p2])<=0 or p2<60: continue
            r1,r2=R.iloc[p1],R.iloc[p2]
            if side>0 and not (r2>r1+3 and r1<40): continue
            if side<0 and not (r2<r1-3 and r1>60): continue
            c=p2+k
            if c>=len(D)-2: continue
            o,j=outcome(D,c,side)
            # area: earlier pivot (same side) 20..250 bars before p1 within 0.6 ATR of p2 extreme
            prior=[q for q in P if p1-250<=q<=p1-15 and abs(price[q]-price[p2])<=0.6*A.iloc[p2]]
            dd=abs(price[p2]-price[p1])/A.iloc[p2]
            print(n,side,str(D.index[p1])[:16],str(D.index[p2])[:16],o,'sep%.1fATR'%dd,'area' if prior else '', str(D.index[prior[-1]])[:10] if prior else '')
