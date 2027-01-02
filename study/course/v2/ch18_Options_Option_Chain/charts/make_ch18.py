"""Ch18 v2 charts: options basics + option chain reading. Real data = NSE F&O bhavcopy (NIFTY, 2018-12..2024-03) + data_pack.
v2 changes (SOURCE_AUDIT/v2/ch18): model charts c07/c08 lose their numbers (label "model, assumed IV"); c13 reads PCR the
book's way (crowd, contrarian); c15 is an observation in two examples; general (MARK-GENERAL) charts carry a grey tag;
every slide number is written to facts_v2.json."""
import sys, os
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from d_optstyle import *
from d_kbfacts import put_kb
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
only = sys.argv[1:]
def want(n): return not only or n in only
FX = Facts(OUT + 'facts_v2.json'); put_kb(FX)

d = bhav(); OPT = d[d.instrument == 'OPT']; FUT = d[d.instrument == 'FUT']
S = spot()
st = pd.read_pickle(SCR + 'optstats.pkl') if os.path.exists(SCR + 'optstats.pkl') else None
LK = 1e5

def chain(date, exp):
    g = OPT[(OPT.date == pd.Timestamp(date)) & (OPT.expiry == pd.Timestamp(exp))]
    c = g[g.opt_type == 'CE'].set_index('strike'); p = g[g.opt_type == 'PE'].set_index('strike')
    return c, p

def futF(date, exp):
    f = FUT[(FUT.date == pd.Timestamp(date)) & (FUT.expiry == pd.Timestamp(exp))]
    return f.close.iloc[0] if len(f) else None

# ---------------- 1-2 payoff of call / put, buyer vs seller ----------------
def payoff_pair(cp, name):
    K, prem = 22000, 150
    x = np.linspace(21400, 22600, 400)
    pay = np.maximum(x - K, 0) - prem if cp == 'CE' else np.maximum(K - x, 0) - prem
    be = K + prem if cp == 'CE' else K - prem
    fig, axs = newfig(f'NIFTY · {"Call" if cp=="CE" else "Put"} option · payoff at expiry (strike 22000, premium 150) · schematic', ncols=2)
    for ax, sgn, who in [(axs[0], 1, 'BUYER (long)'), (axs[1], -1, 'SELLER (short / writer)')]:
        y = sgn * pay
        ax.fill_between(x, y, 0, where=y >= 0, color=UP, alpha=0.25); ax.fill_between(x, y, 0, where=y < 0, color=DN, alpha=0.25)
        ax.plot(x, y, color=GOLD, lw=2.2); ax.axhline(0, color=SLATE, lw=1); ax.axvline(K, color=SLATE, lw=0.8, ls='--')
        style(ax, right=False); ax.set_ylim(-650, 650); ax.set_xlabel('NIFTY at expiry'); ax.set_ylabel('Profit / loss (points)')
        ax.set_title(f'{"Call" if cp=="CE" else "Put"} {who}', color=TXT, fontsize=12, fontweight='bold')
        box(ax, be, 0, f'Breakeven {be:,}', color=TXT, fs=10)
        if sgn == 1:
            box(ax, 21700 if cp == 'CE' else 22300, -230, 'Max loss = premium 150', color=DN, fs=10)
            box(ax, 22380 if cp == 'CE' else 21620, 470, 'Profit grows\nwith the move', color=UP, fs=10)
        else:
            box(ax, 21700 if cp == 'CE' else 22300, 260, 'Max profit = premium 150', color=UP, fs=10)
            box(ax, 22380 if cp == 'CE' else 21620, -470, 'Loss grows\nwith the move', color=DN, fs=10)
        ax.text(K, -620, 'Strike 22,000', color=SLATE, fontsize=10, ha='center')
    gen_tag(fig, 'standard payoff · general information (outside our library)')
    save(fig, OUT + name)
    FX.put('pay_K', K, 'schematic input c01/c02'); FX.put('pay_prem', prem, 'schematic input c01/c02'); FX.put('pay_be_' + cp, be, 'K +/- premium')
if want('1'): payoff_pair('CE', 'c01_call_payoff.png')
if want('2'): payoff_pair('PE', 'c02_put_payoff.png')

# ---------------- 3 real chain: premium = intrinsic + time value ----------------
DATE3, EXP3 = '2023-07-03', '2023-07-27'
if want('3'):
    c, p = chain(DATE3, EXP3); F = futF(DATE3, EXP3); s0 = S.close.get(pd.Timestamp(DATE3))
    ks = [k for k in c.index if 18800 <= k <= 19900 and k % 100 == 0 and c.volume.get(k, 0) > 0 and p.volume.get(k, 0) > 0]
    fig, axs = newfig(f'NIFTY · monthly options (expiry {pd.Timestamp(EXP3):%d %b %y}) on {pd.Timestamp(DATE3):%d %b %y} · premium = intrinsic + time value', ncols=2)
    for ax, side, tab in [(axs[0], 'CE', c), (axs[1], 'PE', p)]:
        pr = np.array([tab.close.get(k, np.nan) for k in ks]); intr = np.array([max(s0 - k, 0) if side == 'CE' else max(k - s0, 0) for k in ks])
        tv = np.maximum(pr - intr, 0); xs = np.arange(len(ks))
        ax.bar(xs, intr, color=UP if side == 'CE' else DN, width=0.7, label='Intrinsic value')
        ax.bar(xs, tv, bottom=intr, color=GOLD, width=0.7, alpha=0.85, label='Time value')
        style(ax, right=False); ax.set_xticks(xs); ax.set_xticklabels([f'{int(k)}' for k in ks], rotation=60, fontsize=9)
        atm = int(np.argmin(abs(np.array(ks) - s0))); ax.axvline(atm + (s0 - ks[atm]) / 100, color=TXT, lw=1, ls='--')
        ax.set_title(f'{"Call (CE)" if side=="CE" else "Put (PE)"} premium by strike', color=TXT, fontsize=12, fontweight='bold')
        ax.set_ylabel('Premium (points)'); ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper right' if side == 'CE' else 'upper left')
        ymax = np.nanmax(pr) * 1.45; ax.set_ylim(0, ymax)
        ax.text(atm + (s0 - ks[atm]) / 100, ymax * 0.62, f'Spot {s0:,.0f}', color=TXT, fontsize=10, ha='center', fontweight='bold', bbox=dict(fc=BG, ec=TXT, boxstyle='round,pad=0.25'))
        k1 = ks[atm]; i1 = atm
        box(ax, i1, pr[i1] + ymax * 0.07, f'ATM {int(k1)}: {pr[i1]:.0f}\n(mostly time value)', fs=9.5)
        j = 2 if side == 'CE' else len(ks) - 3
        box(ax, 3.2 if side == 'CE' else len(ks) - 4.2, ymax * 0.86, f'ITM {int(ks[j])}: {pr[j]:.0f}\n= {intr[j]:.0f} intrinsic + {tv[j]:.0f} time', fs=9.5, color=UP if side == 'CE' else DN)
        ax.plot([j, 3.2 if side == 'CE' else len(ks) - 4.2], [pr[j], ymax * 0.8], color=UP if side == 'CE' else DN, lw=0.9)
    save(fig, OUT + 'c03_intrinsic_time.png')
    print('c03', s0, F)
    FX.put('c03_date', DATE3, 'c03'); FX.put('c03_exp', EXP3, 'c03'); FX.put('c03_spot', round(s0), 'c03 NIFTY close')
    k19 = 19000; FX.put('c03_k19000_ce', round(c.close[k19]), 'c03 bhav close 19000 CE'); FX.put('c03_k19000_intr', round(s0 - k19), 'c03 spot-19000')
    FX.put('c03_k19000_tv', round(c.close[k19]) - round(s0 - k19), 'c03 premium - intrinsic'); kat = int(round(s0 / 100) * 100)
    FX.put('c03_atm_k', kat, 'c03 ATM strike'); FX.put('c03_atm_ce', round(c.close[kat]), 'c03 ATM CE close')

# ---------------- 4 moneyness ladder (real date) ----------------
if want('4'):
    s0 = S.close.get(pd.Timestamp(DATE3))
    fig, ax = newfig(f'NIFTY · moneyness of strikes with spot {s0:,.0f} ({pd.Timestamp(DATE3):%d %b %y})')
    ks = np.arange(18900, 19900, 100); style(ax, right=False)
    ax.set_xlim(-0.5, 3.5); ax.set_ylim(18820, 19900); ax.set_xticks([])
    ax.axhline(s0, color=GOLD, lw=2); box(ax, 1.5, s0, f'Spot {s0:,.0f}', fs=12)
    for k in ks:
        ax.text(1.5, k, f'{k}', color=TXT, fontsize=12, ha='center', va='center', fontweight='bold') if abs(k - s0) > 40 else None
        cm = 'ITM' if k < s0 - 50 else ('ATM' if abs(k - s0) <= 50 else 'OTM'); pm = 'ITM' if k > s0 + 50 else ('ATM' if abs(k - s0) <= 50 else 'OTM')
        col = {'ITM': UP, 'ATM': GOLD, 'OTM': SLATE}
        ax.text(0.3, k, cm, color=col[cm], fontsize=12, ha='center', va='center', fontweight='bold')
        ax.text(2.7, k, pm, color=col[pm], fontsize=12, ha='center', va='center', fontweight='bold')
    ax.text(0.3, 19840, 'CALL (CE)', color=TXT, fontsize=13, ha='center', fontweight='bold')
    ax.text(1.5, 19840, 'STRIKE', color=TXT, fontsize=13, ha='center', fontweight='bold')
    ax.text(2.7, 19840, 'PUT (PE)', color=TXT, fontsize=13, ha='center', fontweight='bold')
    ax.text(3.3, 19600, 'Strikes above spot:\ncall OTM, put ITM', color=TXT, fontsize=10.5, ha='center', va='center')
    ax.text(3.3, 19050, 'Strikes below spot:\ncall ITM, put OTM', color=TXT, fontsize=10.5, ha='center', va='center')
    ax.set_yticks([]); ax.grid(False)
    gen_tag(fig, 'standard definition · general information (outside our library)')
    save(fig, OUT + 'c04_moneyness.png')

# ---------------- 5 time decay: median ATM straddle vs days to expiry (real, all monthly expiries) ----------------
if want('5'):
    mexp = sorted(FUT.expiry.unique())
    recs = []
    for e in mexp:
        g = OPT[(OPT.expiry == e)]
        for dt, gg in g.groupby('date'):
            dte = (e - dt).days
            if dte > 35 or dt not in S.index: continue
            s0 = S.close[dt]; K = gg.strike.unique(); k = K[np.argmin(abs(K - s0))]
            a = gg[gg.strike == k]
            if len(a) < 2: continue
            recs.append((e, dte, a.close.sum() / s0 * 100))
    r = pd.DataFrame(recs, columns=['e', 'dte', 'pct'])
    # normalise each expiry by its value at dte nearest 30
    norm_ = []
    for e, g in r.groupby('e'):
        b = g[(g.dte >= 28) & (g.dte <= 32)]
        if not len(b): continue
        base = b.pct.iloc[0]; norm_.append(g.assign(rel=g.pct / base * 100))
    rn = pd.concat(norm_); med = rn.groupby('dte').rel.median().sort_index(ascending=False); med = med[med.index <= 30]
    n_e = rn.e.nunique()
    fig, ax = newfig(f'NIFTY · time decay of the ATM straddle (call + put) in the last 30 days · median of {n_e} monthly expiries')
    style(ax, right=False)
    for e, g in rn.groupby('e'):
        g = g[g.dte <= 30].sort_values('dte'); ax.plot(g.dte, g.rel, color=SLATE, lw=0.5, alpha=0.25)
    ax.plot(med.index, med.values, color=GOLD, lw=3, marker='o', ms=4)
    t = np.linspace(30, 0, 100); ax.plot(t, 100 * np.sqrt(t / 30), color=UP, lw=1.5, ls='--')
    ax.set_xlim(31, -0.5); ax.set_ylim(0, 160); ax.set_xlabel('Calendar days left to expiry'); ax.set_ylabel('Value, % of 30 days before')
    v15 = med.loc[med.index[np.argmin(abs(med.index - 15))]]; v5 = med.loc[med.index[np.argmin(abs(med.index - 5))]]
    tag(ax, f'15 days left: ~{v15:.0f}% still left\n(half the time gone, ~{100-v15:.0f}% lost)', (15, v15), (20, 135))
    tag(ax, f'5 days left: ~{v5:.0f}% left\ndecay is fastest near expiry', (5, v5), (9, 118))
    box(ax, 26, 25, 'Gold = median (real)   Green dashed = square-root-of-time model', color=TXT, fs=10)
    save(fig, OUT + 'c05_time_decay.png'); print('c05', n_e, v15, v5)
    FX.put('c05_n_exp', n_e, 'c05 monthly expiries'); FX.put('c05_v15', round(v15), 'c05 median % left at 15 days'); FX.put('c05_v5', round(v5), 'c05 median % left at 5 days')
    FX.put('c05_lost15', 100 - round(v15), 'c05'); FX.put('c05_years', [str(rn.e.min().year), str(rn.e.max().year)], 'c05 expiry span')
    FX.put('c05_d15', 15, 'c05 read point'); FX.put('c05_d5', 5, 'c05 read point'); FX.put('c05_d30', 30, 'c05 base day')

# ---------------- 6 one strike through its life: premium converges to intrinsic ----------------
EXP6 = '2023-11-30'
if want('6'):
    e = pd.Timestamp(EXP6); g = OPT[OPT.expiry == e]; days = sorted(g.date.unique()); days = [x for x in days if (e - x).days <= 40]
    s_start = S.close[days[0]]; k = round(s_start / 100) * 100
    ce = g[(g.strike == k) & (g.opt_type == 'CE')].set_index('date').close.reindex(days)
    pe = g[(g.strike == k) & (g.opt_type == 'PE')].set_index('date').close.reindex(days)
    sp = S.close.reindex(days).ffill()
    fig, (a1, a2) = newfig(f'NIFTY · {k} strike call and put of the {e:%d %b %y} expiry · premium melts to intrinsic value', nrows=2, gridspec_kw=dict(height_ratios=[1, 1.4]), sharex=True)
    xs = np.arange(len(days)); style(a1); style(a2)
    a1.plot(xs, sp.values, color=TXT, lw=1.8); a1.axhline(k, color=GOLD, lw=1, ls='--'); a1.set_ylabel('NIFTY spot')
    a1.text(0.3, k, f' strike {k}', color=GOLD, fontsize=10, va='bottom', fontweight='bold')
    a2.plot(xs, ce.values, color=UP, lw=2, label=f'{k} CE premium'); a2.plot(xs, pe.values, color=DN, lw=2, label=f'{k} PE premium')
    a2.plot(xs, np.maximum(sp.values - k, 0), color=UP, lw=1, ls=':', label='CE intrinsic'); a2.plot(xs, np.maximum(k - sp.values, 0), color=DN, lw=1, ls=':', label='PE intrinsic')
    a2.set_ylabel('Premium (points)'); a2.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper left', ncol=2)
    xt(a2, days, n=8, fmt='%d %b')
    tag(a2, f'Start: CE {ce.iloc[0]:.0f} / PE {pe.iloc[0]:.0f}\nmostly time value', (0, max(ce.iloc[0], pe.iloc[0])), (7, max(ce.max(), pe.max()) * 0.75))
    tag(a2, f'Expiry: CE {ce.iloc[-1]:.0f}, PE {pe.iloc[-1]:.2f}\nonly intrinsic left', (len(xs) - 1, ce.iloc[-1]), (len(xs) - 9, ce.iloc[-1] * 0.45))
    a2.set_ylim(0, max(ce.max(), pe.max()) * 1.35)
    save(fig, OUT + 'c06_expiry_converge.png'); print('c06', k, ce.iloc[0], pe.iloc[0], ce.iloc[-1], pe.iloc[-1], sp.iloc[-1])
    FX.put('c06_k', k, 'c06 strike'); FX.put('c06_ce0', round(ce.iloc[0]), 'c06'); FX.put('c06_pe0', round(pe.iloc[0]), 'c06')
    FX.put('c06_ce_end', round(ce.iloc[-1]), 'c06'); FX.put('c06_pe_end', round(pe.iloc[-1], 2), 'c06'); FX.put('c06_exp', EXP6, 'c06')
    FX.put('c06_start', str(pd.Timestamp(days[0]).date()), 'c06 first day'); FX.put('c06_spot_max', int(sp.max() // 100 * 100), 'c06 spot high, floored to 100')

# ---------------- 7 delta & gamma vs spot (model) ----------------
if want('7'):
    K = 22000; x = np.linspace(21000, 23000, 300); vol = 0.13
    fig, (a1, a2) = newfig('Delta and Gamma of an at-the-money call vs spot · model, assumed IV (shape only)', ncols=2)
    for T, col, lab in [(30 / 365, SLATE, '30 days left'), (7 / 365, BLUE, '7 days left'), (1 / 365, GOLD, '1 day left')]:
        g = np.array([greeks(s, K, T, vol, 'CE') for s in x])
        a1.plot(x, g[:, 0], color=col, lw=2, label=lab); a2.plot(x, g[:, 1] * 1e4, color=col, lw=2, label=lab)
    for a, t, yl in [(a1, 'Delta: option move per 1 point of NIFTY', 'Delta'), (a2, 'Gamma: how fast Delta changes', 'Gamma (x 10,000)')]:
        style(a, right=False); a.axvline(K, color=SLATE, ls='--', lw=0.8); a.set_title(t, color=TXT, fontsize=11.5, fontweight='bold'); a.set_ylabel(yl); a.set_xlabel('NIFTY spot')
        a.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper left')
    box(a1, 22000, 0.5, 'ATM', fs=10); box(a1, 22700, 0.88, 'deep ITM: moves\nalmost 1:1 with price', fs=10, color=UP); box(a1, 21300, 0.12, 'far OTM', fs=10, color=DN)
    for a in (a1, a2): a.set_xticklabels([]); a.set_xlabel('spot (strike at the dashed line)')
    a2.set_yticklabels([])
    model_tag(fig, 'model curve, assumed IV · numbers not used on the slide')
    gen_tag(fig, 'general information (outside our library)')
    save(fig, OUT + 'c07_delta_gamma.png')

# ---------------- 8 theta and vega vs days left (model) ----------------
if want('8'):
    K = 22000; F = 22000; vol = 0.13; dte = np.arange(60, 0, -1)
    th = [greeks(F, K, t / 365, vol, 'CE')[2] for t in dte]; vg = [greeks(F, K, t / 365, vol, 'CE')[3] for t in dte]
    pr = [b76(F, K, t / 365, vol, 'CE') for t in dte]
    fig, (a1, a2) = newfig('At-the-money call: Theta and Vega vs days left · model, assumed IV (shape only)', ncols=2)
    a1.plot(dte, np.abs(th), color=DN, lw=2.4); a1.set_xlim(61, 0); style(a1, right=False)
    a1.set_title('Theta: premium lost per day', color=TXT, fontsize=11.5, fontweight='bold'); a1.set_xlabel('Days left'); a1.set_ylabel('Points lost per day')
    tag(a1, 'far from expiry: slow decay', (55, abs(th[5])), (42, abs(th[-1]) * 0.55))
    tag(a1, 'near expiry: fastest decay', (2, abs(th[-2])), (16, abs(th[-2]) * 0.9))
    a1.set_yticklabels([]); a1.set_ylabel('Premium lost per day (shape)')
    a2.plot(dte, vg, color=BLUE, lw=2.4); a2.set_xlim(61, 0); style(a2, right=False)
    a2.set_title('Vega: premium change for 1 IV point', color=TXT, fontsize=11.5, fontweight='bold'); a2.set_xlabel('Days left'); a2.set_ylabel('Points per 1% IV')
    tag(a2, 'long expiry: more IV-sensitive', (55, vg[5]), (36, vg[0] * 0.8))
    tag(a2, 'near expiry: small vega', (5, vg[-5]), (18, vg[0] * 0.35))
    a2.set_yticklabels([]); a2.set_ylabel('Change for an IV move (shape)')
    for a in (a1, a2): a.set_xticklabels([]); a.set_xlabel('days left to expiry  ->  expiry')
    model_tag(fig, 'model curve, assumed IV · numbers not used on the slide')
    save(fig, OUT + 'c08_theta_vega.png')

# ---------------- 9 IV history (real) ----------------
if want('9'):
    ivs = pd.read_pickle(SCR + 'ivts.pkl')
    v = ivs.iv * 100; v = v.rolling(3, min_periods=1).median()
    fig, (a1, a2) = newfig('NIFTY · implied volatility of near-month ATM options (from NSE bhavcopy prices) and NIFTY spot', nrows=2, sharex=True, gridspec_kw=dict(height_ratios=[1, 1.2]))
    sp = S.close.reindex(v.index).ffill(); xs = np.arange(len(v)); style(a1); style(a2)
    a1.plot(xs, sp.values, color=TXT, lw=1.2); a1.set_ylabel('NIFTY')
    a2.fill_between(xs, v.values, color=GOLD, alpha=0.25); a2.plot(xs, v.values, color=GOLD, lw=1.2); a2.set_ylabel('ATM IV %')
    xt(a2, v.index, n=8, fmt='%b %y')
    i = int(np.nanargmax(v.values)); tag(a2, f'Crash: IV ~{v.values[i]:.0f}%\n(premiums very costly)', (i, v.values[i]), (i + 140, v.values[i] * 0.85))
    lo = v[v.index > '2023-01-01']; j = list(v.index).index(lo.idxmin()); tag(a2, f'Calm market: IV ~{lo.min():.0f}%\n(premiums cheap)', (j, lo.min()), (j - 160, 45))
    tag(a1, 'Fall', (i, sp.values[i]), (i + 60, sp.values[i] - 800), color=DN)
    a2.axhline(np.nanmedian(v.values), color=SLATE, lw=0.8, ls='--'); a2.text(5, np.nanmedian(v.values) + 2, f'median {np.nanmedian(v.values):.0f}%', color=SLATE, fontsize=10)
    save(fig, OUT + 'c09_iv_history.png')
    FX.put('c09_iv_max', round(v.values[i]), 'c09 max ATM IV % (3-day median)'); FX.put('c09_iv_max_date', str(v.index[i].date()), 'c09')
    FX.put('c09_iv_median', round(np.nanmedian(v.values)), 'c09 median ATM IV %'); FX.put('c09_iv_low2023', round(lo.min()), 'c09 lowest IV after 2023-01-01')
    q23 = v[(v.index >= '2023-01-01') & (v.index < '2024-01-01')]; FX.put('c09_iv_2023_p25_p75', [round(q23.quantile(.25)), round(q23.quantile(.75))], 'c09 2023 IV quartiles')
    FX.put('c09_years', [str(v.index[0].year), str(v.index[-1].year)], 'c09 span')

# ---------------- 10 IV smile (real) ----------------
DATE10, EXP10 = '2023-09-01', '2023-09-28'
if want('10'):
    c, p = chain(DATE10, EXP10); F = futF(DATE10, EXP10); T = (pd.Timestamp(EXP10) - pd.Timestamp(DATE10)).days / 365
    ks = [k for k in c.index if F - 1300 <= k <= F + 1000 and k % 100 == 0]
    ivp = [iv(p.close[k], F, k, T, 'PE') * 100 if k in p.index and p.volume.get(k, 0) > 0 else np.nan for k in ks]
    ivc = [iv(c.close[k], F, k, T, 'CE') * 100 if c.volume.get(k, 0) > 0 else np.nan for k in ks]
    otm = [ivp[i] if k < F else ivc[i] for i, k in enumerate(ks)]
    fig, ax = newfig(f'NIFTY · implied volatility by strike (skew) · {pd.Timestamp(DATE10):%d %b %y}, expiry {pd.Timestamp(EXP10):%d %b %y}')
    style(ax, right=False); ax.plot(ks, otm, color=GOLD, lw=2.4, marker='o', ms=5)
    ax.axvline(F, color=TXT, ls='--', lw=1); ax.set_xlabel('Strike'); ax.set_ylabel('Implied volatility % (OTM option used)')
    ymin, ymax = np.nanmin(otm), np.nanmax(otm); ax.set_ylim(ymin - 2, ymax + 3)
    box(ax, F, ymax + 1.5, f'Futures {F:,.0f}', color=TXT, fs=10)
    tag(ax, f'OTM puts (downside): IV ~{otm[0]:.0f}%\ncrash protection is costlier', (ks[0], otm[0]), (ks[0] + 450, ymax - 1))
    k2 = ks[-1]; tag(ax, f'OTM calls: IV ~{otm[-1]:.0f}%', (k2, otm[-1]), (k2 - 350, otm[-1] + 2.2))
    save(fig, OUT + 'c10_iv_smile.png'); print('c10', F, otm)
    ia = int(np.argmin([abs(k - F) for k in ks]))
    FX.put('c10_date', DATE10, 'c10'); FX.put('c10_exp', EXP10, 'c10'); FX.put('c10_iv_low_put', round(otm[0]), 'c10 lowest strike OTM put IV %')
    FX.put('c10_iv_atm', round(otm[ia]), 'c10 IV at strike nearest futures'); FX.put('c10_iv_call', round(otm[-1]), 'c10 highest strike OTM call IV %')

# ---------------- 11 OI by strike (real) ----------------
DATE11, EXP11 = '2023-07-17', '2023-07-20'
if want('11'):
    c, p = chain(DATE11, EXP11); s0 = S.close[pd.Timestamp(DATE11)]
    ks = [k for k in c.index if 19200 <= k <= 20300 and k % 50 == 0]
    co = np.array([c.oi.get(k, 0) for k in ks]) / LK; po = np.array([p.oi.get(k, 0) for k in ks]) / LK
    fig, ax = newfig(f'NIFTY · open interest by strike · {pd.Timestamp(DATE11):%d %b %y} (weekly expiry {pd.Timestamp(EXP11):%d %b %y})')
    style(ax, right=False); xs = np.arange(len(ks))
    ax.bar(xs - 0.2, po, 0.4, color=UP, label='Put OI (writers below price = support)'); ax.bar(xs + 0.2, co, 0.4, color=DN, label='Call OI (writers above price = resistance)')
    ax.set_xticks(xs); ax.set_xticklabels([str(int(k)) for k in ks], rotation=60, fontsize=9); ax.set_ylabel('Open interest (lakh units)')
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper right')
    sx = (s0 - ks[0]) / 50; ax.axvline(sx, color=GOLD, lw=1.6, ls='--'); ymax = max(co.max(), po.max()) * 1.25; ax.set_ylim(0, ymax)
    box(ax, sx, ymax * 0.9, f'Spot {s0:,.0f}', fs=11)
    ic, ip = int(np.argmax(co)), int(np.argmax(po))
    tag(ax, f'Call wall {int(ks[ic])}\n{co[ic]:.0f} lakh', (ic + 0.2, co[ic]), (ic - 2.5, ymax * 0.75), color=DN)
    tag(ax, f'Put wall {int(ks[ip])}\n{po[ip]:.0f} lakh', (ip - 0.2, po[ip]), (ip - 5, ymax * 0.97), color=UP)
    save(fig, OUT + 'c11_oi_by_strike.png'); print('c11', s0, ks[ic], ks[ip])
    FX.put('c11_date', DATE11, 'c11'); FX.put('c11_exp', EXP11, 'c11'); FX.put('c11_spot', round(s0), 'c11'); FX.put('c11_cwall', int(ks[ic]), 'c11')
    FX.put('c11_cwall_lakh', round(co[ic]), 'c11'); FX.put('c11_pwall', int(ks[ip]), 'c11'); FX.put('c11_pwall_lakh', round(po[ip]), 'c11')
    FX.put('c11_exp_close', round(S.close[pd.Timestamp(EXP11)]), 'c11 NIFTY close on expiry')

# ---------------- 12 change in OI by strike (real) ----------------
D12a, D12b, EXP12 = '2023-07-17', '2023-07-19', '2023-07-20'
if want('12'):
    c1, p1 = chain(D12a, EXP12); c2, p2 = chain(D12b, EXP12); s0 = S.close[pd.Timestamp(D12b)]
    ks = [k for k in c2.index if 19400 <= k <= 20200 and k % 50 == 0]
    dc = np.array([c2.oi.get(k, 0) - c1.oi.get(k, 0) for k in ks]) / LK; dp = np.array([p2.oi.get(k, 0) - p1.oi.get(k, 0) for k in ks]) / LK
    fig, ax = newfig(f'NIFTY · change in OI by strike from {pd.Timestamp(D12a):%d %b} to {pd.Timestamp(D12b):%d %b %y} (weekly expiry {pd.Timestamp(EXP12):%d %b})')
    style(ax, right=False); xs = np.arange(len(ks))
    ax.bar(xs - 0.2, dp, 0.4, color=UP, label='Put OI change'); ax.bar(xs + 0.2, dc, 0.4, color=DN, label='Call OI change'); ax.axhline(0, color=SLATE)
    ax.set_xticks(xs); ax.set_xticklabels([str(int(k)) for k in ks], rotation=60, fontsize=9); ax.set_ylabel('Change in OI (lakh units)')
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper left')
    sx = (s0 - ks[0]) / 50; ax.axvline(sx, color=GOLD, lw=1.6, ls='--'); y0, y1 = min(dc.min(), dp.min()) * 1.3, max(dc.max(), dp.max()) * 1.3; ax.set_ylim(y0, y1)
    box(ax, sx, y1 * 0.88, f'Spot {s0:,.0f}', fs=11)
    ip = int(np.argmax(dp)); tag(ax, f'Fresh put writing at {int(ks[ip])}\n+{dp[ip]:.0f} lakh: support built', (ip - 0.2, dp[ip]), (ip - 2.5, y1 * 0.7), color=UP)
    ic = int(np.argmin(dc)); tag(ax, f'Calls closed at {int(ks[ic])}\n{dc[ic]:.0f} lakh', (ic + 0.2, dc[ic]), (2, y0 * 0.75), color=DN)
    save(fig, OUT + 'c12_change_oi.png'); print('c12', s0)
    FX.put('c12_from', D12a, 'c12'); FX.put('c12_to', D12b, 'c12'); FX.put('c12_spot_from', round(S.close[pd.Timestamp(D12a)]), 'c12'); FX.put('c12_spot_to', round(s0), 'c12')
    FX.put('c12_pe_k', int(ks[ip]), 'c12'); FX.put('c12_pe_add', round(dp[ip]), 'c12 lakh'); FX.put('c12_ce_k', int(ks[ic]), 'c12'); FX.put('c12_ce_cut', round(dc[ic]), 'c12 lakh')

# ---------------- 13 PCR over time (real) ----------------
if want('13'):
    pcr = st.pcr_all.rolling(5).mean(); sp = st.spot.ffill()
    fig, (a1, a2) = newfig('NIFTY · put-call ratio (total put OI / call OI, all expiries, 5-day average) and spot', nrows=2, sharex=True, gridspec_kw=dict(height_ratios=[1, 1]))
    xs = np.arange(len(st)); style(a1); style(a2)
    a1.plot(xs, sp.values, color=TXT, lw=1.2); a1.set_ylabel('NIFTY')
    a2.plot(xs, pcr.values, color=GOLD, lw=1.3); a2.axhline(1, color=SLATE, lw=0.8, ls='--'); a2.set_ylabel('PCR')
    hi, lo = pcr.quantile(0.95), pcr.quantile(0.05)
    a2.axhline(hi, color=UP, lw=0.8, ls=':'); a2.axhline(lo, color=DN, lw=0.8, ls=':')
    a2.text(len(xs) * 0.995, hi + 0.03, f'top 5%: {hi:.2f}', color=UP, fontsize=10, ha='right'); a2.text(len(xs) * 0.995, lo - 0.1, f'bottom 5%: {lo:.2f}', color=DN, fontsize=10, ha='right')
    xt(a2, st.index, n=8, fmt='%b %y')
    i = int(np.nanargmin(pcr.values)); tag(a2, f'PCR low {pcr.values[i]:.2f}\nmany calls: optimistic crowd', (i, pcr.values[i]), (i + 170, 1.72), color=DN)
    j = int(np.nanargmax(pcr.values)); tag(a2, f'PCR high {pcr.values[j]:.2f}\nmany puts: pessimistic crowd', (j, pcr.values[j]), (j - 150, 1.75), color=UP)
    model_tag(fig, "book reading: crowd sentiment, read contrarian after the extreme reverses; the book's ratio uses equity-option volume, this chart uses index OI")
    save(fig, OUT + 'c13_pcr_history.png'); print('c13', st.index[i], st.index[j])
    FX.put('c13_chart_min', round(pcr.values[i], 2), 'c13 chart tag'); FX.put('c13_chart_max', round(pcr.values[j], 2), 'c13 chart tag'); FX.put('c13_hi', round(hi, 2), 'c13 95th pct 5-day PCR'); FX.put('c13_lo', round(lo, 2), 'c13 5th pct'); FX.put('c13_tail_pct', 5, 'c13 quantile tail')
    FX.put('c13_years', [str(st.index[0].year), str(st.index[-1].year)], 'c13 span'); FX.put('c13_win', 5, 'c13 rolling days')

# ---------------- 14 max pain vs expiry close (real, monthly expiries) ----------------
if want('14'):
    rows = []
    for e, g in st.groupby('mo'):
        g = g[g.index < e]
        if len(g) < 6 or e not in S.index: continue
        r = g.iloc[-5]; rows.append((e, r.maxpain_m, r.spot, S.close[e]))
    m = pd.DataFrame(rows, columns=['e', 'mp', 's5', 'ec']); m['err_mp'] = (m.ec - m.mp).abs(); m['err_s'] = (m.ec - m.s5).abs()
    fig, (a1, a2) = newfig(f'NIFTY · max pain (5 sessions before expiry) vs actual expiry close · {len(m)} monthly expiries', ncols=2, gridspec_kw=dict(width_ratios=[1.6, 1]))
    xs = np.arange(len(m)); style(a1, right=False); style(a2, right=False)
    a1.plot(xs, m.ec, color=TXT, lw=1.6, marker='o', ms=3, label='Expiry close'); a1.plot(xs, m.mp, color=GOLD, lw=1.2, ls='--', marker='s', ms=3, label='Max pain 5 sessions earlier')
    a1.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper left'); xt(a1, list(m.e), n=6, fmt='%b %y')
    within = [(m.err_mp <= t).mean() * 100 for t in (100, 200, 300, 500)]; within_s = [(m.err_s <= t).mean() * 100 for t in (100, 200, 300, 500)]
    bx = np.arange(4); a2.bar(bx - 0.2, within, 0.4, color=GOLD, label='Max pain'); a2.bar(bx + 0.2, within_s, 0.4, color=SLATE, label='Spot 5 sessions earlier')
    a2.set_xticks(bx); a2.set_xticklabels(['<=100', '<=200', '<=300', '<=500']); a2.set_xlabel('Expiry close within ... points'); a2.set_ylabel('% of expiries')
    a2.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=9.5, loc='upper left'); a2.set_ylim(0, 115)
    for i in range(4):
        a2.text(i - 0.2, within[i] + 2, f'{within[i]:.0f}', color=GOLD, ha='center', fontsize=10); a2.text(i + 0.2, within_s[i] + 2, f'{within_s[i]:.0f}', color=TXT, ha='center', fontsize=10)
    a2.set_title('Hit rate: max pain vs plain spot', color=TXT, fontsize=11.5, fontweight='bold')
    save(fig, OUT + 'c14_maxpain.png'); print('c14', len(m), within, within_s, m.err_mp.median(), m.err_s.median())
    FX.put('c14_n', len(m), 'c14 monthly expiries'); FX.put('c14_lag', 5, 'c14 sessions before expiry')
    for t, a, b in zip((100, 200, 300, 500), within, within_s):
        FX.put(f'c14_mp_{t}', round(a), f'c14 % within {t}'); FX.put(f'c14_spot_{t}', round(b), f'c14 % within {t}'); FX.put(f'c14_t{t}', t, 'c14 band')

# ---------------- 15 OI wall shift (real, two weeks) ----------------
if want('15'):
    fig, axs = newfig('NIFTY · OI walls shift with price (weekly expiry, day by day)', ncols=2)
    for ax, (e, t) in zip(axs, [('2023-07-20', 'Rising week: put wall moved UP'), ('2023-03-16', 'Falling week: call wall moved DOWN')]):
        g = st[st.e0 == pd.Timestamp(e)].iloc[:-1]; xs = np.arange(len(g)); style(ax, right=False)
        ax.step(xs, g.cwall_w, where='mid', color=DN, lw=2.4, label='Call wall (max call OI)'); ax.step(xs, g.pwall_w, where='mid', color=UP, lw=2.4, label='Put wall (max put OI)')
        ax.plot(xs, g.spot, color=GOLD, lw=2, marker='o', ms=6, label='NIFTY close')
        for i, (a, b) in enumerate(zip(g.cwall_w, g.pwall_w)):
            ax.text(i, a + 25, f'{int(a)}', color=DN, ha='center', fontsize=10, fontweight='bold'); ax.text(i, b - 55, f'{int(b)}', color=UP, ha='center', fontsize=10, fontweight='bold')
        ax.set_xticks(xs); ax.set_xticklabels([x.strftime('%d %b') for x in g.index]); ax.set_title(t, color=TXT, fontsize=12, fontweight='bold')
        lo, hi = min(g.pwall_w.min(), g.spot.min()) - 150, max(g.cwall_w.max(), g.spot.max()) + 120; ax.set_ylim(lo, hi)
        ax.text(len(xs) - 1, lo + 30, f'expiry {pd.Timestamp(e):%d %b %y}, close {S.close[pd.Timestamp(e)]:,.0f}', color=SLATE, fontsize=9.5, ha='right')
        FX.put(f'c15_{e}_cwall', [int(v) for v in g.cwall_w], 'c15 daily call wall'); FX.put(f'c15_{e}_pwall', [int(v) for v in g.pwall_w], 'c15 daily put wall')
        FX.put(f'c15_{e}_close', round(S.close[pd.Timestamp(e)]), 'c15 expiry close')
    model_tag(fig, 'observation in these two examples: the walls moved after price (not a rule)')
    h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc='upper center', bbox_to_anchor=(0.5, 0.93), ncol=3, facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5)
    fig.tight_layout(rect=(0, 0, 1, 0.86)); fig.savefig(OUT + 'c15_oi_shift.png', facecolor=BG); plt.close(fig)

# ---------------- 16 buildup classes (schematic 2x2) ----------------
if want('16'):
    fig, ax = newfig('Futures / options buildup: read price change together with OI change')
    ax.set_xlim(0, 2); ax.set_ylim(0, 2); ax.axis('off')
    cells = [(0, 1, 'LONG BUILDUP', 'Price UP + OI UP', 'New buyers entering:\nbullish strength', UP),
             (1, 1, 'SHORT COVERING', 'Price UP + OI DOWN', 'Shorts exiting in a hurry:\nrally may be short-lived', BLUE),
             (0, 0, 'SHORT BUILDUP', 'Price DOWN + OI UP', 'New sellers entering:\nbearish strength', DN),
             (1, 0, 'LONG UNWINDING', 'Price DOWN + OI DOWN', 'Longs exiting:\nweak, not fresh selling', GOLD)]
    for x, y, h, s, b, col in cells:
        ax.add_patch(Rectangle((x + 0.04, y + 0.05), 0.92, 0.88, fc=BG, ec=col, lw=2.5))
        ax.text(x + 0.5, y + 0.75, h, color=col, fontsize=20, fontweight='bold', ha='center')
        ax.text(x + 0.5, y + 0.55, s, color=TXT, fontsize=14, fontweight='bold', ha='center')
        ax.text(x + 0.5, y + 0.3, b, color=TXT, fontsize=12.5, ha='center', va='center')
    gen_tag(fig, 'general information (outside our library)')
    save(fig, OUT + 'c16_buildup_grid.png')

# ---------------- 17 buildup on real futures (total OI all expiries) ----------------
if want('17'):
    pv = FUT.pivot_table(index='date', columns='expiry', values='oi')       # OI per contract
    prev = pv.shift(1).fillna(0); chg = (pv - prev).where(pv.notna()).sum(axis=1)  # expired contracts drop out (no settlement artefact)
    base = pv.shift(1).sum(axis=1)
    nf = FUT.sort_values('expiry').groupby('date').first()[['open', 'high', 'low', 'close']]
    f = nf.assign(doi=chg / base * 100); f['dp'] = f.close.diff(); f = f.loc['2022-08-20':'2022-11-05']
    cls = np.where((f.dp > 0) & (f.doi > 0), 'LB', np.where((f.dp > 0) & (f.doi <= 0), 'SC', np.where((f.dp <= 0) & (f.doi > 0), 'SB', 'LU')))
    colm = {'LB': UP, 'SC': BLUE, 'SB': DN, 'LU': GOLD}
    fig, (a1, a2) = newfig('NIFTY · near-month futures daily with total futures OI · each day classified by price + OI change', nrows=2, sharex=True, gridspec_kw=dict(height_ratios=[2, 1]))
    style(a1); style(a2); candles(a1, f); xs = np.arange(len(f))
    a2.bar(xs, f.doi.values, color=[colm[c] for c in cls], width=0.7); a2.axhline(0, color=SLATE); a2.set_ylabel('OI change %')
    for i in range(1, len(f)):
        a1.scatter(i, f.low.iloc[i] - 60, s=28, color=colm[cls[i]], zorder=5)
    xt(a2, f.index, n=8, fmt='%d %b')
    for k, lab in [('LB', 'Long buildup'), ('SB', 'Short buildup'), ('SC', 'Short covering'), ('LU', 'Long unwinding')]:
        a1.scatter([], [], color=colm[k], label=lab)
    a1.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='upper left', ncol=4)
    a1.set_ylim(f.low.min() - 150, f.high.max() + 250)
    save(fig, OUT + 'c17_buildup_real.png')
    print('c17', pd.Series(cls).value_counts().to_dict())
    FX.put('c17_span', [str(f.index[0].date()), str(f.index[-1].date())], 'c17 window')

# ---------------- 18 option chain as a table (real, 17 Jul 2023 vs 14 Jul) ----------------
if want('18'):
    D, P0, E = '2023-07-17', '2023-07-14', '2023-07-20'
    c, p = chain(D, E); c0, p0 = chain(P0, E); s0 = S.close[pd.Timestamp(D)]
    ks = [k for k in range(19450, 20051, 50)]
    fig, ax = newfig(f'NIFTY · option chain view (real EOD data) · {pd.Timestamp(D):%d %b %y}, weekly expiry {pd.Timestamp(E):%d %b %y}, spot {s0:,.0f}')
    ax.axis('off'); ax.set_xlim(0, 9); ax.set_ylim(len(ks) + 2.6, -0.4)
    hdr = ['Call OI\n(lakh)', 'Chg OI', 'Call LTP', 'STRIKE', 'Put LTP', 'Chg OI', 'Put OI\n(lakh)']
    xs = [0.6, 1.8, 3.0, 4.5, 6.0, 7.2, 8.4]
    ax.text(1.8, -0.05, 'CALLS (CE)', color=DN, fontsize=13, fontweight='bold', ha='center'); ax.text(7.2, -0.05, 'PUTS (PE)', color=UP, fontsize=13, fontweight='bold', ha='center')
    for x, h in zip(xs, hdr): ax.text(x, 1.0, h, color=TXT, fontsize=11.5, fontweight='bold', ha='center', va='center')
    cmax = max(c.oi.get(k, 0) for k in ks); pmax = max(p.oi.get(k, 0) for k in ks)
    for r, k in enumerate(ks):
        y = r + 2.1
        itm_c = k < s0; itm_p = k > s0
        if itm_c: ax.add_patch(Rectangle((0, y - 0.45), 3.7, 0.9, color='#16324A', zorder=0))
        if itm_p: ax.add_patch(Rectangle((5.3, y - 0.45), 3.7, 0.9, color='#16324A', zorder=0))
        co, po = c.oi.get(k, 0), p.oi.get(k, 0); dco, dpo = co - c0.oi.get(k, 0), po - p0.oi.get(k, 0)
        ax.add_patch(Rectangle((0.05, y - 0.32), 1.1 * co / cmax, 0.64, color=DN, alpha=0.35, zorder=1))
        ax.add_patch(Rectangle((8.95 - 1.1 * po / pmax, y - 0.32), 1.1 * po / pmax, 0.64, color=UP, alpha=0.35, zorder=1))
        vals = [f'{co/LK:.1f}', f'{dco/LK:+.1f}', f'{c.close.get(k, np.nan):.1f}', f'{k}', f'{p.close.get(k, np.nan):.1f}', f'{dpo/LK:+.1f}', f'{po/LK:.1f}']
        cols = [TXT, UP if dco > 0 else DN, TXT, GOLD, TXT, UP if dpo > 0 else DN, TXT]
        for x, v, cl in zip(xs, vals, cols): ax.text(x, y, v, color=cl, fontsize=11, ha='center', va='center', fontweight='bold' if x == 4.5 else 'normal', zorder=3)
        if co == cmax: box(ax, 0.6, y, f'{co/LK:.1f}', color=DN, fs=11)
        if po == pmax: box(ax, 8.4, y, f'{po/LK:.1f}', color=UP, fs=11)
        ax.plot([0, 9], [y + 0.5, y + 0.5], color=GRID, lw=0.6)
    yy = 2.1 + (s0 - ks[0]) / 50
    ax.plot([0, 9], [yy, yy], color=GOLD, lw=1.8, ls='--', zorder=4); box(ax, 3.85, yy, f'spot {s0:,.0f}', fs=9.5)
    ax.text(0.05, len(ks) + 2.2, 'Shaded rows = ITM.  Chg OI = change since previous session (lakh units).  Bars = size of OI.', color=SLATE, fontsize=10)
    gen_tag(fig, 'column layout = platform convention · general information (outside our library)')
    save(fig, OUT + 'c18_chain_table.png')
    FX.put('c18_date', D, 'c18'); FX.put('c18_exp', E, 'c18'); kp = max(ks, key=lambda k: p.oi.get(k, 0))
    FX.put('c18_pwall', kp, 'c18'); FX.put('c18_pwall_lakh', round(p.oi[kp] / LK), 'c18'); FX.put('c18_pwall_add', round((p.oi[kp] - p0.oi.get(kp, 0)) / LK), 'c18 vs previous session')
    FX.put('c18_cwall', max(ks, key=lambda k: c.oi.get(k, 0)), 'c18')
FX.save()
