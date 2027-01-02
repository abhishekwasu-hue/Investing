from pa_common import *
f=ld('NIFTY_FUT_D'); o,h,l,c,v=[f[x].values for x in ['open','high','low','close','volume']]
rng=h-l; ar=pd.Series(rng).rolling(20).mean().shift(1).values; av=pd.Series(v).rolling(20).mean().shift(1).values
print('== effort without result: vol>=1.8x avg, range<=0.8x avg')
for i in range(21,len(f)-10):
    if v[i]>=1.8*av[i] and rng[i]<=0.8*ar[i]:
        nxt=c[i+10]-c[i]; print(f.index[i].date(), round(v[i]/av[i],2), round(rng[i]/ar[i],2), 'close pos',round((c[i]-l[i])/rng[i],2),'next10',round(nxt))
print('== climax: vol>=2x avg & range>=1.8x avg')
for i in range(21,len(f)-10):
    if v[i]>=2*av[i] and rng[i]>=1.8*ar[i]:
        print(f.index[i].date(), round(v[i]/av[i],2), round(rng[i]/ar[i],2), 'cpos',round((c[i]-l[i])/rng[i],2),'dir', 'up' if c[i]>o[i] else 'dn','next10',round(c[i+10]-c[i]))
