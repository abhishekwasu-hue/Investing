"""Chapter 01 charts: market basics. Run: python3 make_ch01.py"""
from pa_common import *
from sd import zones
import json
OUTD = os.path.dirname(os.path.abspath(__file__)) + '/'
FS = 11
def S(fig, name): save_to(fig, OUTD + name)

# ---------- A. auction ladder (schematic) ----------
def auction():
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Price as an auction: market orders eat the resting orders', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    prices = np.arange(100, 110)
    asks = {105: 40, 106: 55, 107: 30, 108: 60, 109: 45}
    bids = {104: 50, 103: 35, 102: 60, 101: 40, 100: 55}
    for k, ax in enumerate(axs):
        ax.set_facecolor(BG)
        for p in prices:
            if p in asks:
                left = asks[p] if k == 0 else (0 if p in (105, 106) else asks[p])
                if k == 1 and p in (105, 106):
                    ax.barh(p, asks[p], color=DN, alpha=0.18, height=0.7, edgecolor=DN, ls='--')
                else:
                    ax.barh(p, asks[p], color=DN, alpha=0.85, height=0.7)
                ax.text(asks[p] + 2, p, f'sell {asks[p]}', color=TXT, fontsize=10, va='center')
            if p in bids:
                ax.barh(p, -bids[p], color=UP, alpha=0.85, height=0.7)
                ax.text(-bids[p] - 2, p, f'buy {bids[p]}', color=TXT, fontsize=10, va='center', ha='right')
        last = 104.5 if k == 0 else 106.5
        ax.axhline(last, color=GOLD, lw=1.6)
        ax.text(-78, last + 0.28, f'Last price {"104-105" if k==0 else "107"}', color=GOLD, fontsize=FS, fontweight='bold', ha='left')
        ax.set_xlim(-80, 80); ax.set_ylim(99.3, 109.7); ax.set_yticks(prices); style(ax); ax.yaxis.tick_left()
        ax.set_xticks([]); ax.set_ylabel('Price', color=TXT)
        ax.set_title(['Before: buyers and sellers wait (limit orders)', 'After: aggressive buyers took 105 and 106'][k], color=TXT, fontsize=11, loc='left')
    note(axs[1], -75, 108.0, 'Buy market orders: 95 lots', color=GOLD, fs=FS)
    axs[1].annotate('', xy=(-30, 106.6), xytext=(-30, 104.6), arrowprops=dict(arrowstyle='->', color=GOLD, lw=2))
    note(axs[0], -75, 108.0, 'Sell side (asks) above', color=DN, fs=10)
    note(axs[0], 6, 101.5, 'Buy side (bids) below', color=UP, fs=10)
    fig.subplots_adjust(left=0.06, right=0.98, top=0.86, bottom=0.05, wspace=0.18)
    S(fig, 'chart_auction.png')

# ---------- B. three market states (real NIFTY daily) ----------
def three_states():
    d = ld('NIFTY_D')
    segs = [('2023-03-20', '2023-09-20', 'Up: demand > supply', UP), ('2024-09-20', '2025-03-10', 'Down: supply > demand', DN), ('2025-06-20', '2025-10-15', 'Sideways: balance', GOLD)]
    fig, axs = plt.subplots(1, 3, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · Daily · three states of the auction', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    for ax, (a, b, t, col) in zip(axs, segs):
        x = d.loc[a:b]; ax.set_facecolor(BG); candles(ax, x, w=0.6, lw=0.8); ylim_for(ax, x, 0.08); style(ax); setx(ax, x, n=3, fmt='%b %y')
        ax.set_title(t, color=col, fontsize=11.5, fontweight='bold', loc='left')
        if col == GOLD:
            hi, lo = x.high.max(), x.low.min(); ax.axhspan(lo, hi, color=GOLD, alpha=0.08)
        else:
            ax.annotate('', xy=(len(x) - 3, x.close.iloc[-1]), xytext=(2, x.close.iloc[0]), arrowprops=dict(arrowstyle='->', color=col, lw=2.2, alpha=0.8))
        chg = x.close.iloc[-1] - x.close.iloc[0]
        note(ax, 0.04, 0.06 if col != DN else 0.06, f'{x.close.iloc[0]:,.0f} → {x.close.iloc[-1]:,.0f} ({chg:+,.0f})', color=col, fs=10, transform=ax.transAxes)
    fig.subplots_adjust(left=0.02, right=0.94, top=0.86, bottom=0.08, wspace=0.32)
    S(fig, 'chart_three_states.png')

# ---------- C. big order filled in pieces (schematic) ----------
def big_orders():
    fig, ax = newfig('Schematic · A big buyer fills in pieces, the rest stays unfilled')
    y = [120, 112, 104, 98, 92, 88, 90, 89, 91, 90, 89, 90, 100, 112, 124, 133, 138, 132, 124, 114, 100, 93, 103, 116, 128]
    x = np.arange(len(y)); ax.plot(x, y, color=TXT, lw=2.2)
    ax.axhspan(87, 92, xmin=0, xmax=1, color=UP, alpha=0.16)
    for k, xi in enumerate([5, 7, 9, 11]):
        ax.scatter([xi], [y[xi]], s=140, color=GOLD, zorder=5)
        ax.text(xi, y[xi] - 4.8, f'fill {k+1}', color=GOLD, ha='center', fontsize=FS, fontweight='bold')
    note(ax, 0.3, 140, 'Big order: 100 lots\nfilled here: 60 lots', color=GOLD, fs=FS)
    note(ax, 13.6, 82.5, 'Unfilled 40 lots wait in this area', color=UP, fs=FS)
    note(ax, 15.2, 144, 'Price leaves fast (no sellers left)', color=TXT, fs=FS)
    ax.scatter([21], [93], s=260, facecolors='none', edgecolors=GOLD, lw=2.2, zorder=6)
    note(ax, 18.4, 107, 'Return: unfilled orders\nmay act again', color=GOLD, fs=FS)
    ax.set_xlim(-0.5, 25); ax.set_ylim(78, 150); style(ax); ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout(); S(fig, 'chart_big_orders.png')

# ---------- D. unfilled orders real (NIFTY daily DBR) ----------
def unfilled():
    df = ld('NIFTY_D'); o, h, l, c = [df[k].values for k in 'open high low close'.split()]
    Z = zones(df, legK=0.9, legBody=0.4, outK=1.3, outBody=0.55, baseBody=0.6, baseRangeK=1.0, maxBase=4)
    z = [q for q in Z if q['t'].date() == pd.Timestamp('2024-02-14').date()][0]
    j = z['lo']; ft = next(m for m in range(j + 2, len(df)) if l[m] <= z['prox'])
    a = z['li'] - 12; b = ft + 18; d = df.iloc[a:b]; nb = len(d)
    fig, ax = newfig('NIFTY · Daily · base before a strong rally = area of unfilled buy orders')
    candles(ax, d); ylo, yhi = ylim_for(ax, d, 0.2, [z['prox'], z['dist']]); ax.set_xlim(-1, nb + 7); style(ax); setx(ax, d)
    xs = z['b0'] - a - 0.5
    ax.add_patch(Rectangle((xs, z['dist']), nb - xs, z['prox'] - z['dist'], color=UP, alpha=0.18, zorder=1))
    pl = Placer(fig, ax, d)
    margin_labels(ax, nb - 0.4, nb + 0.4, [(z['prox'], f"Top {z['prox']:,.0f}", UP), (z['dist'], f"Bottom {z['dist']:,.0f}", UP)], fs=10, pl=pl)
    nbase = j - z['b0']; bmid = z['b0'] - a + (nbase - 1) / 2
    pl.tag('Base: big buyers fill', (bmid, min(l[z['b0']:j])), 'down', fs=FS)
    pl.tag('Strong rally: buyers win', (j - a, h[j]), 'up', fs=FS)
    ft_x = ft - a; ax.scatter([ft_x], [l[ft]], s=260, facecolors='none', edgecolors=GOLD, lw=2.2, zorder=8); pl.add_box(ft_x - 0.6, l[ft], 24, 24)
    pl.tag('First return', (ft_x, l[ft]), 'down', fs=FS)
    rn = range(ft, min(len(df), ft + 15)); k = max(rn, key=lambda m: h[m]); mv = h[k] - z['prox']
    pl.tag(f'Reaction: +{mv:,.0f} pts', (k - a, h[k]), 'up', fs=FS)
    if pl.warn: print('WARN unfilled', pl.warn)
    fig.tight_layout(); S(fig, 'chart_unfilled.png')
    return dict(base=str(df.index[z['b0']].date()), ret=str(df.index[ft].date()), react=round(mv))

# ---------- E. cycle schematic ----------
def cycle_schematic():
    fig, ax = newfig('Schematic · The market cycle: four phases')
    t = np.linspace(0, 4, 400)
    seg = [(0, 1, lambda s: 20 + 3 * np.sin(s * 18) * (1 - s * 0.3)), (1, 2, lambda s: 21 + 55 * s + 3 * np.sin(s * 22)),
           (2, 3, lambda s: 76 + 3 * np.sin(s * 18)), (3, 4, lambda s: 75 - 55 * s + 3 * np.sin(s * 22))]
    cols = [UP, UP, DN, DN]; names = ['Accumulation', 'Markup', 'Distribution', 'Markdown']
    sub = ['strong hands buy quietly', 'demand > supply, trend up', 'strong hands sell to the crowd', 'supply > demand, trend down']
    for (a, b, f), col, nm, sb in zip(seg, cols, names, sub):
        s = np.linspace(0, 1, 100); x = a + s * (b - a); y = f(s)
        ax.plot(x, y, color=col, lw=2.6)
        if nm in ('Accumulation', 'Distribution'):
            ax.add_patch(Rectangle((a, y.min() - 2), b - a, y.max() - y.min() + 4, color=col, alpha=0.12))
        ytxt = {'Accumulation': 37, 'Markup': 30, 'Distribution': 93, 'Markdown': 84}[nm]
        xtxt = {'Accumulation': 0.5, 'Markup': 1.75, 'Distribution': 2.5, 'Markdown': 3.62}[nm]
        ax.text(xtxt, ytxt, nm, color=col, fontsize=13, fontweight='bold', ha='center')
        ax.text(xtxt, ytxt - 5, sb, color=TXT, fontsize=10.5, ha='center')
    ax.set_xlim(-0.1, 4.1); ax.set_ylim(5, 102); style(ax); ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel('time →', color=TXT, fontsize=10); ax.set_ylabel('price', color=TXT, fontsize=10)
    fig.tight_layout(); S(fig, 'chart_cycle_schematic.png')

# ---------- F. cycle real (NIFTY daily 2019-2020) ----------
def cycle_real():
    d = ld('NIFTY_D').loc['2019-11-01':'2020-12-31']; nb = len(d)
    fig, ax = newfig('NIFTY · Daily · one full cycle seen afterwards (hindsight labels)')
    candles(ax, d, w=0.6, lw=0.8); ylo, yhi = ylim_for(ax, d, 0.1); ax.set_xlim(-2, nb + 2); style(ax); setx(ax, d, n=8, fmt='%b %y')
    def ix(t): return d.index.get_indexer([pd.Timestamp(t)], method='nearest')[0]
    spans = [('2019-11-01', '2020-02-20', 'Top range', DN), ('2020-02-20', '2020-03-24', 'Markdown', DN),
             ('2020-03-24', '2020-05-26', 'Base range\n(accumulation)', UP), ('2020-05-26', '2020-12-31', 'Markup', UP)]
    for a, b, t, col in spans:
        xa, xb = ix(a), ix(b)
        ax.axvspan(xa - 0.5, xb - 0.5, color=col, alpha=0.07 if 'range' in t else 0.0)
        ax.axvline(xa - 0.5, color=GRID, lw=1)
        yy = yhi - 0.07 * (yhi - ylo)
        note(ax, (xa + xb) / 2, yy if t in ('Top range',) or 'Base' in t else ylo + 0.08 * (yhi - ylo), t, color=col, fs=FS, ha='center')
    fig.tight_layout(); S(fig, 'chart_cycle_real.png')

# ---------- volume-panel chart helper ----------
def volchart(name, title, a, b, marks, boxes=(), hl=(), sym='NIFTY_FUT_D'):
    f = ld(sym); d = f.loc[a:b]; nb = len(d)
    fig, ax, av = vol_fig(title)
    candles(ax, d, w=0.62, lw=0.9); ylo, yhi = ylim_for(ax, d, 0.16); style(ax); vol_bars(av, d, full=f)
    ax.set_xlim(-1, nb + 1); setx(av, d, n=8)
    for (t0, t1, lo, hi, txt, col) in boxes:
        x0 = d.index.get_indexer([pd.Timestamp(t0)], method='nearest')[0]; x1 = d.index.get_indexer([pd.Timestamp(t1)], method='nearest')[0]
        ax.add_patch(Rectangle((x0 - 0.5, lo), x1 - x0 + 1, hi - lo, color=col, alpha=0.12, zorder=1))
        ax.plot([x0 - 0.5, x1 + 0.5], [hi, hi], color=col, lw=1); ax.plot([x0 - 0.5, x1 + 0.5], [lo, lo], color=col, lw=1)
    pl = Placer(fig, ax, d)
    for (t, txt, side, col) in marks:
        i = d.index.get_loc(pd.Timestamp(t)); y = d.low.iloc[i] if side == 'down' else d.high.iloc[i]
        ax.scatter([i], [y], s=230, facecolors='none', edgecolors=col, lw=2, zorder=8); pl.add_box(i - 0.6, y, 22, 22)
        pl.tag(txt, (i, y), side, color=col, fs=FS, levels=(0.07, 0.11, 0.15, 0.2, 0.25, 0.3), dxs=(0, -2, 2, -4, 4, -6, 6, -9, 9, -12, 12))
        av.scatter([i], [d.volume.iloc[i] * 1.08], marker='v', color=col, s=40, zorder=6)
    for (x, y, txt, col) in hl:
        note(ax, x, y, txt, color=col, fs=FS, transform=ax.transAxes)
    if pl.warn: print('WARN', name, pl.warn)
    fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.07); S(fig, name)

def accumulation():
    volchart('chart_accumulation.png', 'NIFTY futures · Daily · accumulation after the 2020 fall (volume = near-month futures)',
             '2020-01-20', '2020-06-30',
             [('2020-03-13', 'Climax: highest volume', 'up', GOLD), ('2020-03-24', 'Low of the fall', 'down', GOLD), ('2020-05-18', 'Higher low inside the range', 'down', UP)],
             boxes=[('2020-03-24', '2020-05-26', 7500, 9950, '', UP)],
             hl=[(0.02, 0.06, 'Range volume avg 2.6L vs 3.8L in the fall', UP), (0.84, 0.93, 'Markup', UP)])

def distribution():
    volchart('chart_distribution.png', 'NIFTY futures · Daily · distribution-like top range, then markdown (hindsight)',
             '2021-09-01', '2022-07-15',
             [('2021-10-19', 'Top: vol 1.3x avg', 'up', GOLD), ('2022-01-18', 'Lower high', 'up', DN), ('2022-04-05', 'Lower high again', 'up', DN), ('2022-06-17', 'Markdown low', 'down', GOLD)],
             boxes=[('2021-10-12', '2022-04-08', 15900, 18650, '', DN)],
             hl=[(0.02, 0.06, 'Range volume avg 2.3L (Jan-Apr 22) vs 1.5L before', DN)])

def effort_result():
    volchart('chart_effort_result.png', 'NIFTY futures · Daily · effort (volume) vs result (price progress)',
             '2021-12-20', '2022-04-12',
             [('2022-01-25', 'Big effort, close near high: buyers absorb', 'down', UP), ('2022-03-07', 'High volume, small range at the low', 'down', UP),
              ('2022-02-24', 'Wide down bar on high volume: harmony', 'down', DN)],
             hl=[])

def cause_effect():
    d = ld('NIFTY_D').loc['2021-04-01':'2021-10-29']; nb = len(d)
    a0, a1 = pd.Timestamp('2021-05-19'), pd.Timestamp('2021-07-28')
    r = ld('NIFTY_D').loc[a0:a1]; hi, lo = r.high.max(), r.low.min()
    x0 = d.index.get_loc(d.loc[a0:].index[0]); x1 = d.index.get_loc(d.loc[:a1].index[-1])
    after = d.iloc[x1 + 1:]; k = after.high.values.argmax(); top = after.high.max(); kx = x1 + 1 + k
    fig, ax = newfig('NIFTY · Daily · cause (sideways range) and effect (the move out of it)')
    candles(ax, d, w=0.62); ylo, yhi = ylim_for(ax, d, 0.12); ax.set_xlim(-1, nb + 1); style(ax); setx(ax, d, n=7)
    ax.add_patch(Rectangle((x0 - 0.5, lo), x1 - x0 + 1, hi - lo, color=GOLD, alpha=0.12, zorder=1))
    ax.plot([x0 - 0.5, x1 + 0.5], [hi, hi], color=GOLD, lw=1.2); ax.plot([x0 - 0.5, x1 + 0.5], [lo, lo], color=GOLD, lw=1.2)
    ax.annotate('', xy=(kx, top), xytext=(kx, hi), arrowprops=dict(arrowstyle='<->', color=UP, lw=1.8))
    ax.plot([x1, kx], [hi, hi], color=UP, lw=0.8, ls=':')
    ax.annotate('', xy=(x1 + 0.5, lo - 0.05 * (yhi - ylo)), xytext=(x0 - 0.5, lo - 0.05 * (yhi - ylo)), arrowprops=dict(arrowstyle='<->', color=GOLD, lw=1.5))
    note(ax, (x0 + x1) / 2, lo - 0.1 * (yhi - ylo), f'Cause: {len(r)} days sideways ({hi-lo:,.0f} pts tall)', color=GOLD, fs=FS, ha='center')
    note(ax, kx - 1, (hi + top) / 2, f'Effect: +{top-hi:,.0f} pts\nabove the range', color=UP, fs=FS, ha='right')
    fig.tight_layout(); S(fig, 'chart_cause_effect.png')
    return dict(days=len(r), height=round(hi - lo), move=round(top - hi))

def holders():
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Who holds the shares: weak hands vs strong hands', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    for k, ax in enumerate(axs):
        ax.set_facecolor(BG); ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
        left, right = (('Weak hands', 'panic sellers, late buyers', DN), ('Strong hands', 'patient, large, informed', UP))
        if k == 1: left, right = right, left
        for (x, (nm, sb, col)) in [(0.3, left), (6.2, right)]:
            ax.add_patch(FancyBboxPatch((x, 3.6), 3.5, 2.8, boxstyle='round,pad=0.12', fc=col, ec=col, alpha=0.18))
            ax.text(x + 1.75, 5.5, nm, color=col, fontsize=13, fontweight='bold', ha='center'); ax.text(x + 1.75, 4.5, sb, color=TXT, fontsize=10, ha='center')
        ax.add_patch(FancyArrowPatch((3.95, 5), (6.05, 5), arrowstyle='-|>', mutation_scale=28, color=GOLD, lw=2.5))
        ax.text(5, 8.6, ['At the bottom (accumulation)', 'At the top (distribution)'][k], color=TXT, fontsize=12.5, fontweight='bold', ha='center')
        ax.text(5, 7.5, 'shares move →', color=GOLD, fontsize=11, ha='center', fontweight='bold')
        ax.text(5, 2.2, ['Fear: weak hands sell low,\nstrong hands buy cheap', 'Greed: strong hands sell high,\nweak hands buy late'][k], color=TXT, fontsize=11, ha='center')
        ax.text(5, 0.6, ['→ next: markup (bull move)', '→ next: markdown (bear move)'][k], color=[UP, DN][k], fontsize=12, ha='center', fontweight='bold')
    fig.subplots_adjust(left=0.02, right=0.98, top=0.88, bottom=0.03); S(fig, 'chart_holders.png')

def zigzag(d, pct):
    h, l = d.high.values, d.low.values; piv = []; tr = 0; ext_i = 0; ext = h[0]
    lo_i, lo = 0, l[0]; hi_i, hi = 0, h[0]
    for i in range(1, len(d)):
        if tr >= 0:
            if h[i] > hi: hi, hi_i = h[i], i
            if l[i] < hi * (1 - pct):
                piv.append(('H', hi_i, hi)); tr = -1; lo, lo_i = l[i], i
        if tr < 0:
            if l[i] < lo: lo, lo_i = l[i], i
            if h[i] > lo * (1 + pct):
                piv.append(('L', lo_i, lo)); tr = 1; hi, hi_i = h[i], i
    return piv

def bull_bear():
    d = ld('BANKNIFTY_W').loc['2015-01-01':'2018-09-30']; nb = len(d)
    fig, ax = newfig('BANKNIFTY · Weekly · bear market (lower highs, lower lows) then bull market (higher highs, higher lows)')
    candles(ax, d, w=0.62, lw=0.9); ylo, yhi = ylim_for(ax, d, 0.14); ax.set_xlim(-1, nb + 1); style(ax); setx(ax, d, n=8, fmt='%b %y')
    piv = zigzag(d, 0.11)
    k = 0
    while k < len(piv) - 1:            # drop tiny two-bar wiggles (noise) so labels stay readable
        if piv[k + 1][1] - piv[k][1] <= 3: del piv[k:k + 2]
        else: k += 1
    hv, lv = d.high.values, d.low.values; fixed = []
    for k, (t, i, y) in enumerate(piv):     # re-locate each pivot at the true extreme between its neighbours
        a0 = piv[k - 1][1] + 1 if k else 0; b0 = piv[k + 1][1] if k + 1 < len(piv) else len(d)
        j = a0 + (hv[a0:b0].argmax() if t == 'H' else lv[a0:b0].argmin())
        fixed.append((t, j, hv[j] if t == 'H' else lv[j]))
    piv = fixed
    xs = [p[1] for p in piv]; ys = [p[2] for p in piv]; ax.plot(xs, ys, color=GOLD, lw=1.3, alpha=0.8, zorder=5)
    lastH = lastL = None; pl = Placer(fig, ax, d)
    for t, i, y in piv:
        if t == 'H':
            lab = None if lastH is None else ('HH' if y > lastH else 'LH'); lastH = y
        else:
            lab = None if lastL is None else ('HL' if y > lastL else 'LL'); lastL = y
        if lab:
            col = UP if lab in ('HH', 'HL') else DN
            ax.text(i, y + (0.035 if t == 'H' else -0.035) * (yhi - ylo), lab, color=col, fontsize=FS, fontweight='bold', ha='center', va='center', zorder=10,
                    bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=col, lw=0.8))
    lowi = d.low.values.argmin()
    ax.axvspan(-1, lowi, color=DN, alpha=0.06); ax.axvspan(lowi, nb + 1, color=UP, alpha=0.05)
    note(ax, 0.02, 0.93, 'Bear market', color=DN, fs=12, transform=ax.transAxes)
    note(ax, 0.55, 0.93, 'Bull market', color=UP, fs=12, transform=ax.transAxes)
    fig.tight_layout(); S(fig, 'chart_bull_bear.png')

def fut_volume():
    sp = ld('NIFTY_IDX_5M_v'); fu = ld('NIFTY_FUT_5M_v')
    day = '2026-10-01'; s = sp.loc[day]; f = fu.loc[day]
    fig, axs = plt.subplots(2, 2, figsize=(11, 6.2), dpi=170, sharex='col', gridspec_kw=dict(height_ratios=(2.2, 1), hspace=0.06, wspace=0.14)); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · 5 Min · same session: index (spot) has no volume, near-month futures do', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    for k, (x, nm) in enumerate([(s, 'NIFTY index (spot)'), (f, 'NIFTY near-month futures')]):
        ax, av = axs[0][k], axs[1][k]
        for a in (ax, av): a.set_facecolor(BG)
        candles(ax, x, w=0.6, lw=0.8); ylim_for(ax, x, 0.08); style(ax); ax.set_title(nm, color=TXT, fontsize=11, loc='left')
        av.bar(range(len(x)), x.volume.values, color=[UP if c >= o else DN for o, c in zip(x.open, x.close)], width=0.7); style(av)
        av.set_ylim(0, max(1, fu.loc[day].volume.max()) * 1.1)
        av.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f'{v/1e5:.0f}L' if v >= 1e5 else f'{v:,.0f}'))
        setx(av, x, n=4, fmt='%H:%M')
    note(axs[1][0], 0.5, 0.5, 'Volume = 0 on every bar', color=DN, fs=FS, ha='center', transform=axs[1][0].transAxes)
    note(axs[1][1], 0.5, 0.78, 'Real traded volume', color=UP, fs=FS, ha='center', transform=axs[1][1].transAxes)
    fig.subplots_adjust(left=0.02, right=0.94, top=0.87, bottom=0.07); S(fig, 'chart_fut_volume.png')

def laws():
    fig, axs = plt.subplots(1, 3, figsize=(11, 6.2), dpi=170); fig.patch.set_facecolor(BG)
    fig.suptitle('Schematic · Three basic laws of price movement', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    for ax in axs: ax.set_facecolor(BG); ax.set_xticks([]); ax.set_yticks([]); [s.set_color(GRID) for s in ax.spines.values()]
    # 1 supply/demand: balance scale bars
    ax = axs[0]; ax.bar([0, 1], [7, 4], color=[UP, DN], width=0.6); ax.text(0, 7.3, 'Demand', color=UP, ha='center', fontsize=11, fontweight='bold'); ax.text(1, 4.3, 'Supply', color=DN, ha='center', fontsize=11, fontweight='bold')
    ax.annotate('', xy=(1.5, 9), xytext=(1.5, 5), arrowprops=dict(arrowstyle='->', color=UP, lw=2.5)); ax.text(1.5, 9.4, 'price up', color=UP, ha='center', fontsize=10.5, fontweight='bold')
    ax.set_xlim(-0.6, 2.1); ax.set_ylim(0, 10.5); ax.set_title('1. Supply & demand', color=GOLD, fontsize=12, fontweight='bold')
    # 2 cause/effect
    ax = axs[1]; x = np.arange(0, 40); y = np.where(x < 22, 5 + 0.6 * np.sin(x * 1.3), 5 + (x - 22) * 0.42)
    ax.plot(x, y, color=TXT, lw=2); ax.add_patch(Rectangle((0, 4.1), 22, 1.8, color=GOLD, alpha=0.18)); ax.text(11, 3.2, 'cause (range)', color=GOLD, ha='center', fontsize=10.5, fontweight='bold')
    ax.text(31, 13.2, 'effect (trend)', color=UP, ha='center', fontsize=10.5, fontweight='bold'); ax.set_ylim(2, 14.5); ax.set_title('2. Cause & effect', color=GOLD, fontsize=12, fontweight='bold')
    # 3 effort/result
    ax = axs[2]; v = [3, 3.5, 4, 9, 3]; ax.bar(range(5), v, color=[UP, UP, UP, GOLD, DN], width=0.6)
    ax.text(3, 9.4, 'big effort', color=GOLD, ha='center', fontsize=10.5, fontweight='bold'); ax.text(2, 11.6, 'small result? → warning', color=TXT, ha='center', fontsize=10.5)
    ax.set_ylim(0, 12.8); ax.set_xlim(-0.7, 4.7); ax.set_title('3. Effort & result', color=GOLD, fontsize=12, fontweight='bold'); ax.set_xlabel('volume bars', color=TXT, fontsize=10)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.85, bottom=0.07, wspace=0.08); S(fig, 'chart_laws.png')

# ---------- gallery: volume events on NIFTY futures daily ----------
EV = [('2019-05-14', 'Stopping volume', 'up', 'held'), ('2020-03-19', 'Stopping volume', 'up', 'held'), ('2022-01-25', 'Stopping volume', 'up', 'held'),
      ('2022-03-07', 'Stopping volume', 'up', 'held'), ('2019-08-02', 'Stopping volume', 'up', 'failed'), ('2020-03-09', 'Stopping volume', 'up', 'failed'),
      ('2020-08-31', 'Buying climax', 'dn', 'held'), ('2021-09-17', 'Buying climax', 'dn', 'held'), ('2019-05-23', 'Buying climax', 'dn', 'failed'), ('2020-11-25', 'Buying climax', 'dn', 'failed')]
def gallery():
    f = ld('NIFTY_FUT_D'); o, h, l, c, v = [f[k].values for k in ['open', 'high', 'low', 'close', 'volume']]
    rng = h - l; ar = pd.Series(rng).rolling(20).mean().shift(1).values; avv = pd.Series(v).rolling(20).mean().shift(1).values
    MF = []
    for t, lab, side, oc in EV:
        i = f.index.get_loc(pd.Timestamp(t)); a = i - 30; b = i + 22; d = f.iloc[a:b]; x = i - a
        # outcome check (same rule as scan): move of 1.5x avg range before a close beyond the bar's extreme within 10 bars
        res = None
        for k in range(i + 1, i + 11):
            if side == 'up':
                if c[k] < l[i]: res = ('failed', k); break
                if h[k] - c[i] >= 1.5 * ar[i]: res = ('held', k); break
            else:
                if c[k] > h[i]: res = ('failed', k); break
                if c[i] - l[k] >= 1.5 * ar[i]: res = ('held', k); break
        assert res and res[0] == oc, (t, res)
        title = f'NIFTY futures · Daily · {lab} · ' + ('followed through' if oc == 'held' else 'failed')
        fig, ax, av = vol_fig(title); candles(ax, d, w=0.62); ylo, yhi = ylim_for(ax, d, 0.22); style(ax); vol_bars(av, d, full=f); ax.set_xlim(-1, len(d) + 1); setx(av, d, n=7)
        col = UP if side == 'up' else DN
        y = l[i] if side == 'up' else h[i]
        ax.scatter([x], [y], s=260, facecolors='none', edgecolors=GOLD, lw=2.2, zorder=8)
        pl = Placer(fig, ax, d); pl.add_box(x - 0.6, y, 24, 24)
        pl.tag(f'{lab}: vol {v[i]/avv[i]:.1f}x avg', (x, y), 'down' if side == 'up' else 'up', fs=FS, levels=(0.07, 0.11, 0.15, 0.2, 0.25), dxs=(0, -2, 2, -4, 4, -6, 6, -9, 9))
        ax.plot([x - 0.5, len(d)], [y, y], color=col, lw=1, ls='--', zorder=2)
        k = res[1]; kx = k - a
        if oc == 'held':
            yy = h[k] if side == 'up' else l[k]
            pl.tag('Follow-through', (kx, yy), 'up' if side == 'up' else 'down', color=col, fs=FS, levels=(0.07, 0.11, 0.15, 0.2), dxs=(0, 2, -2, 4, -4, 6, -6))
        else:
            ax.scatter([kx], [c[k]], s=220, facecolors='none', edgecolors='#FFFFFF', lw=2, zorder=8); pl.add_box(kx - 0.6, c[k], 22, 22)
            pl.tag('Failed: close beyond the bar', (kx, l[k] if side == 'up' else h[k]), 'down' if side == 'up' else 'up', color='#FFFFFF', fs=FS, levels=(0.07, 0.11, 0.15, 0.2, 0.25), dxs=(0, 2, -2, 4, -4, 6, -6, 9, -9))
        av.scatter([x], [v[i] * 1.08], marker='v', color=GOLD, s=40)
        if pl.warn: print('WARN gal', t, pl.warn)
        fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.07)
        fn = f"{lab.replace(' ', '')}_D_{oc}_{t.replace('-', '')}.png"; S(fig, 'gallery/' + fn)
        cp = (c[i] - l[i]) / rng[i]
        if side == 'up':
            cap = f'घसरणीच्या तळाशी {v[i]/avv[i]:.1f} पट वॉल्यूम, क्लोज रेंजच्या {int(cp*100)}% वर; ' + ('नंतर तेजी (Follow-through)' if oc == 'held' else 'नंतर क्लोज Low खाली: अपयशी')
        else:
            cap = f'तेजीच्या टोकावर {v[i]/avv[i]:.1f} पट वॉल्यूम, क्लोज रेंजच्या {int(cp*100)}% वर; ' + ('नंतर घसरण (Follow-through)' if oc == 'held' else 'नंतर क्लोज High वर: अपयशी')
        if oc == 'held':
            later = any((c[m] < l[i]) if side == 'up' else (c[m] > h[i]) for m in range(i + 1, min(len(f), i + 21)))
            if later: cap += ', पण लवकरच टोक पुन्हा तुटले'
        MF.append(dict(file=fn, label=lab, tf='Daily', date=t, outcome=oc, badge_mr=('पुढे चालले (Held)' if oc == 'held' else 'अपयशी (Failed)'), caption_mr=cap,
                       vol_x=round(float(v[i] / avv[i]), 2), range_x=round(float(rng[i] / ar[i]), 2), close_pos=round(float(cp), 2)))
    json.dump(MF, open(OUTD + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    auction(); three_states(); big_orders(); print(unfilled()); cycle_schematic(); cycle_real(); accumulation(); distribution(); effort_result()
    print(cause_effect()); holders(); bull_bear(); fut_volume(); laws(); gallery()
