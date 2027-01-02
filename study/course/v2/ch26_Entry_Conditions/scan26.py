"""scan26.py - runs the entry reader (v2/lib/f_entry.py) over every 1H area visit on the 5M data in data_pack.
Writes charts/scan26.json (all visits, every condition)."""
import sys, json, os
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
import pandas as pd
import f_entry as fe

HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for sym in ('NIFTY', 'BANKNIFTY'):
    F = fe.load(sym, '5M'); t_first = F.index[0]
    for a in fe.areas_1h(sym):
        if a['broken_ts'] is not None and a['broken_ts'] < t_first: continue
        lo, hi = sorted([a['dist'], a['prox']])
        k = 0; away_seen = False; idx = F.index
        while k < len(F):
            ts = idx[k]; r = F.iloc[k]; now = ts + fe.BAR['5M']
            if not fe.closed_at('1H', a['born_ts'], now): k += 1; continue
            if not fe.area_alive(a, now): break
            touch = r.low <= hi if a['side'] == 'demand' else r.high >= lo
            if not touch: away_seen = True; k += 1; continue
            if not away_seen: k += 1; continue
            day = ts.normalize(); trend, H, L = fe.daily_trend(sym, day)
            want = 'demand' if trend == 'UP' else ('supply' if trend == 'DOWN' else None)
            res = fe.read_visit(a, ts)
            row = dict(sym=sym, side=a['side'], area_ts=str(a['ts']), born_ts=str(a['born_ts']), dist=a['dist'], prox=a['prox'],
                       visit=str(ts), trend=trend, trend_ok=(want == a['side']), verdict=res['verdict'],
                       end=str(res.get('end')), approach=None if res.get('approach') is None else dict(ts=str(res['approach']['ts']), p=res['approach']['p']),
                       log=[(w, {kk: (str(v) if not isinstance(v, (int, float, type(None), str, bool)) else v) for kk, v in c.items() if kk != 'base'}) for w, c in res['log']])
            if res['verdict'] in ('ENTER', 'SET_NO_VOL'):
                e = res['entry']; out, ots = fe.outcome(res)
                row.update(entry={kk: (str(v) if not isinstance(v, (int, float, type(None), str, bool)) else v) for kk, v in e.items() if kk != 'base'},
                           base=e['base']['band'], base_ts=str(e['base']['ts']), entry_px=res['entry_px'], inv=res['inv'], target=res['target'],
                           outcome=out, outcome_ts=str(ots))
            rows.append(row)
            end = res.get('end'); away_seen = False
            if end is None or str(end) == 'None': break
            k = max(k + 1, idx.get_loc(pd.Timestamp(end)) + 1)
json.dump(rows, open(os.path.join(HERE, 'charts', 'scan26.json'), 'w'), indent=1, default=str)
import collections
print(len(rows))
for r in rows:
    print(r['sym'], r['side'], r['area_ts'], 'visit', r['visit'], r['trend'], r['trend_ok'], '|', r['verdict'], r.get('outcome', ''), r.get('entry', {}).get('form', ''))
