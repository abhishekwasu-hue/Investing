import sys
from pa_common import *
def gaps_in(df, a, b, minatr=0.25):
    A=atr(df).bfill().values; h=df.high.values; l=df.low.values; out=[]
    for i in range(a+1,b):
        for up in (True,False):
            g=(l[i]-h[i-1]) if up else (l[i-1]-h[i])
            if g>=minatr*A[i]:
                fill=None
                for k in range(i+1,len(df)):
                    if (up and l[k]<=h[i-1]) or ((not up) and h[k]>=l[i-1]): fill=k;break
                out.append(dict(i=i,up=up,lo=h[i-1] if up else h[i],hi=l[i] if up else l[i-1],fill=fill))
    return out
if __name__=='__main__':
    nm,s,e,outp=sys.argv[1:5]
    df=load(nm); a=df.index.get_indexer([pd.Timestamp(s)],method='bfill')[0]; b=df.index.get_indexer([pd.Timestamp(e)],method='ffill')[0]+1
    d=df.iloc[a:b]; fig,ax=newfig(f'{nm} gaps'); candles(ax,d); xt(ax,d)
    for g in gaps_in(df,a,b):
        x0=g['i']-a; x1=(g['fill']-a) if g['fill'] and g['fill']<b else len(d)
        ax.add_patch(Rectangle((x0-0.5,g['lo']),x1-x0+0.5,g['hi']-g['lo'],fc=GOLD,alpha=0.3,zorder=1))
        ax.text(x0,g['hi'] if g['up'] else g['lo'],df.index[g['i']].strftime('%d%b'),color=GOLD,fontsize=7)
    finish(fig); save(fig,outp)
