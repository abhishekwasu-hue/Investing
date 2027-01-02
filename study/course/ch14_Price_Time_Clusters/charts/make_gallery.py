# Ch14 gallery: price clusters (4+ levels from 2+ measures, built only from earlier swings) and what price did there.
import sys; sys.path.insert(0, '/home/claude/trade-data/research/course/ch14_Price_Time_Clusters/charts')
from clchart import *
import json
OUT = '/home/claude/trade-data/research/course/ch14_Price_Time_Clusters/charts/gallery/'
TFM = {'W': 'Weekly', 'D': 'Daily', '1H': '1 Hour', '15M': '15 Min'}
TFMR = {'W': 'साप्ताहिक', 'D': 'दैनिक', '1H': '1 तास', '15M': '15 मिनिट'}
ITEMS = [('NIFTY', 'D', '2016-01-20'), ('NIFTY', 'D', '2016-02-12'), ('NIFTY', 'D', '2021-03-25'), ('NIFTY', 'D', '2024-05-03'),
         ('BANKNIFTY', 'D', '2015-08-12'), ('BANKNIFTY', 'W', '2019-05-31'), ('BANKNIFTY', 'W', '2022-09-16'), ('NIFTY', '1H', '2026-10-12 09:15'),
         ('NIFTY', '15M', '2026-08-28 09:15'), ('NIFTY', '1H', '2026-07-15 10:15'),
         ('NIFTY', 'W', '2022-06-17'), ('NIFTY', 'D', '2015-08-10'), ('BANKNIFTY', 'W', '2024-09-27'), ('BANKNIFTY', 'D', '2015-09-07')]
MF = []
for n, (sym, tf, d0) in enumerate(ITEMS):
    I = leg_info(sym, tf, d0); held = I['out'] == 'held'
    title = f"{sym} · {TFM[tf]} · Cluster {'held: swing ended inside' if held else 'failed: price went through'}"
    fn = f"CL_{tf}_{d0[:10].replace('-', '')}_{n}.png"
    m = cluster_chart(I, sym, tf, title, OUT + fn)
    tmr = f"; वेळेच्या {len(m['time_hits'])} खुणाही जवळ" if m['time_hits'] else ''
    cap = (f"{sym} · {TFMR[tf]} · {m['n_levels']} पातळ्या, {m['n_sources']} मोजमापे: क्षेत्र {fmt(m['zone'][0])}-{fmt(m['zone'][1])}; " +
           (f"स्विंग {fmt(m['end_px'])} वर क्षेत्रातच संपला{tmr}" if held else f"भाव क्षेत्र ओलांडून {fmt(m['end_px'])} पर्यंत गेला"))
    m.update(file=fn, label='Cluster', tf=TFM[tf], date=m['start'], outcome='held' if held else 'failed',
             badge_mr='क्षेत्र टिकले (Held)' if held else 'क्षेत्र तुटले (Failed)', caption_mr=cap)
    MF.append(m)
json.dump(MF, open(OUT + 'manifest.json', 'w'), indent=1, ensure_ascii=False)
print(len(MF), sum(m['outcome'] == 'held' for m in MF))
