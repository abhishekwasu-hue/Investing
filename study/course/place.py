from lib import *
import numpy as np
class Placer:
    """Greedy label placer: avoids candles (display-space boxes) and earlier labels."""
    def __init__(s,fig,ax,d,x0=0):
        s.fig,s.ax,s.d,s.x0=fig,ax,d,x0; s.boxes=[]; s.warn=[]
        s.fig.canvas.draw(); s.r=fig.canvas.get_renderer()
        s.cb=[]
        for i,(o,h,l,c) in enumerate(d[['open','high','low','close']].values):
            p=ax.transData.transform([(x0+i-0.42,l),(x0+i+0.42,h)]); s.cb.append((p[0][0],p[0][1],p[1][0],p[1][1]))
    def hit(s,bb,pad=3):
        x0,y0,x1,y1=bb.x0-pad,bb.y0-pad,bb.x1+pad,bb.y1+pad
        for a in s.cb+s.boxes:
            if not (x1<a[0] or x0>a[2] or y1<a[1] or y0>a[3]): return True
        return False
    def reg(s,t):
        s.fig.canvas.draw(); bb=matplotlib.text.Text.get_window_extent(t,s.r)
        s.boxes.append((bb.x0-5,bb.y0-4,bb.x1+5,bb.y1+4))
    def add_box(s,x,y,w=0,h=0):
        p=s.ax.transData.transform([(x,y)]); s.boxes.append((p[0][0],p[0][1],p[0][0]+w,p[0][1]+h))
    def tag(s,txt,anchor,prefer='up',color=GOLD,fs=9,levels=(0.07,0.12,0.17,0.22,0.27),dxs=(0,-1.5,1.5,-3,3,-4.5,4.5,-6,6)):
        ax=s.ax; y0,y1=ax.get_ylim(); yr=y1-y0
        sides=[1,-1] if prefer=='up' else [-1,1]
        best=None
        for sd in sides:
            for lv in levels:
                for dx in dxs:
                    xy=(anchor[0]+dx,anchor[1]+sd*lv*yr)
                    if not (ax.get_xlim()[0]+0.5<xy[0]<ax.get_xlim()[1]-0.5 and y0+0.02*yr<xy[1]<y1-0.02*yr): continue
                    t=ax.annotate(txt,anchor,xy,color=color,fontsize=fs,fontweight='bold',ha='center',va='center',
                        arrowprops=dict(arrowstyle='-',color=color,lw=0.8,shrinkA=0,shrinkB=2),zorder=9,
                        bbox=dict(boxstyle='round,pad=0.25',fc=BG,ec=color,lw=0.8))
                    s.fig.canvas.draw()
                    bb=matplotlib.text.Text.get_window_extent(t,s.r)
                    bb=matplotlib.transforms.Bbox.from_extents(bb.x0-4,bb.y0-3,bb.x1+4,bb.y1+3)
                    ab=ax.get_window_extent()
                    inside=bb.x0>ab.x0+2 and bb.x1<ab.x1-2 and bb.y0>ab.y0+2 and bb.y1<ab.y1-2
                    if inside and not s.hit(bb) and s._line_ok(anchor,xy):
                        s.boxes.append((bb.x0,bb.y0,bb.x1,bb.y1)); return t
                    t.remove()
        s.warn.append(txt)
        t=ax.annotate(txt,anchor,(anchor[0],anchor[1]+0.25*yr),color=color,fontsize=fs,ha='center',zorder=9,arrowprops=dict(arrowstyle='-',color=color))
        return t
    def _line_ok(s,a,b):
        # leader line must not cross other candle bodies' boxes (sampled)
        pa=s.ax.transData.transform([a])[0]; pb=s.ax.transData.transform([b])[0]
        for t in np.linspace(0.15,0.95,12):
            x=pa[0]+(pb[0]-pa[0])*t; y=pa[1]+(pb[1]-pa[1])*t
            for c in s.boxes:
                if c[0]<=x<=c[2] and c[1]<=y<=c[3]: return False
            for c in s.cb:
                if c[0]<=x<=c[2] and c[1]<=y<=c[3] and not (abs(x-pa[0])<2 and abs(y-pa[1])<2): return False
        return True
def margin_labels(ax,xline,xlab,items,fs=8.5,gapf=0.075,pl=None):
    y0,y1=ax.get_ylim(); gap=gapf*(y1-y0)
    items=sorted(items,key=lambda t:t[0]); ys=[]
    for k,(y,_,_) in enumerate(items):
        ys.append(max(y,ys[-1]+gap) if ys else y)
    # shift back down if pushed too far
    over=ys[-1]-(y1-0.04*(y1-y0))
    if over>0: ys=[v-over for v in ys]
    for (y,txt,col),yl in zip(items,ys):
        ax.plot([xline,xlab-0.2],[y,yl],color=col,lw=0.8,zorder=2,clip_on=False)
        t=ax.text(xlab,yl,txt,color=TXT,fontsize=fs,fontweight='bold',ha='left',va='center',zorder=9,clip_on=False,
                bbox=dict(boxstyle='round,pad=0.25',fc=BG,ec=col,lw=0.9))
        if pl is not None: pl.reg(t)
