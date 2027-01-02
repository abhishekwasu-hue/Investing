"""Chapter 03 v2 charts (timeframes). Run: python3 make_ch03_v2.py
v2 rules (SOURCE_AUDIT/v2/ch03_Timeframes.md, Data impact):
- swings on every timeframe = calibrated swings (pa_v2, significance against the market's own normal movement);
- higher-TF trend from its own confirmed swings on COMPLETED higher-TF bars before the lower-TF bar (no look-ahead);
- a lower-TF break = a close beyond the latest known structure swing; outcome by structure: REAL = a swing formed beyond
  before a close back, SWEEP = a close back first (no bar counts, no range multiples);
- this is a breakout SAMPLE for reading; the method itself never enters on a breakout (KB A3 #1);
- stop place in the walk-through = beyond the nearest swing (book wording), shown as reading, not as our entry.
Charts whose rule did not change (styles, tf_ranges, 4-TF chains) stay v1."""
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'lib')))
import pa_v2 as P
from pa_v2 import *
OUTD = os.path.dirname(os.path.abspath(__file__)) + '/'
F = P.Facts(OUTD + 'facts_v2.json')
LV = (0.07, 0.11, 0.15, 0.2, 0.25, 0.3); DX = (0, -2, 2, -4, 4, -6, 6, -9, 9, -12, 12)
_S = {}
LABCOL = {'HH': UP, 'HL': UP, 'LH': DN, 'LL': DN, 'EH': GOLD, 'EL': GOLD}


def S_(sym, tf):
    if (sym, tf) not in _S:
        df = P.load(sym, tf); piv = P.label_struct(P.swings(df, 1), df); piv0 = P.swings(df, 0)
        _S[(sym, tf)] = (df, piv, piv0)
    return _S[(sym, tf)]


def htf_state(piv, upto, df=None):
    """T1S vocabulary from the timeframe's own swings known at `upto`: up / down (HH-HL / LH-LL), 'correction' when the
    protected swing (last HL in an uptrend, last LH in a downtrend) has been closed through since (CHoCH, a warning),
    range when the last two highs / lows disagree, unclear with too few swings."""
    kp = P.known(piv, upto); H = [p for p in kp if p['t'] == 'H'][-2:]; L = [p for p in kp if p['t'] == 'L'][-2:]
    if len(H) < 2 or len(L) < 2: return 'unclear'
    st = 'up' if (H[1]['p'] > H[0]['p'] and L[1]['p'] > L[0]['p']) else ('down' if (H[1]['p'] < H[0]['p'] and L[1]['p'] < L[0]['p']) else 'range')
    if df is not None and st in ('up', 'down'):
        c = df.close.values
        prot = L[1] if st == 'up' else H[1]
        seg = c[prot['i'] + 1:upto + 1]
        if len(seg) and ((seg < prot['p']).any() if st == 'up' else (seg > prot['p']).any()): return 'correction'
    return st


def ltf_breaks(sym, L):
    df, piv, piv0 = S_(sym, L); ev = P.trend_events(df, piv)
    for e in ev: e['out'], e['out_bar'] = P.break_outcome(df, piv0, e['lvl'], e['dir'], e['i'])
    return [e for e in ev if e['out']]


def run(sym, H, L):
    dh, ph, _ = S_(sym, H); dl, _, _ = S_(sym, L); R = []
    for e in ltf_breaks(sym, L):
        t = dl.index[e['i']]
        kh = int(np.searchsorted(dh.index.values, np.datetime64(t.normalize()), side='left')) - 1 if H in ('D', 'W') else None
        if H == 'W':
            kh = int(np.searchsorted(dh.index.values, np.datetime64(t.normalize() - pd.Timedelta(days=6)), side='left')) - 1
        if kh is None or kh < 30: continue
        st = htf_state(ph, kh, dh)
        side = 'up' if e['dir'] > 0 else 'dn'
        align = 'with' if (st == 'up' and side == 'up') or (st == 'down' and side == 'dn') else ('against' if st in ('up', 'down') else 'range')
        R.append(dict(e=e, i=e['i'], t=t, side=side, htf=st, align=align, kh=kh, res=e['out'], m=e['out_bar'], sym=sym, H=H, L=L))
    return R


PAIRS = [('NIFTY', 'W', 'D'), ('BANKNIFTY', 'W', 'D'), ('NIFTY', 'D', '15M'), ('BANKNIFTY', 'D', '15M'), ('BANKNIFTY', 'D', '1H'), ('NIFTY', 'D', '1H')]


def label_swings(ax, df, a, b, fs=10):
    _, piv, _ = None, None, None


def draw_swings(ax, sym, tf, a, b, fs=10):
    df, piv, _ = S_(sym, tf); q = [p for p in piv if a <= p['i'] < b and p['c'] < b]
    ax.plot([p['i'] - a for p in q], [p['p'] for p in q], color=GOLD, lw=1.1, alpha=0.8, zorder=5)
    for p in q:
        if p['lab'] in LABCOL: plab(ax, p['i'] - a, p['p'], p['lab'], p['t'] == 'H', LABCOL[p['lab']], fs=fs)
    return q


def fractal():
    fig, axs = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(wspace=0.14)); fig.patch.set_facecolor(BG)
    fig.suptitle('NIFTY · the same structure repeats on every timeframe (calibrated swings)', color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.97)
    W, _, _ = S_('NIFTY', 'W'); D, _, _ = S_('NIFTY', 'D')
    for ax, sym, tf, s0, s1, ttl in [(axs[0], 'NIFTY', 'W', '2022-06-01', '2024-06-30', 'Weekly: swings of months'), (axs[1], 'NIFTY', 'D', '2023-03-20', '2023-09-30', 'Daily (inside the box): swings of days')]:
        df = S_(sym, tf)[0]; a = df.index.searchsorted(pd.Timestamp(s0)); b = df.index.searchsorted(pd.Timestamp(s1)); x = df.iloc[a:b]
        ax.set_facecolor(BG); candles(ax, x, w=0.6, lw=0.8); lo, hi = x.low.min(), x.high.max(); r = hi - lo; ax.set_ylim(lo - 0.12 * r, hi + 0.12 * r); style(ax); ax.set_xlim(-1, len(x))
        ticks = list(range(0, len(x), max(1, len(x) // 4))); ax.set_xticks(ticks); ax.set_xticklabels([x.index[k].strftime('%b %y') for k in ticks], fontsize=8)
        ax.set_title(ttl, color=GOLD, fontsize=11.5, fontweight='bold', loc='left'); draw_swings(ax, sym, tf, a, b)
        if tf == 'W': wa, wx = a, x
    a = wx.index.searchsorted(pd.Timestamp('2023-03-20')); b = wx.index.searchsorted(pd.Timestamp('2023-09-30')); seg = wx.iloc[a:b + 1]
    axs[0].add_patch(Rectangle((a - 0.5, seg.low.min()), b - a + 1, seg.high.max() - seg.low.min(), fill=False, ec=GOLD, lw=1.5, ls='--', zorder=8))
    fig.subplots_adjust(left=0.02, right=0.94, top=0.86, bottom=0.08); save_to(fig, OUTD + 'chart_fractal.png')


def two_panel(s, name, title, hN=45, lpre=40, lpost=20):
    sym, H, L = s['sym'], s['H'], s['L']; dh, ph, _ = S_(sym, H); dl, pl_, _ = S_(sym, L); i = s['i']; kh = s['kh']; e = s['e']
    hseg = dh.iloc[max(0, kh - hN + 1):kh + 1]; o0 = max(0, kh - hN + 1)
    a = max(0, i - lpre); end = (s['m'] if s['m'] else i) + 6; b = min(len(dl), max(i + lpost, end) + 1); lseg = dl.iloc[a:b]; x = i - a
    fig, (ah, al) = plt.subplots(1, 2, figsize=(11, 6.2), dpi=170, gridspec_kw=dict(width_ratios=(4.3, 5.7), wspace=0.16)); fig.patch.set_facecolor(BG)
    fig.suptitle(title, color=TXT, fontsize=12, fontweight='bold', x=0.02, ha='left', y=0.975)
    ah.set_facecolor(BG); candles(ah, hseg, w=0.6, lw=0.8); lo, hi = hseg.low.min(), hseg.high.max(); r = hi - lo; ah.set_ylim(lo - 0.14 * r, hi + 0.14 * r); style(ah); ah.set_xlim(-1, len(hseg) + 1)
    ticks = list(range(0, len(hseg), max(1, len(hseg) // 4))); ah.set_xticks(ticks); ah.set_xticklabels([hseg.index[k].strftime('%d %b %y') for k in ticks], fontsize=8)
    q = [p for p in P.known(ph, kh) if p['i'] >= o0]
    if q: ah.plot([p['i'] - o0 for p in q], [p['p'] for p in q], color=GOLD, lw=1.1, alpha=0.8, zorder=5)
    for p in q:
        if p['lab'] in LABCOL: plab(ah, p['i'] - o0, p['p'], p['lab'], p['t'] == 'H', LABCOL[p['lab']], fs=9)
    stc = {'up': UP, 'down': DN, 'range': GOLD, 'unclear': GREY, 'correction': VIOLET}[s['htf']]
    ah.set_title(f"{TFN[H]} · completed bars · trend: {s['htf'].upper()}", color=stc, fontsize=11, fontweight='bold', loc='left')
    al.set_facecolor(BG); candles(al, lseg, w=0.6, lw=0.8); lo, hi = lseg.low.min(), lseg.high.max(); r = hi - lo; al.set_ylim(lo - 0.22 * r, hi + 0.22 * r); style(al); al.set_xlim(-1, len(lseg) + 0.5)
    ticks = list(range(0, len(lseg), max(1, len(lseg) // 5))); al.set_xticks(ticks); al.set_xticklabels([lseg.index[k].strftime('%d %b %y' if L in ('D', 'W') else '%d %b %H:%M') for k in ticks], fontsize=8)
    col = UP if s['side'] == 'up' else DN
    rx = max(-1, e['ref']['i'] - a); hline(al, rx, x + 0.5, e['lvl'], col, '--', 1.1)
    circle(al, x, dl.close.iloc[i]); pl = Placer(fig, al, lseg); pl.add_box(x - 0.6, dl.close.iloc[i], 20, 20)
    pl.tag('Close beyond the structure swing', (x, dl.high.iloc[i] if s['side'] == 'up' else dl.low.iloc[i]), 'up' if s['side'] == 'up' else 'down', fs=10.5, levels=LV, dxs=DX)
    if s['m'] is not None and s['m'] < b:
        m = s['m'] - a
        if s['res'] == 'real':
            pp = [p for p in S_(sym, L)[2] if p['c'] == s['m'] and p['i'] >= i]
            if pp: pl.tag('Swing formed beyond: real break', (pp[0]['i'] - a, pp[0]['p']), 'up' if s['side'] == 'up' else 'down', color=col, fs=10.5, levels=LV, dxs=DX)
        else:
            circle(al, m, dl.close.iloc[s['m']], WHITE, s=200); pl.add_box(m - 0.6, dl.close.iloc[s['m']], 20, 20)
            pl.tag('Close back before a swing beyond: sweep', (m, dl.low.iloc[s['m']] if s['side'] == 'up' else dl.high.iloc[s['m']]), 'down' if s['side'] == 'up' else 'up', color=WHITE, fs=10.5, levels=LV, dxs=DX)
    al.set_title(f"{TFN[L]} · close beyond a swing (a reading, not an entry)", color=TXT, fontsize=11, fontweight='bold', loc='left')
    if pl.warn: print('WARN', name, pl.warn)
    fig.subplots_adjust(left=0.02, right=0.94, top=0.86, bottom=0.08); save_to(fig, name)


RUNS = {}


def runs():
    for p in PAIRS: RUNS[p] = run(*p)


def context():
    R = RUNS[('BANKNIFTY', 'D', '1H')]
    s = [r for r in R if r['htf'] == 'down' and r['side'] == 'up' and r['res'] == 'sweep'] or [r for r in R if r['align'] == 'against']
    s = s[-1]
    lt = 'up' if s['side'] == 'up' else 'down'; ht = {'up': 'rising', 'down': 'falling'}.get(s['htf'], s['htf'])
    two_panel(s, OUTD + 'chart_context.png', f"BANKNIFTY · the 1-hour chart broke {lt}, the daily chart was {ht}", hN=50, lpre=45, lpost=25)
    F.put('context', dict(t=str(s['t']), htf=s['htf'], side=s['side'], res=s['res']))


def topdown():
    s = None
    for sym in ('BANKNIFTY', 'NIFTY'):
        for st_, sd_ in (('down', 'dn'), ('up', 'up')):
            c_ = [r for r in RUNS[(sym, 'D', '1H')] if r['htf'] == st_ and r['side'] == sd_ and r['res'] == 'real'
                  and [e for e in ltf_breaks(sym, '15M') if (e['dir'] < 0) == (sd_ == 'dn') and S_(sym, '15M')[0].index[e['i']] >= r['t'] - pd.Timedelta(hours=2)]]
            if c_: s = c_[-1]; break
        if s: break
    sym = s['sym']; dn = s['side'] == 'dn'
    A = s['t']; out = dict(t=str(A), sym=sym, side=s['side'])
    w, pw, _ = S_(sym, 'W'); kw = int(np.searchsorted(w.index.values, np.datetime64(A.normalize() - pd.Timedelta(days=6)), side='left')) - 1; a = kw - 70; ws = w.iloc[a:kw + 1]
    fig, ax = P.base(ws, f'{sym} · Weekly · step 1: the overall state (weeks completed before the reading)', tf='W', right=0.9)
    draw_swings(ax, sym, 'W', a, kw + 1, fs=10.5); out['weekly_state'] = htf_state(pw, kw, w)
    txt(ax, 0.02, 0.06, f"Weekly state from its own swings: {out['weekly_state'].upper()}", GOLD, 11, ha='left', box=True).set_transform(ax.transAxes)
    save_to(fig, OUTD + 'chart_td_w.png')
    d, pdd, _ = S_(sym, 'D'); kd = s['kh']; a = kd - 75; ds = d.iloc[a:kd + 1]
    fig, ax = P.base(ds, f'{sym} · Daily · step 2: the trade side (days completed before the reading)', tf='D', right=0.9)
    draw_swings(ax, sym, 'D', a, kd + 1, fs=10.5); out['daily_state'] = s['htf']
    txt(ax, 0.98, 0.06, f"Daily structure: {s['htf'].upper()} → look for {'sell' if dn else 'buy'}-side readings", DN if dn else UP, 11, ha='right', box=True).set_transform(ax.transAxes)
    save_to(fig, OUTD + 'chart_td_d.png')
    w1, w2 = ('below', 'low') if dn else ('above', 'high')
    for L, nm, ttl in [('1H', 'chart_td_1h.png', f'step 3: the pullback ends, a close {w1} the structure swing {w2}'),
                       ('15M', 'chart_td_15m.png', f"step 4: the candle that closes {w1}, and the nearest swing {'high' if dn else 'low'} (stop place in the books)")]:
        dl, pl_, p0 = S_(sym, L)
        evs = [e for e in ltf_breaks(sym, L) if (e['dir'] < 0) == dn and dl.index[e['i']] >= A - pd.Timedelta(hours=2)]
        e = evs[0]; i = e['i']; a = i - 45; b = min(len(dl), max(i + 26, (e['out_bar'] or i) + 8)); seg = dl.iloc[a:b]; x = i - a
        fig, ax = P.base(seg, f'{sym} · {TFN[L]} · {ttl}', tf=L, right=0.88, pad=0.22)
        draw_swings(ax, sym, L, a, b, fs=9.5)
        hline(ax, max(-1, e['ref']['i'] - a), x + 0.5, e['lvl'], DN if dn else UP, '--', 1.1)
        circle(ax, x, dl.close.iloc[i]); pl = Placer(fig, ax, seg); pl.add_box(x - 0.6, dl.close.iloc[i], 20, 20)
        pl.tag(f'Close {w1} the swing {w2}', (x, dl.low.iloc[i] if dn else dl.high.iloc[i]), 'down' if dn else 'up', fs=FS, levels=LV, dxs=DX)
        sh = [p for p in P.known(pl_, i) if p['t'] == ('H' if dn else 'L')][-1]
        hline(ax, max(-1, sh['i'] - a), len(seg), sh['p'], WHITE, ':', 0.9)
        pl.tag(f"Nearest swing {'high' if dn else 'low'} {sh['p']:,.0f}", (max(0, sh['i'] - a), sh['p']), 'up' if dn else 'down', color=WHITE, fs=10.5, levels=LV, dxs=DX)
        res = e['out']; out[L] = dict(t=str(dl.index[i]), lvl=round(e['lvl']), stop_swing=round(sh['p']), close=round(float(dl.close.iloc[i])), res=res)
        later = seg.low.values[x + 1:] if dn else seg.high.values[x + 1:]
        if len(later):
            out[L]['later_extreme'] = round(float(later.min() if dn else later.max()))
            out[L]['stop_place_closed_through_in_window'] = bool(((seg.close.values[x + 1:] > sh['p']) if dn else (seg.close.values[x + 1:] < sh['p'])).any())
        if pl.warn: print('WARN', nm, pl.warn)
        save_to(fig, OUTD + nm)
    F.put('topdown', out)


def mtf_stats():
    from collections import Counter
    tot = Counter()
    for p, R in RUNS.items(): tot.update(Counter((r['align'], r['res']) for r in R))
    labs = [('with', 'With the higher-TF trend'), ('range', 'Higher TF range / correction / unclear'), ('against', 'Against the higher-TF trend')]
    fig, ax = newfig('NIFTY + BANKNIFTY · lower-TF closes beyond a swing, grouped by the higher-TF trend (a sample; the method never enters on a break)')
    per = {}
    for k, (key, nm) in enumerate(labs):
        r_, s_ = tot[(key, 'real')], tot[(key, 'sweep')]
        if key == 'range':
            for k2 in ('unclear', 'correction'): r_ += tot[(k2, 'real')]; s_ += tot[(k2, 'sweep')]
        p = r_ / (r_ + s_) * 100 if r_ + s_ else 0; per[key] = dict(real=r_, sweep=s_, real_pct=round(p))
        ax.barh(k, p, color=UP, height=0.55); ax.barh(k, 100 - p, left=p, color=DN, height=0.55, alpha=0.85)
        ax.text(1.5, k, f'{r_} real ({p:.0f}%)', color=BG, fontsize=11, fontweight='bold', va='center'); ax.text(98.5, k, f'{s_} sweep', color=WHITE, fontsize=11, fontweight='bold', va='center', ha='right')
    style(ax); ax.yaxis.grid(False); ax.yaxis.tick_left(); ax.set_yticks(range(3)); ax.set_yticklabels([l[1] for l in labs], fontsize=11.5, color=TXT); ax.invert_yaxis(); ax.set_xlim(0, 100)
    ax.set_xlabel('Real = a swing formed beyond before a close back; sweep = a close back first. Trend from swings confirmed on completed higher-TF bars.', color=TXT, fontsize=9)
    fig.tight_layout(); save_to(fig, OUTD + 'chart_mtf_stats.png')
    F.put('mtf_stats', per)


def gallery():
    os.makedirs(OUTD + 'gallery', exist_ok=True); MF = []
    plan = [(('NIFTY', 'W', 'D'), 'with', 'real', 2), (('NIFTY', 'W', 'D'), 'against', 'sweep', 1), (('BANKNIFTY', 'W', 'D'), 'with', 'real', 1),
            (('BANKNIFTY', 'W', 'D'), 'against', None, 1), (('NIFTY', 'W', 'D'), 'with', 'sweep', 1), (('BANKNIFTY', 'D', '15M'), 'with', 'real', 1),
            (('BANKNIFTY', 'D', '15M'), 'against', 'sweep', 1), (('NIFTY', 'D', '15M'), 'with', None, 2), (('BANKNIFTY', 'D', '1H'), 'with', 'real', 1),
            (('BANKNIFTY', 'D', '1H'), 'against', 'sweep', 1), (('NIFTY', 'D', '1H'), 'with', None, 1)]
    used = set()
    for pair, al, res, k in plan:
        R = [r for r in RUNS[pair] if r['align'] == al and (res is None or r['res'] == res) and (pair, r['i']) not in used]
        for r in (R[-k:] if R else []):
            used.add((pair, r['i'])); sym, H, L = pair
            fn = f"{H}to{L}_{sym}_{al}_{r['res']}_{r['t']:%Y%m%d%H%M}.png"
            ttl = f"{sym} · {TFN[H]} → {TFN[L]} · close beyond a swing {'with' if al == 'with' else 'against'} the higher-TF trend · " + ('real break' if r['res'] == 'real' else 'sweep')
            two_panel(r, OUTD + 'gallery/' + fn, ttl, lpost=22)
            dmr = 'वर' if r['side'] == 'up' else 'खाली'; amr = 'मोठ्या TF च्या कलासोबत' if al == 'with' else 'मोठ्या TF च्या कलाविरुद्ध'
            cap = f"{sym} · {TFN[L]} वर स्विंगपलीकडे क्लोज {dmr}, {amr}; " + ('नंतर पलीकडे स्विंग: खरा ब्रेक' if r['res'] == 'real' else 'स्विंगआधी क्लोज परत: स्वीप')
            MF.append(dict(file=fn, label=f'{H} → {L}', tf=sym, timeframes=f'{TFN[H]} → {TFN[L]}', date=str(r['t'])[:16], outcome='held' if r['res'] == 'real' else 'failed',
                           badge_mr=(('सोबत' if al == 'with' else 'विरुद्ध') + (' · खरा ब्रेक' if r['res'] == 'real' else ' · स्वीप')), caption_mr=cap, symbol=sym, htf_trend=r['htf'], align=al))
    json.dump(MF, open(OUTD + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)
    F.put('gallery', dict(n=len(MF), sweeps=sum(1 for m in MF if m['outcome'] == 'failed')))


def kb_facts():
    n = P.kb_pick(r'Time-series momentum (\d+) futures markets')[0]
    F.put('kb_momentum', dict(markets=int(n), src='KB K1 [evidence +]'))
    F.put('book_values', dict(style_chart={'scalper': '5 / 3 min', 'intraday': '15 / 10 min', 'short_term': '60 / 30 min', 'swing': 'Daily / 120 min',
                                           'positional': 'Weekly', 'investor': 'Monthly'}, secondary='1-3 months', minor='1 day - 3 weeks',
                              src='MK p.34 (style table); FTA deck / Decks B2 (Dow durations) - book values, recorded here so slides read them from a script output'))


def styles():
    """Book's style table (MK p.34): main chart per style; read from the book values recorded in kb_facts."""
    sc = F.d['book_values']['style_chart']
    fig, ax = newfig("Schematic · Trading styles and the book's main chart for each")
    rows = [('Scalper', 'minutes', sc['scalper'], 0, 1), ('Intraday', 'hours, same day', sc['intraday'], 0.6, 2.1), ('Short-term', 'days', sc['short_term'], 1.8, 3.4),
            ('Swing', 'days to weeks', sc['swing'], 2.9, 4.6), ('Positional', 'weeks to months', sc['positional'], 4.1, 5.8), ('Investor', 'months to years', sc['investor'], 5.3, 7.0)]
    cols = [DN, '#F28B54', GOLD, UP, BLUE, '#7B61FF']
    for k, (nm, hold, tf, a, b) in enumerate(rows):
        y = len(rows) - k
        ax.barh(y, b - a, left=a, height=0.62, color=cols[k], alpha=0.85)
        ax.text(a + 0.08, y, nm, color=BG, fontsize=12, fontweight='bold', va='center')
        ax.text(b + 0.1, y + 0.13, f'holds: {hold}', color=TXT, fontsize=10.5, va='center'); ax.text(b + 0.1, y - 0.17, f'main chart: {tf}', color=GOLD, fontsize=10.5, va='center', fontweight='bold')
    ax.set_xticks([0.5, 1.5, 2.6, 3.8, 5.0, 6.2]); ax.set_xticklabels(['minutes', 'hours', 'days', 'weeks', 'months', 'years'], color=TXT, fontsize=10.5)
    ax.set_yticks([]); ax.set_xlim(-0.1, 9.2); ax.set_ylim(0.4, 6.7); style(ax); ax.yaxis.grid(False); ax.set_xlabel('holding time →', color=TXT, fontsize=10.5)
    fig.tight_layout(); save_to(fig, OUTD + 'chart_styles.png')


if __name__ == '__main__':
    W = sys.argv[1:] or ['kb_facts', 'fractal', 'runs', 'context', 'topdown', 'mtf_stats', 'gallery']
    for w in W: globals()[w]()
    F.dump()
