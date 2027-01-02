import sys; sys.path.insert(0,'.')
from ckit import *
def outcome(d,c,side,up=3,dn=1.5,maxb=40):
    A=atr(d).iloc[c]; e=d.close.iloc[c]
    for j in range(c+1,min(len(d),c+maxb)):
        if side>0:
            if d.low.iloc[j]<=e-dn*A: return 'failed',j
            if d.high.iloc[j]>=e+up*A: return 'held',j
        else:
            if d.high.iloc[j]>=e+dn*A: return 'failed',j
            if d.low.iloc[j]<=e-up*A: return 'held',j
    return None,None
for n in ['NIFTY_D','BANKNIFTY_D']:
    d=load(n); c=d.close; m,s,h=macd(c); hh=d.high.rolling(20).max().shift(1); ll=d.low.rolling(20).min().shift(1)
    print('== MACD zero+breakout',n)
    for i in range(60,len(d)):
        if m.iloc[i-1]<=0<m.iloc[i] and (c.iloc[i-3:i+1]>hh.iloc[i-3:i+1]).any(): print(' bull',d.index[i].date(),outcome(d,i,1))
        if m.iloc[i-1]>=0>m.iloc[i] and (c.iloc[i-3:i+1]<ll.iloc[i-3:i+1]).any(): print(' bear',d.index[i].date(),outcome(d,i,-1))
    mid,ub,lb=boll(c); bw=(ub-lb)/mid; q=bw.rolling(120).quantile(0.08)
    print('== BB squeeze',n)
    last=-99
    for i in range(130,len(d)):
        sq=(bw.iloc[i-6:i]<=q.iloc[i-6:i]).any()
        if sq and i-last>15:
            if c.iloc[i]>ub.iloc[i]: print(' up',d.index[i].date(),outcome(d,i,1)); last=i
            elif c.iloc[i]<lb.iloc[i]: print(' dn',d.index[i].date(),outcome(d,i,-1)); last=i
    k,dd=stoch(d); s50=sma(c,50)
    print('== stoch exit oversold in uptrend',n)
    for i in range(60,len(d)):
        if k.iloc[i-1]<20 and k.iloc[i]>dd.iloc[i] and k.iloc[i-1]<=dd.iloc[i-1] and c.iloc[i]>s50.iloc[i] and s50.iloc[i]>s50.iloc[i-10]:
            print(' buy',d.index[i].date(),outcome(d,i,1))
        if k.iloc[i-1]>80 and k.iloc[i]<dd.iloc[i] and k.iloc[i-1]>=dd.iloc[i-1] and c.iloc[i]<s50.iloc[i] and s50.iloc[i]<s50.iloc[i-10]:
            print(' sell',d.index[i].date(),outcome(d,i,-1))
