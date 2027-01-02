from pa_common import *
f=ld('NIFTY_FUT_D'); o,h,l,c,v=[f[x].values for x in ['open','high','low','close','volume']]
rng=h-l; ar=pd.Series(rng).rolling(20).mean().shift(1).values; av=pd.Series(v).rolling(20).mean().shift(1).values
hh=pd.Series(h).rolling(20).max().shift(1).values; ll=pd.Series(l).rolling(20).min().shift(1).values
def outcome(i,side,N=10):
    # side 'up' expects rise: held if within N bars price rallies >= 1.5*ar from close before any close below low[i]
    for k in range(i+1,min(len(f),i+N+1)):
        if side=='up':
            if c[k]<l[i]: return 'failed',k
            if h[k]-c[i]>=1.5*ar[i]: return 'held',k
        else:
            if c[k]>h[i]: return 'failed',k
            if c[i]-l[k]>=1.5*ar[i]: return 'held',k
    return 'none',None
R=[]
for i in range(21,len(f)-12):
    cp=(c[i]-l[i])/rng[i]
    if l[i]<=ll[i] and v[i]>=1.5*av[i] and cp>=0.45:
        R.append(('StopVol',i,'up'))
    if h[i]>=hh[i] and v[i]>=1.5*av[i] and cp<=0.55:
        R.append(('BuyClimax',i,'dn'))
for t,i,s in R:
    oc,k=outcome(i,s); print(t,f.index[i].date(),round(v[i]/av[i],2),round(rng[i]/ar[i],2),round((c[i]-l[i])/rng[i],2),oc,k-i if k else '')
