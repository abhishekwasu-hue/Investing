"""Ch19 v2 charts: option strategies. Real prices = NSE F&O bhavcopy (NIFTY). Run spread_scan.py and spread_paths.py first.
v2 (SOURCE_AUDIT/v2/ch19): strike-placement wording leaves the charts (entry chapter); v09 loses model numbers; v08 caption in
sigma-distance terms; v14 stop shown without a multiple; v17 profit take at 60% / 80% (KB A1.4); scan labelled
"example detector, parameters ours"; all slide numbers written to facts_v2.json."""
import sys, os, json
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from d_optstyle import *
from d_kbfacts import put_kb
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
only = sys.argv[1:]
def want(n): return not only or n in only
d = bhav(); OPT = d[d.instrument == 'OPT']; FUT = d[d.instrument == 'FUT']; S = spot()
R = pd.read_pickle(SCR + 'spreads.pkl'); P = pd.read_pickle(SCR + 'spread_paths.pkl'); EX = pd.read_pickle(SCR + 'spread_exits.pkl')
LOT = 65   # KB K14 [नियम] NIFTY lot
FX = Facts(OUT + 'facts_v2.json'); put_kb(FX)
DET = 'example detector, parameters ours (not from our library, not our method)'
NAMES = {'bull_put': 'Bull put spread', 'bear_call': 'Bear call spread', 'iron_condor': 'Iron condor'}

def px(date, exp, k, cp):
    r = OPT[(OPT.date == pd.Timestamp(date)) & (OPT.expiry == pd.Timestamp(exp)) & (OPT.strike == k) & (OPT.opt_type == cp)]
    return float(r.close.iloc[0])

def F_of(date, exp):
    f = FUT[(FUT.date == pd.Timestamp(date)) & (FUT.expiry == pd.Timestamp(exp))]
    return float(f.close.iloc[0]) if len(f) else None

def legs_payoff(x, legs):
    """legs: list of (qty(+buy/-sell), cp, K, price). Returns expiry P&L in points."""
    y = np.zeros_like(x, dtype=float)
    for q, cp, K, pr in legs:
        intr = np.maximum(x - K, 0) if cp == 'CE' else np.maximum(K - x, 0)
        y += q * (intr - pr)
    return y

def legs_now(x, legs, T, F0, date, exp):
    """value curve at T years before expiry using each leg's own implied vol (from entry price)."""
    T0 = (pd.Timestamp(exp) - pd.Timestamp(date)).days / 365
    y = np.zeros_like(x, dtype=float)
    for q, cp, K, pr in legs:
        v = iv(pr, F0, K, T0, cp); v = v if v == v else 0.15
        y += q * (np.array([b76(s, K, T, v, cp) for s in x]) - pr)
    return y

def payoff_ax(ax, x, legs, title, spot0, date=None, exp=None, F0=None, curves=(), ylim=None, be=True):
    y = legs_payoff(x, legs)
    ax.fill_between(x, y, 0, where=y >= 0, color=UP, alpha=0.22); ax.fill_between(x, y, 0, where=y < 0, color=DN, alpha=0.22)
    ax.plot(x, y, color=GOLD, lw=2.4, label='At expiry')
    for T, col, lab in curves:
        ax.plot(x, legs_now(x, legs, T, F0, date, exp), color=col, lw=1.4, ls='--', label=lab)
    ax.axhline(0, color=SLATE, lw=1); ax.axvline(spot0, color=TXT, lw=1, ls=':')
    style(ax, right=False); ax.set_title(title, color=TXT, fontsize=12, fontweight='bold'); ax.set_xlabel('NIFTY at expiry'); ax.set_ylabel('P&L (points)')
    if ylim: ax.set_ylim(*ylim)
    if be:
        sgn = np.sign(y); idx = np.where(np.diff(sgn) != 0)[0]
        for i in idx:
            xb = x[i] - y[i] * (x[i + 1] - x[i]) / (y[i + 1] - y[i]); ax.plot(xb, 0, 'o', color=TXT, ms=6, zorder=6)
            ax.text(xb, (ax.get_ylim()[1] - ax.get_ylim()[0]) * 0.05, f'BE {xb:,.0f}', color=TXT, fontsize=10, ha='center', fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=TXT, lw=0.7), zorder=7)
    return y

# ---------------- 1 strategy selection map ----------------
if want('1'):
    fig, ax = newfig('Choosing an option strategy by your view: direction, range, volatility')
    ax.axis('off'); ax.set_xlim(0, 3); ax.set_ylim(0, 2.1)
    cols = [('BULLISH view', UP, ['Bull put spread (credit)', 'Bull call spread (debit)', '']),
            ('RANGE view', GOLD, ['General: iron condor *', 'General: short strangle *', 'Ours: one spread at an edge']),
            ('BEARISH view', DN, ['Bear call spread (credit)', 'Bear put spread (debit)', ''])]
    for i, (h, c, items) in enumerate(cols):
        ax.add_patch(Rectangle((i + 0.05, 0.85), 0.9, 1.15, fc=BG, ec=c, lw=2.4))
        ax.text(i + 0.5, 1.85, h, color=c, fontsize=17, fontweight='bold', ha='center')
        for k, t in enumerate(items):
            ax.text(i + 0.5, 1.55 - k * 0.24, t, color=TXT, fontsize=12.5, ha='center', fontweight='bold' if k == 0 else 'normal')
    ax.add_patch(Rectangle((0.05, 0.08), 2.9, 0.62, fc=BG, ec=BLUE, lw=2.4))
    ax.text(1.5, 0.55, 'BIG MOVE expected, direction unknown (volatility view)', color=BLUE, fontsize=14, fontweight='bold', ha='center')
    ax.text(1.5, 0.27, 'Long straddle / long strangle: you pay time decay and need a large move.   Calendar: a view on time and IV, not direction.', color=TXT, fontsize=11.5, ha='center')
    gen_tag(fig, '* general information (outside our library) · strike placement rules: entry chapter 26')
    save(fig, OUT + 'v01_strategy_map.png')

def ex(i): return R.loc[i]
BP, BC, FL, IC = 45, 44, 37, 30   # scanned examples (see spread_scan.py output)

# ---------------- 2 / 3 credit spread payoffs (real prices) ----------------
def credit_payoff(i, name):
    r = ex(i); l = r.legs[0]; cp = l['cp']; F0 = F_of(r.entry, r.exp) or r.spot
    legs = [(-1, cp, l['short'], l['short_px']), (1, cp, l['long'], l['long_px'])]
    lo, hi = (l['long'] - 400, r.spot + 500) if cp == 'PE' else (r.spot - 500, l['long'] + 400)
    x = np.linspace(lo, hi, 500); T0 = (r.exp - r.entry).days
    fig, ax = newfig(f'NIFTY · {NAMES[r.kind]} · real prices on {r.entry:%d %b %y}, expiry {r.exp:%d %b %y} (spot {r.spot:,.0f})')
    y = payoff_ax(ax, x, legs, '', r.spot, r.entry, r.exp, F0, curves=[(T0 * 0.6 / 365, BLUE, f'~{int(T0*0.6)} days left'), (T0 * 0.2 / 365, VIO, f'~{int(T0*0.2)} days left')],
                  ylim=(-(200 - r.credit) * 1.35, r.credit * 2.6))
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='lower right' if cp == 'PE' else 'lower left')
    tx = 'Sell' ; info = (f"Sell {l['short']} {cp} @ {l['short_px']:.1f}\nBuy  {l['long']} {cp} @ {l['long_px']:.1f}\n"
                          f"Net credit = {r.credit:.1f} pts (Rs {r.credit*LOT:,.0f}/lot)\nMax loss = 200 - {r.credit:.1f} = {200-r.credit:.1f} pts (Rs {(200-r.credit)*LOT:,.0f}/lot)")
    ax.text(0.02 if cp == 'CE' else 0.98, 0.96, info, transform=ax.transAxes, color=TXT, fontsize=11, va='top', ha='left' if cp == 'CE' else 'right', family='monospace',
            bbox=dict(boxstyle='round,pad=0.5', fc=BG, ec=GOLD, lw=1), zorder=8)
    ymax = r.credit
    box(ax, (r.spot + (hi if cp == 'PE' else lo)) / 2, ymax * 1.35, f'Max profit {r.credit:.0f}', color=UP, fs=10.5)
    box(ax, (l['long'] + lo) / 2 if cp == 'PE' else (l['long'] + hi) / 2, -(200 - r.credit) * 1.15, f'Max loss {200-r.credit:.0f}', color=DN, fs=10.5)
    for k, lab in [(l['short'], 'short'), (l['long'], 'long')]:
        ax.axvline(k, color=SLATE, lw=0.8, ls='--'); ax.text(k, ax.get_ylim()[0] * 0.97, f'{lab} {k}', color=SLATE, fontsize=10, ha='center', va='bottom')
    ax.text(r.spot, ax.get_ylim()[0] * 0.80, f'spot {r.spot:,.0f}', color=TXT, fontsize=10, ha='center', bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=TXT, lw=0.6))
    save(fig, OUT + name)
    p = 'bp' if cp == 'PE' else 'bc'
    for k_, v_ in [('date', str(r.entry.date())), ('exp', str(r.exp.date())), ('spot', round(r.spot)), ('short', int(l['short'])), ('long', int(l['long'])),
                   ('short_px', round(l['short_px'], 1)), ('long_px', round(l['long_px'], 2)), ('credit', round(r.credit, 1)), ('maxloss', round(200 - r.credit, 1)),
                   ('credit_rs', round(r.credit * LOT)), ('maxloss_rs', round((200 - r.credit) * LOT)), ('be', round(l['short'] - r.credit) if cp == 'PE' else round(l['short'] + r.credit)),
                   ('exp_close', round(r.exp_close)), ('pnl', round(r.pnl, 1)), ('swing_low', round(r.swing_low)), ('swing_high', round(r.swing_high))]:
        FX.put(f'{p}_{k_}', v_, f'{name} / spreads.pkl row {i}')
    FX.put('width', 200, 'example detector width (parameter ours)')
if want('2'): credit_payoff(BP, 'v02_bull_put_payoff.png')
if want('3'): credit_payoff(BC, 'v03_bear_call_payoff.png')

# chain date for debit / volatility structures
DD, DE = pd.Timestamp('2023-09-04'), pd.Timestamp('2023-09-28')
S_DD = S.close[DD]; F_DD = F_of(DD, DE)

# ---------------- 4 debit spreads ----------------
if want('4'):
    fig, axs = newfig(f'NIFTY · debit spreads with real prices on {DD:%d %b %y} (spot {S_DD:,.0f}, expiry {DE:%d %b %y})', ncols=2)
    x = np.linspace(18900, 20200, 400)
    a, b = px(DD, DE, 19500, 'CE'), px(DD, DE, 19700, 'CE')
    payoff_ax(axs[0], x, [(1, 'CE', 19500, a), (-1, 'CE', 19700, b)], 'Bull call spread: buy 19500 CE, sell 19700 CE', S_DD, ylim=(-190, 190))
    axs[0].text(0.03, 0.95, f'Debit {a-b:.1f} = max loss\nMax profit {200-(a-b):.1f}', transform=axs[0].transAxes, color=TXT, fontsize=10.5, va='top', bbox=dict(fc=BG, ec=GOLD, boxstyle='round,pad=0.4'))
    c, e = px(DD, DE, 19500, 'PE'), px(DD, DE, 19300, 'PE')
    payoff_ax(axs[1], x, [(1, 'PE', 19500, c), (-1, 'PE', 19300, e)], 'Bear put spread: buy 19500 PE, sell 19300 PE', S_DD, ylim=(-190, 190))
    axs[1].text(0.97, 0.95, f'Debit {c-e:.1f} = max loss\nMax profit {200-(c-e):.1f}', transform=axs[1].transAxes, color=TXT, fontsize=10.5, va='top', ha='right', bbox=dict(fc=BG, ec=GOLD, boxstyle='round,pad=0.4'))
    save(fig, OUT + 'v04_debit_spreads.png'); print('v04', a, b, c, e, S_DD)
    FX.put('dd_date', str(DD.date()), 'v04'); FX.put('dd_spot', round(S_DD), 'v04'); FX.put('bcall_cost', round(a - b, 1), 'v04'); FX.put('bcall_max', round(200 - (a - b), 1), 'v04')
    FX.put('bput_cost', round(c - e, 1), 'v04'); FX.put('bput_max', round(200 - (c - e), 1), 'v04')

# ---------------- 5 straddle / strangle ----------------
if want('5'):
    fig, axs = newfig(f'NIFTY · straddle and strangle with real prices on {DD:%d %b %y} (spot {S_DD:,.0f}, expiry {DE:%d %b %y})', ncols=2)
    x = np.linspace(18700, 20400, 400)
    ce, pe = px(DD, DE, 19500, 'CE'), px(DD, DE, 19500, 'PE')
    payoff_ax(axs[0], x, [(1, 'CE', 19500, ce), (1, 'PE', 19500, pe)], f'Long straddle 19500: pay {ce+pe:.0f}', S_DD, ylim=(-500, 600))
    payoff_ax(axs[0], x, [(-1, 'CE', 19500, ce), (-1, 'PE', 19500, pe)], f'Long straddle 19500 (gold) vs short (dashed)', S_DD, ylim=(-500, 600), be=False)
    axs[0].lines[-3].set_linestyle('--'); axs[0].lines[-3].set_color(DN)
    c2, p2 = px(DD, DE, 19800, 'CE'), px(DD, DE, 19300, 'PE')
    payoff_ax(axs[1], x, [(-1, 'CE', 19800, c2), (-1, 'PE', 19300, p2)], f'Short strangle 19300 PE + 19800 CE: collect {c2+p2:.0f}', S_DD, ylim=(-500, 600))
    axs[1].text(0.5, 0.06, 'Loss is open-ended on both sides', transform=axs[1].transAxes, color=DN, fontsize=11, ha='center', fontweight='bold')
    axs[0].text(0.5, 0.94, 'Buyer needs a move beyond both breakevens', transform=axs[0].transAxes, color=TXT, fontsize=10.5, ha='center', fontweight='bold')
    gen_tag(fig, 'short straddle / strangle risk: general information (outside our library)')
    save(fig, OUT + 'v05_straddle_strangle.png'); print('v05', ce, pe, c2, p2)
    FX.put('strad_cost', round(ce + pe), 'v05'); FX.put('strad_be_lo', round(19500 - (ce + pe)), 'v05'); FX.put('strad_be_hi', round(19500 + (ce + pe)), 'v05'); FX.put('strang_cr', round(c2 + p2), 'v05')

# ---------------- 6 iron condor payoff (real) ----------------
if want('6'):
    r = ex(IC); lp, lc = r.legs[0], r.legs[1]; F0 = F_of(r.entry, r.exp) or r.spot
    legs = [(-1, 'PE', lp['short'], lp['short_px']), (1, 'PE', lp['long'], lp['long_px']), (-1, 'CE', lc['short'], lc['short_px']), (1, 'CE', lc['long'], lc['long_px'])]
    x = np.linspace(lp['long'] - 300, lc['long'] + 300, 500); T0 = (r.exp - r.entry).days
    fig, ax = newfig(f'NIFTY · iron condor · real prices on {r.entry:%d %b %y}, expiry {r.exp:%d %b %y} (spot {r.spot:,.0f})')
    payoff_ax(ax, x, legs, '', r.spot, r.entry, r.exp, F0, curves=[(T0 * 0.5 / 365, BLUE, f'~{int(T0*0.5)} days left')], ylim=(-(200 - r.credit) * 1.5, r.credit * 2.4))
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='lower center')
    info = (f"Sell {lp['short']} PE @ {lp['short_px']:.1f}  Buy {lp['long']} PE @ {lp['long_px']:.1f}\nSell {lc['short']} CE @ {lc['short_px']:.1f}  Buy {lc['long']} CE @ {lc['long_px']:.1f}\n"
            f"Total credit {r.credit:.1f} pts · max loss {200-r.credit:.1f} (one side only)")
    ax.text(0.5, 0.96, info, transform=ax.transAxes, color=TXT, fontsize=10.5, va='top', ha='center', family='monospace', bbox=dict(boxstyle='round,pad=0.5', fc=BG, ec=GOLD))
    for k in [lp['long'], lp['short'], lc['short'], lc['long']]:
        ax.axvline(k, color=SLATE, lw=0.8, ls='--'); ax.text(k, ax.get_ylim()[0] * 0.97, f'{k}', color=SLATE, fontsize=10, ha='center', va='bottom')
    gen_tag(fig, 'iron condor: general information (outside our library)')
    save(fig, OUT + 'v06_iron_condor_payoff.png')
    for k_, v_ in [('date', str(r.entry.date())), ('spot', round(r.spot)), ('ps', int(lp['short'])), ('pl', int(lp['long'])), ('cs', int(lc['short'])), ('cl', int(lc['long'])),
                   ('credit', round(r.credit)), ('credit_rs', round(r.credit * LOT)), ('maxloss', round(200 - r.credit)), ('be_lo', round(lp['short'] - r.credit)), ('be_hi', round(lc['short'] + r.credit)),
                   ('exp_close', round(r.exp_close)), ('swing_low', round(r.swing_low)), ('swing_high', round(r.swing_high))]:
        FX.put(f'ic_{k_}', v_, f'v06 / spreads.pkl row {IC}')

# ---------------- 7 calendar (real entry prices, model value at near expiry) ----------------
if want('7'):
    E2 = pd.Timestamp('2023-10-26'); K = 19500
    a, b = px(DD, DE, K, 'CE'), px(DD, E2, K, 'CE'); F2 = F_of(DD, E2) or S_DD
    v2 = iv(b, F2, K, (E2 - DD).days / 365, 'CE')
    x = np.linspace(18700, 20300, 300); Trem = (E2 - DE).days / 365
    y = np.array([b76(s, K, Trem, v2, 'CE') - b - (max(s - K, 0) - a) for s in x])
    yhi = np.array([b76(s, K, Trem, v2 + 0.03, 'CE') - b - (max(s - K, 0) - a) for s in x])
    fig, ax = newfig(f'NIFTY · calendar spread idea · sell {DE:%b} 19500 CE @ {a:.0f}, buy {E2:%b} 19500 CE @ {b:.0f} (debit {b-a:.0f}) on {DD:%d %b %y}')
    style(ax, right=False); ax.fill_between(x, y, 0, where=y >= 0, color=UP, alpha=0.22); ax.fill_between(x, y, 0, where=y < 0, color=DN, alpha=0.22)
    ax.plot(x, y, color=GOLD, lw=2.4, label=f'P&L on near expiry, IV unchanged ({v2*100:.0f}%)'); ax.plot(x, yhi, color=BLUE, lw=1.5, ls='--', label='same, if IV rises 3 points')
    ax.axhline(0, color=SLATE); ax.axvline(K, color=SLATE, ls='--', lw=0.8); ax.axvline(S_DD, color=TXT, ls=':', lw=1)
    ax.set_xlabel(f'NIFTY on near expiry ({DE:%d %b %y})'); ax.set_ylabel('P&L (points)'); ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5, loc='lower center')
    box(ax, K, y.max() + 12, f'Best near strike {K}: +{y.max():.0f}', color=UP, fs=10.5)
    ax.text(0.02, 0.95, 'Profit = near option decays faster.\nLoss if NIFTY moves far either way.\nValue at near expiry is a model estimate.', transform=ax.transAxes, color=TXT, fontsize=10.5, va='top', bbox=dict(fc=BG, ec=GOLD, boxstyle='round,pad=0.4'))
    ax.set_ylim(min(y.min(), yhi.min()) * 1.25, max(y.max(), yhi.max()) * 1.35)
    gen_tag(fig, 'calendar spread: general information (outside our library)')
    save(fig, OUT + 'v07_calendar.png'); print('v07', a, b, v2)
    FX.put('cal_near', round(a), 'v07'); FX.put('cal_far', round(b), 'v07'); FX.put('cal_cost', round(b - a), 'v07')

# ---------------- 8 bull put P&L through time (theta at work) ----------------
if want('8'):
    r = ex(BP); l = r.legs[0]; F0 = F_of(r.entry, r.exp) or r.spot; T0 = (r.exp - r.entry).days
    legs = [(-1, 'PE', l['short'], l['short_px']), (1, 'PE', l['long'], l['long_px'])]
    x = np.linspace(l['long'] - 300, r.spot + 500, 400)
    fig, ax = newfig(f'NIFTY · the same bull put spread as time passes (model from entry IVs) · {r.entry:%d %b %y}')
    payoff_ax(ax, x, legs, '', r.spot, r.entry, r.exp, F0, curves=[(T0 / 365, SLATE, f'entry ({T0} days)'), (T0 * 0.66 / 365, BLUE, f'{int(T0*0.66)} days left'), (T0 * 0.33 / 365, VIO, f'{int(T0*0.33)} days left'), (2 / 365, UP, '2 days left')], ylim=(-160, 160), be=False)
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10, loc='lower right')
    tag(ax, 'Above the short strike, profit\ngrows each day (theta)', (r.spot + 250, legs_now(np.array([r.spot + 250.]), legs, T0 * 0.33 / 365, F0, r.entry, r.exp)[0]), (r.spot + 150, 125))
    tag(ax, 'Near the short strike the risk is the\nsigma-distance; touch chance ~2x the ITM chance', (l['short'], legs_now(np.array([float(l['short'])]), legs, T0 * 0.33 / 365, F0, r.entry, r.exp)[0]), (l['short'] - 150, -120), color=DN)
    model_tag(fig, 'model curves from entry IVs (shape only)')
    save(fig, OUT + 'v08_time_curves.png')

# ---------------- 9 spread greeks vs spot ----------------
if want('9'):
    r = ex(BP); l = r.legs[0]; F0 = F_of(r.entry, r.exp) or r.spot; T0 = (r.exp - r.entry).days / 365
    vs = iv(l['short_px'], F0, l['short'], T0, 'PE'); vl = iv(l['long_px'], F0, l['long'], T0, 'PE')
    x = np.linspace(l['long'] - 400, r.spot + 600, 300)
    gs = np.array([np.array(greeks(s, l['short'], T0, vs, 'PE')) for s in x]); gl = np.array([np.array(greeks(s, l['long'], T0, vl, 'PE')) for s in x])
    net = -gs + gl
    fig, axs = newfig(f'NIFTY · Greeks of the bull put spread {l["short"]}/{l["long"]} at entry ({r.entry:%d %b %y}, model)', ncols=3)
    for ax, k, t, col in [(axs[0], 0, 'Net delta (per 1 NIFTY point)', UP), (axs[1], 2, 'Net theta (points/day)', GOLD), (axs[2], 3, 'Net vega (points per 1% IV)', BLUE)]:
        ax.plot(x, net[:, k], color=col, lw=2.2); ax.axhline(0, color=SLATE); ax.axvline(r.spot, color=TXT, ls=':'); style(ax, right=False)
        ax.axvline(l['short'], color=DN, ls='--', lw=0.8); ax.set_title(t, color=TXT, fontsize=11.5, fontweight='bold'); ax.set_xlabel('NIFTY')
        ax.tick_params(axis='x', labelrotation=30)
    i0 = int(np.argmin(abs(x - r.spot)))
    box(axs[0], r.spot + 250, net[:, 0].max() * 0.75, 'gains if\nNIFTY rises *', fs=9.5)
    box(axs[1], r.spot + 250, net[:, 2].max() * 0.75 if net[:, 2].max() > 0 else 0.5, 'time helps', fs=9.5)
    box(axs[2], r.spot + 250, net[:, 3].min() * 0.6, 'negative vega:\nIV rise hurts', fs=9.5)
    for a_ in axs: a_.set_yticklabels([])
    model_tag(fig, 'model, shape only: numbers not used'); gen_tag(fig, '* delta: general information (outside our library)')
    save(fig, OUT + 'v09_spread_greeks.png'); print('v09', net[i0])

# ---------------- real trade chart (used by main slides and gallery) ----------------
def trade_chart(i, path, title_extra='', big=False):
    r = ex(i); p = P[i]
    start = S.index.get_loc(r.entry) - 45; dd = S.iloc[max(0, start): S.index.get_loc(r.exp) + 1]
    xi = {t: k for k, t in enumerate(dd.index)}
    fig, (a1, a2) = newfig(f'NIFTY · Daily · {NAMES[r.kind]} · example detector (parameters ours) · entry {r.entry:%d %b %y}, expiry {r.exp:%d %b %y}{title_extra}',
                           nrows=2, sharex=True, gridspec_kw=dict(height_ratios=[2.3, 1]))
    style(a1); style(a2); candles(a1, dd)
    xe, xx = xi[r.entry], xi[r.exp]
    a1.axvspan(xe, xx, color='#16324A', alpha=0.5, zorder=0); a2.axvspan(xe, xx, color='#16324A', alpha=0.5, zorder=0)
    lo, hi = dd.low.min(), dd.high.max()
    for l in r.legs:
        cs = DN if l['cp'] == 'CE' else UP
        a1.plot([xe, xx], [l['short'], l['short']], color=cs, lw=1.8, zorder=5); a1.plot([xe, xx], [l['long'], l['long']], color=cs, lw=1.0, ls='--', zorder=5)
        lo, hi = min(lo, l['long'], l['short']), max(hi, l['long'], l['short'])
    a1.set_ylim(lo - (hi - lo) * 0.06, hi + (hi - lo) * 0.30); a1.set_xlim(-1, len(dd) + 12)
    # labels on the right margin
    items = []
    for l in r.legs:
        cs = DN if l['cp'] == 'CE' else UP
        items += [(l['short'], f"Sell {l['short']} {l['cp']} @ {l['short_px']:.1f}", cs), (l['long'], f"Buy {l['long']} {l['cp']} @ {l['long_px']:.1f}", cs)]
    items.sort(key=lambda t: t[0]); ys = []; y0, y1 = a1.get_ylim(); gap = (y1 - y0) * 0.075
    for y, _, _ in items: ys.append(max(y, ys[-1] + gap) if ys else y)
    for (y, t, c), yl in zip(items, ys):
        a1.plot([xx, xx + 1.6], [y, yl], color=c, lw=0.8); a1.text(xx + 1.7, yl, t, color=TXT, fontsize=9.5, fontweight='bold', va='center', bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=c, lw=0.8), zorder=9)
    # swing used
    for t, v, col in ([(r.swing_low_t, r.swing_low, UP)] if r.kind in ('bull_put', 'iron_condor') else []) + ([(r.swing_high_t, r.swing_high, DN)] if r.kind in ('bear_call', 'iron_condor') else []):
        if t in xi:
            a1.plot(xi[t], v, 'o', ms=13, mfc='none', mec=GOLD, mew=1.8, zorder=8)
            a1.annotate('detector swing', (xi[t], v), (xi[t] - 4, v + (-1 if col == UP else 1) * (hi - lo) * 0.09), color=GOLD, fontsize=10, fontweight='bold', ha='center', va='center',
                        arrowprops=dict(arrowstyle='-', color=GOLD, lw=0.8), bbox=dict(boxstyle='round,pad=0.2', fc=BG, ec=GOLD, lw=0.8), zorder=9)
    a1.plot(xx, r.exp_close, 'o', ms=9, color=GOLD, zorder=8)
    res = 'kept full credit' if r.pnl >= r.credit - 0.05 else ('profit' if r.pnl > 0 else 'loss')
    info = (f"Entry spot {r.spot:,.0f} · credit {r.credit:.1f} pts · max loss {200 - r.credit:.1f}\n"
            f"Expiry close {r.exp_close:,.0f} · result {r.pnl:+.1f} pts ({res}) = Rs {r.pnl*LOT:+,.0f} per lot of {LOT}")
    a1.text(0.01, 0.97, info, transform=a1.transAxes, color=TXT, fontsize=10.5, va='top', ha='left', bbox=dict(boxstyle='round,pad=0.4', fc=BG, ec=UP if r.pnl > 0 else DN, lw=1.1), zorder=10)
    a1.text(xe + 0.3, a1.get_ylim()[0] + (hi - lo) * 0.02, 'entry', color=SLATE, fontsize=9.5); a1.text(xx - 0.3, a1.get_ylim()[0] + (hi - lo) * 0.02, 'expiry', color=SLATE, fontsize=9.5, ha='right')
    # value path
    xs = [xi[t] for t in p.index]
    a2.plot(xs, p.values, color=GOLD, lw=2, marker='o', ms=3); a2.axhline(r.credit, color=TXT, lw=1, ls='--')
    a2.text(xe - 0.5, r.credit, f'credit {r.credit:.0f}', color=TXT, fontsize=9.5, ha='right', va='center')
    a2.set_ylabel('Spread value\n(cost to close)', fontsize=10); a2.set_ylim(-8, max(205, p.max() * 1.1))
    a2.axhline(200, color=DN, lw=0.8, ls=':'); a2.text(xe - 0.5, 200, 'max 200', color=DN, fontsize=9.5, ha='right', va='center')
    ticks = list(range(0, len(dd), max(1, len(dd) // 7))); a2.set_xticks(ticks); a2.set_xticklabels([dd.index[k].strftime('%d %b %y') for k in ticks])
    save(fig, path)
    return r

if want('10'): trade_chart(BP, OUT + 'v10_bull_put_real.png')
if want('11'): trade_chart(BC, OUT + 'v11_bear_call_real.png')
if want('12'): trade_chart(FL, OUT + 'v12_failed_real.png')
if want('13'): trade_chart(IC, OUT + 'v13_iron_condor_real.png')

# ---------------- 14 exits on the failed trade ----------------
if want('14'):
    r = ex(FL); p = P[FL]; l = r.legs[0]; sp = S.close.reindex(p.index)
    fig, (a1, a2) = newfig(f'NIFTY · three exit plans on the same losing bull put {l["short"]}/{l["long"]} (entry {r.entry:%d %b %y})', nrows=2, sharex=True, gridspec_kw=dict(height_ratios=[1, 1.3]))
    xs = np.arange(len(p)); style(a1); style(a2)
    a1.plot(xs, sp.values, color=TXT, lw=1.8, marker='o', ms=3); a1.axhline(l['short'], color=UP, lw=1.5); a1.axhline(r.swing_low, color=GOLD, lw=1, ls='--')
    a1.text(0.3, l['short'], f" short strike {l['short']}", color=UP, fontsize=10, va='bottom'); a1.text(len(xs) - 1, r.swing_low, f'swing low {r.swing_low:,.0f} ', color=GOLD, fontsize=10, va='bottom', ha='right')
    a1.set_ylabel('NIFTY close')
    a2.plot(xs, p.values, color=GOLD, lw=2.2, marker='o', ms=3); a2.axhline(r.credit, color=TXT, ls='--', lw=1); a2.axhline(2 * r.credit, color=BLUE, ls=':', lw=1.2)
    a2.set_ylabel('Spread value (pts)')
    ks = next((k for k, t in enumerate(p.index) if sp[t] < l['short']), None)
    km = next((k for k, t in enumerate(p.index) if p[t] >= 2 * r.credit), None)
    tag(a2, f'Hold: {r.pnl:+.0f}  |  loss stop on the credit: {r.credit - p.iloc[km]:+.0f}  |  structure exit: {r.credit - p.iloc[ks]:+.0f} pts\nThe break came as one gap on the last day: no exit plan could act earlier', (len(xs) - 1, p.iloc[-1]), (len(xs) * 0.45, 150), color=DN)
    a2.text(len(xs) - 1.3, 2 * r.credit + 4, 'loss stop (test setting)', color=BLUE, fontsize=10, ha='right')
    a2.text(0.3, r.credit + 4, f'credit {r.credit:.0f}', color=TXT, fontsize=10)
    a2.set_ylim(-5, 215); xt(a2, p.index, n=7, fmt='%d %b')
    save(fig, OUT + 'v14_exit_plans.png'); print('v14', ks, km, r.credit)
    FX.put('fl_hold', round(r.pnl), 'v14'); FX.put('fl_stop', round(r.credit - p.iloc[km]), 'v14 loss stop on credit'); FX.put('fl_struct', round(r.credit - p.iloc[ks]), 'v14')
    FX.put('fl_near_date', str(p.index[int(np.argmin(sp.values[:-1]))].date()), 'v14 lowest close before expiry day')
    for k_, v_ in [('date', str(r.entry.date())), ('exp', str(r.exp.date())), ('short', int(l['short'])), ('credit', round(r.credit, 1)), ('exp_close', round(r.exp_close)),
                   ('pnl', round(r.pnl, 1)), ('pnl_rs', round(r.pnl * LOT)), ('swing_low', round(r.swing_low))]:
        FX.put(f'fl_{k_}', v_, f'v12 / spreads.pkl row {FL}')

# ---------------- 15 width vs credit vs max loss (real chain) ----------------
if want('15'):
    ks = 19300; rows = []
    for w in (100, 200, 300, 500):
        cr = px(DD, DE, ks, 'PE') - px(DD, DE, ks - w, 'PE'); rows.append((w, cr, w - cr))
    fig, ax = newfig(f'NIFTY · bull put with short 19300 PE, different widths · real prices {DD:%d %b %y} (spot {S_DD:,.0f}) · per lot of {LOT}')
    style(ax, right=False); xs = np.arange(len(rows))
    ax.bar(xs - 0.2, [r_[1] * LOT for r_ in rows], 0.4, color=UP, label='Credit received (max profit)'); ax.bar(xs + 0.2, [r_[2] * LOT for r_ in rows], 0.4, color=DN, label='Max loss = (width - credit) x lot')
    for k, (w, cr, ml) in enumerate(rows):
        ax.text(k - 0.2, cr * LOT + 500, f'Rs {cr*LOT:,.0f}\n({cr:.0f} pts)', color=UP, ha='center', fontsize=10, fontweight='bold')
        ax.text(k + 0.2, ml * LOT + 500, f'Rs {ml*LOT:,.0f}\n({ml:.0f} pts)', color=DN, ha='center', fontsize=10, fontweight='bold')
    ax.set_xticks(xs); ax.set_xticklabels([f'width {w}\n(buy {ks-w} PE)' for w, _, _ in rows]); ax.set_ylabel('Rupees per lot')
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5, loc='upper left'); ax.set_ylim(0, max(r_[2] for r_ in rows) * LOT * 1.25)
    save(fig, OUT + 'v15_width_risk.png'); print('v15', rows)
    FX.put('w_short', ks, 'v15'); FX.put('w_date', str(DD.date()), 'v15')
    for w, cr, ml in rows:
        FX.put(f'w{w}_cr', round(cr), 'v15 pts'); FX.put(f'w{w}_ml', round(ml), 'v15 pts'); FX.put(f'w{w}_cr_rs', round(cr * LOT), 'v15'); FX.put(f'w{w}_ml_rs', round(ml * LOT), 'v15'); FX.put(f'w{w}', w, 'v15 width')

# ---------------- 16 outcome statistics of all scanned spreads ----------------
if want('16'):
    fig, (a1, a2) = newfig(f'NIFTY · {len(R)} monthly credit spreads of the example detector (2019-2024) · hold to expiry, points, before costs', ncols=2, gridspec_kw=dict(width_ratios=[1.5, 1]))
    gen_tag(fig, DET)
    style(a1, right=False); style(a2, right=False)
    o = R.sort_values('entry'); xs = np.arange(len(o))
    a1.bar(xs, o.pnl, color=[UP if v > 0 else DN for v in o.pnl], width=0.8); a1.axhline(0, color=SLATE)
    a1.set_ylabel('Result per spread (points)'); xt(a1, list(o.entry), n=6, fmt='%b %y')
    a1.set_title('Small wins, large losses', color=TXT, fontsize=12, fontweight='bold')
    g = R.groupby('kind').agg(n=('pnl', 'size'), win=('pnl', lambda x: (x > 0).mean() * 100), avg=('pnl', 'mean'), aw=('pnl', lambda x: x[x > 0].mean()), al=('pnl', lambda x: x[x <= 0].mean()))
    kinds = ['bull_put', 'bear_call', 'iron_condor']; bx = np.arange(3)
    a2.bar(bx, [g.loc[k, 'win'] for k in kinds], color=GOLD, width=0.8)
    for k_, k in enumerate(kinds):
        a2.text(k_, g.loc[k, 'win'] + 3, f"{g.loc[k,'win']:.0f}% win\n(n={g.loc[k,'n']})", color=GOLD, ha='center', fontsize=10, fontweight='bold')
        a2.text(k_, 18, f"avg win +{g.loc[k,'aw']:.0f}\navg loss {g.loc[k,'al']:.0f}\nnet avg {g.loc[k,'avg']:+.0f}", color=BG, ha='center', fontsize=9, fontweight='bold')
    a2.set_xticks(bx); a2.set_xticklabels(['Bull put', 'Bear call', 'Iron condor']); a2.set_ylim(0, 115); a2.set_ylabel('Win rate %')
    a2.set_title('High win rate is not profit', color=TXT, fontsize=12, fontweight='bold')
    save(fig, OUT + 'v16_outcome_stats.png'); print('v16', g.round(1).to_dict())
    FX.put('scan_n', len(R), 'spreads.pkl'); FX.put('scan_years', [str(R.entry.min().year), str(R.exp.max().year)], 'spreads.pkl')
    for k in kinds:
        for c_ in ('n', 'win', 'avg', 'aw', 'al'):
            FX.put(f'scan_{k}_{c_}', round(float(g.loc[k, c_])), 'v16 ' + c_)
    FX.put('scan_days_before', 25, 'detector parameter (ours)'); FX.put('scan_pivot_n', 3, 'detector parameter (ours)'); FX.put('scan_strike_step', 100, 'detector parameter (ours)')

# ---------------- 17 exit plan comparison over all spreads ----------------
if want('17'):
    e = EX.copy(); kinds = ['bull_put', 'bear_call', 'iron_condor']
    fig, ax = newfig(f'NIFTY · same {len(e)} scanned spreads, three exit plans · average result per spread (points, before costs)')
    style(ax, right=False); bx = np.arange(3)
    for j, (col, lab, c) in enumerate([('hold', 'Hold to expiry', SLATE), ('struct', 'Exit on close beyond short strike', GOLD), ('tp60', 'Take profit at 60% of credit', UP), ('tp80', 'Take profit at 80% of credit', BLUE)]):
        vals = [e[e.kind == k][col].mean() for k in kinds]
        ax.bar(bx + (j - 1.5) * 0.21, vals, 0.21, color=c, label=lab)
        for k_, v in enumerate(vals):
            ax.text(k_ + (j - 1.5) * 0.21, v + (1 if v >= 0 else -2.5), f'{v:+.1f}', color=TXT, ha='center', fontsize=9, fontweight='bold')
            FX.put(f'ex_{kinds[k_]}_{col}', round(v, 1), 'v17 average points per spread')
            FX.put(f'exw_{kinds[k_]}_{col}', round((e[e.kind == kinds[k_]][col] > 0).mean() * 100), 'v17 % of spreads > 0')
    ax.axhline(0, color=TXT, lw=0.8); ax.set_xticks(bx); ax.set_xticklabels(['Bull put', 'Bear call', 'Iron condor']); ax.set_ylabel('Average points per spread')
    ax.legend(facecolor=BG, edgecolor=GRID, labelcolor=TXT, fontsize=10.5, loc='lower left')
    ax.text(0.99, 0.04, f'Small sample: {len(e)} trades. Shows that the exit plan changes results; it is not proof of an edge.', transform=ax.transAxes, ha='right', color=SLATE, fontsize=10)
    lo = min(e[['hold', 'struct', 'tp60', 'tp80']].groupby(e.kind).mean().min()); ax.set_ylim(lo * 1.6 - 3, 26)
    gen_tag(fig, DET + ' · 60-80% target: our method (KB)')
    save(fig, OUT + 'v17_exit_compare.png')
    FX.put('tp_lo', 60, 'KB A1.4 target low'); FX.put('tp_hi', 80, 'KB A1.4 target high')

# ---------------- gallery ----------------
GAL = [2, 12, 16, 33, 61, 20, 41, 21, 27, 48, 55, 31, 39, 60, 57]
if want('gal'):
    man = []
    for i in GAL:
        r = ex(i); fn = f"{r.kind}_D_{'held' if r.pnl > 0 else 'failed'}_{r.entry:%Y%m%d}.png"
        trade_chart(i, OUT + 'gallery/' + fn)
        legs = ' + '.join(f"{l['short']}/{l['long']} {l['cp']}" for l in r.legs)
        lab = {'bull_put': 'Bull put', 'bear_call': 'Bear call', 'iron_condor': 'Iron condor'}[r.kind]
        if r.pnl > 0:
            cap = f"{lab} {legs} · क्रेडिट {r.credit:.0f} · एक्सपायरी {r.exp_close:,.0f} · निकाल +{r.pnl:.0f} (₹{r.pnl*LOT:,.0f}/लॉट)"
        else:
            cap = f"{lab} {legs} · क्रेडिट {r.credit:.0f} · भाव स्ट्राइकपलीकडे गेला · निकाल {r.pnl:.0f} (₹{r.pnl*LOT:,.0f}/लॉट)"
        man.append(dict(file=fn, label=lab, tf='Daily', date=str(r.entry.date()), outcome='held' if r.pnl > 0 else 'failed',
                        badge_mr='नफा (Profit)' if r.pnl > 0 else 'तोटा (Loss)', caption_mr=cap, credit=round(r.credit, 1), pnl=round(r.pnl, 1),
                        expiry=str(r.exp.date()), legs=[{k: (float(v) if isinstance(v, (int, float, np.floating)) else v) for k, v in l.items()} for l in r.legs]))
    json.dump(man, open(OUT + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)
    print('gallery', len(man))
    FX.put('gal_n', len(man), 'gallery'); FX.put('gal_fail', sum(m['outcome'] == 'failed' for m in man), 'gallery')
    for m in man:
        FX.put('gal_' + m['file'], m['caption_mr'], 'gallery caption numbers')
FX.put('bc_path_max', round(float(P[BC].max())), 'spread_paths BC max value'); FX.put('n_charts', len([x for x in os.listdir(OUT) if x.startswith('v') and x.endswith('.png')]), 'chart count')
FX.save()
