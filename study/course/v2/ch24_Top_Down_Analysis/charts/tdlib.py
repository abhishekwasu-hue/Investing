"""Shared chart helpers for Ch24 / Ch25 (same style as the model chapter). Data: research/course/data_pack."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
P = '/home/claude/trade-data/research/course/data_pack/'
BG='#0F1B2D'; GRID='#22324A'; UP='#2EC4A6'; DN='#F2545B'; TXT='#DCE6F2'; GOLD='#F4B942'; BLUE='#3D7BFD'; VIO='#9B87FF'; GREY='#8A94A6'
_c = {}
def load(sym, tf):
    k = (sym, tf)
    if k in _c: return _c[k]
    if sym == 'NIFTY' and tf == '1H':
        m = load('NIFTY', '15M')
        d = m.groupby([m.index.date, ((m.index.hour*60+m.index.minute-555)//60)]).agg(
            open=('open','first'), high=('high','max'), low=('low','min'), close=('close','last'), ts=('ts','first'))
        d = d.set_index('ts'); d.index.name = 'timestamp'
    else:
        d = pd.read_csv(P+f'{sym}_{tf}.csv', parse_dates=['timestamp']).set_index('timestamp')
        d['ts'] = d.index
    _c[k] = d
    return d
def rsi(c, n=14):
    c = pd.Series(np.asarray(c, float)); d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1/n, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/n, adjust=False).mean()
    return (100 - 100/(1+up/dn)).values
def pivots(df, k=3):
    h, l = df.high.values, df.low.values; H = []; L = []
    for i in range(k, len(df)-k):
        if h[i] == max(h[i-k:i+k+1]): H.append(i)
        if l[i] == min(l[i-k:i+k+1]): L.append(i)
    return H, L
def zones(df, avgN=20, legK=1.0, legBody=0.5, baseBody=0.55, baseRangeK=1.0, maxBase=4, outK=1.3, outBody=0.55):
    o,h,l,c=[df[x].values for x in ['open','high','low','close']]
    rng=h-l; body=abs(c-o); avg=pd.Series(rng).rolling(avgN).mean().shift(1).values
    isleg=lambda i,k,bb: rng[i]>=k*avg[i] and body[i]>=bb*rng[i]
    isbase=lambda i: body[i]<=baseBody*rng[i]+1e-9 or rng[i]<=0.6*avg[i]
    out=[]
    for j in range(avgN+2,len(df)):
        if not isleg(j,outK,outBody): continue
        for n in range(1,maxBase+1):
            b0=j-n; li=b0-1
            if li<avgN: break
            if not all(isbase(k) and rng[k]<=baseRangeK*avg[k] for k in range(b0,j)): continue
            if not isleg(li,legK,legBody): continue
            up_out=c[j]>o[j]; up_in=c[li]>o[li]
            form=('R' if up_in else 'D')+'B'+('R' if up_out else 'D'); side='demand' if up_out else 'supply'
            if side=='demand':
                prox=max(max(o[k],c[k]) for k in range(b0,j)); dist=min(l[k] for k in range(b0,j+1))
            else:
                prox=min(min(o[k],c[k]) for k in range(b0,j)); dist=max(h[k] for k in range(b0,j+1))
            first=None; end=None
            for k in range(j+1,len(df)):
                if side=='demand':
                    if first is None and l[k]<=prox: first=k
                    if c[k]<dist: end=k; break
                else:
                    if first is None and h[k]>=prox: first=k
                    if c[k]>dist: end=k; break
            out.append(dict(li=li,b0=b0,lo=j,form=form,side=side,prox=prox,dist=dist,first=first,end=end,t=df.index[j]))
            break
    return out
# ---------- drawing ----------
def newfig(title, h=6.2, w=11, rows=None):
    if rows:
        fig, axs = plt.subplots(len(rows), 1, figsize=(w, h), dpi=170, gridspec_kw=dict(height_ratios=rows), sharex=True)
        fig.patch.set_facecolor(BG)
        for a in axs: a.set_facecolor(BG)
        axs[0].set_title(title, color=TXT, fontsize=12, loc='left', fontweight='bold'); return fig, axs
    fig, ax = plt.subplots(figsize=(w, h), dpi=170); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12, loc='left', fontweight='bold'); return fig, ax
def style(ax):
    ax.grid(color=GRID, lw=0.6); ax.tick_params(colors=TXT, labelsize=8.5)
    for s in ax.spines.values(): s.set_color(GRID)
    ax.yaxis.tick_right()
def candles(ax, d, x0=0, w=0.66, lw=1.0):
    for i,(o,h,l,c) in enumerate(d[['open','high','low','close']].values):
        col = UP if c >= o else DN; x = x0+i
        ax.plot([x,x],[l,h],color=col,lw=lw,zorder=3)
        ax.add_patch(Rectangle((x-w/2,min(o,c)),w,max(abs(c-o),(h-l)*0.012),color=col,zorder=4))
def xt(ax, d, x0=0, fmt='%d %b %y', n=7):
    ticks = list(range(0, len(d), max(1, len(d)//n))); ax.set_xticks([x0+t for t in ticks]); ax.set_xticklabels([d.index[i].strftime(fmt) for i in ticks])
def zonebox(ax, xs, xe, a, b, col, alpha=0.18, lw=1.3):
    lo, hi = sorted([a, b]); ax.add_patch(Rectangle((xs,lo),xe-xs,hi-lo,color=col,alpha=alpha,zorder=1,lw=0))
    ax.plot([xs,xe],[hi,hi],color=col,lw=lw,zorder=2); ax.plot([xs,xe],[lo,lo],color=col,lw=lw*0.8,ls='--',zorder=2)
def hline(ax, xs, xe, y, col, ls='-', lw=1.3):
    ax.plot([xs,xe],[y,y],color=col,lw=lw,ls=ls,zorder=5)
def box(ax, x, y, txt, col=GOLD, fs=11, ha='left', va='center', fc=BG):
    return ax.text(x, y, txt, color=col, fontsize=fs, fontweight='bold', ha=ha, va=va, zorder=10, clip_on=False,
                   bbox=dict(boxstyle='round,pad=0.3', fc=fc, ec=col, lw=0.9))
def note(ax, txt, xy, xytext, col=GOLD, fs=11, ha='center'):
    return ax.annotate(txt, xy, xytext, color=col, fontsize=fs, fontweight='bold', ha=ha, va='center', zorder=10,
        arrowprops=dict(arrowstyle='-', color=col, lw=0.9, shrinkA=0, shrinkB=3),
        bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=col, lw=0.9))
def ring(ax, x, y, r=0.9, col=GOLD):
    ax.plot([x], [y], marker='o', ms=17, mfc='none', mec=col, mew=2.0, zorder=11)
def legend_box(ax, lines, loc=(0.012, 0.97), fs=10.5):
    """lines = [(text, color)] placed in the axes' top-left corner (axes coords)."""
    y = loc[1]
    for t, c in lines:
        ax.text(loc[0], y, t, transform=ax.transAxes, color=c, fontsize=fs, fontweight='bold', ha='left', va='top', zorder=12,
                bbox=dict(boxstyle='round,pad=0.28', fc=BG, ec=c, lw=0.8))
        y -= 0.075
def save(fig, path):
    fig.tight_layout(); fig.savefig(path, facecolor=BG); plt.close(fig)
# ---------- label placement (same approach as research/course/place.py) ----------
class Placer:
    """Greedy label placer: avoids candles (display-space boxes) and earlier labels."""
    def __init__(s, fig, ax, d, x0=0):
        s.fig, s.ax = fig, ax; s.boxes = []; s.warn = []
        fig.canvas.draw(); s.r = fig.canvas.get_renderer(); s.cb = []
        for i,(o,h,l,c) in enumerate(d[['open','high','low','close']].values):
            p = ax.transData.transform([(x0+i-0.45,l),(x0+i+0.45,h)]); s.cb.append((p[0][0],p[0][1],p[1][0],p[1][1]))
    def _bb(s, t):
        t.draw(s.r); return matplotlib.text.Text.get_window_extent(t, s.r)
    def reg(s, t):
        bb = s._bb(t); s.boxes.append((bb.x0-4,bb.y0-3,bb.x1+4,bb.y1+3))
    def block(s, x0, y0, x1, y1):
        p = s.ax.transData.transform([(x0,y0),(x1,y1)]); s.boxes.append((min(p[0][0],p[1][0]),min(p[0][1],p[1][1]),max(p[0][0],p[1][0]),max(p[0][1],p[1][1])))
    def hit(s, bb, pad=3):
        x0,y0,x1,y1 = bb.x0-pad,bb.y0-pad,bb.x1+pad,bb.y1+pad
        for a in s.cb+s.boxes:
            if not (x1<a[0] or x0>a[2] or y1<a[1] or y0>a[3]): return True
        return False
    def _line_ok(s, a, b):
        pa = s.ax.transData.transform([a])[0]; pb = s.ax.transData.transform([b])[0]
        for t in np.linspace(0.2,0.95,12):
            x = pa[0]+(pb[0]-pa[0])*t; y = pa[1]+(pb[1]-pa[1])*t
            for c in s.boxes:
                if c[0]<=x<=c[2] and c[1]<=y<=c[3]: return False
            for c in s.cb:
                if c[0]<=x<=c[2] and c[1]<=y<=c[3] and not (abs(x-pa[0])<4 and abs(y-pa[1])<4): return False
        return True
    def tag(s, txt, anchor, prefer='up', color=GOLD, fs=10.5, levels=(0.07,0.11,0.15,0.2,0.25,0.3,0.36), dxs=None):
        ax = s.ax; y0,y1 = ax.get_ylim(); yr = y1-y0; xr = ax.get_xlim()[1]-ax.get_xlim()[0]
        dxs = dxs or [0,-0.04,0.04,-0.08,0.08,-0.12,0.12,-0.17,0.17]
        sides = [1,-1] if prefer=='up' else [-1,1]
        for sd in sides:
            for lv in levels:
                for dx in dxs:
                    xy = (anchor[0]+dx*xr, anchor[1]+sd*lv*yr)
                    t = ax.annotate(txt, anchor, xy, color=color, fontsize=fs, fontweight='bold', ha='center', va='center',
                        arrowprops=dict(arrowstyle='-',color=color,lw=0.9,shrinkA=0,shrinkB=3), zorder=12,
                        bbox=dict(boxstyle='round,pad=0.28',fc=BG,ec=color,lw=0.9))
                    bb = s._bb(t); ab = ax.get_window_extent()
                    inside = bb.x0>ab.x0+3 and bb.x1<ab.x1-3 and bb.y0>ab.y0+3 and bb.y1<ab.y1-3
                    bbp = matplotlib.transforms.Bbox.from_extents(bb.x0-4,bb.y0-3,bb.x1+4,bb.y1+3)
                    if inside and not s.hit(bbp) and s._line_ok(anchor, xy):
                        s.boxes.append((bbp.x0,bbp.y0,bbp.x1,bbp.y1)); return t
                    t.remove()
        s.warn.append(txt); print('PLACE-WARN', txt)
        t = ax.annotate(txt, anchor, (anchor[0], anchor[1]+0.3*yr), color=color, fontsize=fs, ha='center', zorder=12, arrowprops=dict(arrowstyle='-',color=color))
        return t
def margin_labels(ax, xline, xlab, items, fs=10, gapf=0.07, pl=None):
    """items = [(y, text, color)]: labels in the right margin at xlab, leader lines from xline, never overlapping."""
    y0,y1 = ax.get_ylim(); gap = gapf*(y1-y0)
    items = sorted(items, key=lambda t: t[0]); ys = []
    for (y,_,_) in items: ys.append(max(y, ys[-1]+gap) if ys else y)
    over = ys[-1]-(y1-0.04*(y1-y0))
    if over > 0: ys = [v-over for v in ys]
    under = (y0+0.04*(y1-y0)) - ys[0]
    if under > 0: ys = [v+under for v in ys]
    for (y,txt,col),yl in zip(items, ys):
        ax.plot([xline, xlab-0.15], [y, yl], color=col, lw=0.8, zorder=2, clip_on=False)
        t = ax.text(xlab, yl, txt, color=TXT, fontsize=fs, fontweight='bold', ha='left', va='center', zorder=12, clip_on=False,
                    bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9))
        if pl is not None: pl.reg(t)
# ---------- generic annotated panel (used by the worked-trade, gallery and exam charts) ----------
def fmtp(v): return f'{v:,.0f}'
def draw(spec, path):
    """spec keys: sym tf start end title [rsi fmt nt zones levels fib tags rings lines rsi_lines rsi_tags pad ylim h data]"""
    d = spec.get('data')
    if d is None:
        d = load(spec['sym'], spec['tf']); d = d[(d.index >= spec['start']) & (d.index <= spec['end'])]
    n = len(d); idx = d.index
    def ix(t):
        if isinstance(t, (int, np.integer)): return int(t)
        t = pd.Timestamp(t); return int(min(n-1, idx.searchsorted(t)))
    rs = spec.get('rsi')
    if spec.get('fig_ax'):
        fig, ax = spec['fig_ax']; ar = None; ax.set_title(spec['title'], color=TXT, fontsize=spec.get('tfs', 12), loc='left', fontweight='bold')
    elif rs:
        fig, (ax, ar) = newfig(spec['title'], h=spec.get('h', 6.2), rows=[3.2, 1])
    else:
        fig, ax = newfig(spec['title'], h=spec.get('h', 6.2)); ar = None
    style(ax); candles(ax, d, w=0.62 if n < 120 else 0.7, lw=1.0 if n < 150 else 0.8)
    labs = [l.get('label') or '' for l in spec.get('levels', [])] + [z.get('label') or '' for z in spec.get('zones', [])] + (['Fib 61.8%  00,000'] if spec.get('fib') else [])
    k = (max([len(x) for x in labs] + [6])*0.083*spec.get('mfs', 10)/10 + 0.35)/9.6
    pad = spec.get('pad', max(3, int(np.ceil(k*n/(1-k)))+1) if labs else 2); ax.set_xlim(-1, n+pad)
    lo = d.low.min(); hi = d.high.max()
    extra = [z['lo'] for z in spec.get('zones', [])] + [z['hi'] for z in spec.get('zones', [])] + [l['y'] for l in spec.get('levels', [])]
    if extra: lo = min(lo, min(extra)); hi = max(hi, max(extra))
    r = hi-lo; yl = spec.get('ylim', (lo-0.1*r, hi+0.1*r)); ax.set_ylim(*yl)
    xt(ax, d, fmt=spec.get('fmt', '%d %b %y'), n=spec.get('nt', 7))
    pl = Placer(fig, ax, d)
    for z in spec.get('zones', []):
        x0 = ix(z['t0']) - 0.4; x1 = ix(z['t1']) + 0.4 if 't1' in z else n - 0.5
        zonebox(ax, x0, x1, z['lo'], z['hi'], z['col'], alpha=z.get('alpha', 0.2))
        pl.block(x0, z['lo'], x1, z['hi']) if z.get('block') else None
    items = []
    fb = spec.get('fib')
    if fb:
        a, b = fb['a'], fb['b']
        for lv in fb.get('lv', [0.382, 0.5, 0.618]):
            y = b - lv*(b-a); x0 = ix(fb.get('t0', fb['tb']))
            ax.plot([x0, n-0.5], [y, y], color=VIO, lw=1.0, ls=(0, (4, 3)), zorder=2)
            items.append((y, f'Fib {lv*100:.1f}%  {fmtp(y)}', VIO))
        if fb.get('leg', True):
            ax.plot([ix(fb['ta']), ix(fb['tb'])], [a, b], color=VIO, lw=1.2, ls=':', zorder=6)
    for l in spec.get('levels', []):
        x0 = ix(l.get('t0', 0)) if l.get('t0') is not None else 0
        ax.plot([x0, n-0.5], [l['y'], l['y']], color=l['col'], lw=l.get('lw', 1.4), ls=l.get('ls', '-'), zorder=5)
        if l.get('label'): items.append((l['y'], l['label'], l['col']))
    for z in spec.get('zones', []):
        if z.get('label'): items.append(((z['lo']+z['hi'])/2, z['label'], z['col']))
    for (p1, p2, col, ls) in spec.get('lines', []):
        ax.plot([ix(p1[0]), ix(p2[0])], [p1[1], p2[1]], color=col, lw=1.4, ls=ls, zorder=6)
    if items: margin_labels(ax, n-0.5, n+0.6, items, fs=spec.get('mfs', 10), gapf=spec.get('gapf', 0.075), pl=pl)
    for (t, y) in spec.get('rings', []):
        ring(ax, ix(t), y)
    for tg in spec.get('tags', []):
        pl.tag(tg['text'], (ix(tg['t']), tg['y']), prefer=tg.get('prefer', 'up'), color=tg.get('col', GOLD), fs=tg.get('fs', 10.5))
    if ar is not None:
        rv = rsi(load(spec['sym'], spec['tf']).close.values)
        full = load(spec['sym'], spec['tf']); m = (full.index >= d.index[0]) & (full.index <= d.index[-1]); rv = rv[m]
        ar.plot(range(n), rv, color=BLUE, lw=1.3); style(ar); ar.set_ylim(10, 90)
        for v in (30, 70): ar.axhline(v, color=GREY, lw=0.7, ls='--')
        ar.text(0.005, 0.93, 'RSI 14', transform=ar.transAxes, color=BLUE, fontsize=10, fontweight='bold', va='top')
        for (p1, p2) in spec.get('rsi_lines', []):
            ar.plot([ix(p1[0]), ix(p2[0])], [p1[1], p2[1]], color=GOLD, lw=1.6, zorder=6)
            for p in (p1, p2): ar.plot([ix(p[0])], [p[1]], 'o', color=GOLD, ms=4)
        for (t, v, txt) in spec.get('rsi_tags', []):
            ar.text(ix(t), v, txt, color=GOLD, fontsize=10, fontweight='bold', ha='center', va='center',
                    bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD, lw=0.8), zorder=9)
        xt(ar, d, fmt=spec.get('fmt', '%d %b %y'), n=spec.get('nt', 7)); ar.set_xlim(-1, n+pad)
        plt.setp(ax.get_xticklabels(), visible=False)
    if path: save(fig, path)
    return pl.warn
