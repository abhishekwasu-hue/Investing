"""Prep for make_ch18.py: daily PCR, OI walls and max pain (nearest weekly + monthly expiry) -> SCR/optstats.pkl"""
import os
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from d_optstyle import *
d=bhav()
o=d[d.instrument=='OPT'].copy()
spot=pd.read_csv('/home/claude/trade-data/research/course/data_pack/NIFTY_D.csv',parse_dates=['timestamp']).set_index('timestamp').close
rows=[]
for dt,g in o.groupby('date'):
    exps=sorted(g.expiry.unique()); e0=exps[0]
    # monthly = last expiry within the month of e0
    mo=[e for e in exps if e.month==e0.month and e.year==e0.year][-1]
    s=spot.get(dt,np.nan)
    def st(gg):
        c=gg[gg.opt_type=='CE'].set_index('strike').oi; p=gg[gg.opt_type=='PE'].set_index('strike').oi
        ks=sorted(set(c.index)|set(p.index)); c=c.reindex(ks).fillna(0); p=p.reindex(ks).fillna(0)
        K=np.array(ks); pain=[(c.values*np.maximum(x-K,0)).sum()+(p.values*np.maximum(K-x,0)).sum() for x in K]
        return dict(pcr=p.sum()/c.sum(), cwall=c.idxmax(), pwall=p.idxmax(), maxpain=K[int(np.argmin(pain))], coi=c.sum(), poi=p.sum())
    a=st(g[g.expiry==e0]); b=st(g[g.expiry==mo]); allp=g[g.opt_type=='PE'].oi.sum()/g[g.opt_type=='CE'].oi.sum()
    rows.append(dict(date=dt,spot=s,e0=e0,mo=mo,pcr_all=allp,**{k+'_w':v for k,v in a.items()},**{k+'_m':v for k,v in b.items()}))
r=pd.DataFrame(rows).set_index('date'); r.to_pickle(SCR+'optstats.pkl'); print(r.tail()); print(r.describe().T[['mean','min','max']])
