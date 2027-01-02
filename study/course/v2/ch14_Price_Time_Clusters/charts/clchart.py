# Ch14 cluster chart renderer (real data). Levels and time marks use only pivots known when the leg starts.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts')
from clus import *
K = 2.5

def leg_info(sym, tf, d0, k=K, need=4):
    df = load(sym, tf); at = atr(df); pv = zigzag(df, k=k)[:-1]
    j = [q for q, p in enumerate(pv) if str(df.index[p[0]])[:len(d0)] == d0][0] + 1   # leg starts at d0
    st, en = pv[j - 1], pv[j]; band = 0.5 * at[st[0]]
    lv = levels_for_turn(pv, j); cl = best_cluster(lv, band, need=need, srcs=2, start=st[1]); tm = time_marks(pv, j)
    down = st[2] == 'H'
    inside = cl and cl[0] - band <= en[1] <= cl[1] + band
    return dict(df=df, pv=pv, j=j, st=st, en=en, band=band, lv=lv, cl=cl, tm=tm, down=down, out='held' if inside else 'failed')

def cluster_chart(I, sym, tf, title, path, show_time=True, nprev=4, after=None, note_xy='auto'):
    df, pv, j, st, en, band, lv, cl, tm = [I[k] for k in ('df', 'pv', 'j', 'st', 'en', 'band', 'lv', 'cl', 'tm')]
    a = max(0, pv[max(0, j - nprev)][0] - 3); b = min(len(df), en[0] + (after if after else max(8, (en[0] - st[0]) // 2)))
    d = df.iloc[a:b]; nb = len(d)
    zlo, zhi = cl[0] - band, cl[1] + band
    vals = list(d.high) + list(d.low) + [zlo, zhi]
    lo, hi = min(vals), max(vals); r = hi - lo; ylo, yhi = lo - 0.1 * r, hi + 0.1 * r; yr = yhi - ylo
    fig, ax = newfig(title); fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.08)
    candles(ax, d); margin = max(14, int(0.62 * nb)); ax.set_xlim(-1, nb + margin); ax.set_ylim(ylo, yhi); style(ax); xticks(ax, d, tf)
    # swing skeleton
    sk = [p for p in pv[max(0, j - nprev):j + 1]]
    ax.plot([p[0] - a for p in sk], [p[1] for p in sk], color=MUTED, lw=1.0, alpha=0.8, zorder=5)
    # all levels (thin), cluster band
    for L in lv:
        if ylo < L[0] < yhi:
            ax.plot([st[0] - a, nb + 0.5], [L[0], L[0]], color=BLUE if L[2][0] == 'R' else VIOL, lw=0.7, ls='--', alpha=0.55, zorder=2)
    ax.add_patch(Rectangle((st[0] - a, zlo), nb + 0.5 - (st[0] - a), zhi - zlo, color=GOLD, alpha=0.18, zorder=1))
    ax.plot([st[0] - a, nb + 0.5], [zlo] * 2, color=GOLD, lw=1.0); ax.plot([st[0] - a, nb + 0.5], [zhi] * 2, color=GOLD, lw=1.0)
    nsrc = len({m[2] for m in cl[2]})
    ax.text(nb + 0.8, (zlo + zhi) / 2, f'Cluster {fmt(zlo)}-{fmt(zhi)}\n{len(cl[2])} levels, {nsrc} measures', color=TXT, fontsize=9, fontweight='bold',
            ha='left', va='center', zorder=11, clip_on=False, bbox=dict(boxstyle='round,pad=0.3', fc=BG, ec=GOLD, lw=1))
    # time marks
    tnear = []
    if show_time:
        for t in tm:
            if st[0] < t[0] < b:
                near = abs(t[0] - en[0]) <= TIME_TOL_DEFAULT
                ax.axvline(t[0] - a, color=GOLD if near else MUTED, ls=':', lw=1.4 if near else 0.8, alpha=0.95 if near else 0.6, zorder=1)
                if near: tnear.append(t)
    # start and end markers
    ax.scatter([st[0] - a], [st[1]], s=70, color=TXT, zorder=12)
    held = I['out'] == 'held'
    ax.add_patch(matplotlib.patches.Ellipse((en[0] - a, en[1]), nb * 0.03, yr * 0.055, fill=False, ec=UP if held else DN, lw=2.2, zorder=12))
    # member list box
    mem = sorted(cl[2], key=lambda m: m[0])
    lines = [f'{fmt(m[0])}  {m[1]}' for m in mem[:6]] + ([f'+{len(mem)-6} more'] if len(mem) > 6 else [])
    lines += [('Swing end ' + fmt(en[1]) + (': inside the zone' if held else ': went through'))]
    if tnear: lines += ['Time: ' + '; '.join(t[1] for t in tnear[:2])]
    mid = (zlo + zhi) / 2; top_free = (yhi - zhi) > (zlo - ylo)
    x_box = nb + 0.8
    y_box = yhi - 0.03 * yr if top_free else ylo + 0.03 * yr
    ax.text(x_box, y_box, '\n'.join(lines), color=TXT, fontsize=8.6, fontweight='bold', ha='left', va='top' if top_free else 'bottom', zorder=13,
            linespacing=1.4, bbox=dict(boxstyle='round,pad=0.4', fc=BG, ec=UP if held else DN, lw=1))
    fig.savefig(path, facecolor=BG); plt.close(fig)
    return dict(start=str(df.index[st[0]])[:16], start_px=round(st[1]), end=str(df.index[en[0]])[:16], end_px=round(en[1]), zone=[round(zlo), round(zhi)],
                n_levels=len(cl[2]), n_sources=nsrc, members=[(round(m[0]), m[1]) for m in mem], outcome=I['out'],
                time_hits=[t[1] for t in tnear], bars=en[0] - st[0])


# ---------------- v2 ----------------
def leg_info_v2(sym, tf, deg, j):
    df = load(sym, tf); mrv = mr(df); pv = zigzag(df, degree=deg)[:-1]
    st, en = pv[j - 1], pv[j]; band = BAND_MR * mrv[st[0]]
    lv = levels_v2(pv, j, mrv); down = st[2] == 'H'
    cl = cluster_v2(lv, band, st[1], down) if lv else None
    tm = time_marks(pv, j)
    inside = bool(cl) and cl[0] - band <= en[1] <= cl[1] + band
    thit = any(abs(en[0] - t[0]) <= TIME_TOL_DEFAULT for t in tm)
    return dict(df=df, pv=pv, j=j, st=st, en=en, band=band, lv=lv, cl=cl, tm=tm, down=down, out='held' if inside else 'failed',
                thit=thit, sym=sym, tf=tf, deg=deg)


def scan_v2(syms=('NIFTY', 'BANKNIFTY'), tfs=('W', 'D', '1H', '15M')):
    out = []
    for sym in syms:
        for tf in tfs:
            for deg in DEGS:
                pv = zigzag(load(sym, tf), degree=deg)[:-1]
                for j in range(6, len(pv)):
                    I = leg_info_v2(sym, tf, deg, j)
                    if I['cl']: out.append(I)
    return out
