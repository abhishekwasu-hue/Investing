from cdet import *
FS = 11
LV = (0.07, 0.11, 0.15, 0.2, 0.25, 0.3); DX = (0, -2, 2, -4, 4, -6, 6, -9, 9, -12, 12)
def fmt_tf(tf): return TFN[tf]
def pattern_chart(sym, tf, t, nm, side, path, pre=26, post=14, title=None, show_outcome=True, label=None, level=True):
    df = series(sym, tf); i = df.index.get_loc(pd.Timestamp(t)); two = nm in TWO
    o, h, l, c, rng, body, up, lo, ar, cp, ll, hh = feats(df)
    oc, m, ext = outcome(df, i, side, two=two)
    a = max(0, i - pre); b = min(len(df), (m + 6 if (m and oc == 'failed') else i + post) + 1); b = max(b, min(len(df), i + 8))
    d = df.iloc[a:b]; x = i - a; nb = len(d)
    lvl = ll[i - 1] if side == 'up' else hh[i - 1]
    fig, ax = newfig(title or f'{sym} · {fmt_tf(tf)} · {nm} at a {"20-bar low (support test)" if side=="up" else "20-bar high (resistance test)"}')
    fig.subplots_adjust(left=0.065, right=0.82, top=0.93, bottom=0.08)
    candles(ax, d, w=0.62); ylo, yhi = ylim_for(ax, d, 0.26); ax.set_xlim(-1, nb + 0.5); style(ax); ax.yaxis.tick_left(); ax.tick_params(labelsize=9)
    fmt = '%d %b %y' if tf in ('D', 'W') else '%d %b %H:%M'; setx(ax, d, n=6, fmt=fmt)
    x0 = x - 1 if two else x
    lo_, hi_ = min(l[i - 1:i + 1]) if two else l[i], max(h[i - 1:i + 1]) if two else h[i]
    ax.add_patch(Rectangle((x0 - 0.5, lo_ - 0.01 * (yhi - ylo)), (x - x0) + 1, hi_ - lo_ + 0.02 * (yhi - ylo), fill=False, ec=GOLD, lw=1.8, zorder=7))
    pl = Placer(fig, ax, d)
    pl.add_box(x0 - 0.6, lo_, 1, 1)
    items = []
    if level:
        lx0 = max(0, x - 20)
        ax.plot([lx0 - 0.4, nb - 0.4], [lvl, lvl], color=UP if side == 'up' else DN, lw=1.1, ls='--', zorder=2)
        items.append((lvl, ('Prior 20-bar low ' if side == 'up' else 'Prior 20-bar high ') + f'{lvl:,.0f}', UP if side == 'up' else DN))
    if items: margin_labels(ax, nb - 0.4, nb + 0.2, items, fs=10, pl=pl)
    anch = (x if not two else x - 0.5, lo_ if side == 'up' else hi_)
    pl.tag(label or nm, anch, 'down' if side == 'up' else 'up', fs=FS, levels=LV, dxs=DX)
    info = dict(outcome=oc, ext=float(ext), bars=(m - i) if m else None)
    if show_outcome and m:
        if oc == 'held':
            seg = range(i + 1, min(len(df), m + 1))
            k = max(seg, key=lambda q: h[q]) if side == 'up' else min(seg, key=lambda q: l[q])
            mv = (h[k] - c[i]) if side == 'up' else (c[i] - l[k])
            pl.tag(f'Follow-through: {mv:,.0f} pts', (k - a, h[k] if side == 'up' else l[k]), 'up' if side == 'up' else 'down', color=UP if side == 'up' else DN, fs=FS, levels=LV, dxs=DX)
            info['move'] = round(float(mv))
        else:
            ax.plot([x0 - 0.5, m - a + 0.5], [ext, ext], color='#FFFFFF', lw=0.9, ls=':', zorder=2)
            ax.scatter([m - a], [c[m]], s=230, facecolors='none', edgecolors='#FFFFFF', lw=2, zorder=8); pl.add_box(m - a - 0.6, c[m], 22, 22)
            pl.tag('Failed: close ' + ('below pattern low' if side == 'up' else 'above pattern high'), (m - a, l[m] if side == 'up' else h[m]), 'down' if side == 'up' else 'up', color='#FFFFFF', fs=FS, levels=LV, dxs=DX)
    if pl.warn: print('WARN', path, pl.warn)
    save_to(fig, path); return info
