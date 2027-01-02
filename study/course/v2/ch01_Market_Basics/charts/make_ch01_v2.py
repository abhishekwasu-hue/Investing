"""Chapter 01 v2 charts (market basics). Run: python3 make_ch01_v2.py
Only the charts whose rule changed are redrawn (SOURCE_AUDIT/v2/ch01_Market_Basics.md, Data impact); the rest stay v1.
- candles from NIFTY SPOT (structure), volume from near-month NIFTY FUTURES (CRM 2 f); a bar without futures volume is
  left out and reported, never zero (T5V);
- volume read by comparison only: per-bar averages of legs (from calibrated swings), never sums, no multipliers;
- climax (T5V): the leg's largest-volume candle is a large candle (range above the leg's earlier candles' average), the
  leg's extreme is on it; known at that bar's close (no look-ahead). Outcome by structure: held = the extreme stays the
  leg's end (a swing forms there); failed = a later close beyond it and a swing formed beyond;
- unfilled-orders band from v2/lib/sd_v2.py."""
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'lib')))
import pa_v2 as P
import sd_v2 as SD
from pa_v2 import *
import matplotlib.ticker as mtick
OUTD = os.path.dirname(os.path.abspath(__file__)) + '/'
F = P.Facts(OUTD + 'facts_v2.json')
SP = P.load('NIFTY', 'D'); FU = P.load_file('NIFTY_FUT_D')
VOL = FU['volume'].reindex(SP.index)                     # NaN where the futures bar is missing (left out, never zero)
PIV0 = P.swings(SP, 0)


def L(v): return f"{v/1e5:.1f}L"


def vol_fig(title):
    fig, (ax, av) = plt.subplots(2, 1, figsize=(11, 6.2), dpi=170, sharex=True, gridspec_kw=dict(height_ratios=(3, 1), hspace=0.04))
    fig.patch.set_facecolor(BG)
    for a in (ax, av): a.set_facecolor(BG)
    ax.set_title(title, color=TXT, fontsize=12, loc='left', fontweight='bold')
    return fig, ax, av


def legs_in(a, b):
    """Legs between consecutive D0 swings inside [a, b) (bar index ranges), with per-bar volume and progress."""
    q = [p for p in PIV0 if a <= p['i'] < b]
    out = []
    for x, y in zip(q, q[1:]):
        seg = range(x['i'] + 1, y['i'] + 1)
        v = VOL.values[list(seg)]; ok = ~np.isnan(v)
        out.append(dict(s=x['i'], e=y['i'], dir=1 if y['p'] > x['p'] else -1, vpb=float(np.nanmean(v)) if ok.any() else None,
                        missing=int((~ok).sum()), ppb=abs(y['p'] - x['p']) / len(seg), n=len(seg)))
    return out


def volchart(name, title, a0, b0, marks=(), boxes=(), legs=True, notes=(), pad=0.16):
    a = SP.index.get_indexer([pd.Timestamp(a0)], method='bfill')[0]; b = SP.index.get_indexer([pd.Timestamp(b0)], method='ffill')[0] + 1
    d = SP.iloc[a:b]; nb = len(d); v = VOL.iloc[a:b].values
    fig, ax, av = vol_fig(title)
    candles(ax, d, w=0.62, lw=0.9); lo, hi = d.low.min(), d.high.max(); r = hi - lo; ax.set_ylim(lo - pad * r, hi + pad * r); style(ax)
    cols = [UP if c >= o else DN for o, c in zip(d.open, d.close)]
    av.bar(range(nb), np.nan_to_num(v), color=cols, width=0.7, alpha=0.85); style(av); av.set_ylabel('FUT volume', color=TXT, fontsize=9)
    av.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, p: f'{x/1e5:.0f}L'))
    miss = np.isnan(v)
    for k in np.flatnonzero(miss): av.text(k, 0, '×', color=GOLD, ha='center', va='bottom', fontsize=8)
    LG = legs_in(a, b) if legs else []
    for g in LG:
        if g['vpb'] is not None:
            av.plot([g['s'] - a + 0.5, g['e'] - a + 0.5], [g['vpb'], g['vpb']], color=GOLD, lw=1.6)
    ax.set_xlim(-1, nb + 1)
    ticks = list(range(0, nb, max(1, nb // 8))); av.set_xticks(ticks); av.set_xticklabels([d.index[i].strftime('%d %b %y') for i in ticks])
    for (t0, t1, y0, y1, col) in boxes:
        x0 = d.index.get_indexer([pd.Timestamp(t0)], method='nearest')[0]; x1 = d.index.get_indexer([pd.Timestamp(t1)], method='nearest')[0]
        band(ax, x0 - 0.5, x1 + 0.5, y0, y1, col, 0.12)
    pl = Placer(fig, ax, d)
    for (t, s, side, col) in marks:
        i = d.index.get_indexer([pd.Timestamp(t)], method='nearest')[0]; y = d.low.iloc[i] if side == 'down' else d.high.iloc[i]
        circle(ax, i, y, col, s=230); pl.add_box(i - 0.6, y, 22, 22)
        pl.tag(s, (i, y), side, color=col, fs=FS, levels=(0.07, 0.11, 0.15, 0.2, 0.25, 0.3), dxs=(0, -2, 2, -4, 4, -6, 6, -9, 9, -12, 12))
    for (x, y, s, col) in notes:
        txt(ax, x, y, s, col, 10.5, ha='left', box=True).set_transform(ax.transAxes)
    txt(av, 0.01, 0.85, 'gold line = per-bar average volume of each swing leg' + (' · × = futures bar missing' if miss.any() else ''), GOLD, 8.5, ha='left').set_transform(av.transAxes)
    if pl.warn: print('WARN', name, pl.warn)
    fig.subplots_adjust(left=0.03, right=0.93, top=0.93, bottom=0.07); save_to(fig, OUTD + name)
    return LG, int(miss.sum())


def per_bar(t0, t1):
    s = VOL.loc[t0:t1]; return float(s.mean()), int(s.isna().sum())


def accumulation():
    fall = per_bar('2020-01-20', '2020-03-24'); rng = per_bar('2020-03-25', '2020-05-26')
    LG, miss = volchart('chart_accumulation.png', 'NIFTY · Daily · accumulation after the 2020 fall (spot candles, near-month futures volume)',
                        '2020-01-20', '2020-06-30',
                        marks=[(ix_maxvol('2020-02-20', '2020-03-24'), 'Largest volume of the fall', 'up', GOLD), ('2020-03-24', 'Low of the fall', 'down', GOLD)],
                        boxes=[('2020-03-24', '2020-05-26', SP.loc['2020-03-24':'2020-05-26'].low.min(), SP.loc['2020-03-24':'2020-05-26'].high.max(), UP)],
                        notes=[(0.02, 0.06, f'Per-bar volume: fall {L(fall[0])} vs range {L(rng[0])}', UP), (0.80, 0.93, 'Markup (hindsight)', UP)])
    F.put('accumulation', dict(fall_vpb=round(fall[0]), range_vpb=round(rng[0]), missing=miss, climax_bar=ix_maxvol('2020-02-20', '2020-03-24')))


def distribution():
    before = per_bar('2021-09-01', '2021-10-11'); rng = per_bar('2022-01-01', '2022-04-08')
    top = ix_maxvol('2021-10-12', '2021-10-25')
    LG, miss = volchart('chart_distribution.png', 'NIFTY · Daily · distribution-like top range, then markdown (hindsight)', '2021-09-01', '2022-07-15',
                        marks=[(top, 'Largest volume of the up-leg', 'down', GOLD), ('2022-01-18', 'Lower high', 'up', DN), ('2022-04-05', 'Lower high again', 'up', DN),
                               ('2022-06-17', 'Markdown low', 'down', GOLD)],
                        boxes=[('2021-10-12', '2022-04-08', 15900, 18650, DN)],
                        notes=[(0.02, 0.06, f'Per-bar volume: before {L(before[0])} vs range Jan-Apr 22 {L(rng[0])}', DN)], pad=0.3)
    F.put('distribution', dict(before_vpb=round(before[0]), range_vpb=round(rng[0]), missing=miss, top=top))


def ix_maxvol(t0, t1):
    s = VOL.loc[t0:t1]; return str(s.idxmax().date())


def effort_result():
    """Leg vs the previous leg in the same direction: effort = per-bar volume, result = progress per bar (T5V)."""
    a0, b0 = '2021-12-20', '2022-04-12'
    a = SP.index.get_indexer([pd.Timestamp(a0)], method='bfill')[0]; b = SP.index.get_indexer([pd.Timestamp(b0)], method='ffill')[0] + 1
    LG = legs_in(a - 60, b)
    reads = []
    for k, g in enumerate(LG):
        prev = [x for x in LG[:k] if x['dir'] == g['dir']]
        if not prev or g['vpb'] is None or prev[-1]['vpb'] is None or g['e'] < a: continue
        p_ = prev[-1]
        more_v = g['vpb'] > p_['vpb']; more_r = g['ppb'] > p_['ppb']
        word = 'effort without result' if (more_v and not more_r) else ('result with ease' if (not more_v and more_r) else 'in harmony')
        reads.append(dict(s=str(SP.index[g['s']].date()), e=str(SP.index[g['e']].date()), dir=g['dir'], vpb=round(g['vpb']), prev_vpb=round(p_['vpb']),
                          ppb=round(g['ppb'], 1), prev_ppb=round(p_['ppb'], 1), read=word))
    marks = []
    for r in reads[-3:]:
        marks.append((r['e'], f"Leg {'up' if r['dir'] > 0 else 'down'}: {r['read']}", 'up' if r['dir'] > 0 else 'down', UP if r['dir'] > 0 else DN))
    volchart('chart_effort_result.png', 'NIFTY · Daily · effort (volume per bar) vs result (progress per bar), leg against leg', a0, b0, marks=marks)
    F.put('effort_result', reads)


def unfilled():
    df = SP; Z = SD.zones(df, P.swings(df, 1), side='demand')
    cand = [z for z in Z if z['life']['visits'] and df.index[z['lo']].year >= 2023 and 2 <= z['nbase'] <= 4]
    best = None
    for z in cand:
        v = z['life']['visits'][0]
        q = next((p for p in PIV0 if p['i'] >= v and p['t'] == 'H' and p['p'] > z['prox'] and (z['life']['broken'] is None or p['c'] < z['life']['broken'])), None)
        if q and v - z['lo'] <= 40 and q['c'] - z['li'] <= 70:
            if best is None or q['p'] - z['prox'] > best[2]['p'] - best[0]['prox']: best = (z, v, q)
    z, v, q = best
    a = z['li'] - 12; b = q['c'] + 6; d = df.iloc[a:b]; nb = len(d)
    fig, ax = newfig('NIFTY · Daily · base before a strong rally = area of probable unfilled buy orders')
    candles(ax, d); lo, hi = d.low.min(), d.high.max(); r = hi - lo; ax.set_ylim(lo - 0.2 * r, hi + 0.15 * r); ax.set_xlim(-1, nb + 7); style(ax)
    ticks = list(range(0, nb, max(1, nb // 7))); ax.set_xticks(ticks); ax.set_xticklabels([d.index[i].strftime('%d %b %y') for i in ticks])
    xs = z['b0'] - a - 0.5
    band(ax, xs, nb, z['dist'], z['prox'], UP, 0.2)
    pl = Placer(fig, ax, d)
    margin_labels(ax, nb - 0.4, nb + 0.4, [(z['prox'], f"Top {fm(z['prox'])} (body)", UP), (z['dist'], f"Bottom {fm(z['dist'])} (wick)", UP)], fs=10, pl=pl)
    bmid = (z['b0'] + z['lo'] - 1) / 2 - a
    pl.tag('Base: big buyers fill', (bmid, df.low.values[z['b0']:z['lo']].min()), 'down', fs=FS)
    pl.tag('Leg-out: strong rally from the base', (z['lo'] - a, df.high.values[z['lo']]), 'up', fs=FS)
    circle(ax, v - a, df.low.values[v]); pl.add_box(v - a - 0.6, df.low.values[v], 24, 24)
    pl.tag('First return', (v - a, df.low.values[v]), 'down', fs=FS)
    mv = q['p'] - z['prox']
    pl.tag(f'Reaction: +{mv:,.0f} pts', (q['i'] - a, q['p']), 'up', fs=FS)
    if pl.warn: print('WARN unfilled', pl.warn)
    fig.tight_layout(); save_to(fig, OUTD + 'chart_unfilled.png')
    F.put('unfilled', dict(base=str(df.index[z['b0']].date()), ret=str(df.index[v].date()), react=round(mv), prox=round(z['prox']), dist=round(z['dist'])))


def climaxes():
    """T5V climax candidates known at the bar's close: in the current leg (since the last known D0 swing) the bar makes the
    leg's extreme, has the leg's largest futures volume so far, and its range is above the leg's earlier candles' average."""
    o, h, l, c = [SP[k].values for k in ('open', 'high', 'low', 'close')]; v = VOL.values; rng = h - l
    out = []
    for i in range(30, len(SP) - 1):
        if np.isnan(v[i]): continue
        kp = P.known(PIV0, i)
        if not kp: continue
        last = kp[-1]; s = last['i'] + 1
        if i - s < 3: continue
        leg = range(s, i)
        if np.isnan(v[list(leg)]).any(): continue                 # missing futures bar in the leg: not read (reported, never zero)
        d = -1 if last['t'] == 'H' else 1                        # leg direction after the last swing
        ext = (l[i] < l[s:i].min()) if d < 0 else (h[i] > h[s:i].max())
        if not ext or v[i] <= np.max(v[list(leg)]) or rng[i] <= rng[s:i].mean(): continue
        piv_here = any(p['i'] == i for p in PIV0)
        oc = 'held' if piv_here else None
        if not piv_here:
            y = h[i] if d > 0 else l[i]
            kind, bb = P.break_outcome(SP, PIV0, y, d, i)
            if kind == 'real': oc = 'failed'
        if oc is None: continue
        label = ('Stopping volume' if (c[i] - l[i]) > (h[i] - c[i]) else 'Selling climax') if d < 0 else 'Buying climax'
        out.append(dict(i=i, d=d, oc=oc, label=label, leg_start=s, vol_vs_leg=float(v[i]), leg_max=float(np.max(v[list(leg)]))))
    return out


def gallery():
    os.makedirs(OUTD + 'gallery', exist_ok=True)
    C = climaxes()
    # dedupe: one candidate per leg (the first one known)
    seen = set(); C2 = []
    for x in C:
        if x['leg_start'] in seen: continue
        seen.add(x['leg_start']); C2.append(x)
    pick = []
    for lab in ('Stopping volume', 'Selling climax', 'Buying climax'):
        for oc, k in (('held', 3), ('failed', 2)):
            xs = [x for x in C2 if x['label'] == lab and x['oc'] == oc]
            step = max(1, len(xs) // k) if xs else 1
            pick += xs[::step][:k]
    o, h, l, c = [SP[k].values for k in ('open', 'high', 'low', 'close')]
    MF = []
    for x in pick:
        i = x['i']; a = max(0, x['leg_start'] - 12); b = min(len(SP), i + 25); t = str(SP.index[i].date())
        nm = f"{x['label'].replace(' ', '')}_D_{x['oc']}_{t.replace('-', '')}.png"
        y = l[i] if x['d'] < 0 else h[i]
        ttl = f"NIFTY · Daily · {x['label']} · " + ('the leg ended here' if x['oc'] == 'held' else 'failed: close beyond + swing beyond')
        a0, b0 = SP.index[a], SP.index[b - 1]
        extra = []
        if x['oc'] == 'failed':
            kind, bb = P.break_outcome(SP, PIV0, y, x['d'], i)
            extra = [(str(SP.index[bb].date()), 'Swing formed beyond: failed', 'down' if x['d'] < 0 else 'up', WHITE)]
        volchart('gallery/' + nm, ttl, a0, b0, marks=[(t, 'Largest volume of the leg, extreme on it', 'down' if x['d'] < 0 else 'up', GOLD)] + extra, legs=True)
        side = 'घसरणीच्या' if x['d'] < 0 else 'तेजीच्या'
        cap = (f"{side} लेगमधील सर्वात मोठा वॉल्यूम, मोठी रेंज आणि लेगचे टोक याच कँडलवर; " +
               ('नंतर याच टोकावर स्विंग: लेग संपला' if x['oc'] == 'held' else 'नंतर टोकापलीकडे क्लोज आणि स्विंग: अपयशी'))
        MF.append(dict(file=nm, label=x['label'], tf='Daily', date=t, outcome=x['oc'], badge_mr=('लेग संपला (Held)' if x['oc'] == 'held' else 'अपयशी (Failed)'), caption_mr=cap))
    json.dump(MF, open(OUTD + 'gallery/manifest.json', 'w'), ensure_ascii=False, indent=1)
    F.put('gallery', dict(n=len(MF), failed=sum(1 for m in MF if m['outcome'] == 'failed'),
                          candidates=len(C2), held=sum(1 for x in C2 if x['oc'] == 'held'), failed_all=sum(1 for x in C2 if x['oc'] == 'failed'),
                          labels=sorted({m['label'] for m in MF})))
    F.put('fut_coverage', dict(first=str(FU.index.min().date()), last=str(FU.index.max().date()),
                               spot_days_missing_fut=int(VOL.loc[FU.index.min():FU.index.max()].isna().sum())))


def kb_facts():
    lo, hi = P.kb_pick(r'(\d+)–(\d+)% individual F&O traders तोट्यात')
    F.put('kb_sebi', dict(lo=int(lo), hi=int(hi), period='FY22–FY25', src='KB K14 [evidence +]'))
    F.put('kb_lot', dict(nifty_lot=int(P.kb_pick(r'NIFTY lot (\d+)')[0]), src='KB K14'))


if __name__ == '__main__':
    W = sys.argv[1:] or ['kb_facts', 'accumulation', 'distribution', 'effort_result', 'unfilled', 'gallery']
    for w in W: globals()[w]()
    F.dump()
