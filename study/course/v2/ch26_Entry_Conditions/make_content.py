"""make_content.py - writes content.json, charts/gallery/manifest.json and moves_map.json for Ch26 (v2).
Every number on a slide is read from charts/facts_v2.json (written by make26.py) - none typed by hand."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(os.path.join(HERE, 'charts', 'facts_v2.json')))
G = json.load(open(os.path.join(HERE, 'charts', 'gallery_raw.json')))


def n(v): return f"{v:,.0f}"


cov = F['coverage']; ce = F['commit_example']; br = F['breakouts']; tal = F['verdict_tally']
bts = F['banknifty_15m_trend_side']; bct = F['banknifty_15m_counter']

# ------------------------------------------------------------------ moved rows -> slide map
RULES = [  # (regex on slide + point, slide id) - first match wins
    (r'stored order|Reading order|Order trend|Six steps|Setup: trend|Checklist 1-4|Trade reason|Entry from structure|Subtitle|One swing framework|Summary: trend|Same checklist|Pullback \+ commitment real', 'S04'),
    (r'closes beyond the area.s far edge', 'S10'),
    (r'15M: commitment candle closed', 'S06'),
    (r'fix stop and area first', 'S05'),
    (r'3rd touch', 'S09'),
    (r'Quiz|PQ\d|PA\d', 'S32'),
    (r'Glossary', 'S34'),
    (r'[Ss]trike|Sold leg|CE above', 'S25'),
    (r'wave-3|Wave-3|Wave 3 row|wave-5|Wave-5|Wave 5 row|Wave-3 entry', 'S23'),
    (r'20-candle low break', 'S21'),
    (r'climax|counter-trade|do not hurry', 'S22'),
    (r'acceptance beyond the impulse origin', 'S22'),
    (r'single opposite candle', 'S19'),
    (r'[Ss]top|Invalidation|invalidation = pattern|fails when its other end', 'S19'),
    (r'R:R|Lots and exit|lots per|less than 1R|little room|Smaller size', 'S20'),
    (r'parent|grandparent|degree', 'S08'),
    (r'5M step|15M: commitment candle closed', 'S16'),
    (r'[Vv]olume', 'S15'),
    (r'In-zone study|handover|tires in the area|weakening in the zone|slowing', 'S12'),
    (r'3rd touch|MAGNET|Area = S/R|Zone = Fib|prior swing low as buyers', 'S09'),
    (r'divergence|Location: in an area|fix stop and area', 'S05'),
    (r'New pullback \+ new commitment', 'S26'),
    (r'[Cc]ommitment|Strong candle in the zone|Strong close out|closes beyond the previous|Close above last|close above|no entry once a candle closes beyond', 'S13'),
    (r'Reading order|Order trend|Six steps|Setup: trend|Checklist|Trade reason|Entry from structure|Subtitle|One swing framework|Summary|stored order|Entry: commitment|Entry on commitment|Pullback \+ commitment real|Same checklist', 'S04'),
    (r'Trend = HH', 'S07'),
]
moves = []; base = '/home/claude/trade-data/research/course/SOURCE_AUDIT/v2'
for f in sorted(os.listdir(base)):
    if not f.startswith('ch'): continue
    for line in open(os.path.join(base, f), encoding='utf8'):
        if not (line.startswith('|') and '| MOVE-TO-ENTRY-CHAPTER |' in line) or 'Action counts' in line: continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        txt = cells[0] + ' ' + cells[1] + ' ' + (cells[3] if len(cells) > 3 else '')
        tgt = next((s for rx, s in RULES if re.search(rx, cells[0] + ' ' + cells[1])), None) or \
              next((s for rx, s in RULES if re.search(rx, txt)), 'S04')
        moves.append(dict(chapter=f[:-3], slide=cells[0], point=cells[1], ch26_slide=tgt))
assert len(moves) == F['moved_total'], (len(moves), F['moved_total'])
json.dump(moves, open(os.path.join(HERE, 'moves_map.json'), 'w'), indent=1, ensure_ascii=False)
per_slide = {}
for m in moves: per_slide[m['ch26_slide']] = per_slide.get(m['ch26_slide'], 0) + 1
F['moved_per_ch26_slide'] = per_slide

CHN = {'ch01_Market_Basics': '1', 'ch02_Candles': '2', 'ch03_Timeframes': '3', 'ch04_Market_Structure': '4', 'ch05_Support_Resistance': '5',
       'ch07_Price_Action_Patterns': '7', 'ch08_Chart_Patterns': '8', 'ch09_VSA': '9', 'ch10_Wyckoff': '10', 'ch11_Fibonacci': '11',
       'ch12_Elliott_Basics': '12', 'ch13_Elliott_Advanced': '13', 'ch15_Indicators': '15', 'ch17_Swing_Strategies': '17',
       'ch19_Option_Strategies': '19', 'ch21_Trade_Management': '21', 'ch23_Plan_Journal': '23', 'ch24_Top_Down_Analysis': '24',
       'ch25_Glossary_Final_Exam': '25', 'ch_supply_demand': '6'}
mv_rows = []
for ch, cnt in F['moved_rows'].items():
    tg = sorted({m['ch26_slide'] for m in moves if m['chapter'] == ch}, key=lambda s: int(s[1:]))
    mv_rows.append([CHN[ch], str(cnt), ', '.join(tg)])
mv_rows.sort(key=lambda r: int(r[0]))
half = (len(mv_rows) + 1) // 2

# ------------------------------------------------------------------ gallery manifest
def cap(g):
    L = {name: (ok, val) for name, ok, val in g['lines']}
    side = 'खरेदीदार क्षेत्र' if g['side'] == 'demand' else 'विक्रेता क्षेत्र'
    v = g['verdict']
    if 'not trend side' in v and g.get('cat') == 'near-miss':
        why = f"बाकी सर्व अटी पूर्ण, पण Daily {g['trend']}: हे trend च्या बाजूचे क्षेत्र नाही ⇒ trade नाही"
    elif 'not trend side' in v:
        why = f"Daily {g['trend']}: हे trend च्या बाजूचे क्षेत्र नाही ⇒ trade नाही"
    elif v.startswith('NO ENTRY: 5M + FUT'):
        why = '15M वर क्षेत्र दिसते, पण 5M trigger आणि FUT volume data नाही ⇒ entry नाही'
    elif 'area broken' in v:
        why = 'पूर्ण संच होण्याआधी क्षेत्र मोडले (close + पलीकडे swing) ⇒ trade नाही'
    elif 'absorption' in v:
        why = 'क्षेत्रात absorption: विरुद्ध बाजू येत राहिली ⇒ trade नाही'
    elif '5M still against' in v:
        why = f"Commitment candle आणि FUT volume ({n(ce['vol'])} वि. सरासरी {n(ce['avg'])}) होते, पण 5M CHoCH नाही ⇒ trade नाही"
    elif 'FUT volume missing' in v:
        why = 'Commitment candle refined base मध्ये आली, पण FUT volume नाही (data problem) ⇒ entry नाही'
    elif 'set incomplete' in v:
        cm = L.get('Commitment candle', (None, ''))[1]
        why = ('Commitment candle refined base बाहेरच' if 'outside' in cm else 'Dominant commitment candle आली नाही') + ' ⇒ संच अपूर्ण, trade नाही'
    else:
        why = v
    pre = 'एक अट कमी · ' if g.get('cat') == 'near-miss' else ''
    return f"{g['sym']} · {side} · {pre}{why}"


man = []
for g in G:
    man.append(dict(file=g['file'], label=g['sym'], tf=g['tf'], date=g['visit'][:10],
                    outcome='failed' if g['broken'] else 'held', badge_mr='क्षेत्र मोडले' if g['broken'] else 'भाव दूर गेला',
                    caption_mr=cap(g)))
json.dump(man, open(os.path.join(HERE, 'charts', 'gallery', 'manifest.json'), 'w'), indent=1, ensure_ascii=False)
labels = []
for m in man:
    if m['label'] not in labels: labels.append(m['label'])

# ------------------------------------------------------------------ slides
nv = F['nifty_5m_visits_total']; ng = F['gallery_n']; ngb = F['gallery_broken']
VR = F['visits_read']; VS = F['visits_scanned']; CS = F['commit_split']; RB = F['read_broken']; FSD = F['fut_spot_days']; GM = F['gallery_mix']
S = []
S.append(dict(id='S01', title_mr='Trade entry च्या अटी (आपली पद्धत)', subtitle_mr='Trend → क्षेत्र → थकलेला correction → handover → commitment → 5M CHoCH',
              blocks=[dict(kind='bullets', items=['प्रकरण 26: आपल्या पद्धतीतील entry चा पूर्ण क्रम', 'सर्व उदाहरणे: NIFTY / BANKNIFTY चे खरे चार्ट',
                                                   'प्रत्येक अट चार्टवर, अट-दर-अट', 'फक्त शिक्षणासाठी, गुंतवणूक सल्ला नाही'])],
              speaker_notes_mr='या प्रकरणात आपल्या पद्धतीत trade मध्ये कधी शिरायचे, त्याच्या सर्व अटी एकाच क्रमाने पाहू. आधीच्या प्रकरणांत संकल्पना शिकलो; entry चे नियम तिथून काढून इथे एकत्र आणले आहेत. प्रत्येक अट खऱ्या NIFTY किंवा BANKNIFTY चार्टवर दाखवली आहे. शेवटी खऱ्या क्षेत्र-भेटींची गॅलरी आहे, जिथे प्रत्येक अट तपासली आहे.'))
S.append(dict(id='S02', title_mr='या प्रकरणात तुम्ही काय शिकाल', blocks=[dict(kind='bullets', items=[
    'Entry चा क्रम: trend ते commitment candle', 'चार आवश्यक अटी आणि फक्त नोंदवायचे पुरावे',
    'Commitment candle आणि त्याची FUT volume तुलना', '5M वर स्वभावबदल (CHoCH) close ने',
    'Invalidation, आणि dashboard settings चे स्थान', 'Breakout entry का नाही, आणि इतर मनाई'])],
    speaker_notes_mr='प्रथम संपूर्ण क्रम पाहू, मग प्रत्येक अट स्वतंत्रपणे चार्टवर. त्यानंतर entry चे प्रकार, invalidation आणि जे निर्णय dashboard वर होतात ते पाहू. शेवटी आपल्या data वर ही पद्धत चालवल्यावर काय दिसले ते प्रामाणिकपणे पाहू.'))
S.append(dict(id='S03', title_mr='ही आपली पद्धत आहे; प्रत्येक trader साठी नियम नाही', blocks=[dict(kind='cards', items=[
    dict(title='आपली पद्धत', body='हे नियम आपल्या method files मधून आहेत: pullback संपल्यावर, trend च्या दिशेने credit spread.'),
    dict(title='सार्वत्रिक नियम नाही', body='इतर पुस्तके किंवा traders वेगळ्या entry वापरतात; त्या चुकीच्या आहेत असे नाही.'),
    dict(title='संभाव्यता (Probability)', body='योग्य वाचनाचा trade सुद्धा तोट्यात जाऊ शकतो. हरलेला trade जिंकवण्यासाठी नियम बदलायचा नाही.'),
    dict(title='Settings तुमचे', body='R:R, SL, target, lots, exits हे dashboard settings आहेत; chart reader त्यावर filter करत नाही.')])],
    speaker_notes_mr='सुरुवातीलाच एक गोष्ट स्पष्ट करतो: हे प्रकरण आपली स्वतःची पद्धत शिकवते. ही पद्धत प्रत्येक trader साठी लागू होणारा नियम नाही. पुस्तकांतील entry पद्धती त्या त्या प्रकरणांत पुस्तकाच्या नावाने राहिल्या आहेत. इथे जे आहे ते आपल्या method files मधील नियम आहेत, आणि ते सुद्धा संभाव्यतेवर चालतात.'))
S.append(dict(id='S04', title_mr='Entry चा पूर्ण क्रम', subtitle_mr='वरून खाली, प्रत्येक वेळी याच क्रमाने', blocks=[dict(kind='steps', items=[
    dict(title='Trend ची बाजू (Trend side)', body='Daily वरची Dow रचना; correction ने trend बदलत नाही'),
    dict(title='क्षेत्र (Buyer / Seller area)', body='1H क्षेत्र, किमतीच्या पुढे, trend च्या बाजूचे (armed)'),
    dict(title='Correction थकतोय', body='क्षेत्राकडे येणाऱ्या pullback चा जोर कमी होतोय'),
    dict(title='Handover', body='क्षेत्रात विरुद्ध बाजू कमकुवत, trend बाजू ताबा घेते'),
    dict(title='Commitment candle', body='Dominant body; approach leg पेक्षा जास्त FUT volume'),
    dict(title='5M CHoCH', body='क्षेत्रात शिरल्यानंतर 5M रचना close ने तुटते'),
    dict(title='Invalidation', body='रचनेवर आधारित: refined base / क्षेत्र / visit चे टोक'),
    dict(title='Target, R:R, lots', body='Dashboard settings; reader त्यावर filter करत नाही')])],
    speaker_notes_mr='हा संपूर्ण क्रम आहे. आधी Daily वर trend ठरवतो. मग 1H वरचे trend च्या बाजूचे क्षेत्र. किंमत तिथे येत असताना pullback चा जोर कमी होतो का ते पाहतो. क्षेत्रात handover, मग dominant commitment candle आणि त्याचे futures volume, आणि 5M वर close ने स्वभावबदल. त्यानंतर invalidation रचनेवरून ठरते, आणि target, R:R, lots हे dashboard वरचे settings आहेत.'))
S.append(dict(id='S05', title_mr='आवश्यक अटी वि. फक्त पुरावा', subtitle_mr=f"Entry साठी {F['crm_required_items']} आवश्यक अटी; बाकी पुरावे फक्त नोंदवायचे",
              blocks=[dict(kind='cards', items=[
                  dict(title='आवश्यक संच (Required set)', body='1 trend ची बाजू बरोबर; 2 handover; 3 commitment candle + volume तुलना; 4 क्षेत्रात शिरल्यानंतर 5M CHoCH.'),
                  dict(title='पुष्टी देणारे पुरावे', body='क्षेत्रात वाढणारे विक्री/खरेदी volume, RSI divergence, confluence, correction ची रेषा तुटणे. यादीत लिहायचे, गुण नाहीत.'),
                  dict(title='RSI divergence', body='फक्त क्षेत्रात, दुसऱ्या push च्या भेटीत पुरावा. एकट्याने trigger नाही; त्यावरून trend विरुद्ध trade नाही.'),
                  dict(title='Label', body='A = आवश्यक संच + किमान एक पुष्टी; B = फक्त आवश्यक संच. बेरीज करून grade नाही.')])],
              speaker_notes_mr='Entry साठी चार गोष्टी एकाच वेळी हव्यात: trend ची बाजू, handover, volume सह commitment candle, आणि 5M वरचा स्वभावबदल. बाकी सगळे, म्हणजे volume चा कल, RSI divergence, confluence, हे पुरावे आहेत; ते यादीत लिहायचे, त्यांना गुण द्यायचे नाहीत. RSI divergence फक्त क्षेत्राच्या आत अर्थपूर्ण आहे; क्षेत्राबाहेर ती फक्त माहिती. Label लागले तर A म्हणजे संच अधिक एक पुरावा, B म्हणजे फक्त संच.'))
S.append(dict(id='S06', title_mr='कोणत्या timeframe वर काय वाचायचे', blocks=[dict(kind='steps', items=[
    dict(title='Weekly', body='बाजाराची एकूण स्थिती'), dict(title='Daily', body='Trend (Dow रचना)'),
    dict(title='1H', body='Buyer / seller क्षेत्रे'), dict(title='15M', body='Pullback, refined base, visit'),
    dict(title='5M', body='Handover, commitment, CHoCH: trigger')]),
    dict(kind='bullets', items=['Volume: near-month futures चे; index ला volume नाही', 'रचना, क्षेत्रे, RSI: spot चार्टवरून',
                                'FII/DII, sentiment, जागतिक संकेत: फक्त context, trigger नाही', 'प्रत्येक 5M close ला फक्त बंद झालेल्या bars वाचायच्या'])],
    speaker_notes_mr='वाचनाचा क्रम वरून खाली आहे. Weekly ने बाजाराची स्थिती, Daily ने trend, 1H ने क्षेत्रे, 15M ने pullback आणि refined base, आणि 5M वर प्रत्यक्ष trigger. Volume नेहमी near-month futures चे घ्यायचे, कारण index ला volume नसते; रचना आणि RSI spot चार्टवरून. बातम्या आणि flows हे context आहेत, entry चे कारण नाहीत.'))
S.append(dict(id='S07', title_mr='अट 1: Trend ची बाजू', subtitle_mr=f"NIFTY Daily: {F['trend_nifty_last']['asof']} पर्यंत trend {F['trend_nifty_last']['state']}",
              chart='chart_trend.png', blocks=[dict(kind='bullets', items=[
                  'HH + HL = UP; LH + LL = DOWN', 'चालू correction ने trend बदलत नाही', 'Uptrend: फक्त bull put; downtrend: फक्त bear call',
                  'Trend विरुद्ध entry नाही', 'अपवाद: S4 flip retest, G7, G10 range कडा'])],
              speaker_notes_mr='पहिली अट trend ची बाजू. Daily चार्टवर खरे swings पाहायचे: उंच high आणि उंच low म्हणजे uptrend, खालचे high आणि खालचे low म्हणजे downtrend. या चार्टवर शेवटची रचना LH आणि LL आहे, म्हणून trend खाली. Pullback चालू असताना trend बदलत नाही; trend तोच राहतो जो त्या pullback आधीच्या impulse चा होता. Trend विरुद्ध entry नाही; फक्त मंजूर अपवाद, प्रत्येकाचा स्वतंत्र हिशोब.'))
S.append(dict(id='S08', title_mr='Trade degree: parent आणि grandparent', blocks=[dict(kind='table', headers=['पातळी', 'उदाहरण', 'भूमिका'], rows=[
    ['Trade degree', '15M वरचा correction', 'ज्याचा शेवट आपण trade करतो'],
    ['Parent', '1H वरची motive चाल', 'Trade ची दिशा हीच ठरवते'],
    ['Grandparent', 'Daily / Weekly', 'विरुद्ध असेल तर फक्त नकारात्मक पुरावा, बंदी नाही'],
    ['Gray count', 'रचना अस्पष्ट', 'Size कमी (dashboard gray_size)']]),
    dict(kind='cards', items=[dict(title='Degree = count मधील जागा', body='Timeframe नाही. वरचे उदाहरण नेहमीचे जुळणे दाखवते, कायमचा नियम नाही.'),
                              dict(title='Grandparent विरुद्ध', body='नकारात्मक पुरावा म्हणून यादीत; trade ची दिशा parent च ठरवते.')])],
    speaker_notes_mr='Trade कोणत्या दिशेने घ्यायचा हे parent degree ठरवते, म्हणजे ज्या motive चालीचा हा correction भाग आहे ती चाल. त्याहून मोठी degree उलट दिशेला असेल तर तो फक्त नकारात्मक पुरावा आहे, trade वर बंदी नाही. Count अस्पष्ट असेल तर size कमी, आणि तो आकार dashboard वर ठरतो.'))
S.append(dict(id='S09', title_mr='अट 2: Armed क्षेत्र', subtitle_mr=f"NIFTY 1H: base candle चे क्षेत्र {n(F['area_example']['prox'])}–{n(F['area_example']['dist'])}",
              chart='chart_area.png', blocks=[dict(kind='bullets', items=[
                  'एकाच base वरून क्षेत्र; base जोडायचे नाहीत', 'क्षेत्र: base candle च्या wick पासून body च्या दूरच्या कडेपर्यंत', 'किमतीच्या पुढचे सगळे क्षेत्र armed, जवळचे आधी',
                  'तिसरा touch = जागा, entry नाही', 'Range चा मध्य / MAGNET: trade नाही'])],
              speaker_notes_mr='दुसरी अट क्षेत्र. एकाच base वरून क्षेत्र काढायचे: base candle च्या wick पासून body च्या दूरच्या कडेपर्यंत. किमतीच्या पुढे trend च्या बाजूचे प्रत्येक वैध क्षेत्र armed ठेवायचे; एक मोडले तर पुढचे तयार असते. रेषेचा तिसरा touch म्हणजे trade ची जागा, entry नाही. Fibonacci एकटी कधीच क्षेत्र नाही, आणि range च्या मध्यात trade नाही.'))
S.append(dict(id='S10', title_mr='Refined base आणि visit', subtitle_mr='1H क्षेत्र = कुठे; 15M refined base = trigger ची नेमकी जागा', chart='chart_refined.png',
              blocks=[dict(kind='bullets', items=['Trigger candle ने स्वतः refined base मध्ये trade करायला हवे', 'नुसता 1H क्षेत्राला स्पर्श पुरेसा नाही',
                                                  'Visit: क्षेत्रात शिरल्यावर सुरू; फक्त रचनेने संपते', 'Sweep नंतर परत आत: क्षेत्र जिवंत', 'Broken पण flip नाही: थांबा'])],
              speaker_notes_mr=f"1H क्षेत्र मोठे असते; त्यात 15M वरचे सर्वात नवीन वळण म्हणजे refined base. Trigger candle ने स्वतः त्या refined base मध्ये trade करायला हवे. या चार्टवर किंमत 1H क्षेत्राच्या खालच्या भागात आली, तिथे {F['refined_example']['candidates']} जोरदार candles आल्या, पण त्या refined base पर्यंत पोहोचल्या नाहीत, म्हणून trigger नाही. Visit क्षेत्रात शिरल्यावर सुरू होतो आणि फक्त रचनेने संपतो, वेळेने नाही."))
S.append(dict(id='S11', title_mr='अट 3: Correction थकतोय (pullback की reversal?)', blocks=[dict(kind='cards', items=[
    dict(title='थकण्याची चिन्हे', body='Correction मधले legs लहान, candles आकुंचन पावतात, closes टोकापासून दूर सरकतात, टोकाचा sweep आणि लगेच reclaim.'),
    dict(title='खोली = फक्त पुरावा', body='खोल pullback ला खरे क्षेत्र किंवा sweep हवा. Impulse च्या origin पलीकडे close + swing (acceptance) = pullback नाही.'),
    dict(title='Correction चा आकार', body='Flag, pennant, channel, wedge, triangle चा E-end: correction चा जोर कमी होतोय याचा पुरावा.'),
    dict(title='अंदाज नाही', body='Correction कुठे संपेल हे कोणालाच माहीत नसते; प्रत्येक armed क्षेत्र किंमत आल्यावर वाचायचे.')])],
    speaker_notes_mr='तिसरी अट: येणारा correction थकतोय का. आधी खात्री करायची की हा pullback आहे, reversal नाही. Pullback चे legs लहान होतात, candles आकुंचन पावतात, आणि शेवटी अनेकदा टोकाचा छोटा sweep होऊन किंमत लगेच परत येते. खोली ही फक्त माहिती आहे, पण impulse च्या उगमापलीकडे किंमत स्वीकारली गेली तर तो pullback राहत नाही, आणि entry नाही.'))
S.append(dict(id='S12', title_mr='अट 4: Handover (क्षेत्रातील वाचन)', subtitle_mr='विरुद्ध बाजू कमकुवत, trend बाजू ताबा घेते',
              charts=['chart_handover_fast.png', 'chart_handover_slow.png', 'chart_absorption.png'],
              chart_labels=['जलद (Fast)', 'संथ (Slow)', 'Absorption'],
              blocks=[dict(kind='cards', items=[
                  dict(title='जलद रूप', body='क्षेत्रातला push नाकारला जातो (लांब wick), आणि लगेच dominant उलटी candle push च्या body पलीकडे close करते.'),
                  dict(title='संथ रूप', body='Visit च्या टोकानंतर trend बाजूच्या candles मोठ्या, विरुद्ध बाजूच्या लहान; volume trend बाजूला झुकते.'),
                  dict(title='Absorption = trade नाही', body='विरुद्ध बाजू लहान candles मध्ये येत राहते, किंमत दूर जात नाही: क्षेत्र मोडण्याची शक्यता.')]),
                  dict(kind='bullets', items=['विरुद्ध बाजू पूर्ण गायब = handover च्या बाजूने', 'Handover commitment पर्यंत टिकतो; absorption किंवा क्षेत्र मोडल्यास रद्द'])],
              speaker_notes_mr='चौथी अट handover. जलद रूपात क्षेत्रातला धक्का नाकारला जातो आणि लगेच एक मोठी उलटी candle त्या candle च्या body पलीकडे बंद होते. संथ रूपात visit च्या टोकानंतर trend बाजूच्या candles मोठ्या होतात आणि विरुद्ध बाजूच्या लहान. तिसऱ्या चार्टवर absorption आहे: विरुद्ध बाजू लहान candles मध्ये येत राहते आणि किंमत क्षेत्रातच अडकते; अशा वेळी trade नाही आणि पुढचे क्षेत्र पाहायचे.'))
S.append(dict(id='S13', title_mr='अट 5: Commitment candle', subtitle_mr=f"NIFTY 5M: {ce['form']}, FUT volume {n(ce['vol'])} वि. तुलना सरासरी {n(ce['avg'])}",
              chart='chart_commit.png', blocks=[dict(kind='bullets', items=[
                  'Handover नंतर trade दिशेची dominant candle', 'Body: visit मधील इतर सर्व candles पेक्षा मोठी', 'आधीच्या candle च्या close पलीकडे close',
                  'फक्त बंद candle, आधी ओळखलेल्या क्षेत्रात', 'Doji / inside bar: पुढची candle थांबा'])],
              speaker_notes_mr=f"पाचवी अट commitment candle. ती handover नंतर येते, तिची body त्या visit मधल्या इतर प्रत्येक candle पेक्षा मोठी असते, आणि ती आधीच्या candle च्या close पलीकडे बंद होते. या उदाहरणात candle चे futures volume {n(ce['vol'])} होते, आणि तुलनेतल्या {ce['n_comp']} candles ची सरासरी {n(ce['avg'])}. म्हणजे commitment पास झाली. तरीही trade झाला नाही, कारण 5M वर स्वभावबदल अजून आला नव्हता; ते पुढच्या अटीत पाहू."))
S.append(dict(id='S14', title_mr='Commitment चे प्रकार (तुलनेने, गुणोत्तराने नाही)', chart='chart_forms.png', blocks=[dict(kind='bullets', items=[
    'Engulfing: आधीच्या उलट body ला झाकते', 'Pin: नाकार wick उरलेल्या candle पेक्षा लांब', 'Strong close: body दोन्ही wicks पेक्षा मोठी',
    'Star, tweezer, inside bar नंतर पलीकडे close', 'नाव फक्त नोंदीसाठी; निर्णय संदर्भावरून'])],
    speaker_notes_mr='कोणताही ओळखीचा reversal आकार चालतो, पण तो नेहमी तुलनेने ओळखायचा: body आणि wicks एकमेकांशी किती मोठे, कोणतेही गुणोत्तर नाही. एकटी candle जवळजवळ नाणेफेकीसारखी असते; ती फक्त खऱ्या क्षेत्रात, pullback च्या शेवटी आणि पुष्टीसह अर्थपूर्ण ठरते.'))
S.append(dict(id='S15', title_mr='Volume तुलना: कोणत्या candles शी?', subtitle_mr=f"Near-month FUT 5M volume + 5M spot एकत्र: NIFTY {FSD['NIFTY']} दिवस, BANKNIFTY {FSD['BANKNIFTY']} दिवस",
              chart='chart_coverage.png', blocks=[dict(kind='bullets', items=[
                  'तुलना: approach leg च्या candles + visit मधील विरुद्ध candles', 'नाकारलेला push आणि commitment स्वतः तुलनेत नाहीत',
                  'सर्वात मोठी candle निर्णय करत नाही', 'कमी volume: थांबा', 'FUT volume नाही: data problem, entry नाही'])],
              speaker_notes_mr=f"Commitment candle चे volume कोणाशी तुलना करायचे? क्षेत्रात आणणाऱ्या leg च्या candles आणि visit मधल्या विरुद्ध बाजूच्या candles यांच्या सरासरीशी. नाकारलेला push आणि commitment स्वतः या तुलनेत येत नाहीत. Volume near-month futures चे, roll च्या दिवशी सुद्धा फक्त near-month, कधीही बेरीज नाही. Futures volume नसेल तर ती data ची अडचण आहे आणि entry नाही. आपल्याकडे NIFTY चा 5M spot {cov['NIFTY 5M spot']['days']} दिवसांचा आहे, पण त्यापैकी फक्त {FSD['NIFTY']} दिवसांत near-month futures volume आहे; BANKNIFTY चा 5M spot फक्त {cov['BANKNIFTY 5M spot']['days']} दिवसांचा. बाकी दिवसांत नियमानुसार entry नाही. ज्या futures file मध्ये contract चे नाव नाही आणि एकाच सत्रात दोन contracts मिसळलेले दिसतात, तिचे volume आपण वापरले नाही."))
S.append(dict(id='S16', title_mr='अट 6: 5M वर स्वभावबदल (CHoCH) close ने', subtitle_mr=f"NIFTY 5M: swing high {n(F['choch_example']['level'])} च्या वर close",
              chart='chart_choch.png', blocks=[dict(kind='bullets', items=[
                  'क्षेत्रात शिरल्यानंतरच', 'तुटणारा swing: confirmed 5M swing, टोकाआधीचा', 'Wick पलीकडे पण close नाही = CHoCH नाही',
                  'Gap ने उघडलेली candle एकटी CHoCH नाही', '5M अजून विरुद्ध trend मध्ये: entry नाही'])],
              speaker_notes_mr='सहावी अट. क्षेत्रात शिरल्यानंतर 5M वर विरुद्ध चाललेली रचना close ने तुटली पाहिजे. तुटणारा swing म्हणजे visit च्या टोकाआधीचा, confirmed झालेला 5M swing; टोकाच्या आधीची candle नव्हे. फक्त wick पलीकडे गेली तर तो CHoCH नाही, आणि gap ने त्या swing पलीकडे उघडलेली candle स्वतः CHoCH नाही. पहिला CHoCH म्हणजे reversal नाही, फक्त इशारा.'))
S.append(dict(id='S17', title_mr='Trigger चे रूप: correction ची स्वतःची रेषा', chart='chart_trigger_line.png', blocks=[dict(kind='bullets', items=[
    'Flag / wedge / channel ची कड', 'Dominant commitment candle ने क्षेत्रातच close ने तोडली: वैध', 'क्षेत्रापासून दूर रेषा तुटणे: noise',
    'Commitment शिवाय रेषा तुटणे: noise', 'छोटा swing / छोटी trendline एकटी: noise'])],
    speaker_notes_mr='Correction ची स्वतःची रेषा, म्हणजे flag, wedge किंवा channel ची कड, जर dominant commitment candle ने क्षेत्रातच close ने तोडली तर ते वैध trigger रूप आहे. तीच रेषा क्षेत्रापासून दूर तुटली, किंवा commitment candle शिवाय तुटली, तर तो फक्त आवाज आहे. हा फरक breakout entry आणि आपल्या entry मधला मुख्य फरक आहे.'))
S.append(dict(id='S18', title_mr='Entry चे प्रकार E1–E4', blocks=[dict(kind='table', headers=['Model', 'Trigger (5M)', 'Invalidation'], rows=[
    ['E1 आक्रमक', 'Visit ची refined base वरची पहिली candle', 'Base च्या दूरच्या कडेपलीकडे'],
    ['E2 पुष्टी', 'Commitment candle + FUT volume', 'Base कड आणि visit टोक यातील दूरचे'],
    ['E3 रचना', 'CHoCH करणारी candle (base मध्ये)', 'Base कड आणि visit टोक यातील दूरचे'],
    ['E4 (a) sweep', 'Sweep नंतर पुढचा push अपयशी', 'Sweep च्या टोकापलीकडे'],
    ['E4 (b) retest', 'Flip झालेल्या वस्तूवर rejection, तुटलेल्या बाजूने', 'Retest वस्तूपलीकडे']]),
    dict(kind='cards', items=[dict(title='एका visit मध्ये एकदाच', body='प्रत्येक model एकदा; absorption असताना E2 / E3 नाहीत; प्रति क्षेत्र trades = dashboard setting.'),
                              dict(title='E4 (b) फक्त तुटलेल्या बाजूने', body='मूळ बाजूने आलेली किंवा वस्तूतून close झालेली candle = breakdown candle, entry नाही.')])],
    speaker_notes_mr='आपल्या पद्धतीत चार entry models आहेत, आणि सर्वांचा trigger 5M candle आहे. E1 आक्रमक, E2 पुष्टीची, E3 रचनेची, E4 sweep किंवा flip झालेल्या क्षेत्राचा retest. प्रत्येक model एका visit मध्ये एकदाच. Retest फक्त तुटलेल्या बाजूने परत आलेल्या किमतीवर; मूळ बाजूने आलेली candle breakdown candle आहे, entry नाही.'))
S.append(dict(id='S19', title_mr='Invalidation: रचनेवर आधारित', subtitle_mr=f"NIFTY 5M: refined base आणि visit टोक यातील दूरचे = {n(F['invalidation_example']['inv'])}",
              chart='chart_invalidation.png', blocks=[dict(kind='bullets', items=[
                  'प्रत्येक entry ला स्पष्ट invalidation', '5M trigger candle चे स्वतःचे टोक नाही', 'Sweep model: sweep च्या टोकापलीकडे',
                  'एक उलटी candle म्हणजे exit नाही', 'False break वर exit नाही'])],
              speaker_notes_mr=f"Invalidation रचनेवरून ठरते: refined base ची दूरची कड, क्षेत्र, किंवा visit चे टोक, यातले दूरचे. या उदाहरणात refined base आणि visit चे टोक पाहून invalidation {n(F['invalidation_example']['inv'])} वर येते. 5M trigger candle चे स्वतःचे टोक invalidation नाही. एक उलटी candle म्हणजे exit नाही, आणि false break वर exit नाही; खरा break म्हणजे close आणि पलीकडे swing. या उदाहरणात futures volume data नसल्याने नियमानुसार entry झालीच नसती."))
S.append(dict(id='S20', title_mr='Target, R:R, SL, lots: dashboard settings', blocks=[dict(kind='table', headers=['', 'पुस्तक म्हणते …', 'आपली पद्धत'], rows=[
    ['R:R', 'किमान R:R चा filter लावा', f"KB: R:R ≥ {F['kb_rr']} spot वर; पण तो dashboard setting, reader filter करत नाही"],
    ['Target', 'पुढचे विरुद्ध क्षेत्र', 'पुढचे विरुद्ध क्षेत्र किंवा impulse चे टोक; target_mode setting'],
    ['Size', 'भांडवलाचा ठरावीक भाग', 'Grade A / B: setting प्रमाणे; gray count: gray_size'],
    ['Exit', 'Stop / target', 'Dashboard exits; false break वर exit नाही']]),
    dict(kind='cards', items=[dict(title='चाचणी म्हणते', body='Chart reader R:R वर कधीच filter करत नाही; प्रत्येक वाचनाची गोष्ट आणि invalidation देतो.'),
                              dict(title='हे आकडे कोण ठरवते?', body='तुमचे dashboard: R:R, SL, target, lots, exits. Chart फक्त जागा आणि invalidation सांगतो.')])],
    speaker_notes_mr=f"इथे पुस्तक आणि आपली पद्धत शेजारी ठेवली आहेत. पुस्तके किमान R:R चा filter सुचवतात. आपल्या knowledge base मध्ये R:R {F['kb_rr']} spot वर असा नियम आहे, पण तो dashboard वरचा setting आहे; chart reader त्यावर trade गाळत नाही. SL, target, lots आणि exits हे सगळे dashboard वरचे निर्णय आहेत. Count अस्पष्ट असेल तर size कमी, तो सुद्धा setting."))
S.append(dict(id='S21', title_mr='Breakout entry का नाही (पक्का नियम)', subtitle_mr=f"15M breakout closes (trend दिशेने): {br['n']}; नंतर तुटलेल्या पातळीवर परत आल्या: {br['came_back']}",
              chart='chart_breakout.png', blocks=[dict(kind='bullets', items=[
                  'Support वर bear call नाही; resistance वर bull put नाही', 'Gap-and-go, ORB, पहिल्या candle चा break: नाही', 'क्षेत्रापासून दूर कोणत्याही पातळीचा break: नाही',
                  'Neckline / कड तुटणे: नाही', 'Pullback नाही तर setup नाही'])],
              speaker_notes_mr=f"आपल्या पद्धतीचा पक्का नियम: breakout किंवा पाठलाग करून entry नाही. आपल्या data मध्ये trend च्या दिशेने 15M वर swing तोडणाऱ्या {br['n']} closes सापडल्या; त्यातल्या {br['came_back']} वेळा किंमत नंतर तुटलेल्या पातळीवर परत आली. म्हणजे breakout candle वर उडी मारण्याऐवजी pullback ची वाट पाहण्याला जागा असते. तुटलेले क्षेत्र flip झाल्यावरच retest हे trade ची जागा ठरते."))
S.append(dict(id='S22', title_mr='कधीच नाही: मनाईची यादी', blocks=[dict(kind='cards', items=[
    dict(title='Pullback च नाही', body='Origin पलीकडे acceptance; count स्पष्ट असताना A-end किंवा B / triangle / X च्या आत; gap नंतर pullback आलाच नाही.'),
    dict(title='चुकीची जागा', body='Range चा मध्य, MAGNET पातळी, broken पण flip न झालेले क्षेत्र, एकटी Fibonacci.'),
    dict(title='चुकीची वेळ', body='न बंद झालेली candle; reclaim close आधी sweep वर; climax candle वर लगेच उलटा trade.'),
    dict(title='चुकीची दिशा', body='Trend विरुद्ध, फक्त divergence वर, किंवा acceptance विरुद्ध (fade) entry.')])],
    speaker_notes_mr='ही मनाईची यादी आहे. काही गोष्टी असतील तर ती चाल pullback च नाही, उदाहरणार्थ impulse च्या उगमापलीकडे किंमत स्वीकारली गेली. काही जागा trade साठी नाहीत, जसे range चा मध्य. काही वेळा चुकीच्या आहेत, जसे candle बंद होण्याआधी. आणि trend विरुद्ध किंवा फक्त divergence वर entry कधीच नाही. Climax नंतर सुद्धा लगेच उलटा trade नाही.'))
S.append(dict(id='S23', title_mr='Wave वाचनातील entries, आपल्या पद्धतीने', blocks=[dict(kind='table', headers=['ठिकाण', 'आपली entry', 'Invalidation'], rows=[
    ['Wave 2 चा शेवट (G1)', 'C-end ला बंद reversal / commitment candle', 'Wave 1 ची सुरुवात'],
    ['Wave 3 मधील उथळ pullback (G8)', 'Pullback च्या शेवटी commitment candle', 'Sub-wave (i) ची सुरुवात'],
    ['Wave 4 चा शेवट (G9)', 'Commitment candle; target कमी (Tier C)', 'Wave 1 चे टोक'],
    ['Triangle E-end (G3)', 'E-end ला reversal; B-D रेषेचा break नाही', 'C चे टोक'],
    ['Expanded flat (G2)', 'Sweep नंतरची पहिली मजबूत candle', 'C चे टोक']]),
    dict(kind='cards', items=[dict(title='Break entry आपली नाही', body='Wave 1 च्या वर close किंवा W4 swing तुटताच entry = breakout; त्याऐवजी correction च्या शेवटी.'),
                              dict(title='Count = फक्त context', body='Wave count, maturity, C = A हे पुरावे; reader त्यांवरून trade अडवत नाही, legs ची तुलना करतो.')])],
    speaker_notes_mr='आधीच्या प्रकरणांत wave 3 ची entry wave 1 च्या वर close वर दाखवली होती; ती breakout entry आहे, म्हणून इथे ती आपल्या पद्धतीने बदलली आहे. आपली entry correction च्या शेवटी असते: wave 2 च्या शेवटी, wave 3 मधल्या उथळ pullback च्या शेवटी, किंवा wave 4 च्या शेवटी, बंद commitment candle वर. Wave count हा फक्त context आहे; reader त्यावरून trade अडवत नाही.'))
S.append(dict(id='S24', title_mr='Golden setups G1–G10', blocks=[dict(kind='table', headers=['#', 'Setup', 'Entry'], rows=[
    ['G1', 'Zigzag / ABC चा शेवट आधीच्या demand वर', 'C-end ला बंद reversal candle'],
    ['G2', 'Expanded flat: C चा sweep आणि परत आत', 'Sweep नंतरची पहिली मजबूत candle'],
    ['G3', 'Triangle चा E-end', 'E-end ला reversal'],
    ['G4', 'Flip झालेल्या क्षेत्राचा retest', 'Dominant commitment + FUT volume + 5M CHoCH'],
    ['G5', 'Ending diagonal C, रेषा / क्षेत्रावर', 'क्षेत्रावर reversal candle'],
    ['G6', 'Trend मधला साधा pullback demand वर', 'बंद hammer / engulfing'],
    ['G7', 'मोठ्या zone मध्ये exhaustion gap', 'नकारानंतरच्या पहिल्या pullback वर'],
    ['G8 / G9', 'Wave 3 मधील उथळ pullback / wave 4 चा शेवट', 'Commitment candle'],
    ['G10', 'Range च्या कडा', 'खालची कड bull put, वरची bear call']]),
    dict(kind='bullets', items=['सर्वांमध्ये: स्पष्ट impulse, corrective pullback, खरे क्षेत्र, बंद candle, जवळचे invalidation'])],
    speaker_notes_mr='हे आपल्या पद्धतीचे मंजूर golden setups आहेत. सगळ्यांमध्ये पाच गोष्टी सारख्या: स्पष्ट impulse, corrective pullback, खऱ्या क्षेत्रात शेवट, बंद reversal candle, आणि जवळचे स्पष्ट invalidation. कोणत्याही setup मध्ये breakout चा पाठलाग नाही.'))
S.append(dict(id='S25', title_mr='Option spread शी जोड', blocks=[dict(kind='steps', items=[
    dict(title='दिशा', body='Uptrend: bull put; downtrend: bear call'),
    dict(title='वेळ', body='Pullback संपल्याची पुष्टी झाल्यावरच'),
    dict(title='Strike', body='Invalidation च्या पलीकडे आणि पुरेसे σ-अंतर'),
    dict(title='Range', body='कडेवर एकच spread; मध्यात नाही'),
    dict(title='Hold', body=f"सुमारे दोन दिवस; लक्ष्य {F['kb_premium_target']}% premium (KB)")]),
    dict(kind='bullets', items=['Strike साठी अंतर निर्णायक; level स्वतः संरक्षण देत नाही', 'VIX म्हणजे size, दिशा नाही: पुरावा, gate नाही'])],
    speaker_notes_mr=f"Chart वरची entry शेवटी option spread मध्ये बदलते. Uptrend मध्ये bull put, downtrend मध्ये bear call, आणि तेही pullback संपल्याची खात्री झाल्यावरच. विकलेला strike invalidation च्या पलीकडे आणि पुरेशा σ-अंतरावर; breach चा धोका मुख्यतः अंतरावर अवलंबून असतो, level वर नाही. Knowledge base मधले लक्ष्य {F['kb_premium_target']} टक्के premium आहे, आणि hold सुमारे दोन दिवस."))
S.append(dict(id='S26', title_mr='पुन्हा entry आणि add', blocks=[dict(kind='cards', items=[
    dict(title='पुढचा visit नव्याने', body='Visit trade शिवाय संपला तर त्याच क्षेत्राचा पुढचा visit सुरुवातीपासून वाचायचा.'),
    dict(title='Add = नवीन setup', body='नवीन pullback आणि नवीन commitment candle; त्याच अटी पुन्हा.'),
    dict(title='Soft stop नंतर', body='Hard invalidation टिकून असेल तर एकदा पुन्हा entry चालते.'),
    dict(title='शेवटच्या bar वरचा signal', body='खंडानंतर आपोआप entry नाही; पुन्हा वाचन आणि नवीन commitment हवी.')])],
    speaker_notes_mr='एकदा trade संपला किंवा visit trade शिवाय संपला, तर त्याच क्षेत्राचा पुढचा visit नव्याने वाचायचा. Position वाढवायची असेल तर ती नवीन pullback आणि नवीन commitment candle वरच. Soft stop लागला पण hard invalidation टिकून असेल तर एकदा पुन्हा entry घेता येते. Trading थांबण्याआधीच्या शेवटच्या bar वरचा signal पुढच्या bar ला आपोआप घ्यायचा नाही; पुन्हा वाचायचा.'))
S.append(dict(id='S27', title_mr='आपल्या data वर ही पद्धत: काय दिसले', subtitle_mr=f"5M वर वाचलेल्या visits: NIFTY {VR['NIFTY']}, BANKNIFTY {VR['BANKNIFTY']}; पूर्ण संच (entry): {F['entries_full_set']}",
              chart='chart_results.png', blocks=[dict(kind='bullets', items=[
                  f"{VR['NIFTY'] + VR['BANKNIFTY']} visits अट-दर-अट तपासल्या; {RB['NIFTY'] + RB['BANKNIFTY']} मध्ये पूर्ण संचाआधी क्षेत्र मोडले",
                  f"Commitment candle आलेल्या {CS['candidate']} पैकी {CS['outside_base']} मध्ये ती refined base बाहेर",
                  f"{CS['none']} visits मध्ये dominant commitment candle आलीच नाही",
                  f"{sum(F['set_but_counter_trend'].values())} visit मध्ये बाकी सर्व अटी पूर्ण, पण क्षेत्र trend च्या उलट बाजूचे ⇒ entry नाही",
                  f"FUT volume + 5M spot: NIFTY {FSD['NIFTY']}, BANKNIFTY {FSD['BANKNIFTY']} दिवस", 'निष्कर्ष: पद्धत निवडक आहे; data मर्यादित'])],
              speaker_notes_mr=f"आपल्या data वर हा reader चालवला. 5M वर पूर्ण वाचता आलेल्या {VR['NIFTY']} NIFTY आणि {VR['BANKNIFTY']} BANKNIFTY क्षेत्र-भेटींपैकी एकातही चारही आवश्यक अटी futures volume सह पूर्ण झाल्या नाहीत. ज्या {CS['candidate']} भेटींत dominant commitment candle आली, त्यातल्या {CS['outside_base']} मध्ये ती refined base बाहेर होती; {CS['none']} भेटींत अशी candle आलीच नाही. {sum(F['set_but_counter_trend'].values())} भेटीत बाकी सर्व अटी पूर्ण झाल्या, पण क्षेत्र Daily trend च्या उलट बाजूचे होते, म्हणून ती entry नाही. {RB['NIFTY'] + RB['BANKNIFTY']} भेटींत पूर्ण संचाआधी क्षेत्र मोडले, आणि near-month futures volume व 5M spot एकत्र फक्त NIFTY चे {FSD['NIFTY']} आणि BANKNIFTY चे {FSD['BANKNIFTY']} दिवस आहेत. याचा अर्थ पद्धत निवडक आहे, आणि हा नमुना लहान आहे; यावरून पद्धतीच्या यशाबद्दल निष्कर्ष काढता येत नाही."))
S.append(dict(id='GAL', layout='gallery'))
FILLS = dict(S03='chart_results.png', S05='chart_commit.png', S11='chart_handover_slow.png', 
             S22='chart_breakout.png', S25='chart_area.png', S26='chart_refined.png')
S.append(dict(id='S28', title_mr='इतर प्रकरणांतून इथे आलेले मुद्दे', subtitle_mr=f"एकूण {F['moved_total']} मुद्दे entry च्या अटी म्हणून इथे हलवले",
              blocks=[dict(kind='table', headers=['प्रकरण', 'मुद्दे', 'इथे स्लाइड', 'प्रकरण', 'मुद्दे', 'इथे स्लाइड'],
                           rows=[mv_rows[i] + (mv_rows[i + half] if i + half < len(mv_rows) else ['', '', '']) for i in range(half)]),
                      dict(kind='bullets', items=['त्या प्रकरणांत आता एकच ओळ: "Entry च्या अटी: प्रकरण 26"'])],
              speaker_notes_mr='आधीच्या प्रकरणांत काही entry चे नियम संकल्पनांसोबत आले होते. ते तिथून काढून इथे एकत्र केले, आणि जिथे ते आपल्या पद्धतीशी जुळत नव्हते तिथे पद्धतीचा नियम ठेवला. त्या प्रकरणांत आता फक्त एक ओळ आहे: Entry च्या अटी: प्रकरण 26. हा तक्ता सांगतो की कोणत्या प्रकरणातून किती मुद्दे आले आणि ते इथे कोणत्या स्लाइडवर आहेत.'))
S.append(dict(id='S29', title_mr='Entry आधीची checklist', blocks=[dict(kind='steps', items=[
    dict(title='Trend ची बाजू बरोबर?', body='Daily रचना; अपवाद फक्त मंजूर'),
    dict(title='Armed क्षेत्र, refined base?', body='Trigger candle base मध्ये'),
    dict(title='Handover? Absorption नाही?', body='जलद / संथ रूप'),
    dict(title='Commitment + FUT volume?', body='Dominant, बंद, तुलनेत जास्त volume'),
    dict(title='5M CHoCH close ने?', body='क्षेत्रात शिरल्यानंतर'),
    dict(title='Invalidation स्पष्ट?', body='रचनेवरून; बाकी dashboard')])],
    speaker_notes_mr='Entry आधी ही यादी एकदा मोठ्याने वाचा. पहिल्या पाच प्रश्नांचे उत्तर हो हवे; एकही नाही असेल तर trade नाही, किंवा थांबा. सहावा प्रश्न invalidation चा: ते रचनेवरून स्पष्ट असले पाहिजे. बाकी आकडे dashboard वरचे settings आहेत.'))
S.append(dict(id='S30', title_mr='नेहमीच्या चुका', blocks=[dict(kind='cards', items=[
    dict(title='Breakout चा पाठलाग', body='पातळी तुटताच उडी; pullback ची वाट नाही.'),
    dict(title='न बंद candle वर निर्णय', body='Candle पूर्ण होण्याआधी entry; sweep वर reclaim आधी entry.'),
    dict(title='Volume न पाहता entry', body='FUT volume नसताना किंवा कमी असताना commitment मानणे.'),
    dict(title='नियम बदलणे', body='एक तोटा झाला म्हणून नियम बदलणे; एका दिवसासाठी नियम बसवणे.')])],
    speaker_notes_mr='या चुका सर्वात जास्त होतात. Breakout चा पाठलाग, candle बंद होण्याआधी निर्णय, volume न पाहता commitment मानणे, आणि एका तोट्यानंतर नियम बदलणे. संयम म्हणजे बाजाराला आधी commit करू देणे, मग आपण commit करणे.'))
S.append(dict(id='S31', title_mr='सारांश: 5 मुद्दे', blocks=[dict(kind='steps', items=[
    dict(title='क्रम', body='Trend → क्षेत्र → थकवा → handover → commitment → CHoCH'),
    dict(title='चार आवश्यक', body='बाकी पुरावे फक्त यादीत'),
    dict(title='Volume', body='FUT volume नाही तर entry नाही'),
    dict(title='Breakout नाही', body='Pullback आणि क्षेत्रातच entry'),
    dict(title='Settings तुमचे', body='R:R, SL, target, lots: dashboard')])],
    speaker_notes_mr='थोडक्यात: entry एका ठरलेल्या क्रमाने येते. चार आवश्यक अटी एकत्र हव्यात, बाकी पुरावे फक्त नोंदीसाठी. Futures volume नसेल तर entry नाही. Breakout वर कधीच entry नाही. आणि आकडे dashboard वर ठरतात, chart वर नाही.'))
S.append(dict(id='S32', title_mr='प्रश्नमंजुषा (Practical test)', subtitle_mr='5 प्रश्न · प्रत्येकी एक योग्य उत्तर', blocks=[dict(kind='quiz', questions=[
    dict(q='1. आपल्या पद्धतीत commitment candle कोणती?', options=['A. सर्वात जास्त volume ची कोणतीही candle', 'B. Handover नंतरची dominant trade-दिशेची candle', 'C. आधीच्या high वर close होणारी कोणतीही', 'D. क्षेत्रातली पहिली हिरवी candle'], answer=1),
    dict(q='2. Entry कधी घ्यायची?', options=['A. Candle चालू असतानाच', 'B. पातळी तुटताच', 'C. बंद candle वर, चारही अटी पूर्ण', 'D. Gap open ला'], answer=2),
    dict(q='3. Bear call चा विकलेला strike कुठे?', options=['A. क्षेत्राच्या अगदी वर', 'B. Invalidation पलीकडे + पुरेसे σ-अंतर', 'C. ATM', 'D. Support वर'], answer=1),
    dict(q='4. बाकी सर्व अटी पूर्ण, पण FUT volume data नाही:', options=['A. Entry घ्या', 'B. अर्धा size', 'C. Entry नाही (data problem)', 'D. 15M volume वापरा'], answer=2),
    dict(q='5. क्षेत्रापासून दूर पातळीचा breakout close:', options=['A. लगेच entry', 'B. Entry नाही; pullback थांबा', 'C. उलट दिशेने entry', 'D. अर्धी entry'], answer=1)])],
    speaker_notes_mr='हे प्रश्न अंतिम परीक्षेतून इथे हलवले आहेत, कारण ते आपल्या entry नियमांची चाचणी घेतात. प्रत्येक प्रश्नासाठी कोणती अट लागू होते ते आठवा.'))
S.append(dict(id='S33', title_mr='उत्तरे', blocks=[dict(kind='table', headers=['प्रश्न', 'उत्तर', 'कारण'], rows=[
    ['1', 'B', 'Dominant body, आधीच्या close पलीकडे close, तुलनेत जास्त FUT volume'],
    ['2', 'C', 'फक्त बंद candle; trend, handover, commitment, 5M CHoCH एकत्र'],
    ['3', 'B', 'Strike साठी अंतर निर्णायक; level संरक्षण देत नाही'],
    ['4', 'C', 'Method: FUT volume नाही = data problem, entry नाही'],
    ['5', 'B', 'Breakout / chase entry नाही (पक्का नियम)']])],
    speaker_notes_mr='उत्तरे तपासा. चौथ्या प्रश्नात knowledge base मधील जुनी ओळ volume पुरावा शून्य असे म्हणते, पण method file स्पष्ट सांगते की entry नाही, आणि method file जिंकते.'))
S.append(dict(id='S34', title_mr='शब्दसूची (Glossary)', subtitle_mr='मराठी ↔ English', blocks=[dict(kind='glossary', items=[
    dict(mr='हस्तांतरण', en='Handover', meaning_mr='क्षेत्रात ताबा trend बाजूकडे'),
    dict(mr='शोषण', en='Absorption', meaning_mr='विरुद्ध बाजू येत राहते; trade नाही'),
    dict(mr='आवश्यक संच', en='Required set', meaning_mr='Trend, handover, commitment, CHoCH'),
    dict(mr='वचनबद्ध candle', en='Commitment candle', meaning_mr='Handover नंतरची dominant candle'),
    dict(mr='सूक्ष्म base', en='Refined base', meaning_mr='1H क्षेत्रातील 15M वळण'),
    dict(mr='भेट', en='Visit', meaning_mr='क्षेत्रात शिरल्यापासून रचनेने संपेपर्यंत'),
    dict(mr='स्वभावबदल', en='CHoCH', meaning_mr='विरुद्ध रचना close ने तुटणे'),
    dict(mr='खरा break', en='Real break', meaning_mr='Close पलीकडे + पलीकडे swing'),
    dict(mr='खोटा break', en='False break / sweep', meaning_mr='पलीकडे जाऊन परत आत, swing नाही'),
    dict(mr='स्वीकार', en='Acceptance', meaning_mr='पलीकडे close आणि swing'),
    dict(mr='MAGNET पातळी', en='MAGNET level', meaning_mr='वारंवार ओलांडलेली; trade नाही'),
    dict(mr='क्षेत्र स्थिती', en='Active / Tested / Broken / Flipped', meaning_mr='क्षेत्राचे जीवनचक्र'),
    dict(mr='Parent / grandparent', en='Degree', meaning_mr='दिशा ठरवणारी / फक्त पुरावा'),
    dict(mr='σ-अंतर', en='Sigma distance', meaning_mr='Strike चे अपेक्षित हालचालीपासून अंतर')])],
    speaker_notes_mr='या प्रकरणातले मुख्य शब्द. Handover, absorption, refined base, visit आणि CHoCH हे आपल्या पद्धतीचे शब्द आहेत; त्यांचा अर्थ नीट लक्षात ठेवा.'))
S.append(dict(id='S35', title_mr='अस्वीकरण (Disclaimer)', blocks=[dict(kind='bullets', items=[
    'ही आपली पद्धत आहे; प्रत्येक trader साठी नियम नाही', 'हा मजकूर फक्त शिक्षणासाठी; गुंतवणूक किंवा trading शिफारस नाही',
    'कोणत्याही पद्धतीत नफ्याची हमी नसते', 'F&O मध्ये भांडवल गमावण्याचा धोका', 'निर्णयापूर्वी स्वतः अभ्यास करा; गरज असल्यास नोंदणीकृत सल्लागार'])],
    speaker_notes_mr='हे प्रकरण आपली entry पद्धत समजावण्यासाठी आहे, कोणता trade घ्यायचा हे सांगण्यासाठी नाही. मागच्या चार्टवरचे निकाल पुढे तसेच येतील याची खात्री नाही. आधी paper trading मध्ये सराव करा आणि स्वतःच्या जबाबदारीवर निर्णय घ्या.'))

FILLS.update(S30='chart_trigger_line.png', S31='chart_forms.png')
for sl in S:
    if sl['id'] in FILLS: sl['fill_chart'] = FILLS[sl['id']]
META = dict(chapter_no=26, title_mr='Trade entry च्या अटी (आपली पद्धत)', slug='Entry_Conditions_v2', cover_chart='chart_commit.png', panel_chart='chart_trend.png',
            gallery_title_mr='उदाहरण गॅलरी (Example gallery)',
            gallery_subtitle_mr=f"{ng} खऱ्या क्षेत्र-भेटी, प्रत्येक अट तपासलेली: एक अट कमी {GM['near-miss']}, क्षेत्र मोडले {GM['broken']}, trade नाही {GM['no trade']}",
            gallery_notes_mr='पुढील प्रत्येक चार्ट एक खरी क्षेत्र-भेट आहे. उजवीकडे प्रत्येक अट तपासली आहे: हिरवी खूण म्हणजे अट पूर्ण, लाल म्हणजे नाही, राखाडी म्हणजे data नाही. आधी स्वतः चार्ट वाचा, मग उजवीकडची यादी पाहा. आधी NIFTY, मग BANKNIFTY; प्रत्येकात आधी एकच अट कमी पडलेल्या भेटी, मग क्षेत्र मोडलेल्या भेटी, मग trade नसलेल्या भेटी. BANKNIFTY च्या शेवटच्या काही भेटी 15M वर आहेत, कारण त्या दिवसांचा 5M data नाही.' + (' आपल्या data मध्ये एकही पूर्ण entry मिळाली नाही.' if F['entries_full_set'] == 0 else ''),
            gallery_order=labels)
json.dump(dict(meta=META, slides=S), open(os.path.join(HERE, 'content.json'), 'w'), indent=1, ensure_ascii=False)
json.dump(F, open(os.path.join(HERE, 'charts', 'facts_v2.json'), 'w'), indent=1, ensure_ascii=False)
print(len(S), 'slides;', len(man), 'gallery;', per_slide)
