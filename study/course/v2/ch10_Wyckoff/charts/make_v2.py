"""Ch10 v2 charts: re-runs the concept charts and the gallery with comparison volume words (wylib.vol_words), the P&F count
anchored at the LPS (WY Part 3), the cross-reference note on the 13 Mar 2020 bar (owner default 8), and rebuilds the gallery
captions with the volume words taken from the chart events. Writes facts_v2.json. Run: python3 make_v2.py"""
import sys, json, re
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/ch10_Wyckoff/charts')
import wylib
EV = {}
_w = wylib.wchart


def wchart(fname, *a, **kw):
    if fname == 'ACC_D_2020.png':
        kw['note'] = '13 Mar 2020 = PS here (structure read); Chapter 9 VSA reads the same bar as a selling climax'
    out = _w(fname, *a, **kw); EV[fname] = [[e[0], str(e[1].date()), e[2], e[3]] for e in out]
    return out


wylib.wchart = wchart
import make_concepts as MC
FACTS = {}
MC.effort_result(); MC.phase_a(); MC.phase_b(); MC.spring_real(); MC.sos_lps(); MC.trade_real()
FACTS['pnf'] = MC.pnf(); MC.mtf()
import make_gallery as MG          # runs the gallery (module level), events recorded in EV
VWM = {'leg max': 'लेगमध्ये सर्वाधिक', '> leg': 'लेगपेक्षा जास्त', '< leg': 'लेगपेक्षा कमी'}
STORY = {   # the v1 captions with the volume multiples taken out; the volume words are added from the chart events below
    'ACC_D_2020.png': 'V आकाराचा संचय; 13 मार्च इथे PS, प्रकरण 9 मध्ये SC.',
    'ACC_D_2019.png': 'Phase C ची चाचणी तळ न मोडता; SOS बातमीच्या गॅपवर; BU क्रीकवर टिकला.',
    'ACC_D_2022a.png': 'स्प्रिंग SC च्या खाली आणि लगेच परत; दोन दिवसांत भाव क्रीकपर्यंत (SOS).',
    'ACC_D_2022b.png': 'ST उंच तळावर; SOS ने क्रीक ओलांडले आणि परतीत (BU) भाव क्रीकजवळ टिकला.',
    'REACC_D_2023b.png': 'शेकआउट AR तळाच्या खूप खाली, पण भाव परत रेंजमध्ये; चाचणी उंच तळावर, मग नवा उच्चांक.',
    'DIST_D_2020.png': 'परतीची रॅली BC पर्यंत पोहोचली नाही (खालचा उच्चांक), नंतर SOW ने Ice तोडला.',
    'DIST_D_2021.png': 'ST खालचा उच्चांक; LPSY तुटलेल्या Ice खाली परत अडला.',
    'REDIST_D_2023.png': 'LPSY रॅली Ice खाली अडली; मग नवीन नीचांक.',
    'FAIL_D_2024.png': 'रेंजच्या वर ब्रेकआउट पण भाव पुन्हा आत: ब्रेकआउटवरची एंट्री अडकली; नंतर रेंज वरच सुटली.',
    'ACC_W_2020.png': 'साप्ताहिक संचय; मग वर्षभर तेजी.'}
M = json.load(open(MG.GOUT + 'manifest.json'))
for m in M:
    ev = EV.get(m['file'], [])
    m['events'] = ev
    if m['file'] in STORY:
        vv = [f"{e[0]} {VWM[e[3]]}" for e in ev if e[3] in VWM]
        m['caption_mr'] = STORY[m['file']] + (' व्हॉल्यूम: ' + ', '.join(vv[:3 if len(STORY[m['file']]) < 60 else 2]) if vv else '')
    assert not re.search(r'\d\.\dx', m['caption_mr']), m['file']
json.dump(M, open(MG.GOUT + 'manifest.json', 'w'), ensure_ascii=False, indent=1)
FACTS['concept_events'] = {k: v for k, v in EV.items() if k.startswith('chart_')}
FACTS['gallery'] = dict(n=len(M), failed=sum(m['outcome'] != 'held' for m in M))
json.dump(FACTS, open(wylib.HERE + 'facts_v2.json', 'w'), ensure_ascii=False, indent=1, default=str)
print(json.dumps(FACTS, ensure_ascii=False, indent=0, default=str)[:4000])
for m in M: print(m['file'], m['caption_mr'])
