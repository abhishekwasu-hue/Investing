"""Prep for make_ch18.py: near-month ATM implied volatility per day -> SCR/ivts.pkl"""
import sys; sys.path.insert(0,'/home/claude/trade-data/research/course/ch18_Options_Option_Chain/charts')
from optstyle import *
d=bhav(); fut=d[d.instrument=='FUT']; o=d[d.instrument=='OPT']
rows=[]
for dt,g in o.groupby('date'):
    fg=fut[fut.date==dt].sort_values('expiry')
    for _,f in fg.iterrows():
        T=(f.expiry-dt).days/365
        if T*365>=7: break
    e=f.expiry; F=f.close
    gg=g[g.expiry==e]
    K=gg.strike.unique(); k=K[np.argmin(abs(K-F))]
    ivs=[]
    for cp in ['CE','PE']:
        r=gg[(gg.strike==k)&(gg.opt_type==cp)]
        if len(r) and r.volume.iloc[0]>0: ivs.append(iv(r.close.iloc[0],F,k,T,cp))
    rows.append(dict(date=dt,F=F,exp=e,k=k,T=T,iv=np.nanmean(ivs) if ivs else np.nan))
r=pd.DataFrame(rows).set_index('date'); r.to_pickle(SCR+'ivts.pkl'); print(r.iv.describe()); print(r.iv.resample('QE').mean())
