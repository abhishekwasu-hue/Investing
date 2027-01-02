"""Ch20 charts: risk and position sizing. Simulations use fixed random seeds (reproducible);
R-multiples of real trades come from the Ch19 spread scan (NIFTY bhavcopy)."""
import sys, os
sys.path.insert(0, '/home/claude/trade-data/research/course/ch18_Options_Option_Chain/charts')
from optstyle import *
from matplotlib.colors import LinearSegmentedColormap
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
only = sys.argv[1:]
def want(n): return not only or n in only
LOT = 65
WIN, RR = 0.45, 1.5          # reference system for simulations: 45% winners, avg win 1.5R, loss 1R  -> +0.125R per trade
def seq(n, rng, p=WIN, rr=RR):
    return np.where(rng.random(n) < p, rr, -1.0)
def equity(r, risk, start=1.0):
    return start * np.cumprod(1 + risk * r)
def maxdd(eq):
    pk = np.maximum.accumulate(np.concatenate([[1.0], eq])); e = np.concatenate([[1.0], eq]); return ((pk - e) / pk).max()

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
    save(fig, OUT + 'r01_sizing_flow.png')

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
    save(fig, OUT + 'r02_lots_table.png')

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
    save(fig, OUT + 'r03_r_multiples.png'); print('r03', len(wins), wins.mean(), len(loss), loss.mean(), rm.mean())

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
    save(fig, OUT + 'r04_expectancy_heatmap.png')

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
        ax.annotate(f'{nm}: needs {100/(1+aw/al):.0f}%, got {w:.0f}%', (aw / al, w), (aw / al + (0.35 if k == 'bull_put' else 1.2), w + (6 if k == 'bull_put' else -42)), color=col, fontsize=11, fontweight='bold', arrowprops=dict(arrowstyle='-', color=col, lw=0.8))
    save(fig, OUT + 'r05_breakeven_winrate.png')

# ---------------- 6 same trades, different risk % ----------------
if want('6'):
    rng = np.random.default_rng(7); r = seq(200, rng)
    fig, ax = newfig(f'Same 200 trades (45% winners, win 1.5R, loss 1R), four risk levels · simulation')
    style(ax, right=False)
    for risk, col in [(0.01, UP), (0.02, BLUE), (0.05, GOLD), (0.10, DN)]:
        eq = equity(r, risk) * 100; ax.plot(np.arange(1, 201), eq, color=col, lw=2, label=f'{risk*100:.0f}% risk per trade: end {eq[-1]:.0f}, worst drawdown {maxdd(eq/100)*100:.0f}%')
    ax.axhline(100, color=SLATE, lw=0.8, ls='--'); ax.set_xlabel('Trade number'); ax.set_ylabel('Account (start = 100)')
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5, loc='upper left')
    save(fig, OUT + 'r06_risk_levels.png')

# ---------------- 7 Monte Carlo fan 1% vs 5% ----------------
if want('7'):
    rng = np.random.default_rng(11); N, T = 300, 200
    fig, axs = newfig(f'{N} possible futures of the same system (45% win, 1.5R / 1R) · 200 trades · simulation', ncols=2, sharey=True)
    for ax, risk in zip(axs, [0.01, 0.05]):
        style(ax, right=False); ends = []; dds = []
        for k in range(N):
            eq = equity(seq(T, rng), risk) * 100; ends.append(eq[-1]); dds.append(maxdd(eq / 100))
            ax.plot(eq, color=GOLD if risk == 0.01 else DN, lw=0.5, alpha=0.18)
        ends = np.array(ends); dds = np.array(dds)
        ax.axhline(100, color=TXT, lw=1, ls='--'); ax.set_yscale('log'); ax.set_ylim(5, 2000)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:g}'))
        ax.set_title(f'{risk*100:.0f}% risk per trade', color=TXT, fontsize=12.5, fontweight='bold'); ax.set_xlabel('Trade number')
        ax.text(0.03, 0.96, f'median end: {np.median(ends):.0f}\nended below start: {(ends<100).mean()*100:.0f}%\nmedian worst drawdown: {np.median(dds)*100:.0f}%\nfell 50%+ at some point: {(dds>=0.5).mean()*100:.0f}%',
                transform=ax.transAxes, va='top', color=TXT, fontsize=11, bbox=dict(fc=BG, ec=GOLD, boxstyle='round,pad=0.4'))
        print('r07', risk, np.median(ends), (ends < 100).mean(), np.median(dds), (dds >= 0.5).mean())
    axs[0].set_ylabel('Account (start = 100, log)')
    save(fig, OUT + 'r07_monte_carlo.png')

# ---------------- 8 risk of ruin ----------------
if want('8'):
    rng = np.random.default_rng(3); risks = [0.005, 0.01, 0.02, 0.03, 0.05, 0.075, 0.10]; N, T = 4000, 200
    pr = []
    for risk in risks:
        hit = 0
        for k in range(N):
            eq = equity(seq(T, rng), risk)
            if eq.min() <= 0.5: hit += 1
        pr.append(hit / N * 100)
    fig, ax = newfig(f'Chance of losing HALF the account within 200 trades · a WINNING system (45%, 1.5R / 1R) · {N} simulations each')
    style(ax, right=False); xs = np.arange(len(risks))
    ax.bar(xs, pr, color=[UP if p < 5 else (GOLD if p < 25 else DN) for p in pr], width=0.65)
    for k, p in enumerate(pr): ax.text(k, p + 1.5, f'{p:.1f}%', color=TXT, ha='center', fontsize=12, fontweight='bold')
    ax.set_xticks(xs); ax.set_xticklabels([f'{r*100:g}%' for r in risks]); ax.set_xlabel('Risk per trade'); ax.set_ylabel('% of simulated accounts that fell 50%')
    ax.set_ylim(0, max(pr) * 1.18 + 5)
    save(fig, OUT + 'r08_risk_of_ruin.png'); print('r08', dict(zip(risks, pr)))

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
    save(fig, OUT + 'r09_drawdown_recovery.png')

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
    ax.set_xlabel('Losses in a row (N)'); ax.set_ylabel('Probability %'); ax.set_xticks(Ls); ax.set_ylim(0, 105)
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=11, loc='upper right')
    p6 = p_streak(100, 0.5, 6) * 100; tag(ax, f'50% win rate: {p6:.0f}% chance of\n6 losses in a row', (6, p6), (7.6, 75))
    save(fig, OUT + 'r10_losing_streaks.png')

# ---------------- 11 daily and monthly loss limits ----------------
if want('11'):
    rng = np.random.default_rng(21); days = 21
    # a bad month: same system but a cold patch; 2 trades per day max, risk 1% each
    res = []; cum = 0.0; stopped = False; stop_day = None; dl = -2.0; ml = -6.0
    rows = []
    for d_ in range(days):
        day = 0.0; tr = []
        if not stopped:
            for t in range(2):
                r = 1.5 if rng.random() < 0.33 else -1.0   # cold patch: 33% winners
                day += r; tr.append(r)
                if day <= dl: break
            cum += day
            if cum <= ml: stopped = True; stop_day = d_
        rows.append((d_ + 1, day, cum, len(tr)))
    df = pd.DataFrame(rows, columns=['d', 'day', 'cum', 'n'])
    fig, ax = newfig('One bad month with limits: 1% risk per trade, daily stop -2%, monthly stop -6% · simulation')
    style(ax, right=False)
    ax.bar(df.d, df.day, color=[UP if v > 0 else (DN if v < 0 else SLATE) for v in df.day], width=0.6, label='Day result %')
    ax.plot(df.d, df.cum, color=GOLD, lw=2.4, marker='o', label='Month so far %')
    ax.axhline(dl, color=DN, ls=':', lw=1.2); ax.axhline(ml, color=DN, ls='--', lw=1.6)
    ax.text(22.0, dl + 0.12, 'daily stop -2%', color=DN, fontsize=10.5, va='bottom'); ax.text(22.0, ml + 0.12, 'monthly stop -6%', color=DN, fontsize=10.5, va='bottom')
    if stop_day is not None:
        ax.axvspan(stop_day + 1.5, days + 0.5, color='#3A1F2B', alpha=0.6)
        ax.text((stop_day + days) / 2 + 1, 2.0, 'No new trades for the rest of the month:\nreview, paper trade, come back next month', color=TXT, fontsize=11.5, ha='center', fontweight='bold')
    ax.set_xlim(0.3, 26.5); ax.set_ylim(min(-7.5, df.cum.min() - 1), 3.5); ax.set_xlabel('Trading day of the month'); ax.set_ylabel('% of account')
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5, loc='lower left')
    save(fig, OUT + 'r11_loss_limits.png'); print('r11 stop day', stop_day, df.cum.iloc[-1])

# ---------------- 12 size step-down after losses ----------------
if want('12'):
    rng = np.random.default_rng(5); N, T = 2000, 200; base = 0.02
    fixed_dd, step_dd, fixed_end, step_end = [], [], [], []
    for k in range(N):
        r = seq(T, rng); eq1 = equity(r, base)
        acc = 1.0; size = base; ls = 0; ws = 0; e2 = []
        for x in r:
            acc *= 1 + size * x; e2.append(acc)
            if x < 0: ls += 1; ws = 0
            else: ws += 1; ls = 0
            if ls >= 2: size = base / 2
            if ws >= 2: size = base
        e2 = np.array(e2)
        fixed_dd.append(maxdd(eq1)); step_dd.append(maxdd(e2)); fixed_end.append(eq1[-1]); step_end.append(e2[-1])
    fig, (a1, a2) = newfig(f'Fixed 2% risk vs step-down (half size after 2 losses, back after 2 wins) · {N} simulations', ncols=2)
    for a in (a1, a2): style(a, right=False)
    b = np.linspace(0, 0.6, 31)
    a1.hist(np.array(fixed_dd) * 100, bins=b * 100, color=DN, alpha=0.6, label=f'fixed: median {np.median(fixed_dd)*100:.0f}%')
    a1.hist(np.array(step_dd) * 100, bins=b * 100, color=UP, alpha=0.6, label=f'step-down: median {np.median(step_dd)*100:.0f}%')
    a1.set_title('Worst drawdown in 200 trades', color=TXT, fontsize=12, fontweight='bold'); a1.set_xlabel('Drawdown %'); a1.set_ylabel('Simulations')
    a1.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5)
    lb = np.log10(np.array(fixed_end)); ls_ = np.log10(np.array(step_end)); bb = np.linspace(min(lb.min(), ls_.min()), max(lb.max(), ls_.max()), 31)
    a2.hist(lb, bins=bb, color=DN, alpha=0.6, label=f'fixed: median end {np.median(fixed_end)*100:.0f}')
    a2.hist(ls_, bins=bb, color=UP, alpha=0.6, label=f'step-down: median end {np.median(step_end)*100:.0f}')
    a2.set_title('Account after 200 trades (start 100)', color=TXT, fontsize=12, fontweight='bold'); a2.set_xlabel('Account (log scale)')
    a2.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{10**v*100:.0f}'))
    a2.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5)
    save(fig, OUT + 'r12_step_down.png'); print('r12', np.median(fixed_dd), np.median(step_dd), np.median(fixed_end), np.median(step_end))

# ---------------- 13 gambler's fallacy: doubling after losses ----------------
if want('13'):
    rng = np.random.default_rng(13); T = 1000; N = 8
    fig, ax = newfig('Doubling after a loss (martingale) vs fixed 1% risk · 50% win, 1R / 1R coin-flip trades · simulation')
    style(ax, right=False)
    blow = 0
    for k in range(N):
        r = np.where(rng.random(T) < 0.5, 1.0, -1.0)
        acc = 100.0; bet = 1.0; e = []
        for x in r:
            b = min(bet, acc)
            acc += b * x; e.append(acc)
            bet = 1.0 if x > 0 else bet * 2
            if acc <= 0: break
        e = np.array(e + [np.nan] * (T - len(e))); ax.plot(e, color=DN, lw=1.6, alpha=0.85, label='double after loss' if k == 0 else None)
        if np.nanmin(e) <= 0: blow += 1; ax.plot(np.nanargmin(e), 0, 'x', color=TXT, ms=10, mew=2)
        f = equity(r, 0.01) * 100; ax.plot(f, color=UP, lw=1.2, alpha=0.8, label='fixed 1% risk' if k == 0 else None)
    ax.axhline(100, color=SLATE, ls='--', lw=0.8); ax.set_xlabel('Trade number'); ax.set_ylabel('Account (start = 100)'); ax.set_ylim(-5, 460)
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=11, loc='upper left')
    box(ax, T * 0.7, 420, f'{blow} of {N} doubling accounts wiped out (x)\nslow small gains, then one long losing run', color=DN, fs=11)
    save(fig, OUT + 'r13_gamblers_fallacy.png'); print('r13 blow', blow)
