"""Ch15 Indicators - concept charts + gallery. Run: python3 make_ch15.py [names...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ckit import *
HERE = os.path.dirname(os.path.abspath(__file__)); GAL = os.path.join(HERE, 'gallery')
SYM = lambda n: n.split('_')[0]
TFN = {'D': 'Daily', 'W': 'Weekly', '1H': '1 Hour', '15M': '15 Min', '5M': '5 Min'}
def tfname(n): return TFN[n.split('_')[-1]]
def pos(d, t): return d.index.get_indexer([pd.Timestamp(t)], method='nearest')[0]
def win(d, a, b): return d.iloc[max(0, a):min(len(d), b)]

def outcome(d, c, side, up=2.0, dn=2.0, maxb=60):
    A = atr(d).iloc[c]; e = d.close.iloc[c]
    for j in range(c + 1, min(len(d), c + maxb)):
        if side > 0:
            if d.low.iloc[j] <= e - dn * A: return 'failed', j
            if d.high.iloc[j] >= e + up * A: return 'held', j
        else:
            if d.high.iloc[j] >= e + dn * A: return 'failed', j
            if d.low.iloc[j] <= e - up * A: return 'held', j
    return None, None

# ---------------------------------------------------------------- divergence chart
def div_chart(name, t1, t2, side, out, k=5, pre=45, post=35, title=None, area=None):
    D = load(name); R = rsi(D.close); p1, p2 = pos(D, t1), pos(D, t2)
    a, b = p1 - pre, p2 + post; d = win(D, a, b); r = R.iloc[max(0, a):b]; o = max(0, a)
    i1, i2 = p1 - o, p2 - o; c = i2 + k
    fig, ax, (ar,) = newfig(title or f'{SYM(name)} · {tfname(name)} · RSI {"bullish" if side > 0 else "bearish"} divergence', ['RSI (14)'], ratios=[2.6, 1])
    candles(ax, d); xt(ar, d); yfit(ax, d, pad=0.1); rsi_panel(ar, r); ar.set_xlim(ax.get_xlim())
    col = UP if side > 0 else DN
    py = d.low.values if side > 0 else d.high.values
    ax.plot([i1, i2], [py[i1], py[i2]], color=col, lw=2.2, zorder=6); ar.plot([i1, i2], [r.iloc[i1], r.iloc[i2]], color=col, lw=2.2, zorder=6)
    for i in (i1, i2): ar.scatter([i], [r.iloc[i]], s=30, color=col, zorder=7)
    res, j = outcome(D, p2 + k, side)
    A = Auto(fig, ax, d)
    if area:
        lo, hi, lab = area; zonebox(ax, 0, len(d), lo, hi, 'demand' if side > 0 else 'supply', alpha=0.13)
        note(ax, lab, x=0.012, y=0.04 if side > 0 else 0.86, color=col, ec=col)
    w1 = 'Lower low' if side > 0 else 'Higher high'; w2 = 'Higher low' if side > 0 else 'Lower high'
    pref = 'down' if side > 0 else 'up'
    A.tag(f'Price: {w1}', (i2, py[i2]), prefer=pref, color=col)
    ar.annotate(f'RSI: {w2}', (i2, r.iloc[i2]), (i2 + 6, 82 if side < 0 else 22), color=col, fontsize=FS, fontweight='bold', ha='left', va='center',
                arrowprops=dict(arrowstyle='-', color=col, lw=0.9), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9), zorder=12)
    if c < len(d):
        circle(ax, c, d.close.iloc[c]); A.tag('Swing confirmed', (c, d.close.iloc[c]), prefer='up' if side > 0 else 'down')
    if res and j - o < len(d):
        jj = j - o; yv = d.high.iloc[jj] if (res == 'held') == (side > 0) else d.low.iloc[jj]
        A.tag('Follow-through' if res == 'held' else 'Divergence failed', (jj, yv), prefer='up' if yv == d.high.iloc[jj] else 'down', color=UP if res == 'held' else DN)
    save(fig, out); return res

# ---------------------------------------------------------------- generic overlays
def ma_lines(ax, D, o, n_, sets):
    for f, nn, col, lab, ls in sets:
        s = f(D.close, nn).iloc[o:o + n_]; ax.plot(range(len(s)), s.values, color=col, lw=1.5, ls=ls, zorder=5)

MAS = [(ema, 10, GOLD, '10 EMA', '-'), (ema, 20, BLUE, '20 EMA', '-'), (sma, 50, PURP, '50 SMA', '-'), (sma, 200, WHITE, '200 SMA', '--')]

def chart_ma_stack():
    D = load('NIFTY_D'); a, b = pos(D, '2023-03-01'), pos(D, '2023-12-29'); d = win(D, a, b)
    fig, ax, _ = newfig('NIFTY · Daily · Moving-average stack in an uptrend (10 / 20 EMA, 50 / 200 SMA)')
    candles(ax, d); xt(ax, d); ma_lines(ax, D, a, len(d), MAS)
    yfit(ax, d, [sma(D.close, 200).iloc[a:b].values], pad=0.05)
    legend(ax, [(t, c, ls) for _, _, c, t, ls in MAS], loc='upper left')
    e20 = ema(D.close, 20).iloc[a:b].values; e10 = ema(D.close, 10).iloc[a:b].values; s50 = sma(D.close, 50).iloc[a:b].values
    A = Auto(fig, ax, d); A.block(0, ax.get_ylim()[1] * 0.999, 22, ax.get_ylim()[1] - (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.32)
    last = -20; n = 0
    for i in range(1, len(d)):
        if e10[i] > e20[i] > s50[i] and d.low.iloc[i] <= e20[i] * 1.001 and d.close.iloc[i] > e20[i] and i - last > 12:
            circle(ax, i, d.low.iloc[i], s=200); last = i; n += 1
            if n in (1, 3): A.tag('Pullback holds 20 EMA', (i, d.low.iloc[i]), prefer='down')
    note(ax, 'Stack in order: price > 10 EMA > 20 EMA > 50 SMA > 200 SMA', x=0.988, y=0.04, ha='right', color=GOLD, ec=GOLD)
    save(fig, os.path.join(HERE, 'chart_ma_stack.png'))

def chart_ma_whipsaw():
    D = load('NIFTY_D'); e10, e20 = ema(D.close, 10), ema(D.close, 20); x = np.sign(e10 - e20).diff().abs().fillna(0) > 0
    cnt = x.rolling(100).sum(); end = int(np.nanargmax(cnt.values[300:])) + 300; a, b = end - 100, end + 5
    d = win(D, a, b)
    fig, ax, _ = newfig('NIFTY · Daily · 10 / 20 EMA crossovers inside a range (whipsaw)')
    candles(ax, d); xt(ax, d); ma_lines(ax, D, a, len(d), MAS[:2]); yfit(ax, d, pad=0.12)
    legend(ax, [('10 EMA', GOLD, '-'), ('20 EMA', BLUE, '-')], loc='upper left')
    xs = [i for i in range(len(d)) if x.iloc[a + i]]
    for i in xs: circle(ax, i, e20.iloc[a + i], color=GOLD, s=120)
    note(ax, f'{len(xs)} crossovers in {len(d)} bars\nmost reversed within a few bars', x=0.988, y=0.04, ha='right', color=GOLD, ec=GOLD)
    save(fig, os.path.join(HERE, 'chart_ma_whipsaw.png')); return d.index[0].date(), d.index[-1].date(), len(xs)

def chart_vwap():
    D = load('NIFTY_FUT_5M'); days = sorted(set(D.index.date)); sel = [days[3], days[4]]
    d = D[[x in sel for x in D.index.date]]; v = vwap(d)
    fig, ax, (av,) = newfig('NIFTY futures · 5 Min · VWAP (resets every session)', ['Volume'])
    candles(ax, d); xt(av, d, '%d %b %H:%M'); day_seps(ax, d, [av]); yfit(ax, d, [v.values], 0.08)
    ax.plot(range(len(d)), v.values, color=CYAN, lw=1.8, zorder=5)
    av.bar(range(len(d)), d.volume.values, color=[UP if c >= o else DN for o, c in zip(d.open, d.close)], width=0.7, alpha=0.8)
    av.set_yticks([])
    legend(ax, [('VWAP', CYAN, '-')], loc='upper left')
    above = (d.close > v).values
    A = Auto(fig, ax, d)
    # session halves: text describing side
    for k, day in enumerate(sel):
        idx = [i for i in range(len(d)) if d.index[i].date() == day]; frac = above[idx].mean()
        mid = idx[len(idx) // 2]
        A.tag(f'{day.strftime("%d %b")}: {frac*100:.0f}% of closes above VWAP', (mid, v.iloc[mid]), prefer='up' if frac > 0.5 else 'down', color=UP if frac > 0.5 else DN)
    save(fig, os.path.join(HERE, 'chart_vwap.png')); return sel

def chart_rsi_trap():
    D = load('NIFTY_D'); R = rsi(D.close); ob = (R > 70).rolling(120).sum(); gain = D.close / D.close.shift(120) - 1
    sc = (ob * (gain > 0)).fillna(0).values; end = int(np.argmax(sc[:len(D) - 10])); a, b = end - 120, end + 5
    d = win(D, a, b); r = R.iloc[a:b]
    fig, ax, (ar,) = newfig('NIFTY · Daily · RSI stays overbought in a strong trend', ['RSI (14)'])
    candles(ax, d); xt(ar, d); rsi_panel(ar, r); yfit(ax, d, pad=0.08)
    ins = [i for i in range(1, len(d)) if r.iloc[i - 1] > 70 >= r.iloc[i]]
    for i in ins: circle(ax, i, d.high.iloc[i], color=DN, s=150); ar.scatter([i], [r.iloc[i]], s=40, color=DN, zorder=7)
    A = Auto(fig, ax, d)
    if ins: A.tag('"Sell" when RSI leaves 70', (ins[0], d.high.iloc[ins[0]]), prefer='up', color=DN)
    pct = (d.close.iloc[-1] / d.close.iloc[0] - 1) * 100
    note(ax, f'Days with RSI > 70: {int((r > 70).sum())} of {len(d)}\nPrice change in window: +{pct:.1f}%', x=0.988, y=0.04, ha='right', color=GOLD, ec=GOLD)
    save(fig, os.path.join(HERE, 'chart_rsi_trap.png')); return d.index[0].date(), d.index[-1].date()

def chart_macd():
    D = load('NIFTY_D'); a, b = pos(D, '2020-06-15'), pos(D, '2020-12-10'); d = win(D, a, b)
    m, s, h = macd(D.close); m, s, h = m.iloc[a:b], s.iloc[a:b], h.iloc[a:b]
    fig, ax, (am,) = newfig('NIFTY · Daily · MACD (12, 26, 9): zero line as the trend filter', ['MACD'])
    candles(ax, d); xt(am, d); yfit(ax, d, pad=0.08)
    am.bar(range(len(d)), h.values, color=[UP if v >= 0 else DN for v in h.values], alpha=0.55, width=0.7)
    am.plot(range(len(d)), m.values, color=CYAN, lw=1.4); am.plot(range(len(d)), s.values, color=GOLD, lw=1.2); am.axhline(0, color=TXT, lw=0.9)
    hh = D.high.rolling(20).max().shift(1).iloc[a:b]
    zc = [i for i in range(1, len(d)) if m.iloc[i - 1] <= 0 < m.iloc[i]]
    bo = [i for i in range(len(d)) if d.close.iloc[i] > hh.iloc[i]]
    A = Auto(fig, ax, d)
    # mark crosses below zero vs above zero
    cr = [i for i in range(1, len(d)) if m.iloc[i - 1] <= s.iloc[i - 1] and m.iloc[i] > s.iloc[i]]
    for i in cr:
        col = UP if m.iloc[i] > 0 else GREY; am.scatter([i], [m.iloc[i]], s=60, color=col, zorder=7, edgecolors=BG)
    for i in zc:
        nb = [j for j in bo if abs(j - i) <= 4]
        if nb:
            circle(ax, nb[0], d.close.iloc[nb[0]]); A.tag('Range high breaks as MACD crosses zero', (nb[0], d.high.iloc[nb[0]]), prefer='up')
            am.annotate('MACD crosses above 0', (i, 0), (i - 22, m.max() * 0.75), color=GOLD, fontsize=FS, fontweight='bold', ha='center',
                        arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.9), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD, lw=0.9))
            break
    legend(am, [('MACD line', CYAN, '-'), ('Signal line', GOLD, '-')], loc='lower right', fs=8.5)
    save(fig, os.path.join(HERE, 'chart_macd.png'))

def chart_adx():
    D = load('BANKNIFTY_D'); a, b = pos(D, '2020-07-01'), pos(D, '2021-01-29'); d = win(D, a, b)
    pdi, mdi, ax_ = adx(D); pdi, mdi, ax_ = pdi.iloc[a:b], mdi.iloc[a:b], ax_.iloc[a:b]
    fig, ax, (aa,) = newfig('BANKNIFTY · Daily · ADX / DMI: trend strength vs direction', ['ADX / DMI (14)'])
    candles(ax, d); xt(aa, d); yfit(ax, d, pad=0.08)
    aa.plot(range(len(d)), ax_.values, color=WHITE, lw=1.8); aa.plot(range(len(d)), pdi.values, color=UP, lw=1.2); aa.plot(range(len(d)), mdi.values, color=DN, lw=1.2)
    aa.axhline(25, color=GREY, ls='--', lw=0.8); aa.axhline(20, color=GREY, ls=':', lw=0.8); aa.set_ylim(0, max(60, ax_.max() + 5)); aa.set_yticks([20, 25])
    legend(aa, [('ADX', WHITE, '-'), ('+DI', UP, '-'), ('-DI', DN, '-')], loc='upper right', fs=8.5)
    low = ax_.values < 20
    # shade low-ADX stretches on price panel
    i = 0
    while i < len(d):
        if low[i]:
            j = i
            while j < len(d) and low[j]: j += 1
            if j - i >= 5: ax.axvspan(i - 0.5, j - 0.5, color=GREY, alpha=0.12, zorder=0); aa.axvspan(i - 0.5, j - 0.5, color=GREY, alpha=0.12)
            i = j
        else: i += 1
    up = [i for i in range(1, len(d)) if ax_.iloc[i - 1] < 25 <= ax_.iloc[i] and pdi.iloc[i] > mdi.iloc[i]]
    A = Auto(fig, ax, d)
    lows = [i for i in range(len(d)) if low[i]]
    if lows: A.tag('ADX < 20: no trend (range)', (lows[len(lows) // 2], d.low.iloc[lows[len(lows) // 2]]), prefer='down', color=GREY)
    if up:
        circle(ax, up[-1], d.close.iloc[up[-1]]); A.tag('ADX rises above 25 with +DI on top', (up[-1], d.low.iloc[up[-1]]), prefer='down')
    save(fig, os.path.join(HERE, 'chart_adx.png'))

def chart_bb():
    D = load('BANKNIFTY_D'); a, b = pos(D, '2017-01-02'), pos(D, '2017-06-15'); d = win(D, a, b)
    mid, ub, lb = boll(D.close); mid, ub, lb = mid.iloc[a:b], ub.iloc[a:b], lb.iloc[a:b]; bw = ((ub - lb) / mid * 100)
    fig, ax, (ab,) = newfig('BANKNIFTY · Daily · Bollinger Bands (20, 2): squeeze, then a close outside', ['Band width %'])
    candles(ax, d); xt(ab, d); yfit(ax, d, [ub.dropna().values, lb.dropna().values], 0.05)
    x = range(len(d)); ax.plot(x, ub.values, color=GREY, lw=1.1); ax.plot(x, lb.values, color=GREY, lw=1.1); ax.plot(x, mid.values, color=BLUE, lw=1.1, ls='--')
    ax.fill_between(x, lb.values, ub.values, color=GREY, alpha=0.07)
    ab.plot(x, bw.values, color=GOLD, lw=1.4); ab.set_yticks([])
    i_sq = int(np.nanargmin(bw.values[:60])); ab.scatter([i_sq], [bw.iloc[i_sq]], s=50, color=GOLD, zorder=6)
    ab.annotate('Squeeze: narrowest bands', (i_sq, bw.iloc[i_sq]), (i_sq + 14, bw.max() * 0.85), color=GOLD, fontsize=FS, fontweight='bold',
                arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.9), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD, lw=0.9))
    br = next(i for i in range(i_sq, len(d)) if d.close.iloc[i] > ub.iloc[i])
    A = Auto(fig, ax, d); circle(ax, br, d.close.iloc[br]); A.tag('First close above upper band', (br, d.high.iloc[br]), prefer='up')
    legend(ax, [('Upper / lower band', GREY, '-'), ('20 SMA (middle)', BLUE, '--')], loc='upper left')
    save(fig, os.path.join(HERE, 'chart_bb.png')); return d.index[br].date()

def chart_stoch():
    D = load('NIFTY_D'); a, b = pos(D, '2023-05-15'), pos(D, '2023-10-20'); d = win(D, a, b)
    k, dd = stoch(D); k, dd = k.iloc[a:b], dd.iloc[a:b]; s50 = sma(D.close, 50).iloc[a:b]
    fig, ax, (asx,) = newfig('NIFTY · Daily · Stochastic (14, 3, 3): buy only when it LEAVES oversold, with the trend', ['Stochastic %K / %D'])
    candles(ax, d); xt(asx, d); yfit(ax, d, [s50.values], 0.07)
    ax.plot(range(len(d)), s50.values, color=PURP, lw=1.5)
    asx.plot(range(len(d)), k.values, color=CYAN, lw=1.3); asx.plot(range(len(d)), dd.values, color=GOLD, lw=1.1)
    for v in (20, 80): asx.axhline(v, color=GREY, ls='--', lw=0.8)
    asx.set_ylim(-5, 105); asx.set_yticks([20, 80])
    legend(ax, [('50 SMA (trend)', PURP, '-')], loc='upper left')
    A = Auto(fig, ax, d)
    sig = [i for i in range(1, len(d)) if k.iloc[i - 1] < 20 and k.iloc[i - 1] <= dd.iloc[i - 1] and k.iloc[i] > dd.iloc[i]]
    zone = [i for i in range(len(d)) if k.iloc[i] < 20]
    if zone: asx.axvspan(zone[0] - 0.5, zone[0] + 0.5, color=DN, alpha=0.0)
    for i in sig:
        circle(ax, i, d.low.iloc[i]); asx.scatter([i], [k.iloc[i]], s=50, color=GOLD, zorder=7)
    if sig: A.tag('%K crosses up and leaves 20', (sig[0], d.low.iloc[sig[0]]), prefer='down')
    if zone: A.tag('Oversold alone is not a buy', (zone[0], d.low.iloc[zone[0]]), prefer='down', color=GREY)
    save(fig, os.path.join(HERE, 'chart_stoch.png'))

def chart_regime():
    D = load('NIFTY_D'); a, b = pos(D, '2022-01-03'), pos(D, '2023-12-29'); d = win(D, a, b)
    pdi, mdi, X = adx(D); X = X.iloc[a:b]
    fig, ax, (aa,) = newfig('NIFTY · Daily · Regime map: trend (ADX >= 25) vs range (ADX < 20)', ['ADX (14)'])
    candles(ax, d, lw=0.7, w=0.6); xt(aa, d); yfit(ax, d, pad=0.05)
    aa.plot(range(len(d)), X.values, color=WHITE, lw=1.4); aa.axhline(25, color=GREY, ls='--', lw=0.8); aa.axhline(20, color=GREY, ls=':', lw=0.8)
    aa.set_yticks([20, 25])
    for i in range(len(d)):
        v = X.iloc[i]; c = UP if (v >= 25 and pdi.iloc[a + i] > mdi.iloc[a + i]) else DN if v >= 25 else (GREY if v < 20 else None)
        if c: ax.axvspan(i - 0.5, i + 0.5, color=c, alpha=0.10 if c != GREY else 0.13, zorder=0, lw=0)
    tr = (X >= 25).mean() * 100; rg = (X < 20).mean() * 100
    note(ax, f'Trend up (ADX >= 25, +DI > -DI)', x=0.012, y=0.92, color=UP, ec=UP, va='top')
    note(ax, f'Trend down (ADX >= 25, -DI > +DI)', x=0.012, y=0.82, color=DN, ec=DN, va='top')
    note(ax, f'Range (ADX < 20)', x=0.012, y=0.72, color=GREY, ec=GREY, va='top')
    note(ax, f'Trend bars: {tr:.0f}%   Range bars: {rg:.0f}%   In between: {100-tr-rg:.0f}%', x=0.988, y=0.04, ha='right', color=GOLD, ec=GOLD)
    save(fig, os.path.join(HERE, 'chart_regime.png')); return tr, rg

def chart_families():
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0, 0, 1, 1]); ax.set_facecolor(BG); ax.axis('off')
    ax.set_xlim(0, 11); ax.set_ylim(0, 6.2)
    ax.text(0.4, 5.75, 'Two families of indicators and the market they suit', color=TXT, fontsize=15, fontweight='bold')
    boxes = [(0.4, 'TREND / MOMENTUM (lagging)', ['Moving averages, EMA stack', 'MACD and its zero line', 'ADX / DMI', 'VWAP side (intraday)'], ['Late, but fewer false signals', 'Best when price is trending', 'Fail in a range: whipsaw'], UP),
             (5.7, 'OSCILLATORS (leading)', ['RSI and divergence', 'Stochastic', 'Bollinger band touches'], ['Early, but more false signals', 'Best when price is in a range', 'Fail in a trend: stay overbought'], GOLD)]
    for x, t, items, notes_, col in boxes:
        ax.add_patch(matplotlib.patches.FancyBboxPatch((x, 1.25), 4.9, 4.1, boxstyle='round,pad=0.02,rounding_size=0.15', fc='#16253D', ec=col, lw=1.8))
        ax.text(x + 0.25, 4.95, t, color=col, fontsize=13.5, fontweight='bold')
        for k, it in enumerate(items): ax.text(x + 0.35, 4.4 - k * 0.45, '•  ' + it, color=TXT, fontsize=12)
        for k, it in enumerate(notes_): ax.text(x + 0.35, 2.55 - k * 0.42, '→  ' + it, color=col, fontsize=11.5, fontweight='bold')
    ax.add_patch(matplotlib.patches.FancyBboxPatch((0.4, 0.3), 10.2, 0.7, boxstyle='round,pad=0.02,rounding_size=0.12', fc=GOLD, ec=GOLD))
    ax.text(5.5, 0.65, 'First read the regime from price structure, then pick the family. Indicators = evidence, never the reason.', color=BG, fontsize=12.5, fontweight='bold', ha='center', va='center')
    fig.savefig(os.path.join(HERE, 'chart_families.png'), facecolor=BG); plt.close(fig)

def chart_confluence(name='BANKNIFTY_D', t1='2025-08-08', t2='2025-09-03', ta='2025-05-09'):
    D = load(name); R = rsi(D.close); A_ = atr(D); p1, p2, pa = pos(D, t1), pos(D, t2), pos(D, ta)
    a, b = pa - 12, p2 + 30; d = win(D, a, b); r = R.iloc[a:b]; i1, i2, ia = p1 - a, p2 - a, pa - a
    fig, ax, (ar,) = newfig(f'{SYM(name)} · Daily · Evidence stack: area + RSI divergence + commitment candle', ['RSI (14)'], ratios=[2.6, 1])
    candles(ax, d); xt(ar, d); rsi_panel(ar, r); yfit(ax, d, pad=0.1); y0, y1 = ax.get_ylim(); ax.set_ylim(y0 - 0.22 * (y1 - y0), y1)
    lo = d.low.iloc[ia]; hi = min(d.open.iloc[ia], d.close.iloc[ia]); hi = max(hi, lo + 0.5 * A_.iloc[pa])
    zonebox(ax, ia, len(d), lo, hi, 'demand', alpha=0.15)
    ax.plot([i1, i2], [d.low.iloc[i1], d.low.iloc[i2]], color=UP, lw=2.2, zorder=6); ar.plot([i1, i2], [r.iloc[i1], r.iloc[i2]], color=UP, lw=2.2)
    cc = next(i for i in range(i2 + 1, len(d)) if d.close.iloc[i] > d.high.iloc[i - 1] and (d.close.iloc[i] - d.low.iloc[i]) > 0.66 * (d.high.iloc[i] - d.low.iloc[i]))
    circle(ax, cc, d.close.iloc[cc])
    A = Auto(fig, ax, d)
    A.tag('1  Buyer area (earlier swing low)', (ia, lo), prefer='down', color=UP)
    A.tag('2  Lower low into the area', (i2, d.low.iloc[i2]), prefer='down', color=UP)
    A.tag('3  Commitment candle', (cc, d.high.iloc[cc]), prefer='up')
    ar.annotate('RSI: higher low', (i2, r.iloc[i2]), (i2 + 9, 20), color=UP, fontsize=FS, fontweight='bold', ha='left', va='center', arrowprops=dict(arrowstyle='-', color=UP, lw=0.9), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=UP, lw=0.9))
    save(fig, os.path.join(HERE, 'chart_confluence.png')); return str(d.index[cc].date())

def chart_signal_stats():
    """same symmetric test for every signal: +2 ATR before -2 ATR within 60 bars, NIFTY_D + BANKNIFTY_D 2015-2026."""
    res = {}
    def add(key, ok):
        res.setdefault(key, [0, 0]); res[key][0 if ok == 'held' else 1] += 1
    for n in ['NIFTY_D', 'BANKNIFTY_D']:
        D = load(n); c = D.close; R = rsi(c); s200 = sma(c, 200); ph, pl = pivots(D, 5)
        for side, P, price in ((1, pl, D.low.values), (-1, ph, D.high.values)):
            for p1, p2 in zip(P, P[1:]):
                if not 6 <= p2 - p1 <= 45 or side * (price[p1] - price[p2]) <= 0 or p2 < 210: continue
                r1, r2 = R.iloc[p1], R.iloc[p2]
                if side > 0 and not (r2 > r1 + 3 and r1 < 40): continue
                if side < 0 and not (r2 < r1 - 3 and r1 > 60): continue
                cc = p2 + 5
                if cc >= len(D) - 2: continue
                o, _ = outcome(D, cc, side)
                if o is None: continue
                add('RSI divergence (all)', o); add('RSI bullish divergence' if side > 0 else 'RSI bearish divergence', o)
        m, s, h = macd(c)
        for i in range(210, len(D) - 2):
            if m.iloc[i - 1] <= s.iloc[i - 1] and m.iloc[i] > s.iloc[i]:
                o, _ = outcome(D, i, 1)
                if o: add('MACD bull cross above 0' if m.iloc[i] > 0 else 'MACD bull cross below 0', o)
        k, dd = stoch(D)
        for i in range(210, len(D) - 2):
            if k.iloc[i - 1] < 20 and k.iloc[i - 1] <= dd.iloc[i - 1] and k.iloc[i] > dd.iloc[i]:
                o, _ = outcome(D, i, 1)
                if o: add('Stoch. buy, price > 200 SMA' if c.iloc[i] > s200.iloc[i] else 'Stoch. buy, price < 200 SMA', o)
    keys = ['RSI divergence (all)', 'RSI bullish divergence', 'RSI bearish divergence', 'MACD bull cross above 0', 'MACD bull cross below 0', 'Stoch. buy, price > 200 SMA', 'Stoch. buy, price < 200 SMA']
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.30, 0.13, 0.62, 0.74]); style(ax, right=False)
    vals = [res[k][0] / sum(res[k]) * 100 for k in keys]; ns = [sum(res[k]) for k in keys]
    cols = [GOLD, UP, DN, BLUE, GREY, BLUE, GREY]
    ax.barh(range(len(keys))[::-1], vals, color=cols, height=0.62)
    for i, (v, nn) in enumerate(zip(vals, ns)): ax.text(v + 1, len(keys) - 1 - i, f'{v:.0f}%  (n={nn})', color=TXT, va='center', fontsize=11, fontweight='bold')
    ax.set_yticks(range(len(keys))[::-1]); ax.set_yticklabels(keys, fontsize=11, color=TXT); ax.set_xlim(0, 100)
    ax.axvline(50, color=TXT, ls='--', lw=1); ax.text(50.5, len(keys) - 0.45, 'coin flip = 50%', color=TXT, fontsize=10)
    ax.set_xlabel('Signals that reached +2 ATR before -2 ATR (%)', color=TXT, fontsize=10.5)
    fig.text(0.02, 0.94, 'NIFTY + BANKNIFTY · Daily 2015-2026 · How often did a lone indicator signal work?', color=TXT, fontsize=12.5, fontweight='bold')
    fig.text(0.02, 0.03, 'Same test for every signal: target 2 x ATR(14) vs stop 2 x ATR(14) from the signal close, 60 bars max. Education only.', color=GREY, fontsize=9.5)
    fig.savefig(os.path.join(HERE, 'chart_signal_stats.png'), facecolor=BG); plt.close(fig)
    return {k: (res[k], round(v, 1)) for k, v in zip(keys, vals)}

# ---------------------------------------------------------------- gallery
GALLERY = []
def gdiv(name, t1, t2, side, k=5, pre=40, post=35):
    lab = 'RSI divergence'
    fn = f'RSIdiv_{name.split("_")[-1]}_{SYM(name)}_{t2[:10].replace("-", "")}.png'
    res = div_chart(name, t1, t2, side, os.path.join(GAL, fn), k=k, pre=pre, post=post)
    kind = 'तेजीचे (Bullish)' if side > 0 else 'मंदीचे (Bearish)'
    if res == 'held': cap = f'{SYM(name)} · {kind} RSI डायव्हर्जन्स · स्विंग पक्का झाल्यावर भाव 2 ATR पुढे गेला'
    else: cap = f'{SYM(name)} · {kind} RSI डायव्हर्जन्स · भावाने टोक मोडले, संकेत फसला (Failed)'
    GALLERY.append(dict(file=fn, label=lab, tf=tfname(name), date=t2[:10], outcome=res, caption_mr=cap))

def g_macd(name, t, pre=60, post=40):
    D = load(name); p = pos(D, t); a, b = p - pre, p + post; d = win(D, a, b)
    m, s, h = macd(D.close); m, s, h = m.iloc[a:b], s.iloc[a:b], h.iloc[a:b]; side = 1 if m.iloc[pre] > 0 else -1
    fig, ax, (am,) = newfig(f'{SYM(name)} · {tfname(name)} · MACD crosses the zero line with a range break', ['MACD (12, 26, 9)'])
    candles(ax, d); xt(am, d); yfit(ax, d, pad=0.1)
    am.bar(range(len(d)), h.values, color=[UP if v >= 0 else DN for v in h.values], alpha=0.5, width=0.7)
    am.plot(range(len(d)), m.values, color=CYAN, lw=1.4); am.plot(range(len(d)), s.values, color=GOLD, lw=1.1); am.axhline(0, color=TXT, lw=0.9)
    lvl = (D.high if side > 0 else D.low).rolling(20).max().shift(1).iloc[a + pre] if side > 0 else D.low.rolling(20).min().shift(1).iloc[a + pre]
    hline(ax, lvl, pre - 22, pre + 3, GOLD, '--', 1.3)
    am.scatter([pre], [m.iloc[pre]], s=60, color=GOLD, zorder=7)
    o, j = outcome(D, p, side)
    A = Auto(fig, ax, d); circle(ax, pre, d.close.iloc[pre])
    A.tag('Close beyond 20-bar range + MACD over 0' if side > 0 else 'Close below 20-bar range + MACD under 0', (pre, d.close.iloc[pre]), prefer='up' if side > 0 else 'down')
    if j and j - a < len(d):
        jj = j - a; held = o == 'held'; yv = d.high.iloc[jj] if (held == (side > 0)) else d.low.iloc[jj]
        A.tag('Follow-through' if held else 'Signal failed', (jj, yv), prefer='up' if yv == d.high.iloc[jj] else 'down', color=UP if held else DN)
    fn = f'MACD_{name.split("_")[-1]}_{SYM(name)}_{t.replace("-", "")}.png'; save(fig, os.path.join(GAL, fn))
    cap = f'{SYM(name)} · MACD शून्य रेषा (Zero line) + रेंज ब्रेक · ' + ('भाव 2 ATR पुढे गेला' if o == 'held' else 'ब्रेक टिकला नाही, भाव उलट 2 ATR गेला')
    GALLERY.append(dict(file=fn, label='MACD zero line', tf=tfname(name), date=t, outcome=o, caption_mr=cap))

def g_bb(name, t, side, pre=70, post=35):
    D = load(name); p = pos(D, t); a, b = p - pre, p + post; d = win(D, a, b)
    mid, ub, lb = boll(D.close); mid, ub, lb = mid.iloc[a:b], ub.iloc[a:b], lb.iloc[a:b]
    fig, ax, _ = newfig(f'{SYM(name)} · {tfname(name)} · Bollinger squeeze, then a close outside the band')
    candles(ax, d); xt(ax, d); yfit(ax, d, [ub.values, lb.values], 0.06)
    x = range(len(d)); ax.plot(x, ub.values, color=GREY, lw=1.1); ax.plot(x, lb.values, color=GREY, lw=1.1); ax.plot(x, mid.values, color=BLUE, lw=1.0, ls='--')
    ax.fill_between(x, lb.values, ub.values, color=GREY, alpha=0.07)
    bw = (ub - lb).values; isq = int(np.nanargmin(bw[max(0, pre - 30):pre])) + max(0, pre - 30)
    A = Auto(fig, ax, d); circle(ax, pre, d.close.iloc[pre])
    A.tag('Squeeze', (isq, ub.iloc[isq]), prefer='up', color=GREY)
    A.tag('Close outside band', (pre, d.close.iloc[pre]), prefer='up' if side > 0 else 'down')
    o, j = outcome(D, p, side)
    if j and j - a < len(d):
        jj = j - a; held = o == 'held'; yv = d.high.iloc[jj] if (held == (side > 0)) else d.low.iloc[jj]
        A.tag('Follow-through' if held else 'Break failed', (jj, yv), prefer='up' if yv == d.high.iloc[jj] else 'down', color=UP if held else DN)
    fn = f'BB_{name.split("_")[-1]}_{SYM(name)}_{t.replace("-", "")}.png'; save(fig, os.path.join(GAL, fn))
    cap = f'{SYM(name)} · बँड आकुंचन (Squeeze) नंतर बँडबाहेर क्लोज · ' + ('भाव 2 ATR पुढे गेला' if o == 'held' else 'ब्रेक फसला, भाव परत आत आला')
    GALLERY.append(dict(file=fn, label='Bollinger squeeze', tf=tfname(name), date=t, outcome=o, caption_mr=cap))

def g_stoch(name, t, pre=60, post=35):
    D = load(name); p = pos(D, t); a, b = p - pre, p + post; d = win(D, a, b)
    k, dd = stoch(D); k, dd = k.iloc[a:b], dd.iloc[a:b]; s50 = sma(D.close, 50).iloc[a:b]
    fig, ax, (asx,) = newfig(f'{SYM(name)} · {tfname(name)} · Stochastic leaves oversold in an uptrend', ['Stochastic (14, 3, 3)'])
    candles(ax, d); xt(asx, d); yfit(ax, d, [s50.values], 0.08); ax.plot(range(len(d)), s50.values, color=PURP, lw=1.5)
    asx.plot(range(len(d)), k.values, color=CYAN, lw=1.3); asx.plot(range(len(d)), dd.values, color=GOLD, lw=1.1)
    for v in (20, 80): asx.axhline(v, color=GREY, ls='--', lw=0.8)
    asx.set_ylim(-5, 105); asx.set_yticks([20, 80]); asx.scatter([pre], [k.iloc[pre]], s=50, color=GOLD, zorder=7)
    legend(ax, [('50 SMA', PURP, '-')], loc='upper left')
    A = Auto(fig, ax, d); circle(ax, pre, d.low.iloc[pre]); A.tag('%K crosses up out of 20', (pre, d.low.iloc[pre]), prefer='down')
    o, j = outcome(D, p, 1)
    if j and j - a < len(d):
        jj = j - a; held = o == 'held'; yv = d.high.iloc[jj] if held else d.low.iloc[jj]
        A.tag('Follow-through' if held else 'Signal failed', (jj, yv), prefer='up' if held else 'down', color=UP if held else DN)
    fn = f'STOCH_{name.split("_")[-1]}_{SYM(name)}_{t.replace("-", "")}.png'; save(fig, os.path.join(GAL, fn))
    cap = f'{SYM(name)} · स्टोकॅस्टिक ओव्हरसोल्डमधून बाहेर, 50 SMA वरचा कल · ' + ('भाव 2 ATR वर गेला' if o == 'held' else 'संकेत फसला, भाव 2 ATR खाली गेला')
    GALLERY.append(dict(file=fn, label='Stochastic', tf=tfname(name), date=t, outcome=o, caption_mr=cap))

def gallery():
    for f in os.listdir(GAL):
        if f.endswith('.png'): os.remove(os.path.join(GAL, f))
    gdiv('NIFTY_D', '2019-08-05', '2019-08-23', 1)
    gdiv('BANKNIFTY_D', '2016-02-12', '2016-02-29', 1)
    gdiv('NIFTY_D', '2020-01-02', '2020-01-20', -1)
    gdiv('BANKNIFTY_D', '2019-04-01', '2019-04-18', -1)
    gdiv('BANKNIFTY_1H', '2026-08-17 10:15', '2026-08-19 09:15', 1)
    gdiv('NIFTY_15M', '2026-09-21 13:45', '2026-09-22 09:15', -1)
    gdiv('BANKNIFTY_W', '2024-07-05', '2024-09-27', -1, k=3, pre=40, post=30)
    gdiv('NIFTY_D', '2016-06-07', '2016-07-15', -1)
    gdiv('NIFTY_D', '2026-01-21', '2026-02-01', 1)
    gdiv('NIFTY_15M', '2026-09-24 10:15', '2026-09-25 09:15', 1)
    g_macd('NIFTY_D', '2020-10-06'); g_macd('BANKNIFTY_D', '2023-11-29'); g_macd('BANKNIFTY_D', '2024-02-21')
    g_bb('BANKNIFTY_D', '2017-04-25', 1); g_bb('NIFTY_D', '2023-06-28', 1); g_bb('NIFTY_D', '2024-07-26', 1)
    g_stoch('NIFTY_D', '2024-03-21'); g_stoch('BANKNIFTY_D', '2019-12-12')
    write_manifest(os.path.join(GAL, 'manifest.json'), GALLERY)
    for g in GALLERY: print(g['file'], g['outcome'])

ALL = dict(ma_stack=chart_ma_stack, ma_whipsaw=chart_ma_whipsaw, vwap=chart_vwap, rsi_trap=chart_rsi_trap, macd=chart_macd, adx=chart_adx, bb=chart_bb,
           stoch=chart_stoch, regime=chart_regime, families=chart_families, confluence=chart_confluence, stats=chart_signal_stats,
           div_bull=lambda: div_chart('BANKNIFTY_D', '2019-08-05', '2019-08-23', 1, os.path.join(HERE, 'chart_rsi_bull_div.png')),
           div_bear=lambda: div_chart('NIFTY_D', '2020-01-02', '2020-01-20', -1, os.path.join(HERE, 'chart_rsi_bear_div.png')),
           div_fail=lambda: div_chart('BANKNIFTY_D', '2020-12-17', '2021-01-21', -1, os.path.join(HERE, 'chart_rsi_div_failed.png'), title='BANKNIFTY · Daily · Bearish RSI divergence that failed in a strong trend'),
           gallery=gallery)
if __name__ == '__main__':
    for n in (sys.argv[1:] or list(ALL)):
        print(n, ALL[n]())
