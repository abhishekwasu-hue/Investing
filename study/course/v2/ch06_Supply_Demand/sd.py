import pandas as pd, numpy as np
def load(tf):
    df=pd.read_csv(f'/home/claude/trade-data/banknifty/BANKNIFTY_{tf}.csv.gz',parse_dates=['timestamp']).set_index('timestamp')
    return df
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
