"""ch24 v2 facts: every number the v2 slides use, read or computed from data_pack.
- trades: entry = close of the trigger bar; outcome = first of SL / target hit on the 15M bars after entry (no look-ahead);
  points, R and (NIFTY only, lot 65 per KB K14) rupees. BANKNIFTY lot has no stored value: no rupee figure.
- tag_check: every price tag of the worked-trade charts compared with the OHLC of its bar (match within 1 point).
- fib: the Fibonacci levels drawn on the charts; rsi: RSI(14) at the points the charts and slides name.
- trigger form: engulfing (body covers the previous opposite body) or the books' close-confirmed trigger."""
import sys, json; sys.path.insert(0, '.')
from tdlib import *
import make_trades as MT
O = '/home/claude/trade-data/research/course/v2/ch24_Top_Down_Analysis/charts/'
LOT = {'NIFTY': 65}


def bar(sym, tf, t):
    d = load(sym, tf); return d.iloc[d.index.get_loc(pd.Timestamp(t))]


def form(sym, t, long_):
    d = load(sym, '15M'); i = d.index.get_loc(pd.Timestamp(t)); o, c = d.open.values, d.close.values
    prev_opp = (c[i - 1] < o[i - 1]) if long_ else (c[i - 1] > o[i - 1])
    eng = prev_opp and (max(o[i], c[i]) >= max(o[i - 1], c[i - 1])) and (min(o[i], c[i]) <= min(o[i - 1], c[i - 1]))
    return 'engulfing' if eng else 'close-confirmed trigger'


TR = [dict(n=1, sym='BANKNIFTY', long=True, trig='2026-07-24 12:15', sl=55960, tg=[57800], lots=1),
      dict(n=2, sym='NIFTY', long=True, trig='2026-08-20 10:00', sl=23870, tg=[24590], lots=1),
      dict(n=3, sym='NIFTY', long=False, trig='2026-09-22 10:30', sl=23620, tg=[23130, 22717], lots=2),
      dict(n=4, sym='BANKNIFTY', long=False, trig='2026-09-23 14:45', sl=57030, tg=[55750, 54728], lots=2)]
trades = []
for t in TR:
    d = load(t['sym'], '15M'); i0 = d.index.get_loc(pd.Timestamp(t['trig'])); e = round(d.close.values[i0]); L = t['long']; sg = 1 if L else -1
    risk = abs(e - t['sl']); left = list(t['tg']); legs = []; stop = t['sl']; share = 1 / len(t['tg'])
    for k in range(i0 + 1, len(d)):
        o, h, l = d.open.values[k], d.high.values[k], d.low.values[k]
        if (L and l <= stop) or ((not L) and h >= stop):
            px = (min(o, stop) if L else max(o, stop)); legs += [(str(d.index[k]), round(px), 'stop')] * len(left); break
        while left and ((L and h >= left[0]) or ((not L) and l <= left[0])):
            px = (max(o, left[0]) if L else min(o, left[0])); legs.append((str(d.index[k]), round(px), 'target')); left.pop(0)
            stop = e  # books' step: after T1 the stop goes to entry (R25 rule 21)
        if not left: break
    pts = [sg * (px - e) for _, px, _ in legs]
    R = sum(p * share for p in pts) / risk
    trades.append(dict(n=t['n'], sym=t['sym'], side='long' if L else 'short', entry=e, sl=t['sl'], risk=risk, targets=t['tg'], legs=legs, pts=pts,
                       R=round(R, 2), lots=t['lots'], lot=LOT.get(t['sym']), risk_rs=risk * LOT[t['sym']] if t['sym'] in LOT else None, risk_rs_all_lots=risk * LOT[t['sym']] * t['lots'] if t['sym'] in LOT else None,
                       result_rs=sum(pts) * LOT[t['sym']] * (t['lots'] / len(t['tg'])) if t['sym'] in LOT else None,
                       trigger_form=form(t['sym'], t['trig'], L), trigger_bar=t['trig']))

# tag check on the worked-trade charts
chk = []
for k, s in MT.specs.items():
    d = load(s['sym'], s['tf'])
    for tg in s.get('tags', []):
        t = pd.Timestamp(tg['t']); i = int(min(len(d) - 1, d.index.searchsorted(t)))
        b = d.iloc[i]; m = [f for f in ('open', 'high', 'low', 'close') if abs(b[f] - tg['y']) <= 1.0]
        chk.append(dict(chart=k, t=str(d.index[i]), y=tg['y'], text=tg['text'].replace('\n', ' '), match=m[0] if m else None))
# zone edges and drawn levels: each must equal an OHLC value of some bar in the chart window (within 1 point)
fib_all = {k: {str(v): round(s['fib']['b'] + (s['fib']['a'] - s['fib']['b']) * v) for v in s['fib']['lv']} for k, s in MT.specs.items() if 'fib' in s}
zchk = []
for k, s_ in MT.specs.items():
    d = load(s_['sym'], s_['tf']); d = d[(d.index >= s_['start']) & (d.index <= s_['end'])]; vals = d[['open', 'high', 'low', 'close']].values.ravel()
    for z in s_.get('zones', []):
        for e_ in (z['lo'], z['hi']):
            src = None
            for tf_ in ('D', 'W', '1H', '15M'):
                dd = load(s_['sym'], tf_); dd = dd[(dd.index >= pd.Timestamp(s_['start']) - pd.Timedelta(days=200)) & (dd.index <= s_['end'])]
                hit = [(str(i), c) for i, row in dd[['open', 'high', 'low', 'close']].iterrows() for c in row.index if abs(row[c] - e_) <= 1.0]
                if hit: src = (tf_,) + hit[-1]; break
            fibhit = [kk for kk, v in fib_all.items() if any(abs(x - e_) <= 1 for x in v.values())]
            zchk.append(dict(chart=k, value=e_, kind='zone edge', in_data=src is not None or bool(fibhit), source=src, fib=fibhit))
t1b = bar('BANKNIFTY', 'D', '2026-07-24')
named = dict(t1_D_close_back_inside=round(t1b.close), t1_D_low=round(t1b.low))
fib = {k: {str(v): round(s['fib']['b'] + (s['fib']['a'] - s['fib']['b']) * v) for v in s['fib']['lv']} for k, s in MT.specs.items() if 'fib' in s}
ext = {}
for n, sym, (a, b), top in ((3, 'NIFTY', (23593, 23116), '2026-09-22 09:15'), (4, 'BANKNIFTY', (56996, 55795), '2026-09-22 09:15')):
    # T2 = 161.8% of the drawn daily leg, projected from the pullback high (the correction's extreme on the 15M / 1H chart)
    hi = round(bar(sym, '15M' if n == 3 else '1H', top).high)
    ext[n] = dict(leg=a - b, from_high=hi, t2=round(hi - 1.618 * (a - b)))

rsiv = {k: [[str(p[0]), round(MT.rsi_at(MT.specs[k]['sym'], MT.specs[k]['tf'], p[0]), 1)] for ln in MT.specs[k].get('rsi_lines', []) for p in ln]
        for k in ('t1_1H', 't1_15M', 't3_15M', 't4_1H')}
# T4 1H: push 2 inside push 1's wick-to-body band (equal high, CRM RSI rule)
b1 = bar('BANKNIFTY', '1H', '2026-09-22 09:15'); b2 = bar('BANKNIFTY', '1H', '2026-09-23 10:15')
eq_high = bool(b2.high >= max(b1.open, b1.close))
r1, r2 = MT.rsi_at('BANKNIFTY', '1H', '2026-09-22 09:15'), MT.rsi_at('BANKNIFTY', '1H', '2026-09-23 10:15')
t4div = dict(push1_high=round(b1.high), push1_body_top=round(max(b1.open, b1.close)), push2_high=round(b2.high), equal_high=eq_high,
             rsi1=round(r1, 1), rsi2=round(r2, 1), bearish_divergence=bool(eq_high and r2 < r1))
# T2 1H RSI range named on the slide
d = load('NIFTY', '1H'); rr = pd.Series(rsi(d.close.values), index=d.index)
t2rsi = [dict(t=t, low=round(float(d.low[t])), rsi=round(float(rr[t]), 1)) for t in (pd.Timestamp('2026-08-18 14:15'), pd.Timestamp('2026-08-19 14:15'))]
t2rsi.append(dict(bullish_divergence=bool(t2rsi[1]['low'] <= t2rsi[0]['low'] and t2rsi[1]['rsi'] > t2rsi[0]['rsi'])))
# T2 room to target in R
t2 = trades[1]; t2room = round(abs(t2['targets'][0] - t2['entry']) / t2['risk'], 2)
F = dict(zone_check=zchk, zone_not_in_data=[z for z in zchk if not z['in_data']], named=named, trades=trades, total_R=round(sum(t['R'] for t in trades), 2), tag_check=chk, tag_mismatch=[c for c in chk if c['match'] is None],
         fib=fib, ext161=ext, rsi=rsiv, t4_1H_divergence=t4div, t2_1H_rsi_range=t2rsi, t2_room_R=t2room)
json.dump(F, open(O + 'facts_v2.json', 'w'), indent=1, default=str)
print(json.dumps(dict(trades=[(t['n'], t['entry'], t['risk'], t['pts'], t['R'], t['result_rs'], t['trigger_form']) for t in trades], total=F['total_R'],
                      mismatch=F['tag_mismatch'], fib=fib, ext=ext, rsi=rsiv, t4=t4div, t2rsi=t2rsi, room=t2room), indent=0, default=str))
