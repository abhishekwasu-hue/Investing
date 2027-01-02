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
    GALLERY.append(dict(file=fn, label='MACD zero line', tf=tfname(name), date=t, outcome=o, caption_mr=cap, badge_mr='एंट्रीपेक्षा वर (Above entry)' if o == 'held' else 'एंट्रीपेक्षा खाली (Below entry)'))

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
    GALLERY.append(dict(file=fn, label='Bollinger squeeze', tf=tfname(name), date=t, outcome=o, caption_mr=cap, badge_mr='एंट्रीपेक्षा वर (Above entry)' if o == 'held' else 'एंट्रीपेक्षा खाली (Below entry)'))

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
    GALLERY.append(dict(file=fn, label='Stochastic', tf=tfname(name), date=t, outcome=o, caption_mr=cap, badge_mr='एंट्रीपेक्षा वर (Above entry)' if o == 'held' else 'एंट्रीपेक्षा खाली (Below entry)'))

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


# ======================================================================= v2 (agent C) =======================================================
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
import c_struct as CST
import re as _re
TFK = {'D': 'D', 'W': 'W', '1H': '1H', '15M': '15M', '5M': '5M'}
FACTS = {}

def div_chart_v2(name, dv, out, title=None, pre=40, post=35):
    D = load(name); R = rsi(D.close); p1, p2, side = dv['p1'], dv['p2'], dv['side']
    a, b = max(0, p1 - pre), min(len(D), p2 + post); d = win(D, a, b); r = R.iloc[a:b]; o = a
    i1, i2 = p1 - o, p2 - o; c = dv['known'] - o
    fig, ax, (ar,) = newfig(title or f'{SYM(name)} · {tfname(name)} · RSI {"bullish" if side > 0 else "bearish"} divergence (two consecutive pushes)', ['RSI (14)'], ratios=[2.6, 1])
    candles(ax, d); xt(ar, d); yfit(ax, d, pad=0.1); rsi_panel(ar, r); ar.set_xlim(ax.get_xlim())
    col = UP if side > 0 else DN
    py = d.low.values if side > 0 else d.high.values
    ax.plot([i1, i2], [py[i1], py[i2]], color=col, lw=2.2, zorder=6); ar.plot([i1, i2], [r.iloc[i1], r.iloc[i2]], color=col, lw=2.2, zorder=6)
    for i in (i1, i2): ar.scatter([i], [r.iloc[i]], s=30, color=col, zorder=7)
    res, j = CST.div_result(D, dv)
    A = Auto(fig, ax, d)
    eq = dv['equal']
    w1 = ('Equal low' if eq else 'Lower low') if side > 0 else ('Equal high' if eq else 'Higher high')
    w2 = 'RSI higher' if side > 0 else 'RSI lower'
    A.tag(f'Push 2: {w1}', (i2, py[i2]), prefer='down' if side > 0 else 'up', color=col)
    ar.annotate(f'{w2} at push 2', (i2, r.iloc[i2]), (min(len(d) - 1, i2 + 6), 82 if side < 0 else 22), color=col, fontsize=FS, fontweight='bold', ha='left', va='center',
                arrowprops=dict(arrowstyle='-', color=col, lw=0.9), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=col, lw=0.9), zorder=12)
    if c < len(d):
        circle(ax, c, d.close.iloc[c]); A.tag('Push 2 confirmed', (c, d.close.iloc[c]), prefer='up' if side > 0 else 'down')
    if res and j - o < len(d):
        jj = j - o; yv = d.close.iloc[jj] if res == 'turned' else (d.high.iloc[jj] if side < 0 else d.low.iloc[jj])
        A.tag('Structure turned' if res == 'turned' else 'Price went beyond push 2', (jj, yv), prefer='down' if (res == 'turned') == (side < 0) else 'up',
              color=UP if res == 'turned' else DN)
    save(fig, out); return res

def scan_divs(names=('NIFTY_D', 'BANKNIFTY_D', 'NIFTY_W', 'BANKNIFTY_W', 'BANKNIFTY_1H', 'NIFTY_15M', 'BANKNIFTY_15M')):
    out = []
    for n in names:
        D = load(n); R = rsi(D.close)
        for dv in CST.rsi_divergences(D, R):
            if dv['p1'] < 30: continue          # RSI warm-up
            res, j = CST.div_result(D, dv)
            if res: dv.update(name=n, res=res, j=j); out.append(dv)
    return out

def chart_adx():
    D = load('BANKNIFTY_D'); a, b = pos(D, '2020-07-01'), pos(D, '2021-01-29'); d = win(D, a, b)
    pdi, mdi, ax_ = adx(D); pdi, mdi, ax_ = pdi.iloc[a:b], mdi.iloc[a:b], ax_.iloc[a:b]
    fig, ax, (aa,) = newfig('BANKNIFTY · Daily · ADX / DMI: ADX = strength, the DMI lines = side', ['ADX / DMI (14)'])
    candles(ax, d); xt(aa, d); yfit(ax, d, pad=0.08)
    aa.plot(range(len(d)), ax_.values, color=WHITE, lw=1.8); aa.plot(range(len(d)), pdi.values, color=UP, lw=1.2); aa.plot(range(len(d)), mdi.values, color=DN, lw=1.2)
    aa.set_ylim(0, max(60, ax_.max() + 5)); aa.set_yticks([])
    legend(aa, [('ADX', WHITE, '-'), ('+DI', UP, '-'), ('-DI', DN, '-')], loc='upper right', fs=8.5)
    A = Auto(fig, ax, d)
    cross = [i for i in range(1, len(d)) if pdi.iloc[i - 1] <= mdi.iloc[i - 1] and pdi.iloc[i] > mdi.iloc[i]]
    if cross:
        i = cross[0]; circle(ax, i, d.close.iloc[i]); aa.scatter([i], [pdi.iloc[i]], s=50, color=GOLD, zorder=7)
        A.tag('+DI crosses above -DI: the official buy signal', (i, d.low.iloc[i]), prefer='down')
    rise = [i for i in range(5, len(d)) if all(ax_.iloc[i - q] > ax_.iloc[i - q - 1] for q in range(5)) and pdi.iloc[i] > mdi.iloc[i]]
    if rise:
        i = rise[len(rise) // 2]; A.tag('ADX rising, +DI on top: trend strengthening', (i, d.high.iloc[i]), prefer='up')
    save(fig, os.path.join(HERE, 'chart_adx.png'))

def chart_bb():
    D = load('BANKNIFTY_D'); a, b = pos(D, '2017-01-02'), pos(D, '2017-06-15'); d = win(D, a, b)
    mid, ub, lb = CST.boll_ema(D.close); mid, ub, lb = mid.iloc[a:b], ub.iloc[a:b], lb.iloc[a:b]; bw = ((ub - lb) / mid * 100)
    fig, ax, (ab,) = newfig('BANKNIFTY · Daily · Bollinger Bands around an EMA: squeeze, then a close outside', ['Band width %'])
    candles(ax, d); xt(ab, d); yfit(ax, d, [ub.dropna().values, lb.dropna().values], 0.05)
    x = range(len(d)); ax.plot(x, ub.values, color=GREY, lw=1.1); ax.plot(x, lb.values, color=GREY, lw=1.1); ax.plot(x, mid.values, color=BLUE, lw=1.1, ls='--')
    ax.fill_between(x, lb.values, ub.values, color=GREY, alpha=0.07)
    ab.plot(x, bw.values, color=GOLD, lw=1.4); ab.set_yticks([])
    i_sq = int(np.nanargmin(bw.values[:60])); ab.scatter([i_sq], [bw.iloc[i_sq]], s=50, color=GOLD, zorder=6)
    ab.annotate('Squeeze: narrowest bands', (i_sq, bw.iloc[i_sq]), (i_sq + 14, bw.max() * 0.85), color=GOLD, fontsize=FS, fontweight='bold',
                arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.9), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD, lw=0.9))
    br = next(i for i in range(i_sq, len(d)) if d.close.iloc[i] > ub.iloc[i])
    A = Auto(fig, ax, d); circle(ax, br, d.close.iloc[br]); A.tag('First close above upper band', (br, d.high.iloc[br]), prefer='up')
    ex = next((i for i in range(br + 1, len(d)) if d.close.iloc[i] < mid.iloc[i]), None)
    if ex: circle(ax, ex, d.close.iloc[ex], color=DN); A.tag('Close back through the middle EMA: trend end (book)', (ex, d.low.iloc[ex]), prefer='down', color=DN)
    legend(ax, [('Upper / lower band (2 SD)', GREY, '-'), ('20 EMA (middle)', BLUE, '--')], loc='upper left')
    save(fig, os.path.join(HERE, 'chart_bb.png')); return d.index[br].date()

def stoch_signals(D):
    k, dd = stoch(D); out = []; armed = False
    for i in range(1, len(D)):
        if k.iloc[i - 1] < 20 and k.iloc[i - 1] <= dd.iloc[i - 1] and k.iloc[i] > dd.iloc[i]: armed = True
        if armed and k.iloc[i - 1] <= 20 < k.iloc[i]: out.append(i); armed = False
    return out, k, dd

def stoch_exit(D, i, k, dd):
    for j in range(i + 1, len(D)):
        if k.iloc[j] < 20: return j
        if k.iloc[j - 1] >= 80 > k.iloc[j]: return j
    return None

def chart_stoch():
    for name in ('BANKNIFTY_D', 'NIFTY_15M', 'BANKNIFTY_1H'):
        D = load(name); stt = CST.market_state(D, name.split('_')[-1]); sig, k, dd = stoch_signals(D)
        pick = next((i for i in sig if i > 60 and stt[i] == 'RANGE' and stoch_exit(D, i, k, dd)), None)
        if pick is not None: break
    a, b = max(0, pick - 70), pick + 40; d = win(D, a, b); kk, dk = k.iloc[a:b], dd.iloc[a:b]
    FACTS['stoch_concept'] = dict(name=name)
    fig, ax, (asx,) = newfig(f'{SYM(name)} · {tfname(name)} · Stochastic (14, 3, 3) in a range: buy when it LEAVES oversold', ['Stochastic %K / %D'])
    candles(ax, d); xt(asx, d); yfit(ax, d, pad=0.08)
    for i in range(len(d)):
        if stt[a + i] == 'RANGE': ax.axvspan(i - 0.5, i + 0.5, color=GREY, alpha=0.08, zorder=0, lw=0)
    asx.plot(range(len(d)), kk.values, color=CYAN, lw=1.3); asx.plot(range(len(d)), dk.values, color=GOLD, lw=1.1)
    for v in (20, 80): asx.axhline(v, color=GREY, ls='--', lw=0.8)
    asx.set_ylim(-5, 105); asx.set_yticks([20, 80])
    A = Auto(fig, ax, d); i = pick - a
    circle(ax, i, d.low.iloc[i]); asx.scatter([i], [kk.iloc[i]], s=50, color=GOLD, zorder=7)
    A.tag('%K leaves 20 after crossing %D', (i, d.low.iloc[i]), prefer='down')
    note(ax, 'Grey = range by price structure (no HH + HL or LH + LL)', x=0.012, y=0.92, va='top', color=GREY, ec=GREY)
    save(fig, os.path.join(HERE, 'chart_stoch.png')); return str(d.index[i].date())

def chart_regime():
    D = load('NIFTY_D'); a, b = pos(D, '2022-01-03'), pos(D, '2023-12-29'); d = win(D, a, b)
    stt = CST.market_state(D, 'D')[a:b]
    fig, ax, _ = newfig('NIFTY · Daily · Market state from price structure (Dow: HH + HL / LH + LL / range)')
    candles(ax, d, lw=0.7, w=0.6); xt(ax, d); yfit(ax, d, pad=0.05)
    colmap = {'UP': UP, 'DOWN': DN, 'RANGE': GREY}
    for i, sv in enumerate(stt):
        if sv: ax.axvspan(i - 0.5, i + 0.5, color=colmap[sv], alpha=0.10 if sv != 'RANGE' else 0.13, zorder=0, lw=0)
    n = len(stt); up = sum(x == 'UP' for x in stt) / n * 100; dn = sum(x == 'DOWN' for x in stt) / n * 100; rg = sum(x == 'RANGE' for x in stt) / n * 100
    note(ax, 'Up: higher highs + higher lows', x=0.012, y=0.92, color=UP, ec=UP, va='top')
    note(ax, 'Down: lower highs + lower lows', x=0.012, y=0.82, color=DN, ec=DN, va='top')
    note(ax, 'Range: four new swings without a decision', x=0.012, y=0.72, color=GREY, ec=GREY, va='top')
    note(ax, f'Up bars: {up:.0f}%   Down bars: {dn:.0f}%   Range bars: {rg:.0f}%', x=0.988, y=0.04, ha='right', color=GOLD, ec=GOLD)
    save(fig, os.path.join(HERE, 'chart_regime.png')); FACTS['regime'] = dict(up=round(up), down=round(dn), range=round(rg)); return up, dn, rg

def chart_macd():
    D = load('NIFTY_D'); a, b = pos(D, '2020-06-15'), pos(D, '2020-12-10'); d = win(D, a, b)
    m, s, h = macd(D.close); m, s, h = m.iloc[a:b], s.iloc[a:b], h.iloc[a:b]
    fig, ax, (am,) = newfig('NIFTY · Daily · MACD (12, 26, 9): crosses above zero are the better buy crosses', ['MACD'])
    candles(ax, d); xt(am, d); yfit(ax, d, pad=0.08)
    am.bar(range(len(d)), h.values, color=[UP if v >= 0 else DN for v in h.values], alpha=0.55, width=0.7)
    am.plot(range(len(d)), m.values, color=CYAN, lw=1.4); am.plot(range(len(d)), s.values, color=GOLD, lw=1.2); am.axhline(0, color=TXT, lw=0.9)
    cr = [i for i in range(1, len(d)) if m.iloc[i - 1] <= s.iloc[i - 1] and m.iloc[i] > s.iloc[i]]
    for i in cr:
        col = UP if m.iloc[i] > 0 else GREY; am.scatter([i], [m.iloc[i]], s=60, color=col, zorder=7, edgecolors=BG)
    A = Auto(fig, ax, d)
    ab = [i for i in cr if m.iloc[i] > 0]
    if ab: circle(ax, ab[0], d.close.iloc[ab[0]]); A.tag('Buy cross above zero', (ab[0], d.low.iloc[ab[0]]), prefer='down')
    hm = h.values; sh = next((i for i in range(len(d) - 1, 3, -1) if hm[i] > 0 and hm[i] < hm[i - 1] < hm[i - 2] < hm[i - 3]), None)
    if sh: am.annotate('Histogram shrinking = convergence', (sh, hm[sh]), (sh - 30, m.max() * 0.85), color=GOLD, fontsize=FS, fontweight='bold', ha='center',
                       arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.9), bbox=dict(boxstyle='round,pad=0.25', fc=BG, ec=GOLD, lw=0.9))
    legend(am, [('MACD line', CYAN, '-'), ('Signal line', GOLD, '-'), ('Cross above 0', UP, ':'), ('Cross below 0', GREY, ':')], loc='lower right', fs=8.5)
    save(fig, os.path.join(HERE, 'chart_macd.png'))

def chart_signal_stats():
    """Owner default (B): our own lone-signal test is dropped; the stored comparison is shown (KB K10.2, parsed from the KB)."""
    kb = open('/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/KB.md', encoding='utf8').read()
    m = _re.search(r'Bulkowski \((\d+) stocks, ([\d,]+) नमुने\): फक्त bull market मधला bullish divergence index पेक्षा चांगला \(win (\d+)–(\d+)%; (\d{4}) पासून मोजल्यास (\d+)–(\d+)%\)', kb)
    st, smp, w1, w2, yr, w3, w4 = m.groups()
    FACTS['bulkowski'] = dict(stocks=int(st), samples=smp, win_lo=int(w1), win_hi=int(w2), since=int(yr), since_lo=int(w3), since_hi=int(w4))
    fig = plt.figure(figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG); ax = fig.add_axes([0.30, 0.18, 0.62, 0.62]); style(ax, right=False)
    keys = ['Bullish divergence in a bull market\n(full period)', f'Same, measured from {yr}']
    lo = [int(w1), int(w3)]; hi = [int(w2), int(w4)]
    for i, (a_, b_) in enumerate(zip(lo, hi)):
        y = 1 - i; ax.barh(y, b_ - a_, left=a_, color=GOLD if i == 0 else GREY, height=0.45)
        ax.text(b_ + 1, y, f'win {a_}-{b_}%', color=TXT, va='center', fontsize=12, fontweight='bold')
    ax.set_yticks([1, 0]); ax.set_yticklabels(keys, fontsize=11, color=TXT); ax.set_xlim(30, 70); ax.set_ylim(-0.7, 1.7)
    ax.axvline(50, color=TXT, ls='--', lw=1); ax.text(50.4, 1.55, 'coin flip = 50%', color=TXT, fontsize=10)
    fig.text(0.02, 0.92, 'Stored research figure (practitioner dataset, US stocks): RSI divergence on its own is weak evidence', color=TXT, fontsize=12.5, fontweight='bold')
    fig.text(0.02, 0.86, f'{st} stocks, {smp} samples. Only bullish divergence in a bull market beat the index. Other divergences: weaker.', color=GREY, fontsize=10.5)
    fig.text(0.02, 0.05, '"Fails more often than it works." Our own NIFTY signal test is not shown (owner default B).', color=GOLD, fontsize=10.5, fontweight='bold')
    fig.savefig(os.path.join(HERE, 'chart_signal_stats.png'), facecolor=BG); plt.close(fig)
    return FACTS['bulkowski']

def book_result(D, i, side, exit_i):
    if exit_i is None: return None
    return 'held' if (D.close.iloc[exit_i] - D.close.iloc[i]) * side > 0 else 'failed'

def g_macd_v2(name, i, pre=60, post=40):
    D = load(name); p = i; a, b = max(0, p - pre), min(len(D), p + post); d = win(D, a, b)
    m, s, h = macd(D.close); side = 1
    ex = next((j for j in range(p + 1, len(D)) if m.iloc[j - 1] >= s.iloc[j - 1] and m.iloc[j] < s.iloc[j]), None)
    o = book_result(D, p, side, ex)
    mm, ss, hh = m.iloc[a:b], s.iloc[a:b], h.iloc[a:b]
    fig, ax, (am,) = newfig(f'{SYM(name)} · {tfname(name)} · MACD crosses up through zero as price breaks resistance', ['MACD (12, 26, 9)'])
    candles(ax, d); xt(am, d); yfit(ax, d, pad=0.1)
    am.bar(range(len(d)), hh.values, color=[UP if v >= 0 else DN for v in hh.values], alpha=0.5, width=0.7)
    am.plot(range(len(d)), mm.values, color=CYAN, lw=1.4); am.plot(range(len(d)), ss.values, color=GOLD, lw=1.1); am.axhline(0, color=TXT, lw=0.9)
    ph, _ = CST.fractal_pivots(D); res = max([q for q in ph if q + CST.PIVOT_K < p], default=None)
    if res is not None: hline(ax, D.high.iloc[res], max(0, res - a), p - a + 3, GOLD, '--', 1.3)
    am.scatter([p - a], [mm.iloc[p - a]], s=60, color=GOLD, zorder=7)
    A = Auto(fig, ax, d); circle(ax, p - a, d.close.iloc[p - a])
    A.tag('Close above the last swing high + MACD through 0', (p - a, d.close.iloc[p - a]), prefer='up')
    if ex is not None and ex - a < len(d):
        jj = ex - a; A.tag('Book exit: MACD crosses back under signal', (jj, d.close.iloc[jj]), prefer='down', color=UP if o == 'held' else DN)
    t = str(D.index[p].date()); fn = f'MACD_{name.split("_")[-1]}_{SYM(name)}_{t.replace("-", "")}.png'; save(fig, os.path.join(GAL, fn))
    cap = f'{SYM(name)} · MACD शून्यरेषेतून वर + रेझिस्टन्स ब्रेक · पुस्तकाच्या बाहेर पडण्याच्या नियमाने (MACD सिग्नल रेषेखाली) ' + ('भाव एंट्रीपेक्षा वर' if o == 'held' else 'भाव एंट्रीपेक्षा खाली')
    GALLERY.append(dict(file=fn, label='MACD zero line', tf=tfname(name), date=t, outcome=o, caption_mr=cap, badge_mr='एंट्रीपेक्षा वर (Above entry)' if o == 'held' else 'एंट्रीपेक्षा खाली (Below entry)'))

def g_bb_v2(name, i, pre=70, post=35):
    D = load(name); p = i; a, b = max(0, p - pre), min(len(D), p + post); d = win(D, a, b)
    mid, ub, lb = CST.boll_ema(D.close)
    ex = next((j for j in range(p + 1, len(D)) if D.close.iloc[j] < mid.iloc[j]), None); o = book_result(D, p, 1, ex)
    m_, u_, l_ = mid.iloc[a:b], ub.iloc[a:b], lb.iloc[a:b]
    fig, ax, _ = newfig(f'{SYM(name)} · {tfname(name)} · Bollinger squeeze, then a close outside the band')
    candles(ax, d); xt(ax, d); yfit(ax, d, [u_.values, l_.values], 0.06)
    x = range(len(d)); ax.plot(x, u_.values, color=GREY, lw=1.1); ax.plot(x, l_.values, color=GREY, lw=1.1); ax.plot(x, m_.values, color=BLUE, lw=1.0, ls='--')
    ax.fill_between(x, l_.values, u_.values, color=GREY, alpha=0.07)
    A = Auto(fig, ax, d); circle(ax, p - a, d.close.iloc[p - a]); A.tag('Close outside band', (p - a, d.close.iloc[p - a]), prefer='up')
    if ex is not None and ex - a < len(d):
        jj = ex - a; A.tag('Book exit: close back through middle EMA', (jj, d.close.iloc[jj]), prefer='down', color=UP if o == 'held' else DN)
    legend(ax, [('Bands', GREY, '-'), ('Middle EMA', BLUE, '--')], loc='upper left')
    t = str(D.index[p].date()); fn = f'BB_{name.split("_")[-1]}_{SYM(name)}_{t.replace("-", "")}.png'; save(fig, os.path.join(GAL, fn))
    cap = f'{SYM(name)} · बँड आकुंचन (Squeeze) नंतर बँडबाहेर क्लोज · मधल्या EMA खाली क्लोज (पुस्तकाचा नियम) झाला तेव्हा ' + ('भाव एंट्रीपेक्षा वर' if o == 'held' else 'भाव एंट्रीपेक्षा खाली')
    GALLERY.append(dict(file=fn, label='Bollinger squeeze', tf=tfname(name), date=t, outcome=o, caption_mr=cap, badge_mr='एंट्रीपेक्षा वर (Above entry)' if o == 'held' else 'एंट्रीपेक्षा खाली (Below entry)'))

def g_stoch_v2(name, i, pre=60, post=35):
    D = load(name); p = i; a, b = max(0, p - pre), min(len(D), p + post); d = win(D, a, b)
    sig, k, dd = stoch_signals(D); ex = stoch_exit(D, p, k, dd); o = book_result(D, p, 1, ex)
    stt = CST.market_state(D, name.split('_')[-1])
    fig, ax, (asx,) = newfig(f'{SYM(name)} · {tfname(name)} · Stochastic leaves oversold in a range', ['Stochastic (14, 3, 3)'])
    candles(ax, d); xt(asx, d); yfit(ax, d, pad=0.08)
    for q in range(len(d)):
        if stt[a + q] == 'RANGE': ax.axvspan(q - 0.5, q + 0.5, color=GREY, alpha=0.08, zorder=0, lw=0)
    asx.plot(range(len(d)), k.iloc[a:b].values, color=CYAN, lw=1.3); asx.plot(range(len(d)), dd.iloc[a:b].values, color=GOLD, lw=1.1)
    for v in (20, 80): asx.axhline(v, color=GREY, ls='--', lw=0.8)
    asx.set_ylim(-5, 105); asx.set_yticks([20, 80]); asx.scatter([p - a], [k.iloc[p]], s=50, color=GOLD, zorder=7)
    A = Auto(fig, ax, d); circle(ax, p - a, d.low.iloc[p - a]); A.tag('%K leaves 20', (p - a, d.low.iloc[p - a]), prefer='down')
    if ex is not None and ex - a < len(d):
        jj = ex - a; A.tag('Book exit: leaves 80, or back under 20', (jj, d.close.iloc[jj]), prefer='up', color=UP if o == 'held' else DN)
    t = str(D.index[p].date()); fn = f'STOCH_{name.split("_")[-1]}_{SYM(name)}_{t.replace("-", "")}.png'; save(fig, os.path.join(GAL, fn))
    cap = f'{SYM(name)} · रेंजमध्ये स्टोकॅस्टिक ओव्हरसोल्डमधून बाहेर (पुस्तक: रेंजमध्ये ऑसिलेटर) · पुस्तकाच्या बाहेर पडण्याच्या नियमाने ' + ('भाव एंट्रीपेक्षा वर' if o == 'held' else 'भाव एंट्रीपेक्षा खाली')
    GALLERY.append(dict(file=fn, label='Stochastic', tf=tfname(name), date=t, outcome=o, caption_mr=cap, badge_mr='एंट्रीपेक्षा वर (Above entry)' if o == 'held' else 'एंट्रीपेक्षा खाली (Below entry)'))

def gallery():
    for f in os.listdir(GAL):
        if f.endswith('.png'): os.remove(os.path.join(GAL, f))
    DV = scan_divs(); FACTS['div_scan'] = dict(n=len(DV), turned=sum(x['res'] == 'turned' for x in DV), overrun=sum(x['res'] == 'overrun' for x in DV))
    byn = {}
    for x in DV: byn.setdefault(x['name'], []).append(x)
    for n_ in byn: byn[n_] = byn[n_][::-1]                      # most recent first
    DVr = [x for grp in __import__('itertools').zip_longest(*byn.values()) for x in grp if x is not None]
    picked = []; seen = set(); used_n = {}
    for want in [(1, 'turned'), (-1, 'turned'), (1, 'overrun'), (-1, 'overrun')] * 3:
        for dv in sorted(DVr, key=lambda x: used_n.get(x['name'], 0)):
            key = (dv['name'], dv['side'], dv['res'])
            if (dv['side'], dv['res']) == want and key not in seen and dv not in picked and dv['p1'] > 60:
                picked.append(dv); seen.add(key); used_n[dv['name']] = used_n.get(dv['name'], 0) + 1; break
        if len(picked) >= 10: break
    for dv in picked:
        n = dv['name']; t2 = str(load(n).index[dv['p2']])[:16]
        fn = f'RSIdiv_{n.split("_")[-1]}_{SYM(n)}_{t2[:10].replace("-", "")}.png'
        div_chart_v2(n, dv, os.path.join(GAL, fn))
        kind = 'तेजीचे (Bullish)' if dv['side'] > 0 else 'मंदीचे (Bearish)'
        cap = f'{SYM(n)} · {kind} RSI डायव्हर्जन्स (लागोपाठचे दोन पुश) · ' + ('नंतर भावाने दोन पुशमधील टोक बंदाने तोडले: रचना वळली' if dv['res'] == 'turned' else 'नंतर भाव पुश 2 च्या पलीकडे गेला: डायव्हर्जन्सने चाल थांबली नाही')
        GALLERY.append(dict(file=fn, label='RSI divergence', tf=tfname(n), date=t2[:10], outcome='held' if dv['res'] == 'turned' else 'failed', caption_mr=cap,
                            badge_mr='रचना वळली (Turned)' if dv['res'] == 'turned' else 'पुढे गेला (Overrun)'))
    # MACD: lines cross up through zero on the same bar as a close above the last confirmed swing high (TS 1.9 strong confirmation)
    mac = []
    for n in ('NIFTY_D', 'BANKNIFTY_D'):
        D = load(n); m, s_, h_ = macd(D.close); ph, _ = CST.fractal_pivots(D)
        for i in range(210, len(D) - 40):
            if m.iloc[i - 1] <= 0 < m.iloc[i] and m.iloc[i] > s_.iloc[i]:
                res = max([q for q in ph if q + CST.PIVOT_K < i], default=None)
                if res is not None and D.close.iloc[i] > D.high.iloc[res] and D.close.iloc[i - 1] <= D.high.iloc[res]: mac.append((n, i))
    for n, i in mac[::max(1, len(mac) // 3)][:3]: g_macd_v2(n, i)
    bbs = []
    for n in ('NIFTY_D', 'BANKNIFTY_D'):
        D = load(n); mid, ub, lb = CST.boll_ema(D.close); w = (ub - lb).values
        for i in range(60, len(D) - 40):
            if D.close.iloc[i] > ub.iloc[i] and D.close.iloc[i - 1] <= ub.iloc[i - 1]:
                tr = [q for q in range(i - 20, i - 3) if w[q] == np.nanmin(w[q - 3:q + 4])]
                if tr: bbs.append((n, i))
    for n, i in bbs[::max(1, len(bbs) // 3)][:3]: g_bb_v2(n, i)
    sts = []
    for n in ('BANKNIFTY_D', 'NIFTY_15M', 'BANKNIFTY_1H'):
        D = load(n); sig, k, dd = stoch_signals(D); stt = CST.market_state(D, n.split('_')[-1])
        sts += [(n, i) for i in sig if i > 60 and stt[i] == 'RANGE' and stoch_exit(D, i, k, dd)]
    for n, i in sts[1:3]: g_stoch_v2(n, i)
    write_manifest(os.path.join(GAL, 'manifest.json'), GALLERY)
    for g in GALLERY: print(g['file'], g['outcome'])
    FACTS['gallery'] = dict(n=len(GALLERY), held=sum(g['outcome'] == 'held' for g in GALLERY), failed=sum(g['outcome'] == 'failed' for g in GALLERY))

def concept_divs():
    DV = scan_divs(('BANKNIFTY_D', 'NIFTY_D'))
    bull = next(x for x in DV if x['side'] > 0 and x['res'] == 'turned' and x['p1'] > 300)
    bear = next(x for x in DV if x['side'] < 0 and x['res'] == 'turned' and x['p1'] > 300 and x['name'] != bull['name'])
    stt = {n: CST.market_state(load(n), 'D') for n in ('BANKNIFTY_D', 'NIFTY_D')}
    fail = next(x for x in DV if x['side'] < 0 and x['res'] == 'overrun' and stt[x['name']][x['p2']] == 'UP' and x['p1'] > 300)
    div_chart_v2(bull['name'], bull, os.path.join(HERE, 'chart_rsi_bull_div.png'))
    div_chart_v2(bear['name'], bear, os.path.join(HERE, 'chart_rsi_bear_div.png'))
    div_chart_v2(fail['name'], fail, os.path.join(HERE, 'chart_rsi_div_failed.png'), title=f'{SYM(fail["name"])} · Daily · Bearish RSI divergence in an uptrend that did not stop the move')
    def info(x):
        D = load(x['name']); R = rsi(D.close); lv = D.low if x['side'] > 0 else D.high
        return dict(sym=SYM(x['name']), p1=str(D.index[x['p1']].date()), p2=str(D.index[x['p2']].date()), px1=round(float(lv.iloc[x['p1']])), px2=round(float(lv.iloc[x['p2']])),
                    r1=round(float(R.iloc[x['p1']]), 1), r2=round(float(R.iloc[x['p2']]), 1), res=x['res'], equal=x['equal'])
    FACTS['concept_div'] = dict(bull=info(bull), bear=info(bear), fail=info(fail))
    return FACTS['concept_div']

def write_facts():
    ma = chart_ma_whipsaw(); FACTS['whipsaw'] = dict(start=str(ma[0]), end=str(ma[1]), crosses=ma[2])
    D = load('NIFTY_D'); R = rsi(D.close); rt = chart_rsi_trap()
    a, b = pos(D, str(rt[0])), pos(D, str(rt[1])) + 1; d = D.iloc[a:b]; r = R.iloc[a:b]
    FACTS['rsi_trap'] = dict(days_ob=int((r > 70).sum()), n=len(d), pct=round(float((d.close.iloc[-1] / d.close.iloc[0] - 1) * 100), 1))
    V = load('NIFTY_FUT_5M'); days = sorted(set(V.index.date)); sel = [days[3], days[4]]; vv = V[[x in sel for x in V.index.date]]; vw = vwap(vv)
    FACTS['vwap'] = [dict(day=str(dd), above_pct=round(float((vv.close > vw)[[x == dd for x in vv.index.date]].mean() * 100))) for dd in sel]
    FACTS['windows'] = dict(ma_stack=str(load('NIFTY_D').index[pos(load('NIFTY_D'), '2023-03-01')].year), macd=str(load('NIFTY_D').index[pos(load('NIFTY_D'), '2020-06-15')].year),
                           adx='2020-21', bb=str(load('BANKNIFTY_D').index[pos(load('BANKNIFTY_D'), '2017-01-02')].year), regime='2022-2023',
                           rsi_trap_year=str(D.index[a].year), whipsaw_bars=len(load('NIFTY_D').loc[ma[0]:ma[1]]))
    FACTS['pivot_k'] = CST.PIVOT_K
    sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib'); import c_kbfacts; FACTS['kb'] = c_kbfacts.kb_facts()
    import json as _j
    _j.dump(FACTS, open(os.path.join(HERE, 'facts_v2.json'), 'w'), indent=1, default=str)
ALL = dict(ma_stack=chart_ma_stack, vwap=chart_vwap, macd=chart_macd, adx=chart_adx, bb=chart_bb,
           stoch=chart_stoch, regime=chart_regime, families=chart_families, stats=chart_signal_stats, divs=concept_divs,
           gallery=gallery, facts=write_facts)
if __name__ == '__main__':
    for n in (sys.argv[1:] or list(ALL)):
        print(n, ALL[n]())
