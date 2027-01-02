# v2: all Ch14 slide numbers (charts/facts_v2.json): stats14.json, manifest.json, gallery, and the KB-cited figures (parsed from the KB).
import json, re, sys
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts')
from clus import BAND_MR, IMPULSE_MR, TIME_TOL
D = '/home/claude/trade-data/research/course/v2/ch14_Price_Time_Clusters/charts/'
st = json.load(open(D + 'stats14.json')); mf = {m['file']: m for m in json.load(open(D + 'manifest.json'))}
gal = json.load(open(D + 'gallery/manifest.json'))
kb = open('/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/KB.md', encoding='utf8').read()
fx = re.search(r'~([\d,]+) FX corrections', kb).group(1)
ts = re.search(r'Tsinaslanidis et al\. \((\d{4})\)', kb).group(1)
mrn = re.search(r'\*\*MR\*\* = शेवटच्या (\d+) बंद candles', kb).group(1)
F = dict(stats=st, real=mf, gallery=dict(n=len(gal), held=sum(g['outcome'] == 'held' for g in gal), failed=sum(g['outcome'] == 'failed' for g in gal)),
         settings=dict(band_mr=BAND_MR, impulse_mr=IMPULSE_MR, time_tol=list(TIME_TOL), mr_n=int(mrn)),
         kb=dict(fx_corrections=fx, fib_zone_study_year=int(ts)))
json.dump(F, open(D + 'facts_v2.json', 'w'), indent=1, default=str); print(F['gallery'], F['settings'], F['kb'])
