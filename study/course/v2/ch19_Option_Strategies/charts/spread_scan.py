"""Ch19 v2 EXAMPLE DETECTOR (parameters ours: pivots N=3, entry ~25 days before monthly expiry, width 200, next 100 strike;
not from our library and not our method; owner default A keeps it, labelled). Logic unchanged from v1.
Ch19 detector: real NIFTY monthly credit spreads placed beyond the last confirmed daily swing (no look-ahead).
Entry = session nearest 25 calendar days before each monthly expiry (operational setting). Width 200 pts.
Trend = last two confirmed swing highs/lows (HH+HL up, LH+LL down, else range).
Support/resistance = last confirmed swing low/high, or a lower low/higher high printed after it.
Skipped when spot is already beyond the swing used for the short strike (short leg would be ITM)."""
import sys, os
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from d_optstyle import *
d = bhav(); OPT = d[d.instrument == 'OPT']; FUT = d[d.instrument == 'FUT']
S = spot(); N = 3; W = 200
def pivots(df, upto):
    h, l = df.high.values, df.low.values; idx = df.index; ph, pl = [], []
    for i in range(N, len(df) - N):
        if idx[i + N] > upto: break      # confirmed only N bars later, on or before entry
        if h[i] == max(h[i - N:i + N + 1]): ph.append((idx[i], h[i]))
        if l[i] == min(l[i - N:i + N + 1]): pl.append((idx[i], l[i]))
    return ph, pl
def px(date, exp, k, cp):
    r = OPT[(OPT.date == date) & (OPT.expiry == exp) & (OPT.strike == k) & (OPT.opt_type == cp)]
    return (r.close.iloc[0], r.volume.iloc[0]) if len(r) else (np.nan, 0)
rows = []
for e in sorted(FUT.expiry.unique()):
    if e < pd.Timestamp('2019-01-20') or e not in S.index: continue
    days = S.index[(S.index < e)]; ent = days[np.argmin(abs((e - days).days - 25))]
    ph, pl = pivots(S.loc[:ent], ent)
    if len(ph) < 2 or len(pl) < 2: continue
    (h1, h2), (l1, l2) = (ph[-2][1], ph[-1][1]), (pl[-2][1], pl[-1][1])
    trend = 'up' if h2 > h1 and l2 > l1 else ('down' if h2 < h1 and l2 < l1 else 'range')
    s0 = S.close[ent]; ec = S.close[e]
    # level = the swing extreme or any lower low / higher high printed after it (not yet confirmed as a pivot)
    seg = S.loc[pl[-1][0]:ent]; lo_t = seg.low.idxmin(); pl[-1] = (lo_t, seg.low.min())
    seg = S.loc[ph[-1][0]:ent]; hi_t = seg.high.idxmax(); ph[-1] = (hi_t, seg.high.max())
    legs = []
    if trend in ('up', 'range'):
        ks = int(np.floor(pl[-1][1] / 100) * 100); legs.append(('bull_put', ks, ks - W, 'PE'))
    if trend in ('down', 'range'):
        ks = int(np.ceil(ph[-1][1] / 100) * 100); legs.append(('bear_call', ks, ks + W, 'CE'))
    rec = dict(exp=e, entry=ent, trend=trend, spot=s0, exp_close=ec, swing_low=pl[-1][1], swing_low_t=pl[-1][0], swing_high=ph[-1][1], swing_high_t=ph[-1][0])
    ok = True; credit = 0; value = 0; parts = []
    if any((cp == 'PE' and ks >= s0) or (cp == 'CE' and ks <= s0) for _, ks, _, cp in legs):
        continue          # price already beyond the swing: structure level broken, no setup
    for name, ks, kl, cp in legs:
        a, va = px(ent, e, ks, cp); b, vb = px(ent, e, kl, cp)
        if np.isnan(a) or np.isnan(b) or va == 0 or vb == 0: ok = False; break
        cr = a - b; val = (max(ks - ec, 0) - max(kl - ec, 0)) if cp == 'PE' else (max(ec - ks, 0) - max(ec - kl, 0))
        parts.append(dict(name=name, short=ks, long=kl, cp=cp, short_px=a, long_px=b, credit=cr, value=val, pnl=cr - val))
        credit += cr; value += val
    if not ok or not parts: continue
    rec.update(kind='iron_condor' if len(parts) == 2 else parts[0]['name'], credit=credit, exp_value=value, pnl=credit - value,
               max_loss=W - credit, legs=parts)
    rows.append(rec)
R = pd.DataFrame(rows); R.to_pickle(SCR + 'spreads.pkl')
pd.set_option('display.width', 250)
print(R[['exp', 'entry', 'trend', 'kind', 'spot', 'exp_close', 'credit', 'exp_value', 'pnl', 'max_loss']].round(1).to_string())
print(R.groupby('kind').agg(n=('pnl', 'size'), win=('pnl', lambda x: (x > 0).mean()), avg=('pnl', 'mean'), cr=('credit', 'mean')))
