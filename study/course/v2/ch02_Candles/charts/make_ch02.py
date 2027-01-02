"""Chapter 02 charts: candle reading. Run: python3 make_ch02.py"""
from pchart import *
import json
OUTD = os.path.dirname(os.path.abspath(__file__)) + '/'
def S(fig, name): save_to(fig, OUTD + name)

def build():
    d5 = ld('NIFTY_5M').loc['2026-10-01 09:15':'2026-10-01 10:10']
    d15 = resample(d5, '15min'); d60 = resample(d5, '60min')
    fig, axs = plt.subplots(1, 3, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(width_ratios=(12, 4, 2.2), wspace=0.08)); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · 01 Oct 2026, 09:15-10:15 · twelve 5-min candles = four 15-min candles = one 1-hour candle', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    for ax, d, t in zip(axs, (d5, d15, d60), ('5 Min (12 candles)', '15 Min (4)', '1 Hour (1)')):
        ax.set_facecolor(BG); candles(ax, d, w=0.6); style(ax); ax.set_xlim(-0.8, len(d) - 0.2); ax.set_title(t, color=GOLD, fontsize=11.5, fontweight='bold', loc='left')
        ax.set_xticks(range(len(d))); ax.set_xticklabels([x.strftime('%H:%M') for x in d.index], rotation=0 if len(d) < 6 else 60, fontsize=8)
    yl = ylim_for(axs[0], d5, 0.12); axs[1].set_ylim(*yl); axs[2].set_ylim(*yl); axs[2].yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f'{v:,.0f}'))
    for k in range(1, 4): axs[0].axvline(k * 3 - 0.5, color=GOLD, lw=0.8, ls=':')
    b = d60.iloc[0]
    for y, t in [(b.high, f'High {b.high:,.0f}'), (b.low, f'Low {b.low:,.0f}'), (b.open, f'Open {b.open:,.0f}'), (b.close, f'Close {b.close:,.0f}')]:
        axs[2].plot([-0.8, 0.8], [y, y], color=GRID, lw=0.6)
    note(axs[0], 0.02, 0.95, 'Open = first open · High = highest high · Low = lowest low · Close = last close', color=TXT, fs=10.5, transform=axs[0].transAxes)
    for a in axs[:2]: a.tick_params(axis='y', length=0, labelright=False, labelleft=False)
    fig.subplots_adjust(left=0.02, right=0.93, top=0.86, bottom=0.12); S(fig, 'chart_build.png')

def anatomy():
    fig, ax = newfig('Schematic · Candle anatomy: open, high, low, close, body, wicks, close position')
    def cnd(x, o, h, l, c, col):
        ax.plot([x, x], [l, h], color=col, lw=2.5, zorder=3); ax.add_patch(Rectangle((x - 0.45, min(o, c)), 0.9, abs(c - o), color=col, zorder=4))
    cnd(1.5, 40, 92, 18, 78, UP); cnd(5.0, 78, 92, 18, 40, DN)
    def lab(x, y, t, col=TXT, ha='left'): ax.text(x, y, t, color=col, fontsize=11.5, fontweight='bold', ha=ha, va='center')
    for x, sgn, o, c in [(1.5, 1, 40, 78), (5.0, 1, 78, 40)]:
        lab(x + 0.65, 92, 'High'); lab(x + 0.65, 18, 'Low'); lab(x + 0.65, o, 'Open'); lab(x + 0.65, c, 'Close', GOLD)
        ax.annotate('', xy=(x - 0.75, 92), xytext=(x - 0.75, 18), arrowprops=dict(arrowstyle='<->', color=MUTED, lw=1.2)); lab(x - 0.85, 55, 'Range', MUTED, 'right')
    lab(0.2, 85, 'Upper wick', TXT); lab(0.2, 28, 'Lower wick', TXT); ax.text(1.5, 59, 'Body', color=BG, fontsize=11.5, fontweight='bold', ha='center', va='center', zorder=6)
    ax.text(5.0, 59, 'Body', color=BG, fontsize=11.5, fontweight='bold', ha='center', va='center', zorder=6)
    ax.text(1.5, 5, 'Bullish: close > open', color=UP, fontsize=12, fontweight='bold', ha='center'); ax.text(5.0, 5, 'Bearish: close < open', color=DN, fontsize=12, fontweight='bold', ha='center')
    # close position thirds
    x0 = 8.2
    for k, (a, b_, t, col) in enumerate([(66.7, 92, 'Close in upper third: buyers won', UP), (43.3, 66.7, 'Middle third: balance', GOLD), (18, 43.3, 'Lower third: sellers won', DN)]):
        ax.add_patch(Rectangle((x0 - 0.5, a), 1.0, b_ - a, color=col, alpha=0.18)); ax.text(x0 + 0.7, (a + b_) / 2, t, color=col, fontsize=11, fontweight='bold', va='center')
    ax.plot([x0, x0], [18, 92], color=TXT, lw=2); ax.text(x0, 97, 'Where did it close?', color=TXT, fontsize=11.5, fontweight='bold', ha='center')
    ax.set_xlim(-0.6, 13.2); ax.set_ylim(0, 102); ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
    fig.tight_layout(); S(fig, 'chart_anatomy.png')

def close_pos():
    d = ld('NIFTY_D').loc['2024-05-20':'2024-06-21']; nb = len(d)
    fig, ax = newfig('NIFTY · Daily · close position inside the range: who won the candle?')
    candles(ax, d, w=0.6); ylo, yhi = ylim_for(ax, d, 0.3); ax.set_xlim(-1, nb); style(ax); setx(ax, d, n=6)
    o, h, l, c = d.open.values, d.high.values, d.low.values, d.close.values; cp = (c - l) / (h - l); rr = h - l
    big = [k for k in range(nb) if rr[k] >= np.median(rr)]
    picks = [max(big, key=lambda k: cp[k]), min(big, key=lambda k: abs(cp[k] - 0.5)), min(big, key=lambda k: cp[k])]
    pl = Placer(fig, ax, d)
    for k, col in zip(picks, (UP, GOLD, DN)):
        ax.scatter([k], [c[k]], s=90, color=col, zorder=9, edgecolors=BG); pl.add_box(k - 0.6, c[k], 14, 14)
        pl.tag(f'Close at {cp[k]*100:.0f}% of range', (k, h[k] if cp[k] >= 0.5 else l[k]), 'up' if cp[k] >= 0.5 else 'down', color=col, fs=FS, levels=LV, dxs=DX)
    note(ax, 0.02, 0.06, 'Dot = close · 100% = closed at the high, 0% = closed at the low', color=TXT, fs=10.5, transform=ax.transAxes)
    if pl.warn: print('WARN close_pos', pl.warn)
    fig.tight_layout(); S(fig, 'chart_close_pos.png')
    return [str(d.index[k].date()) + f' {cp[k]:.2f}' for k in picks]

def story():
    day = '2026-10-01'; d15 = ld('NIFTY_15M').loc[day]; dd = ld('NIFTY_D').loc[day]
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170, sharey=True, gridspec_kw=dict(width_ratios=(9, 2), wspace=0.05)); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · 01 Oct 2026 · the story inside one daily candle (15-min path)', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    ax = axs[0]; ax.set_facecolor(BG); candles(ax, d15, w=0.6); style(ax); ax.yaxis.tick_left(); ax.set_xlim(-1, len(d15)); setx(ax, d15, n=6, fmt='%H:%M')
    v = list(d15.high) + list(d15.low); lo_, hi_ = min(v), max(v); ax.set_ylim(lo_ - 0.25 * (hi_ - lo_), hi_ + 0.25 * (hi_ - lo_))
    k = d15.low.values.argmin(); pl = Placer(fig, ax, d15)
    pl.tag('Sellers push to the low', (k, d15.low.iloc[k]), 'down', color=DN, fs=FS, levels=LV, dxs=DX)
    pl.tag('Open', (0, d15.open.iloc[0]), 'up', fs=FS, levels=LV, dxs=DX)
    pl.tag('Buyers take it back: close', (len(d15) - 1, d15.close.iloc[-1]), 'up', color=UP, fs=FS, levels=LV, dxs=(0, -2, -4, -6, -8))
    ax2 = axs[1]; ax2.set_facecolor(BG); candles(ax2, pd.DataFrame([dd]), w=0.5, lw=2); style(ax2); ax2.set_xlim(-1, 1); ax2.set_xticks([0]); ax2.set_xticklabels(['Daily candle'])
    ax2.set_title('Result', color=GOLD, fontsize=11.5, fontweight='bold')
    lw = (min(dd.open, dd.close) - dd.low) / (dd.high - dd.low)
    note(ax2, 0.5, 0.06, f'Lower wick {lw*100:.0f}%\nof the range', color=UP, fs=10.5, ha='center', transform=ax2.transAxes)
    if pl.warn: print('WARN story', pl.warn)
    fig.subplots_adjust(left=0.07, right=0.98, top=0.88, bottom=0.08); S(fig, 'chart_candle_story.png')

def intensity():
    fig, ax = newfig('Schematic · Candle strength: body size, wicks and close position')
    specs = [(10, 92, 8, 90, 'Strongest\nbull'), (20, 90, 12, 72, 'Strong'), (40, 92, 15, 60, 'Weak bull:\nlong upper wick'), (50, 90, 20, 52, 'Indecision\n(doji)'),
             (60, 85, 10, 48, 'Weak bear:\nlong lower wick'), (80, 88, 12, 30, 'Strong'), (90, 92, 8, 10, 'Strongest\nbear')]
    for k, (o, h, l, c, t) in enumerate(specs):
        x = k * 1.6; col = UP if c > o else (DN if c < o else GOLD)
        if abs(c - o) < 3: col = GOLD
        ax.plot([x, x], [l, h], color=col, lw=2.4); ax.add_patch(Rectangle((x - 0.42, min(o, c)), 0.84, max(abs(c - o), 1.2), color=col))
        ax.text(x, -6, t, color=TXT, fontsize=10.5, fontweight='bold', ha='center', va='top')
    ax.annotate('', xy=(-0.5, 104), xytext=(4.3, 104), arrowprops=dict(arrowstyle='<-', color=UP, lw=2)); ax.text(-0.5, 108, 'buyers in control', color=UP, fontsize=11, fontweight='bold')
    ax.annotate('', xy=(10.1, 104), xytext=(5.3, 104), arrowprops=dict(arrowstyle='<-', color=DN, lw=2)); ax.text(10.1, 108, 'sellers in control', color=DN, fontsize=11, fontweight='bold', ha='right')
    ax.set_xlim(-1, 10.6); ax.set_ylim(-26, 115); ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
    fig.tight_layout(); S(fig, 'chart_intensity.png')

def shapes():
    fig, ax = newfig('Schematic · The pattern map (bullish versions; bearish = mirror image)')
    def c1(x, o, h, l, c, w=0.5):
        col = UP if c > o else (DN if c < o else GOLD)
        ax.plot([x, x], [l, h], color=col, lw=2.2); ax.add_patch(Rectangle((x - w / 2, min(o, c)), w, max(abs(c - o), 0.8), color=col))
    groups = [('Doji', [(50, 70, 30, 50.5)]), ('Dragonfly\ndoji', [(68, 69, 30, 68.5)]), ('Hammer', [(58, 70, 28, 66)]), ('Shooting star\n(bearish)', [(42, 72, 30, 34)]),
              ('Bullish\nengulfing', [(60, 63, 40, 44), (42, 70, 39, 66)]), ('Inside\nbar', [(68, 72, 30, 34), (40, 58, 38, 52)]), ('Outside\nbar', [(52, 60, 44, 56), (50, 72, 34, 70)]),
              ('Two-bar\nreversal', [(70, 72, 30, 32), (32, 72, 30, 70)])]
    x = 0
    for nm, cs in groups:
        for k, s in enumerate(cs): c1(x + k * 0.7, *s)
        ax.text(x + (len(cs) - 1) * 0.35, 18, nm, color=TXT, fontsize=10.5, fontweight='bold', ha='center', va='top'); x += 1.25 + 0.7 * (len(cs) - 1)
    ax.set_xlim(-0.8, x - 0.4); ax.set_ylim(0, 82); ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
    fig.tight_layout(); S(fig, 'chart_shapes.png')

def real_patterns():
    info = {}
    R = [('chart_hammer.png', 'BANKNIFTY', 'D', '2026-09-29', 'Hammer', 'up'), ('chart_star.png', 'BANKNIFTY', 'D', '2016-06-10', 'Shooting star', 'dn'),
         ('chart_engulf.png', 'NIFTY', 'D', '2018-12-11', 'Bullish engulfing', 'up'), ('chart_inside.png', 'BANKNIFTY', '1H', '2026-08-19 10:15', 'Inside bar', 'up'),
         ('chart_outside.png', 'BANKNIFTY', 'W', '2018-10-12', 'Outside bar', 'up'), ('chart_twobar.png', 'BANKNIFTY', 'D', '2025-09-03', 'Two-bar reversal', 'up'),
         ('chart_doji.png', 'BANKNIFTY', 'W', '2024-01-05', 'Doji', 'dn'), ('chart_failure.png', 'NIFTY', 'D', '2026-09-02', 'Hammer', 'up')]
    for fn, sym, tf, t, nm, sd in R:
        df = series(sym, tf); i = df.index.get_loc(pd.Timestamp(t)); assert any(j == i and n == nm and s == sd for j, n, s in detect(df)), (fn, t)
        title = None
        if fn == 'chart_failure.png': title = f'{sym} · Daily · a hammer that failed: no follow-through inside a strong fall'
        info[fn] = pattern_chart(sym, tf, t, nm, sd, OUTD + fn, title=title)
    return info

def multi_and_stack():
    info = {}
    # multiple rejections
    df = series('BANKNIFTY', '15M'); o, h, l, c, rng, body, up, lo, ar, cp, ll, hh = feats(df)
    i1, i2 = df.index.get_loc(pd.Timestamp('2026-08-19 09:30')), df.index.get_loc(pd.Timestamp('2026-08-19 11:00'))
    a = i1 - 22; b = i2 + 16; d = df.iloc[a:b]; nb = len(d)
    fig, ax = newfig('BANKNIFTY · 15 Min · multiple rejections of the same low (long lower wicks)')
    fig.subplots_adjust(left=0.035, right=0.93, top=0.93, bottom=0.08)
    candles(ax, d, w=0.62); ylo, yhi = ylim_for(ax, d, 0.22); ax.set_xlim(-1, nb); style(ax); setx(ax, d, n=6, fmt='%d %b %H:%M')
    lv = min(l[i1], l[i2]); ax.axhspan(lv, lv + 0.2 * ar[i2], color=UP, alpha=0.15)
    pl = Placer(fig, ax, d)
    rej = [k for k in range(i1, i2 + 1) if lo[k] >= 0.45 * rng[k] and l[k] <= lv + 0.2 * ar[i2]]
    for n_, k in enumerate(rej):
        ax.scatter([k - a], [l[k]], s=200, facecolors='none', edgecolors=GOLD, lw=2, zorder=8); pl.add_box(k - a - 0.6, l[k], 20, 20)
    for n_, k in enumerate(rej): pl.tag(f'Rejection {n_+1}', (k - a, l[k]), 'down', fs=FS, levels=LV, dxs=DX)
    oc, m, e = outcome(df, i2, 'up'); seg = range(i2 + 1, b); kk = max(seg, key=lambda q: h[q])
    pl.tag(f'Rally: +{h[kk]-c[i2]:,.0f} pts', (kk - a, h[kk]), 'up', color=UP, fs=FS, levels=LV, dxs=DX)
    if pl.warn: print('WARN multi', pl.warn)
    S(fig, 'chart_multi.png'); info['multi'] = dict(n=len(rej), dates=[str(df.index[k]) for k in rej], rally=round(h[kk] - c[i2]), outcome=oc)
    # stack: shrinking candles, rejection, momentum
    df = series('NIFTY', 'D'); o, h, l, c, rng, body, up, lo, ar, cp, ll, hh = feats(df)
    i = df.index.get_loc(pd.Timestamp('2016-02-29')); a = i - 22; b = i + 14; d = df.iloc[a:b]; nb = len(d)
    fig, ax = newfig('NIFTY · Daily · reading a sequence: shrinking candles, rejection, then a momentum candle')
    fig.subplots_adjust(left=0.035, right=0.93, top=0.93, bottom=0.08)
    candles(ax, d, w=0.62); ylo, yhi = ylim_for(ax, d, 0.24); ax.set_xlim(-1, nb); style(ax); setx(ax, d, n=6)
    pl = Placer(fig, ax, d)
    for k in (i - 3, i - 2, i - 1):
        ax.add_patch(Rectangle((k - a - 0.45, l[k]), 0.9, h[k] - l[k], fill=False, ec=MUTED, lw=1.2, ls='--', zorder=6))
    pl.add_box(i - 3 - a - 0.5, l[i - 3], 3 * 12, 1)
    pl.tag('1. Shrinking candles', (i - 2 - a, h[i - 2]), 'up', color=TXT, fs=FS, levels=LV, dxs=DX)
    pl.tag('2. Rejection (lower wick)', (i - a, l[i]), 'down', fs=FS, levels=LV, dxs=DX)
    pl.tag('3. Momentum candle', (i + 1 - a, h[i + 1]), 'up', color=UP, fs=FS, levels=LV, dxs=DX)
    ax.plot([i - 20 - a, nb], [ll[i], ll[i]], color=UP, lw=1, ls='--')
    if pl.warn: print('WARN stack', pl.warn)
    S(fig, 'chart_stack.png')
    oc, m, e = outcome(df, i + 1, 'up', two=True); info['stack'] = dict(outcome=oc)
    return info

def context():
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · Daily · same shape, different place: context decides', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    df = series('NIFTY', 'D'); o, h, l, c, rng, body, up, lo, ar, cp, ll, hh = feats(df); res = {}
    for ax, t, ttl, lvl in zip(axs, ('2023-03-20', '2026-08-17'), ('Hammer at a 20-bar low (support test)', 'Hammer in the middle of nowhere'), (True, False)):
        ax.set_facecolor(BG); i = df.index.get_loc(pd.Timestamp(t)); a = i - 18; oc, m, e = outcome(df, i, 'up'); b = max(i + 10, (m or i) + 4); d = df.iloc[a:b]
        candles(ax, d, w=0.6); ylo, yhi = ylim_for(ax, d, 0.25); style(ax); ax.set_xlim(-1, len(d)); setx(ax, d, n=4, fmt='%d %b %y')
        ax.set_title(ttl, color=UP if lvl else MUTED, fontsize=11.5, fontweight='bold', loc='left')
        x = i - a; ax.add_patch(Rectangle((x - 0.5, l[i]), 1, h[i] - l[i], fill=False, ec=GOLD, lw=1.8, zorder=7))
        if lvl: ax.plot([0, len(d)], [ll[i], ll[i]], color=UP, ls='--', lw=1.1)
        ya = l[i] - 0.12 * (yhi - ylo) if lvl else h[i] + 0.14 * (yhi - ylo)
        ax.annotate('Hammer', (x, l[i] if lvl else h[i]), (x, ya), color=GOLD, fontsize=FS, fontweight='bold', ha='center', arrowprops=dict(arrowstyle='-', color=GOLD), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD))
        msg = ('Held: follow-through' if oc == 'held' else 'Failed: close below the hammer low')
        note(ax, 0.03, 0.93, msg, color=UP if oc == 'held' else '#FFFFFF', fs=FS, transform=ax.transAxes)
        if oc == 'failed': ax.scatter([m - a], [c[m]], s=200, facecolors='none', edgecolors='#FFFFFF', lw=2, zorder=8)
        res[t] = oc
    fig.subplots_adjust(left=0.02, right=0.93, top=0.86, bottom=0.08, wspace=0.22); S(fig, 'chart_context.png'); return res

def stats():
    from collections import Counter
    cnt = Counter()
    for sym, tf in SETS:
        df = series(sym, tf)
        for i, nm, sd in detect(df):
            oc, m, e = outcome(df, i, sd, two=nm in TWO)
            if oc != 'open': cnt[(nm, oc)] += 1
    names = ['Hammer', 'Shooting star', 'Doji', 'Bullish engulfing', 'Bearish engulfing', 'Inside bar', 'Outside bar', 'Two-bar reversal']
    hv = [cnt[(n, 'held')] for n in names]; fv = [cnt[(n, 'failed')] for n in names]
    fig, ax = newfig('NIFTY + BANKNIFTY · W, D, 1H, 15M · pattern alone at a 20-bar extreme: how often did it work?')
    y = np.arange(len(names)); tot = np.array(hv) + np.array(fv); hp = np.array(hv) / tot * 100
    ax.barh(y, hp, color=UP, height=0.6); ax.barh(y, 100 - hp, left=hp, color=DN, height=0.6, alpha=0.85)
    for k in range(len(names)):
        ax.text(1.5, k, f'{hv[k]} held ({hp[k]:.0f}%)', color=BG, fontsize=10.5, fontweight='bold', va='center')
        ax.text(98.5, k, f'{fv[k]} failed', color='#FFFFFF', fontsize=10.5, fontweight='bold', va='center', ha='right')
    style(ax); ax.set_axisbelow(True); ax.yaxis.grid(False); ax.yaxis.tick_left(); ax.set_yticks(y); ax.set_yticklabels(names, color=TXT, fontsize=11.5); ax.invert_yaxis(); ax.set_xlim(0, 100); ax.axvline(50, color=GOLD, lw=1.2, ls='--', zorder=5)
    ax.set_xlabel('Held = moved 2x average range before closing beyond the pattern; Failed = closed beyond the pattern first (10 bars)', color=TXT, fontsize=9.5)
    fig.tight_layout(); S(fig, 'chart_stats.png')
    return {n: (h_, f_) for n, h_, f_ in zip(names, hv, fv)}

GAL = [('Hammer', 'BANKNIFTY', 'D', '2024-11-21', 'up', 'held'), ('Hammer', 'BANKNIFTY', '1H', '2026-09-11 09:15', 'up', 'held'), ('Hammer', 'NIFTY', 'D', '2026-09-29', 'up', 'failed'),
       ('Shooting star', 'NIFTY', 'D', '2018-05-15', 'dn', 'held'), ('Shooting star', 'BANKNIFTY', 'D', '2024-04-30', 'dn', 'held'), ('Shooting star', 'NIFTY', 'D', '2023-05-05', 'dn', 'failed'),
       ('Bullish engulfing', 'NIFTY', 'D', '2023-09-01', 'up', 'held'), ('Bullish engulfing', 'BANKNIFTY', 'D', '2019-08-06', 'up', 'failed'), ('Bearish engulfing', 'BANKNIFTY', 'W', '2021-10-29', 'dn', 'held'),
       ('Inside bar', 'NIFTY', 'W', '2019-05-31', 'dn', 'held'), ('Inside bar', 'NIFTY', 'D', '2025-08-04', 'up', 'failed'), ('Outside bar', 'BANKNIFTY', 'W', '2019-09-20', 'up', 'held'),
       ('Two-bar reversal', 'BANKNIFTY', 'D', '2026-01-27', 'up', 'held'), ('Two-bar reversal', 'NIFTY', 'D', '2024-07-19', 'dn', 'held'), ('Doji', 'NIFTY', 'D', '2025-01-28', 'up', 'held'),
       ('Doji', 'BANKNIFTY', 'D', '2023-07-21', 'dn', 'held')]
MR = {'Hammer': 'हॅमर', 'Shooting star': 'शूटिंग स्टार', 'Bullish engulfing': 'तेजीची एंगल्फिंग', 'Bearish engulfing': 'मंदीची एंगल्फिंग', 'Inside bar': 'इनसाइड बार',
      'Outside bar': 'आउटसाइड बार', 'Two-bar reversal': 'दोन-कँडल उलटफेर', 'Doji': 'डोजी'}
def gallery():
    MF = []
    for nm, sym, tf, t, sd, want in GAL:
        df = series(sym, tf); i = df.index.get_loc(pd.Timestamp(t)); assert any(j == i and n == nm and s == sd for j, n, s in detect(df)), (nm, t)
        fn = f"{nm.replace(' ', '')}_{sym}_{tf}_{want}_{pd.Timestamp(t).strftime('%Y%m%d%H%M' if tf in ('1H', '15M') else '%Y%m%d')}.png"
        inf = pattern_chart(sym, tf, t, nm, sd, OUTD + 'gallery/' + fn)
        assert inf['outcome'] == want, (nm, t, inf)
        where = '20-कँडल तळावर' if sd == 'up' else '20-कँडल शिखरावर'
        if want == 'held': cap = f"{sym} · {where} {MR[nm]}; पुढील {inf['bars']} कँडल्समध्ये {inf['move']:,} पॉइंट्सची हालचाल"
        else: cap = f"{sym} · {where} {MR[nm]}; {inf['bars']} कँडल्सनंतर क्लोज पॅटर्नच्या {'Low खाली' if sd == 'up' else 'High वर'}: अपयशी"
        MF.append(dict(file=fn, label=nm, tf=TFN[tf], date=t, outcome=want, badge_mr=('चालले (Worked)' if want == 'held' else 'अपयशी (Failed)'), caption_mr=cap, symbol=sym,
                       pattern_extreme=round(inf['ext']), bars_to_result=inf['bars'], move_pts=inf.get('move')))
    json.dump(MF, open(OUTD + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)
    return len(MF)

if __name__ == '__main__':
    build(); anatomy(); print(close_pos()); story(); intensity(); shapes(); print(real_patterns()); print(multi_and_stack()); print(context()); print(stats()); print(gallery())
