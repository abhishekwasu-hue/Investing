# v2: every number on the Ch12 slides comes from here (charts/facts_v2.json). Inputs: stats.json, manifest.json, gallery/manifest.json.
import json
D = '/home/claude/trade-data/research/course/v2/ch12_Elliott_Basics/charts/'
st = json.load(open(D + 'stats.json')); mf = {m['file']: m for m in json.load(open(D + 'manifest.json'))}
gal = json.load(open(D + 'gallery/manifest.json'))
F = dict(stats=st)
def P(f): return mf[f]['prices']
def legs(p): return [abs(p[k + 1] - p[k]) for k in range(len(p) - 1)]
c = P('chart_cycle_real.png'); L = legs(c)
F['cycle'] = dict(sym=mf['chart_cycle_real.png']['sym'], tf='W', p0=c[0], p5=c[5], w4=c[4], w3=c[3], A=c[6], B=c[7], C=c[8],
                  c_pos=mf['chart_cycle_real.png']['c_pos'], up=c[1] > c[0])
d = P('chart_degrees.png'); F['degrees'] = dict(p0=d[0], p5=d[5], w3a=d[2], w3b=d[3], up=d[1] > d[0])
r = P('chart_rules_real.png'); L = legs(r)
F['rules'] = dict(p0=r[0], p1=r[1], p2=r[2], p4=r[4], w1=L[0], w3=L[2], w5=L[4])
v = P('chart_invalid.png'); F['invalid'] = dict(p0=v[0], p1=v[1], p3=v[3], p4=v[4], brk=mf['chart_invalid.png']['break_bar'])
e = P('chart_ext_real.png'); L = legs(e); F['ext'] = dict(w1=L[0], w3=L[2], w5=L[4], x3=round(L[2] / L[0], 2), up=e[1] > e[0])
a = mf['chart_alternation.png']; F['alt'] = dict(bars2=a['bars2'], bars4=a['bars4'], r2=a['r2'], r4=a['r4'])
ch = mf['chart_channel.png']; F['channel'] = dict(upper_at5=ch['upper_at5'], p5=ch['prices'][5])
z = P('chart_abc_real.png'); L = legs(z)
F['abc'] = dict(p0=z[0], p5=z[5], A=L[5], rb=round(L[6] / L[5], 2), C=L[7], rc=round(L[7] / L[5], 2), c_end=z[8])
fb = mf['chart_fib_real.png']; p = fb['prices']
F['fib'] = dict(r2=fb['r2'], x3=fb['x3'], r4=fb['r4'], proj1618=round(p[2] + (p[1] - p[0]) * 1.618), up=p[1] > p[0])
pe = P('chart_personality.png'); F['pers'] = dict(p=pe)
F['gallery'] = dict(n=len(gal), held=sum(1 for g in gal if g['outcome'] == 'held'), failed=sum(1 for g in gal if g['outcome'] == 'failed'))
import re
kb = open('/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/KB.md', encoding='utf8').read()
m = re.search(r'(\d+) पैकी (\d+) चाचण्या significant, तर योगायोगाने ([\d.]+) अपेक्षित', kb)
F['kb'] = dict(br_tests=int(m.group(1)), br_sig=int(m.group(2)), br_chance=float(m.group(3)), source='KB K3 reliability line (Batchelor & Ramyar)')
json.dump(F, open(D + 'facts_v2.json', 'w'), indent=1); print(json.dumps(F)[:2000])
