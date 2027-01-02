import sys; sys.path.insert(0,'/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/course')
from sd import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
BG='#0F1B2D'; GRID='#22324A'; UP='#2EC4A6'; DN='#F2545B'; TXT='#DCE6F2'; GOLD='#F4B942'
OUT='/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/course/charts/'
PR=dict(legK=1.0,legBody=0.5,outK=1.3,outBody=0.55,baseBody=0.55,baseRangeK=1.0,maxBase=4)
_c={}
def get(tf):
    if tf not in _c: _c[tf]=load(tf)
    return _c[tf]
def findz(df,t,**kw):
    p=dict(PR);p.update(kw)
    t=pd.Timestamp(t)
    for x in zones(df,**p):
        if x['t'].normalize()==t.normalize() and (t.hour==0 and t.minute==0 or x['t']==t): return x
def newfig(title,h=6.2):
    fig,ax=plt.subplots(figsize=(11,h),dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_title(title,color=TXT,fontsize=12,loc='left',fontweight='bold')
    return fig,ax
def style(ax,xl=None):
    ax.grid(color=GRID,lw=0.6); ax.tick_params(colors=TXT,labelsize=8)
    for s in ax.spines.values(): s.set_color(GRID)
    ax.yaxis.tick_right()
def candles(ax,d,x0=0,w=0.66,lw=1.1):
    for i,(o,h,l,c) in enumerate(d[['open','high','low','close']].values):
        col=UP if c>=o else DN; x=x0+i
        ax.plot([x,x],[l,h],color=col,lw=lw,zorder=3)
        ax.add_patch(Rectangle((x-w/2,min(o,c)),w,max(abs(c-o),(h-l)*0.012),color=col,zorder=4))
def xt(ax,d,x0=0,fmt='%d %b %y',n=7):
    ticks=list(range(0,len(d),max(1,len(d)//n))); ax.set_xticks([x0+t for t in ticks]); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])
def zonebox(ax,xs,xe,prox,dist,side,alpha=0.18,lines=True,lw=1.4):
    col=UP if side=='demand' else DN; lo,hi=sorted([prox,dist])
    ax.add_patch(Rectangle((xs,lo),xe-xs,hi-lo,color=col,alpha=alpha,zorder=1))
    if lines:
        ax.plot([xs,xe],[prox,prox],color=col,lw=lw,zorder=2); ax.plot([xs,xe],[dist,dist],color=col,lw=1.0,ls='--',zorder=2)
def tag(ax,txt,xy,xytext,color=GOLD,fs=9,ha='center'):
    ax.annotate(txt,xy,xytext,color=color,fontsize=fs,fontweight='bold',ha=ha,va='center',
      arrowprops=dict(arrowstyle='-',color=color,lw=0.8,shrinkA=0,shrinkB=2),zorder=9,
      bbox=dict(boxstyle='round,pad=0.25',fc=BG,ec=color,lw=0.8))
def label_right(ax,x,y,txt,color=TXT,fs=8.5,ec=None):
    ax.text(x,y,txt,color=color,fontsize=fs,fontweight='bold',ha='left',va='center',zorder=9,clip_on=False,
            bbox=dict(boxstyle='round,pad=0.25',fc=BG,ec=ec or color,lw=0.8))
def save(fig,name):
    fig.tight_layout(); fig.savefig(OUT+name,facecolor=BG); plt.close(fig)
