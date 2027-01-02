"""Ch20 v2 charts: risk and position sizing (SOURCE_AUDIT/v2/ch20).
v2: the seeded "45% / 1.5R reference system" is gone. r06/r07/r08/r11/r12/r13 use the R series of the 158 real trades
(NIFTY + BANKNIFTY daily; entry rule ours = pa_style.find_setups, owner default 13) read from the v1 ch23 journal
(read-only), in their real order and in 1,000 random orders (method of ch22 p13). r12 tests the book rule (one lot after two
losers, back after two winners). R-multiples of spreads (r03/r05) come from the Ch19 example detector. Every slide number
goes to facts_v2.json."""
import sys, os
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from d_optstyle import *
from d_kbfacts import put_kb
from matplotlib.colors import LinearSegmentedColormap
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
only = sys.argv[1:]
def want(n): return not only or n in only
LOT = 65
FX = Facts(OUT + 'facts_v2.json'); put_kb(FX)
TR = pd.read_csv('/home/claude/trade-data/research/course/ch23_Plan_Journal/charts/journal_158_trades.csv', parse_dates=['date', 'exit_date'])
V = TR.R.values; NS = 1000
SRC = '158 real trades (entry rule ours, owner default 13), v1 ch23 journal_158_trades.csv'
def seq_perm(rng):
    return rng.permutation(V)
def equity(r, risk, start=1.0):
    return start * np.cumprod(1 + risk * r)
def maxdd(eq):
    pk = np.maximum.accumulate(np.concatenate([[1.0], eq])); e = np.concatenate([[1.0], eq]); return ((pk - e) / pk).max()

w_ = V[V > 0.05]; l_ = V[V < -0.05]
FX.put('t_n', len(V), SRC); FX.put('t_win', round(len(w_) / len(V) * 100), SRC + ' win % (R>0.05)')
FX.put('t_avgw', round(w_.mean(), 2), SRC); FX.put('t_avgl', round(l_.mean(), 2), SRC); FX.put('t_exp', round(V.mean(), 2), SRC + ' mean R')
FX.put('t_years', [str(TR.date.min().year), str(TR.date.max().year)], SRC)
FX.put('ns', NS, 'random orders')

# ---------------- 1 sizing flow ----------------
if want('1'):
    fig, ax = newfig('Position size in four steps (example numbers, NIFTY lot 65 as reference)')
    ax.axis('off'); ax.set_xlim(0, 4); ax.set_ylim(0, 2)
    steps = [('1. Capital', 'Rs 5,00,000', 'your trading account', TXT),
             ('2. Risk per trade', '1% = Rs 5,000', 'max you accept to lose', GOLD),
             ('3. Risk per lot', '60 pts x 65 = Rs 3,900', 'entry to stop x lot size', BLUE),
             ('4. Lots', '5,000 / 3,900 = 1.28 -> 1', 'always round DOWN', UP)]
    for i, (h, v, s, c) in enumerate(steps):
        ax.add_patch(matplotlib.patches.FancyBboxPatch((i + 0.06, 0.75), 0.82, 1.0, boxstyle='round,pad=0.02', fc=BG, ec=c, lw=2.4))
        ax.text(i + 0.47, 1.55, h, color=c, fontsize=15, fontweight='bold', ha='center')
        ax.text(i + 0.47, 1.22, v, color=TXT, fontsize=12.5, fontweight='bold', ha='center')
        ax.text(i + 0.47, 0.95, s, color=SLATE, fontsize=11.5, ha='center')
        if i < 3: ax.annotate('', (i + 1.05, 1.25), (i + 0.9, 1.25), arrowprops=dict(arrowstyle='-|>', color=GOLD, lw=2))
    ax.text(2.0, 0.42, 'Real risk taken = 1 x 3,900 = Rs 3,900 (0.78%), inside the 1% limit.', color=TXT, fontsize=13, ha='center', fontweight='bold')
    ax.text(2.0, 0.15, 'If even one lot risks more than the limit: skip the trade, or use a defined-risk spread with a smaller max loss.', color=DN, fontsize=12, ha='center')
    gen_tag(fig, 'example inputs: capital and stop are examples; lot 65 = current NIFTY rule')
    save(fig, OUT + 'r01_sizing_flow.png')
    FX.put('ex_capital', 500000, 'example input'); FX.put('ex_risk1_rs', 5000, '1% of example capital'); FX.put('ex_risk2_rs', 10000, '2% of example capital')
    FX.put('ex_stop', 60, 'example stop (points)'); FX.put('ex_lot_risk', 60 * 65, 'arithmetic'); FX.put('ex_lots_raw', round(5000 / 3900, 2), 'arithmetic'); FX.put('ex_real_pct', round(3900 / 500000 * 100, 2), 'arithmetic')

# ---------------- 2 lots table (heatmap) ----------------
if want('2'):
    caps = [200000, 500000, 1000000, 2500000]; risks = [2000, 3900, 6500, 8600, 13000]
    M = np.array([[int(c * 0.01 // r) for r in risks] for c in caps])
    fig, ax = newfig('Lots allowed at 1% risk per trade = floor(capital x 1% / risk per lot)')
    cm = LinearSegmentedColormap.from_list('x', ['#3A1F2B', '#16324A', '#1F5F5A', UP])
    ax.imshow(M, cmap=cm, aspect='auto', vmin=0, vmax=M.max())
    for i in range(len(caps)):
        for j in range(len(risks)):
            v = M[i, j]; ax.text(j, i, 'SKIP\n(0 lots)' if v == 0 else f'{v} lot' + ('s' if v > 1 else ''), color=DN if v == 0 else TXT, ha='center', va='center', fontsize=14, fontweight='bold')
    ax.set_xticks(range(len(risks))); ax.set_xticklabels([f'Rs {r:,}' for r in risks], fontsize=11, color=TXT)
    ax.set_yticks(range(len(caps))); ax.set_yticklabels([f'Rs {c/1e5:.0f} lakh\n(1% = Rs {c*0.01:,.0f})' for c in caps], fontsize=11, color=TXT)
    ax.set_xlabel('Risk per lot (entry-to-stop x lot, or spread max loss per lot)', color=TXT, fontsize=11.5); ax.tick_params(length=0)
    for s in ax.spines.values(): s.set_visible(False)
    gen_tag(fig, 'example table from example inputs')
    save(fig, OUT + 'r02_lots_table.png')
    FX.put('tab_caps', caps, 'r02 example capitals'); FX.put('tab_risks', risks, 'r02 example risk per lot'); FX.put('tab_M', M.tolist(), 'r02 lots')

# ---------------- 3 R multiples of real spreads ----------------
if want('3'):
    R = pd.read_pickle(SCR + 'spreads.pkl'); rm = (R.pnl / R.max_loss).values
    fig, ax = newfig(f'NIFTY · {len(R)} real credit spreads from chapter 19 · result in R (1R = planned max loss)')
    style(ax, right=False); bins = np.arange(-1.05, 1.0, 0.1)
    h, e = np.histogram(rm, bins=bins); c = [(e[k] + e[k + 1]) / 2 for k in range(len(h))]
    ax.bar(c, h, width=0.085, color=[UP if x > 0 else DN for x in c])
    ax.set_xlabel('Result in R'); ax.set_ylabel('Number of trades')
    wins = rm[rm > 0]; loss = rm[rm <= 0]
    box(ax, 0.45, h.max() * 0.85, f'{len(wins)} winners, average +{wins.mean():.2f}R', color=UP, fs=12)
    box(ax, -0.6, h.max() * 0.85, f'{len(loss)} losers, average {loss.mean():.2f}R', color=DN, fs=12)
    box(ax, 0.0, h.max() * 0.62, f'Expectancy = {rm.mean():+.3f}R per trade', color=GOLD, fs=12.5)
    ax.set_ylim(0, h.max() * 1.05)
    gen_tag(fig, 'example detector of ch19, parameters ours')
    save(fig, OUT + 'r03_r_multiples.png'); FX.put('sp_n', len(R), 'spreads'); FX.put('sp_nw', len(wins), 'r03'); FX.put('sp_aw', round(wins.mean(), 2), 'r03'); FX.put('sp_nl', len(loss), 'r03'); FX.put('sp_al', round(loss.mean(), 2), 'r03'); FX.put('sp_exp', round(rm.mean(), 2), 'r03'); print('r03', len(wins), wins.mean(), len(loss), loss.mean(), rm.mean())

# ---------------- 4 expectancy heatmap ----------------
if want('4'):
    wr = np.arange(0.30, 0.81, 0.05); rr = np.array([0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0])
    E = np.array([[w * r - (1 - w) for r in rr] for w in wr])
    fig, ax = newfig('Expectancy per trade (in R) = win% x avg win - loss% x avg loss')
    cm = LinearSegmentedColormap.from_list('d', [DN, '#3A1F2B', BG, '#1F5F5A', UP])
    ax.imshow(E, cmap=cm, vmin=-0.8, vmax=0.8, aspect='auto', origin='lower')
    for i in range(len(wr)):
        for j in range(len(rr)):
            ax.text(j, i, f'{E[i,j]:+.2f}', ha='center', va='center', color=TXT, fontsize=10.5, fontweight='bold' if abs(E[i, j]) < 0.05 else 'normal')
    ax.set_xticks(range(len(rr))); ax.set_xticklabels([f'{r:g} : 1' for r in rr], color=TXT); ax.set_yticks(range(len(wr))); ax.set_yticklabels([f'{w*100:.0f}%' for w in wr], color=TXT)
    ax.set_xlabel('Average win : average loss (reward : risk)', color=TXT); ax.set_ylabel('Win rate', color=TXT)
    # break-even curve
    xs = np.linspace(0, len(rr) - 1, 200); rv = np.interp(xs, range(len(rr)), rr); wb = 1 / (1 + rv)
    ax.plot(xs, (wb - wr[0]) / 0.05, color=GOLD, lw=2.5); ax.text(0.1, 1.0, 'gold line = break-even', color=GOLD, fontsize=12, fontweight='bold', bbox=dict(fc=BG, ec=GOLD, boxstyle='round,pad=0.3'))
    for s in ax.spines.values(): s.set_visible(False)
    gen_tag(fig, 'arithmetic · general information (outside our library)')
    save(fig, OUT + 'r04_expectancy_heatmap.png')
    FX.put('hm_30_3', round(0.3 * 3 - 0.7, 2), 'arithmetic'); FX.put('hm_80_025', round(0.8 * 0.25 - 0.2, 2), 'arithmetic')

# ---------------- 5 break-even win rate ----------------
if want('5'):
    rr = np.linspace(0.15, 3.5, 300); be = 1 / (1 + rr) * 100
    R = pd.read_pickle(SCR + 'spreads.pkl')
    fig, ax = newfig('Win rate needed just to break even, for each reward : risk')
    style(ax, right=False); ax.plot(rr, be, color=GOLD, lw=2.8); ax.fill_between(rr, be, 100, color=UP, alpha=0.12); ax.fill_between(rr, 0, be, color=DN, alpha=0.12)
    ax.set_xlabel('Average win / average loss'); ax.set_ylabel('Break-even win rate %'); ax.set_ylim(0, 100); ax.set_xlim(0.15, 3.5)
    ax.text(2.6, 70, 'PROFIT zone', color=UP, fontsize=15, fontweight='bold'); ax.text(0.5, 15, 'LOSS zone', color=DN, fontsize=15, fontweight='bold')
    for r_, lab in [(0.5, 'credit spread\n(win 0.5, risk 1)'), (1.0, '1 : 1'), (2.0, '2 : 1'), (3.0, '3 : 1')]:
        b = 100 / (1 + r_); ax.plot(r_, b, 'o', color=TXT, ms=7, zorder=5); ax.annotate(f'{lab}: {b:.0f}%', (r_, b), (r_ + 0.18, b + 9), color=TXT, fontsize=11, fontweight='bold', arrowprops=dict(arrowstyle='-', color=TXT, lw=0.8))
    for k, nm, col in [('bull_put', 'Bull put (real)', UP), ('bear_call', 'Bear call (real)', DN)]:
        g = R[R.kind == k]; aw = g.pnl[g.pnl > 0].mean(); al = -g.pnl[g.pnl <= 0].mean(); w = (g.pnl > 0).mean() * 100
        ax.plot(aw / al, w, 's', color=col, ms=10, zorder=6, mec=TXT)
        FX.put(f'be_{k}_need', round(100 / (1 + aw / al)), 'r05'); FX.put(f'be_{k}_got', round(w), 'r05')
        ax.annotate(f'{nm}: needs {100/(1+aw/al):.0f}%, got {w:.0f}%', (aw / al, w), (aw / al + (0.35 if k == 'bull_put' else 1.2), w + (6 if k == 'bull_put' else -42)), color=col, fontsize=11, fontweight='bold', arrowprops=dict(arrowstyle='-', color=col, lw=0.8))
    gen_tag(fig, 'break-even curve: arithmetic · real points: ch19 example detector (parameters ours)')
    save(fig, OUT + 'r05_breakeven_winrate.png')
    for r_ in (0.5, 1, 2, 3): FX.put(f'be_rr_{r_}', round(100 / (1 + r_)), 'arithmetic')

# ---------------- 6 same real trades, different risk % ----------------
if want('6'):
    fig, ax = newfig(f'Same {len(V)} real trades in their real order, four risk levels (entry rule ours)')
    style(ax, right=False)
    for risk, col in [(0.01, UP), (0.02, BLUE), (0.05, GOLD), (0.10, DN)]:
        eq = np.maximum(equity(V, risk), 0) * 100; dd_ = maxdd(eq / 100) * 100
        ax.plot(np.arange(1, len(V) + 1), eq, color=col, lw=2, label=f'{risk*100:.0f}% risk per trade: end {eq[-1]:.0f}, worst drawdown {dd_:.0f}%')
        FX.put(f'r06_end_{int(risk*100)}', round(eq[-1]), 'r06 real order'); FX.put(f'r06_dd_{int(risk*100)}', round(dd_), 'r06 real order')
    ax.axhline(100, color=SLATE, lw=0.8, ls='--'); ax.set_xlabel('Trade number'); ax.set_ylabel('Account (start = 100)'); ax.set_yscale('log')
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:g}'))
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5, loc='upper left')
    save(fig, OUT + 'r06_risk_levels.png')

# ---------------- 7 the same real trades in 1,000 random orders: 1% vs 5% ----------------
if want('7'):
    rng = np.random.default_rng(11)
    fig, axs = newfig(f'The same {len(V)} real trades in {NS} random orders (entry rule ours) · 1% vs 5% risk', ncols=2, sharey=True)
    for ax, risk in zip(axs, [0.01, 0.05]):
        style(ax, right=False); ends = []; dds = []
        for k in range(NS):
            eq = np.maximum(equity(seq_perm(rng), risk), 1e-6) * 100; ends.append(eq[-1]); dds.append(maxdd(eq / 100))
            if k < 300: ax.plot(eq, color=GOLD if risk == 0.01 else DN, lw=0.5, alpha=0.18)
        ends = np.array(ends); dds = np.array(dds)
        ax.axhline(100, color=TXT, lw=1, ls='--'); ax.set_yscale('log'); ax.set_ylim(5, 3000)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:g}'))
        ax.set_title(f'{risk*100:.0f}% risk per trade', color=TXT, fontsize=12.5, fontweight='bold'); ax.set_xlabel('Trade number')
        ax.text(0.03, 0.96, f'end is the same in every order: {np.median(ends):.0f}\nmedian worst drawdown: {np.median(dds)*100:.0f}%\nfell 50%+ at some point: {(dds>=0.5).mean()*100:.0f}% of orders',
                transform=ax.transAxes, va='top', color=TXT, fontsize=11, bbox=dict(fc=BG, ec=GOLD, boxstyle='round,pad=0.4'))
        p = int(risk * 100)
        FX.put(f'r07_end_{p}', round(np.median(ends)), 'r07'); FX.put(f'r07_dd_{p}', round(np.median(dds) * 100), 'r07 median worst drawdown %')
        FX.put(f'r07_f50_{p}', round((dds >= 0.5).mean() * 100), 'r07 % orders with 50%+ fall'); FX.put(f'r07_maxdd_{p}', round(dds.max() * 100), 'r07 worst drawdown of all orders %')
        print('r07', risk, np.median(ends), np.median(dds), (dds >= 0.5).mean(), dds.max())
    axs[0].set_ylabel('Account (start = 100, log)')
    model_tag(fig, 'only the order of the same trades changes: the end value is the same, the path is not')
    save(fig, OUT + 'r07_monte_carlo.png')

# ---------------- 8 risk of ruin on the real trades ----------------
if want('8'):
    rng = np.random.default_rng(3); risks = [0.005, 0.01, 0.02, 0.03, 0.05, 0.075, 0.10]
    pr = []
    for risk in risks:
        hit = 0
        for k in range(NS):
            eq = equity(seq_perm(rng), risk)
            pk = np.maximum.accumulate(np.concatenate([[1.0], eq]))
            if ((pk[1:] - eq) / pk[1:]).max() >= 0.5: hit += 1
        pr.append(hit / NS * 100)
    fig, ax = newfig(f'Chance of a 50% fall from a peak · same {len(V)} real trades (expectancy {V.mean():+.2f}R) in {NS} random orders')
    style(ax, right=False); xs = np.arange(len(risks))
    ax.bar(xs, pr, color=[UP if p < 5 else (GOLD if p < 25 else DN) for p in pr], width=0.65)
    for k, p in enumerate(pr): ax.text(k, p + 1.5, f'{p:.1f}%', color=TXT, ha='center', fontsize=12, fontweight='bold')
    ax.set_xticks(xs); ax.set_xticklabels([f'{r*100:g}%' for r in risks]); ax.set_xlabel('Risk per trade'); ax.set_ylabel('% of orders with a 50% fall')
    ax.set_ylim(0, max(pr) * 1.18 + 5)
    save(fig, OUT + 'r08_risk_of_ruin.png'); print('r08', dict(zip(risks, pr)))
    for r_, p in zip(risks, pr): FX.put(f'r08_{r_*100:g}', round(p, 1), 'r08 % of orders with 50% fall'); FX.put(f'r08_risk_{r_*100:g}', r_ * 100, 'risk level')

# ---------------- 9 drawdown recovery ----------------
if want('9'):
    loss = np.array([5, 10, 20, 30, 40, 50, 60, 75, 90]); gain = loss / (100 - loss) * 100
    fig, ax = newfig('Gain needed to recover a loss: the deeper the hole, the harder the climb')
    style(ax, right=False); xs = np.arange(len(loss))
    ax.bar(xs - 0.2, loss, 0.4, color=DN, label='Loss %'); ax.bar(xs + 0.2, np.minimum(gain, 300), 0.4, color=UP, label='Gain needed to get back %')
    for k in range(len(loss)):
        ax.text(k + 0.2, min(gain[k], 300) + 6, f'{gain[k]:.0f}%', color=UP, ha='center', fontsize=11.5, fontweight='bold')
        ax.text(k - 0.2, loss[k] + 6, f'{loss[k]}%', color=DN, ha='center', fontsize=11.5, fontweight='bold')
    ax.set_xticks(xs); ax.set_xticklabels([f'-{l}%' for l in loss]); ax.set_ylim(0, 330); ax.set_ylabel('%')
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=11, loc='upper left')
    gen_tag(fig, 'arithmetic · general information (outside our library)')
    save(fig, OUT + 'r09_drawdown_recovery.png')
    for l_, g_ in zip(loss, gain): FX.put(f'rec_{l_}', round(g_), 'arithmetic')
    FX.put('book_three50', 87.5, 'book IEW p.161: three 50% losers = -87.5%')

# ---------------- 10 losing streaks ----------------
if want('10'):
    def p_streak(n, p_loss, L):   # probability of a run of >= L losses in n trades (exact DP)
        st = np.zeros(L); st[0] = 1.0; hit = 0.0
        for _ in range(n):
            new = np.zeros(L); new[0] = st.sum() * (1 - p_loss)
            for k in range(L - 1): new[k + 1] = st[k] * p_loss
            hit += st[L - 1] * p_loss; st = new
        return hit
    Ls = np.arange(3, 13)
    fig, ax = newfig('Chance of at least N losses IN A ROW somewhere in 100 trades (exact calculation)')
    style(ax, right=False)
    for w, col in [(0.40, DN), (0.50, GOLD), (0.60, UP), (0.80, BLUE)]:
        ps = [p_streak(100, 1 - w, L) * 100 for L in Ls]; ax.plot(Ls, ps, color=col, lw=2.4, marker='o', label=f'win rate {w*100:.0f}%')
        print('r10', w, dict(zip(Ls, np.round(ps, 1))))
        for L, p_ in zip(Ls, ps): FX.put(f'st_{int(w*100)}_{L}', round(p_), 'r10 exact probability %')
    ax.set_xlabel('Losses in a row (N)'); ax.set_ylabel('Probability %'); ax.set_xticks(Ls); ax.set_ylim(0, 105)
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=11, loc='upper right')
    p6 = p_streak(100, 0.5, 6) * 100; tag(ax, f'50% win rate: {p6:.0f}% chance of\n6 losses in a row', (6, p6), (7.6, 75))
    gen_tag(fig, 'probability · general information (outside our library)')
    save(fig, OUT + 'r10_losing_streaks.png')

# ---------------- 11 the book's monthly 6% rule on the real trades ----------------
if want('11'):
    t = TR.copy(); t['m'] = t.exit_date.dt.to_period('M'); risk = 1.0
    mm = t.groupby('m').R.apply(lambda r: (r * risk).sum()); worst = mm.sort_values().head(6)
    # walk each month trade by trade; stop new trades once the month reaches -6% (realised)
    stops = 0; saved = []
    for m, g in t.groupby('m'):
        c = 0.0; hit = False
        for x in g.R.values:
            if hit: saved.append(x * risk); continue
            c += x * risk
            if c <= -6: hit = True; stops += 1
    fig, ax = newfig(f'{len(V)} real trades at 1% risk each · result per calendar month (%) · the book monthly -6% line')
    style(ax, right=False); xs = np.arange(len(mm))
    ax.bar(xs, mm.values, color=[UP if v > 0 else DN for v in mm.values], width=0.7)
    ax.axhline(-6, color=DN, ls='--', lw=1.6); ax.text(len(xs) - 1, -6.3, 'monthly stop -6% (book)', color=DN, fontsize=10.5, ha='right', va='top')
    ax.axhline(0, color=SLATE, lw=0.8); ax.set_ylabel('% of account in the month'); ax.set_xlabel('Months with at least one trade')
    ticks = list(range(0, len(mm), max(1, len(mm) // 8))); ax.set_xticks(ticks); ax.set_xticklabels([str(mm.index[k]) for k in ticks])
    gen_tag(fig, 'entry rule ours (owner default 13); 6% rule = book')
    save(fig, OUT + 'r11_loss_limits.png'); print('r11', len(mm), mm.min(), stops)
    FX.put('r11_months', len(mm), 'r11 months with trades'); FX.put('r11_worst', round(mm.min(), 1), 'r11 worst month %'); FX.put('r11_hits', int((mm <= -6).sum()), 'r11 months at or below -6%')
    FX.put('r11_stops', stops, 'r11 months where the -6% line was reached during the month'); FX.put('book_month_pct', 6, 'book: monthly 6% rule')

# ---------------- 12 book rule: one lot after two losers, back after two winners ----------------
if want('12'):
    NORMAL, ONE = 2, 1        # example input: normal size 2 lots, each lot = 1% risk
    def run(v, rule):
        acc = 1.0; size = NORMAL; ls = ws = 0; e = []
        for x in v:
            lots = size if rule else NORMAL
            acc *= 1 + lots / 100 * x; e.append(acc)
            if x < -0.05: ls += 1; ws = 0
            elif x > 0.05: ws += 1; ls = 0
            if ls >= 2: size = ONE
            if ws >= 2: size = NORMAL
        return np.array(e)
    f0, s0 = run(V, False), run(V, True)
    rng = np.random.default_rng(5); fd, sd, fe, se = [], [], [], []
    for k in range(NS):
        v = seq_perm(rng); a, b = run(v, False), run(v, True)
        fd.append(maxdd(a)); sd.append(maxdd(b)); fe.append(a[-1]); se.append(b[-1])
    fig, (a1, a2) = newfig(f'Book rule on the {len(V)} real trades: normal 2 lots, ONE lot after two losers, back after two winners', ncols=2)
    for a in (a1, a2): style(a, right=False)
    a1.plot(f0 * 100, color=DN, lw=1.8, label=f'always 2 lots: end {f0[-1]*100:.0f}, worst fall {maxdd(f0)*100:.0f}%')
    a1.plot(s0 * 100, color=UP, lw=1.8, label=f'book rule: end {s0[-1]*100:.0f}, worst fall {maxdd(s0)*100:.0f}%')
    a1.set_title('Real order', color=TXT, fontsize=12, fontweight='bold'); a1.set_xlabel('Trade number'); a1.set_ylabel('Account (start 100)')
    a1.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper left')
    b = np.linspace(0, 0.4, 31)
    a2.hist(np.array(fd) * 100, bins=b * 100, color=DN, alpha=0.6, label=f'always 2 lots: median {np.median(fd)*100:.0f}%')
    a2.hist(np.array(sd) * 100, bins=b * 100, color=UP, alpha=0.6, label=f'book rule: median {np.median(sd)*100:.0f}%')
    a2.set_title(f'Worst fall in {NS} random orders', color=TXT, fontsize=12, fontweight='bold'); a2.set_xlabel('Worst fall %'); a2.set_ylabel('Orders')
    a2.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10)
    gen_tag(fig, 'example input: normal size 2 lots, 1 lot = 1% risk · entry rule ours')
    save(fig, OUT + 'r12_step_down.png'); print('r12', maxdd(f0), maxdd(s0), f0[-1], s0[-1], np.median(fd), np.median(sd), np.median(fe), np.median(se))
    FX.put('r12_normal', NORMAL, 'example input'); FX.put('r12_one', ONE, 'book rule'); FX.put('r12_two', 2, 'book rule: two losers / two winners')
    FX.put('r12_dd_fixed', round(maxdd(f0) * 100), 'r12 real order'); FX.put('r12_dd_rule', round(maxdd(s0) * 100), 'r12 real order')
    FX.put('r12_end_fixed', round(f0[-1] * 100), 'r12 real order'); FX.put('r12_end_rule', round(s0[-1] * 100), 'r12 real order')
    FX.put('r12_mdd_fixed', round(np.median(fd) * 100), 'r12 random orders median'); FX.put('r12_mdd_rule', round(np.median(sd) * 100), 'r12 random orders median')

# ---------------- 13 doubling after a loss on the real trades ----------------
if want('13'):
    def run(v, rule):
        e = [100.0]; w_ = l_ = 0
        for x in v:
            r = rule(w_, l_); e.append(max(e[-1] * (1 + r / 100 * x), 0.0))
            if x > 0.05: w_ += 1; l_ = 0
            elif x < -0.05: l_ += 1; w_ = 0
        return np.array(e)
    fixed = run(V, lambda w, l: 1.0); dbl = run(V, lambda w, l: min(2 ** l, 16.0))
    def dd(e): pk = np.maximum.accumulate(e); return ((e - pk) / pk).min() * 100
    rng = np.random.default_rng(7); fall_f = fall_d = 0
    for k in range(NS):
        v = seq_perm(rng)
        fall_f += dd(run(v, lambda w, l: 1.0)) < -50; fall_d += dd(run(v, lambda w, l: min(2 ** l, 16.0))) < -50
    fig, ax = newfig(f'Doubling after a loss vs fixed 1% · the {len(V)} real trades (entry rule ours) · risk capped at 16%')
    style(ax, right=False); ax.plot(fixed, color=UP, lw=2, label=f'fixed 1%: worst fall {dd(fixed):.0f}%'); ax.plot(dbl, color=DN, lw=2, label=f'double after each loss: worst fall {dd(dbl):.0f}%')
    ax.set_yscale('log'); ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v_, _: f'{v_:g}'))
    ax.axhline(100, color=SLATE, ls='--', lw=0.8); ax.set_xlabel('Trade number'); ax.set_ylabel('Account (start = 100, log)')
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=11, loc='upper left')
    box(ax, len(V) * 0.62, 30, f'Same trades in {NS} random orders: a fall of more than 50% in\n{fall_f/NS*100:.0f}% of orders (fixed 1%) vs {fall_d/NS*100:.0f}% (doubling)', color=DN, fs=10.5)
    save(fig, OUT + 'r13_gamblers_fallacy.png')
    FX.put('r13_dd_fixed', round(dd(fixed)), 'r13 real order'); FX.put('r13_dd_dbl', round(dd(dbl)), 'r13 real order')
    FX.put('r13_f50_fixed', round(fall_f / NS * 100), 'r13 random orders'); FX.put('r13_f50_dbl', round(fall_d / NS * 100), 'r13 random orders'); FX.put('r13_cap', 16, 'risk cap %')
    FX.put('r13_end_fixed', round(fixed[-1]), 'r13 real order end'); FX.put('r13_end_dbl', round(dbl[-1]), 'r13 real order end')
    print('r13', dd(fixed), dd(dbl), fall_f, fall_d)
FX.put('n_charts', len([x for x in os.listdir(OUT) if x.startswith('r') and x.endswith('.png')]), 'chart count')
FX.save()
