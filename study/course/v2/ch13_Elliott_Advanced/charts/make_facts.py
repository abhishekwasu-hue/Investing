# v2: all Ch13 slide numbers in one file (charts/facts_v2.json): stats13.json, manifest.json (real charts), gallery manifest.
import json, collections
D = '/home/claude/trade-data/research/course/v2/ch13_Elliott_Advanced/charts/'
st = json.load(open(D + 'stats13.json')); mf = {m['file']: m for m in json.load(open(D + 'manifest.json'))}
gal = json.load(open(D + 'gallery/manifest.json'))
F = dict(stats=st, real={k: v for k, v in mf.items()},
         gallery=dict(n=len(gal), by_kind=dict(collections.Counter(g['label'] for g in gal)),
                      by_result=dict(collections.Counter(g['result'] for g in gal))),
         definitions=dict(swings='swings2 D0/D1/D2 calibration', zz_flat_target='100% of prior leg projected from C end (Sanden p.31/p.42)',
                          zz_flat_entry='close beyond wave [iv] of C if beyond A end, else beyond B (VG notes 4)', zz_stop='C extreme',
                          tri_entry='close beyond D', tri_stop='E extreme', tri_target='widest width from E (VG 1.6)',
                          diag_target='diagonal origin (VG 1.3, 4)', diag_fail='trade beyond wave 5'))
json.dump(F, open(D + 'facts_v2.json', 'w'), indent=1, default=str); print(F['gallery'], st)
