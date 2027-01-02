"""Chapter 03 charts: timeframes and trading styles. Run: python3 make_ch03.py"""
from mtf import *
import json
OUTD = os.path.dirname(os.path.abspath(__file__)) + '/'
FS = 11
LV = (0.07, 0.11, 0.15, 0.2, 0.25, 0.3, 0.36); DX = (0, -2, 2, -4, 4, -6, 6, -9, 9, -12, 12, -15, 15)
def S(fig, name): save_to(fig, OUTD + name)
def fmt_for(tf): return '%d %b %y' if tf in ('W', 'D') else '%d %b %H:%M'
def get(sym, tf):
    if sym == 'NIFTY' and tf == '1H': return resample(ld('NIFTY_15M'), '60min')
    return ld(f'{sym}_{tf}')
def label_swings(ax, d, pct, fs=10, only_last=None):
    piv = zigzag_conf(d, pct); xs = [p[1] for p in piv]; ys = [p[2] for p in piv]
    ax.plot(xs, ys, color=GOLD, lw=1.1, alpha=0.75, zorder=5); lastH = lastL = None; y0, y1 = ax.get_ylim()
    for t, i, y, ci in piv:
        if t == 'H': lab = None if lastH is None else ('HH' if y > lastH else 'LH'); lastH = y
        else: lab = None if lastL is None else ('HL' if y > lastL else 'LL'); lastL = y
        if lab:
            col = UP if lab in ('HH', 'HL') else DN
            ax.text(i, y + (0.045 if t == 'H' else -0.045) * (y1 - y0), lab, color=col, fontsize=fs, fontweight='bold', ha='center', va='center', zorder=10, bbox=dict(boxstyle='round,pad=0.18', fc=BG, ec=col, lw=0.7))
    return piv

def styles():
    fig, ax = newfig('Schematic · Trading styles: how long a trade lives and which charts are used')
    rows = [('Scalper', 'minutes', '1-5 Min', 0, 1), ('Intraday', 'hours, same day', '5-15 Min', 0.6, 2.1), ('Short-term', '1-5 days', '15 Min-1 Hour', 1.8, 3.4),
            ('Swing', 'days to weeks', '1 Hour-Daily', 2.9, 4.6), ('Positional', 'weeks to months', 'Daily-Weekly', 4.1, 5.8), ('Investor', 'months to years', 'Weekly-Monthly', 5.3, 7.0)]
    cols = [DN, '#F28B54', GOLD, UP, BLUE, PURPLE]
    for k, (nm, hold, tf, a, b) in enumerate(rows):
        y = len(rows) - k
        ax.barh(y, b - a, left=a, height=0.62, color=cols[k], alpha=0.85)
        ax.text(a + 0.08, y, nm, color=BG, fontsize=12, fontweight='bold', va='center')
        ax.text(b + 0.1, y + 0.13, f'holds: {hold}', color=TXT, fontsize=10.5, va='center'); ax.text(b + 0.1, y - 0.17, f'charts: {tf}', color=GOLD, fontsize=10.5, va='center', fontweight='bold')
    ax.set_xticks([0.5, 1.5, 2.6, 3.8, 5.0, 6.2]); ax.set_xticklabels(['minutes', 'hours', 'days', 'weeks', 'months', 'years'], color=TXT, fontsize=10.5)
    ax.set_yticks([]); ax.set_xlim(-0.1, 9.2); ax.set_ylim(0.4, 6.7); style(ax); ax.yaxis.grid(False); ax.set_xlabel('holding time →', color=TXT, fontsize=10.5)
    fig.tight_layout(); S(fig, 'chart_styles.png')

def tf_ranges():
    rows = []
    for nm, d in [('5 Min', ld('NIFTY_5M')), ('15 Min', ld('NIFTY_15M')), ('1 Hour', resample(ld('NIFTY_15M'), '60min')), ('Daily', ld('NIFTY_D').loc['2026-07-01':'2026-10-13']), ('Weekly', ld('NIFTY_W').loc['2026-01-01':'2026-10-16'])]:
        rows.append((nm, float((d.high - d.low).median())))
    fig, ax = newfig('NIFTY · median candle range by timeframe (Jul-Oct 2026; weekly: 2026)')
    x = np.arange(len(rows)); v = [r[1] for r in rows]; cols = [MUTED, BLUE, PURPLE, UP, GOLD]
    ax.bar(x, v, color=cols, width=0.6)
    for k, val in enumerate(v): ax.text(k, val + max(v) * 0.02, f'{val:,.0f} pts', color=TXT, fontsize=12, fontweight='bold', ha='center')
    ax.set_xticks(x); ax.set_xticklabels([r[0] for r in rows]); style(ax); ax.tick_params(labelsize=11); ax.set_ylim(0, max(v) * 1.15); ax.set_ylabel('points', color=TXT)
    note(ax, 0.02, 0.9, 'Bigger timeframe → bigger candles → wider stop for the same idea', color=GOLD, fs=11, transform=ax.transAxes)
    fig.tight_layout(); S(fig, 'chart_tf_ranges.png'); return {r[0]: round(r[1]) for r in rows}

def chain(sym, anchor, name):
    tfs = ['W', 'D', '1H', '15M']; N = {'W': 52, 'D': 60, '1H': 56, '15M': 60}; after = {'W': 2, 'D': 4, '1H': 6, '15M': 14}
    A = pd.Timestamp(anchor); frames = {}
    for tf in tfs:
        d = get(sym, tf)
        if tf == 'W': k = d.index.searchsorted(A.normalize())          # week label = week end
        elif tf == 'D': k = d.index.get_loc(A.normalize())
        else: k = d.index.searchsorted(A, side='right') - 1
        frames[tf] = (d.iloc[max(0, k - N[tf] + after[tf] + 1):k + after[tf] + 1], k - max(0, k - N[tf] + after[tf] + 1))
    fig, axs = plt.subplots(2, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle(f'{sym} · same moment ({A.strftime("%d %b %Y %H:%M")}) on four timeframes · gold box = next panel\'s window', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.975)
    for n, (ax, tf) in enumerate(zip(axs.flat, tfs)):
        d, x = frames[tf]; ax.set_facecolor(BG); candles(ax, d, w=0.6, lw=0.8); ylim_for(ax, d, 0.1); style(ax); ax.set_xlim(-1, len(d)); setx(ax, d, n=4, fmt=fmt_for(tf)); ax.tick_params(labelsize=7.5)
        ax.set_title(TFN[tf], color=GOLD, fontsize=11, fontweight='bold', loc='left')
        y = d.close.iloc[x]; ax.scatter([x], [y], s=110, facecolors='none', edgecolors=GOLD, lw=1.8, zorder=9)
        if n < 3:
            nxt = frames[tfs[n + 1]][0]; t0, t1 = nxt.index[0], nxt.index[-1]
            if tf == 'W': a = d.index.searchsorted(t0.normalize()); b = d.index.searchsorted(t1.normalize())
            elif tf == 'D': a = d.index.searchsorted(t0.normalize()); b = d.index.searchsorted(t1.normalize(), side='right') - 1
            else: a = d.index.searchsorted(t0, side='right') - 1; b = d.index.searchsorted(t1, side='right') - 1
            a = max(a, 0); b = min(b, len(d) - 1); seg = d.iloc[a:b + 1]
            ax.add_patch(Rectangle((a - 0.5, seg.low.min()), b - a + 1, seg.high.max() - seg.low.min(), fill=False, ec=GOLD, lw=1.4, ls='--', zorder=8))
    fig.subplots_adjust(left=0.02, right=0.94, top=0.88, bottom=0.06, hspace=0.32, wspace=0.13); S(fig, name)

def fractal():
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(wspace=0.14)); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · the same structure repeats on every timeframe (fractal)', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    w = ld('NIFTY_W').loc['2022-06-01':'2024-06-30']; d = ld('NIFTY_D').loc['2023-03-20':'2023-09-30']
    for ax, x, pct, ttl in [(axs[0], w, 0.05, 'Weekly: swings of months'), (axs[1], d, 0.017, 'Daily (inside the box): swings of days')]:
        ax.set_facecolor(BG); candles(ax, x, w=0.6, lw=0.8); ylim_for(ax, x, 0.12); style(ax); ax.set_xlim(-1, len(x)); setx(ax, x, n=4, fmt='%b %y'); ax.tick_params(labelsize=8)
        ax.set_title(ttl, color=GOLD, fontsize=11.5, fontweight='bold', loc='left'); label_swings(ax, x, pct)
    a = w.index.searchsorted(d.index[0]); b = w.index.searchsorted(d.index[-1]); seg = w.iloc[a:b + 1]
    axs[0].add_patch(Rectangle((a - 0.5, seg.low.min()), b - a + 1, seg.high.max() - seg.low.min(), fill=False, ec=GOLD, lw=1.5, ls='--', zorder=8))
    fig.subplots_adjust(left=0.02, right=0.94, top=0.86, bottom=0.08); S(fig, 'chart_fractal.png')

def two_panel(sym, H, L, sig, name, title, hN=45, lpre=40, lpost=20, show_box=True, htf_after=0):
    """HTF panel (completed bars before the signal) + LTF panel around a breakout signal."""
    dh = get(sym, H); dl = get(sym, L); t = sig['t']; i = sig['i']
    done = dh.index[dh.index < t.normalize()]; kh = len(done) - 1
    hseg = dh.iloc[max(0, kh - hN + 1):kh + 1 + htf_after]; piv = zigzag_conf(dh, ZZ[H])
    st = htf_state(piv, kh)
    a = max(0, i - lpre); b = min(len(dl), i + lpost + 1); lseg = dl.iloc[a:b]; x = i - a
    fig, (ah, al) = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(width_ratios=(4.3, 5.7), wspace=0.16)); fig.patch.set_facecolor(BG)
    fig.suptitle(title, color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.975)
    ah.set_facecolor(BG); candles(ah, hseg, w=0.6, lw=0.8); ylim_for(ah, hseg, 0.14); style(ah); ah.set_xlim(-1, len(hseg) + 1); setx(ah, hseg, n=4, fmt=fmt_for(H)); ah.tick_params(labelsize=8)
    off = hseg.index[0]; o0 = dh.index.get_loc(off)
    P = [p for p in piv if p[3] <= kh and p[1] >= o0]
    if P: ah.plot([p[1] - o0 for p in P], [p[2] for p in P], color=GOLD, lw=1.1, alpha=0.8, zorder=5)
    y0, y1 = ah.get_ylim()
    for p in P: ah.scatter([p[1] - o0], [p[2]], s=22, color=UP if p[0] == 'L' else DN, zorder=6)
    stc = {'up': UP, 'down': DN, 'range': GOLD}[st]
    ah.set_title(f'{TFN[H]} · trend from confirmed swings: {st.upper()}', color=stc, fontsize=11, fontweight='bold', loc='left')
    if show_box:
        bx = len(done) - o0
        ah.axvspan(bx - 0.5, len(hseg) + 0.5, color=GOLD, alpha=0.12)
        ah.text(bx - 1, y1 - 0.04 * (y1 - y0), 'now →', color=GOLD, fontsize=10, fontweight='bold', ha='right', va='top')
    al.set_facecolor(BG); candles(al, lseg, w=0.6, lw=0.8); ylo, yhi = ylim_for(al, lseg, 0.22); style(al); al.set_xlim(-1, len(lseg) + 0.5); setx(al, lseg, n=5, fmt=fmt_for(L)); al.tick_params(labelsize=8)
    side = sig['side']; col = UP if side == 'up' else DN
    lvl = (dl.high.iloc[i - 20:i].max() if side == 'up' else dl.low.iloc[i - 20:i].min())
    al.plot([x - 20, x + 0.5], [lvl, lvl], color=col, lw=1.1, ls='--')
    al.plot([x - 0.5, len(lseg)], [sig['stop'], sig['stop']], color='#FFFFFF', lw=0.9, ls=':')
    al.scatter([x], [dl.close.iloc[i]], s=200, facecolors='none', edgecolors=GOLD, lw=2, zorder=9)
    pl = Placer(fig, al, lseg); pl.add_box(x - 0.6, dl.close.iloc[i], 20, 20)
    pl.tag('Breakout ' + ('up' if side == 'up' else 'down'), (x, dl.high.iloc[i] if side == 'up' else dl.low.iloc[i]), 'up' if side == 'up' else 'down', fs=FS, levels=LV, dxs=DX)
    pl.tag('Stop (5-bar extreme)', (min(len(lseg) - 2, x + 3), sig['stop']), 'down' if side == 'up' else 'up', color='#FFFFFF', fs=10, levels=LV, dxs=(0, 2, 4, 6, 8, 10, -2, -4))
    if sig['m'] is not None and sig['m'] < b:
        m = sig['m'] - a
        if sig['res'] == 'held':
            yy = dl.high.iloc[sig['m']] if side == 'up' else dl.low.iloc[sig['m']]
            pl.tag(f'Moved 2x avg range', (m, yy), 'up' if side == 'up' else 'down', color=col, fs=FS, levels=LV, dxs=DX)
        else:
            al.scatter([m], [dl.close.iloc[sig['m']]], s=200, facecolors='none', edgecolors='#FFFFFF', lw=2, zorder=9); pl.add_box(m - 0.6, dl.close.iloc[sig['m']], 20, 20)
            pl.tag('Failed: close beyond stop', (m, dl.low.iloc[sig['m']] if side == 'up' else dl.high.iloc[sig['m']]), 'down' if side == 'up' else 'up', color='#FFFFFF', fs=FS, levels=LV, dxs=DX)
    al.set_title(f'{TFN[L]} · breakout of the 20-bar ' + ('high' if side == 'up' else 'low'), color=TXT, fontsize=11, fontweight='bold', loc='left')
    if pl.warn: print('WARN', name, pl.warn)
    fig.subplots_adjust(left=0.02, right=0.94, top=0.86, bottom=0.08); save_to(fig, name); return st

def find_sig(sym, H, L, t):
    for r in run(sym, H, L):
        if r['t'] == pd.Timestamp(t): return r
    raise KeyError((sym, H, L, t))

def context():
    s = find_sig('BANKNIFTY', 'D', '1H', '2026-09-21 13:15')
    return two_panel('BANKNIFTY', 'D', '1H', s, OUTD + 'chart_context.png', 'BANKNIFTY · the 1-hour chart turned up, the daily chart was still falling', hN=50, lpre=45, lpost=30)

def topdown():
    sym = 'BANKNIFTY'; A = pd.Timestamp('2026-09-09 14:15'); out = {}
    # weekly: completed weeks before the signal week
    w = ld('BANKNIFTY_W'); kw = w.index.searchsorted(A.normalize()) - 1; ws = w.iloc[kw - 70:kw + 1]
    fig, ax = newfig('BANKNIFTY · Weekly · step 1: the big picture (weeks completed before the trade)')
    candles(ax, ws, w=0.6); ylo, yhi = ylim_for(ax, ws, 0.12); style(ax); ax.set_xlim(-1, len(ws) + 1); setx(ax, ws, n=7, fmt='%b %y')
    label_swings(ax, ws, 0.06, fs=10.5)
    hi = ws.high.max(); k = ws.high.values.argmax(); ax.plot([k, len(ws)], [hi, hi], color=DN, ls='--', lw=1); note(ax, len(ws) - 1, hi, f'High {hi:,.0f}', color=DN, fs=10.5, ha='right', va='bottom')
    note(ax, 0.02, 0.06, 'Long-term uptrend, but price is falling from the top', color=GOLD, fs=11, transform=ax.transAxes)
    fig.tight_layout(); S(fig, 'chart_td_w.png')
    # daily
    d = ld('BANKNIFTY_D'); kd = d.index.get_loc(A.normalize()) - 1; ds = d.iloc[kd - 75:kd + 1]
    fig, ax = newfig('BANKNIFTY · Daily · step 2: daily structure (days completed before the trade)')
    candles(ax, ds, w=0.62); ylim_for(ax, ds, 0.12); style(ax); ax.set_xlim(-1, len(ds) + 1); setx(ax, ds, n=7)
    piv = label_swings(ax, ds, 0.025, fs=10.5); st = htf_state(zigzag_conf(d, ZZ['D']), kd); out['daily_state'] = st
    note(ax, 0.98, 0.06, f'Daily structure: lower highs and lower lows → {st.upper()}', color=DN, fs=11, ha='right', transform=ax.transAxes)
    fig.tight_layout(); S(fig, 'chart_td_d.png')
    # 1 hour and 15 min with the breakout signals
    s1 = find_sig(sym, 'D', '1H', '2026-09-09 14:15'); s15 = [r for r in ltf_signals(get(sym, '15M'), gap=1) if r['t'] == pd.Timestamp('2026-09-09 15:00')][0]
    out['1H'] = (s1['res'], s1['m'] - s1['i'], float(s1['stop']), float(get(sym,'1H').close.iloc[s1['i']])); out['15M'] = (s15['res'], s15['m'], float(s15['stop']), float(get(sym,'15M').close.iloc[s15['i']]))
    for s, L, nm, ttl in [(s1, '1H', 'chart_td_1h.png', 'step 3: the pullback ends, price breaks the 20-bar low'), (s15, '15M', 'chart_td_15m.png', 'step 4: the exact candle that breaks, and where the stop goes')]:
        dl = get(sym, L); i = s['i']; a = i - 45; b = min(len(dl), i + (26 if L == '1H' else 50)); seg = dl.iloc[a:b]; x = i - a
        fig, ax = newfig(f'BANKNIFTY · {TFN[L]} · {ttl}')
        fig.subplots_adjust(left=0.035, right=0.93, top=0.93, bottom=0.08)
        candles(ax, seg, w=0.6); ylim_for(ax, seg, 0.22); style(ax); ax.set_xlim(-1, len(seg) + 0.5); setx(ax, seg, n=6, fmt='%d %b %H:%M')
        lvl = dl.low.iloc[i - 20:i].min(); ax.plot([x - 20, x + 0.5], [lvl, lvl], color=DN, ls='--', lw=1.1)
        ax.plot([x - 0.5, len(seg)], [s['stop'], s['stop']], color='#FFFFFF', ls=':', lw=0.9)
        ax.scatter([x], [dl.close.iloc[i]], s=220, facecolors='none', edgecolors=GOLD, lw=2, zorder=9)
        pl = Placer(fig, ax, seg); pl.add_box(x - 0.6, dl.close.iloc[i], 20, 20)
        pl.tag('Break of 20-bar low', (x, dl.low.iloc[i]), 'down', fs=FS, levels=LV, dxs=DX)
        pl.tag(f'Stop {s["stop"]:,.0f}', (min(len(seg) - 2, x + 2), s['stop']), 'up', color='#FFFFFF', fs=10.5, levels=LV, dxs=(0, 2, 4, 6, 8))
        if s['m'] is not None:
            m = s['m'] - a; pl.tag('Moved 2x avg range', (m, dl.low.iloc[s['m']]), 'down', color=DN, fs=FS, levels=LV, dxs=DX)
        else:
            k = int(seg.low.values[x + 1:].argmin()) + x + 1; out['15M_later_low'] = (str(seg.index[k]), float(seg.low.iloc[k]))
            pl.tag(f'Later low {seg.low.iloc[k]:,.0f} (stop not hit in this window)', (k, seg.low.iloc[k]), 'down', color=DN, fs=FS, levels=LV, dxs=DX)
        hi_k = dl.high.iloc[i - 20:i].values.argmax() + i - 20 - a
        pl.tag('Pullback high', (hi_k, dl.high.iloc[hi_k + a]), 'up', color=TXT, fs=10.5, levels=LV, dxs=DX)
        if pl.warn: print('WARN', nm, pl.warn)
        S(fig, nm)
    return out

def mtf_stats():
    from collections import Counter
    tot = Counter(); per = {}
    for p in PAIRS:
        R = run(*p); c = Counter((r['align'], r['res']) for r in R if r['res'] != 'open'); tot.update(c)
    labs = [('with', 'With higher-TF trend'), ('range', 'Higher TF sideways'), ('against', 'Against higher-TF trend')]
    fig, ax = newfig('NIFTY + BANKNIFTY · lower-TF 20-bar breakouts grouped by the higher-TF trend label (W→D, D→1H, D→15M)')
    y = np.arange(3)
    for k, (key, nm) in enumerate(labs):
        h_, f_ = tot[(key, 'held')], tot[(key, 'failed')]; p = h_ / (h_ + f_) * 100; per[key] = (h_, f_, round(p, 1))
        ax.barh(k, p, color=UP, height=0.55); ax.barh(k, 100 - p, left=p, color=DN, height=0.55, alpha=0.85)
        ax.text(1.5, k, f'{h_} held ({p:.0f}%)', color=BG, fontsize=11, fontweight='bold', va='center'); ax.text(98.5, k, f'{f_} failed', color='#FFFFFF', fontsize=11, fontweight='bold', va='center', ha='right')
    style(ax); ax.set_axisbelow(True); ax.yaxis.grid(False); ax.yaxis.tick_left(); ax.set_yticks(y); ax.set_yticklabels([l[1] for l in labs], fontsize=11.5, color=TXT); ax.invert_yaxis(); ax.set_xlim(0, 100)
    ax.set_xlabel('Trend label = last two swings confirmed on completed higher-TF bars (lags at turns). Held = 2x avg range before a close beyond the 5-bar stop (15 bars).', color=TXT, fontsize=9)
    fig.tight_layout(); S(fig, 'chart_mtf_stats.png'); return per

GAL = [('NIFTY', 'W', 'D', '2020-06-02'), ('NIFTY', 'W', 'D', '2023-04-12'), ('NIFTY', 'W', 'D', '2024-05-23'), ('BANKNIFTY', 'W', 'D', '2023-10-04'),
       ('BANKNIFTY', 'W', 'D', '2017-03-14'), ('NIFTY', 'W', 'D', '2021-12-20'), ('BANKNIFTY', 'D', '15M', '2026-09-08 09:15'), ('BANKNIFTY', 'D', '15M', '2026-10-06 12:30'),
       ('NIFTY', 'D', '15M', '2026-07-31 09:15'), ('NIFTY', 'D', '15M', '2026-08-24 09:15'), ('BANKNIFTY', 'D', '1H', '2026-09-28 09:15'), ('BANKNIFTY', 'D', '1H', '2026-10-07 10:15')]
def gallery():
    MF = []
    for sym, H, L, t in GAL:
        s = find_sig(sym, H, L, t); lab = f'{H} → {L}'
        fn = f"{H}to{L}_{sym}_{s['align']}_{s['res']}_{pd.Timestamp(t).strftime('%Y%m%d%H%M')}.png"
        ttl = f"{sym} · {TFN[H]} → {TFN[L]} · breakout {'with' if s['align'] == 'with' else 'against'} the higher-TF trend · " + ('worked' if s['res'] == 'held' else 'failed')
        two_panel(sym, H, L, s, OUTD + 'gallery/' + fn, ttl, lpost=22)
        dmr = 'वर' if s['side'] == 'up' else 'खाली'; amr = 'मोठ्या TF च्या कलासोबत' if s['align'] == 'with' else 'मोठ्या TF च्या कलाविरुद्ध'
        cap = f"{sym} · {TFN[L]} वर 20-कँडल ब्रेकआउट {dmr}, {amr}; " + (f"{s['m']-s['i']} कँडल्समध्ये 2× सरासरी रेंज हालचाल" if s['res'] == 'held' else f"{s['m']-s['i']} कँडल्सनंतर क्लोज स्टॉपपलीकडे: अपयशी")
        MF.append(dict(file=fn, label=lab, tf=sym, timeframes=f'{TFN[H]} → {TFN[L]}', date=t, outcome=s['res'], badge_mr=(('सोबत' if s['align'] == 'with' else 'विरुद्ध') + (' · चालले' if s['res'] == 'held' else ' · अपयशी')),
                       caption_mr=cap, symbol=sym, htf_trend=s['htf'], align=s['align'], side=s['side'], bars_to_result=s['m'] - s['i'], stop=round(float(s['stop']))))
    json.dump(MF, open(OUTD + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1); return [(m['date'], m['align'], m['outcome']) for m in MF]

if __name__ == '__main__':
    styles(); print(tf_ranges()); chain('NIFTY', '2026-09-24 12:15', 'chart_4tf_nifty.png'); chain('BANKNIFTY', '2026-09-24 09:15', 'chart_4tf_banknifty.png')
    fractal(); print('context', context()); print(topdown()); print(mtf_stats()); print(gallery())
