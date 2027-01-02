"""ch25 v2 content: v1 content.json + SOURCE_AUDIT/v2/ch25_Glossary_Final_Exam.md, plus the Ch26 (entry conditions) key terms and
exam items, taken from CHART_READER_METHOD (governing), method_pack §5-§7 and the KB. Numbers from charts/facts_v2.json.
OWNER-DECIDES 1 default A: score bands kept, labelled 'course scoring (ours)'."""
import sys, json
sys.path.insert(0, '/home/claude/trade-data/research/course/v2/lib')
from e_content import *

D = '/home/claude/trade-data/research/course/v2/ch25_Glossary_Final_Exam/'
R = load('/home/claude/trade-data/research/course/ch25_Glossary_Final_Exam/content.json'); F = json.load(open(D + 'charts/facts_v2.json'))
OURS = 'course scoring (आपले)'
SL = R['slides']


def gl(sid):
    return blk(sl(R, sid), 'table')['rows']


def row(rows, en):
    return [r for r in rows if r[1] == en][0]


# ---- glossary fixes ----
r = row(gl('G02'), 'Commitment candle'); r[2] = 'आपल्या पद्धतीची व्याख्या: प्रकरण 26'
r = row(gl('G03'), 'ERC'); r[2] = 'Expanded range candle: लेगची मोठी कँडल; लेग-आउट मात्र जोरदार'
r = row(gl('G06'), '38.2% level'); r[2] = 'यापेक्षा उथळ माघार = मजबूत कल (आपली पद्धत); wave 4 ची खोली (पुस्तक)'
for en in ('Strike price', 'Premium', 'Open interest (OI)', 'Put-call ratio', 'Delta'):
    r = row(gl('G08'), en); r[0] = star(r[0])
row(gl('G08'), 'Put-call ratio')[2] = 'पुट OI ÷ कॉल OI (पुस्तक: volume, उलट अर्थ)'
for en in ('R (risk unit)', 'Drawdown', 'Expectancy', 'Win rate'):
    r = row(gl('G09'), en); r[0] = star(r[0])
for en in ('Fear', 'Confirmation bias'):
    r = row(gl('G10'), en); r[0] = star(r[0])
MERGED = []
def merge(sid, en1, en2, mr, en, mean):
    MERGED.append(en)
    rows_ = gl(sid); i = rows_.index(row(rows_, en1)); rows_.remove(row(rows_, en2)); rows_[i] = [mr, en, mean]
# the grey tag line needs one row of room: two paired terms share a row (no term dropped)
merge('G08', 'Call option', 'Put option', 'कॉल / पुट', 'Call / Put option', 'ठरलेल्या भावावर खरेदी / विक्रीचा हक्क')
merge('G08', 'Bull put spread', 'Bear call spread', 'बुल पुट / बेअर कॉल', 'Bull put / Bear call spread', 'तेजीचा / मंदीचा क्रेडिट स्प्रेड')
merge('G09', 'Breakeven stop', 'Trailing stop', 'ब्रेकइव्हन / ट्रेलिंग स्टॉप', 'Breakeven / Trailing stop', 'स्टॉप एंट्रीवर / भावामागे सरकणारा')
merge('G10', 'Trading journal', 'Trading plan', 'जर्नल / प्लॅन', 'Trading journal / plan', 'ट्रेडची नोंद / लिहिलेले नियम')
row(gl('G08'), 'Put-call ratio')[2] = 'पुट OI ÷ कॉल OI'
sl(R, 'G08')['speaker_notes_mr'] += ' PCR बद्दल: पुस्तकातील गुणोत्तर equity options च्या traded volume वरून मोजले जाते आणि उलट अर्थाने वाचले जाते.'
for sid in ('G08', 'G09', 'G10'): add_tag(sl(R, sid))

# ---- new glossary: Ch26 entry-condition terms (our method; source: CRM §3-§4, MP §1, §5-§7, KB A3, K5, K14, conventions) ----
G26 = [
    ['भेट', 'Visit', 'क्षेत्रात शिरल्यापासून; रचनेने संपते, वेळेने नाही'],
    ['हस्तांतर: मंद', 'Handover (slow)', 'ट्रेंड-बाजूच्या कँडल मोठ्या, उलट लहान; volume ट्रेंडकडे'],
    ['हस्तांतर: जलद', 'Handover (fast)', 'push नाकारला; लगेच प्रबळ उलट कँडल त्याच्या body पलीकडे'],
    ['शोषण', 'Absorption', 'उलट बाजू येत राहते, भाव हलत नाही: ट्रेड नाही'],
    ['प्रबळ कमिटमेंट कँडल', 'Dominant commitment candle', 'हस्तांतरानंतर, भेटीतील सर्वात मोठी body'],
    ['Volume तुलना', 'Volume comparison', 'FUT volume आणणाऱ्या leg पेक्षा जास्त; नसेल तर entry नाही'],
    ['5M CHoCH', 'Change of character', 'क्षेत्रानंतर 5M उलट स्विंग close ने तुटणे'],
    ['आवश्यक संच', 'Required entry set', 'ट्रेंड बाजू + हस्तांतर + कमिटमेंट (volume) + 5M CHoCH'],
    ['A / B लेबल', 'A / B label', 'A = संच + किमान एक पुष्टी पुरावा; B = फक्त संच'],
    ['Entry models', 'E1–E4', 'चार प्रकार; एका भेटीत प्रत्येकी एकदाच'],
    ['बंद कँडलवर entry', 'Closed-candle entry', 'फक्त बंद कँडलवर, आधीच ओळखलेल्या क्षेत्रात'],
    ['Breakout entry बंदी', 'No breakout / chase', 'breakout, पाठलाग, gap-and-go, ORB: कधीच नाही'],
]
G27 = [
    ['Invalidation', 'Invalidation', 'क्षेत्रापलीकडे थोडे, किंवा reversal कँडलच्या टोकापलीकडे'],
    ['खरा ब्रेक', 'Real break', 'क्षेत्रापलीकडे close आणि पलीकडे स्विंग बनणे'],
    ['खोटा ब्रेक / sweep', 'False break / sweep', 'स्विंगआधी आत परत: क्षेत्र जिवंत, exit नाही'],
    ['Acceptance', 'Acceptance', 'पलीकडे पुढची कँडलही बंद: त्याविरुद्ध ट्रेड नाही'],
    ['क्षेत्राच्या स्थिती', 'Area states', 'ACTIVE / TESTED / BROKEN / FLIPPED / MAGNET'],
    ['MAGNET level', 'Magnet level', 'वारंवार ओलांडलेली level, range चा मध्य: ट्रेड नाही'],
    ['Liquidity sweep', 'Sweep + reclaim', 'टोकापलीकडे जाऊन परत आत close; त्याआधी कृती नाही'],
    ['पालक degree', 'Parent degree', 'ज्या चालीचा pullback ट्रेड करतो; तीच दिशा ठरवते'],
    ['आजोबा degree', 'Grandparent degree', 'विरुद्ध दिशेला असेल तर फक्त नकारात्मक पुरावा'],
    ['MR', 'MR (unit)', 'बंद कँडलच्या range चा median; अंतरे त्याच्या पटीत'],
    ['σ-अंतर', 'Sigma distance', 'spot × IV × √(दिवस/365); strike साठी'],
    ['R:R', 'Risk-reward', 'dashboard setting; वाचनात फिल्टर नाही'],
]
i10 = SL.index(sl(R, 'G10'))
NG = 13
ALL26 = G26 + G27
new = []
for k, rows in ((11, ALL26[:8]), (12, ALL26[8:16]), (13, ALL26[16:])):
    new.append(dict(id=f'G{k}', title_mr=f'शब्दकोश {k}/{NG} · Entry च्या अटी (प्रकरण 26)', subtitle_mr='आपली पद्धत; प्रत्येक trader साठी नियम नाही',
                    blocks=[dict(kind='table', headers=['मराठी', 'English', 'अर्थ'], rows=rows)],
                    speaker_notes_mr=('हा प्रकरण 26 चा शब्दसंग्रह आहे: आपल्या पद्धतीतील entry च्या अटी. या व्याख्या आपल्या पद्धतीच्या आहेत, प्रत्येक trader साठी नियम नाहीत. '
                                      'प्रत्येक शब्दाचा पूर्ण अर्थ आणि खरे चार्ट प्रकरण 26 मध्ये आहेत.')))
SL[i10 + 1:i10 + 1] = new
for k in range(1, 11):
    s = sl(R, f'G{k:02d}'); s['title_mr'] = s['title_mr'].replace(f'{k}/10', f'{k}/{NG}')
n_terms = sum(len(b_.get('rows', b_.get('items', []))) for k in range(1, NG + 1) for b_ in sl(R, f'G{k:02d}' if k < 11 else f'G{k}')['blocks']) + len(MERGED)  # a merged row holds two terms

# ---- cover / how-to ----
s = sl(R, 'S01'); it = blk(s, 'bullets')['items']
it[0] = f'{n_terms} शब्द: मराठी ↔ English, {NG} भागांत (प्रकरण 26 सह)'
it[1] = '30 + 5 बहुपर्यायी प्रश्न (MCQ), उत्तरे आणि कारणे'
it[3] = star(it[3]); it.append(TAGLINE)
s['speaker_notes_mr'] = s['speaker_notes_mr'].replace('महत्त्वाचे शब्द विषयानुसार मराठी आणि इंग्रजीत दिले आहेत.', 'महत्त्वाचे शब्द विषयानुसार मराठी आणि इंग्रजीत दिले आहेत, आणि शेवटी प्रकरण 26 मधील entry च्या अटींचे शब्द.').replace('तीस प्रश्नांची अंतिम परीक्षा आहे', 'तीस मुख्य प्रश्न आणि प्रकरण 26 चे पाच प्रश्न आहेत')
s = sl(R, 'S02'); it = blk(s, 'bullets')['items']; it[2] = 'प्रत्येक बरोबर उत्तराला 1 गुण: मुख्य 30 + प्रकरण 26 चे 5'
s['speaker_notes_mr'] = s['speaker_notes_mr'].replace('शब्दकोश दहा विषयांत विभागला आहे: रचना, कँडल, क्षेत्रे, VSA, वायकॉफ, फिबोनाची, एलियट वेव्ह, ऑप्शन्स, जोखीम आणि मानसिकता.',
    'शब्दकोश तेरा भागांत आहे: रचना, कँडल, क्षेत्रे, VSA, वायकॉफ, फिबोनाची, एलियट वेव्ह, ऑप्शन्स, जोखीम, मानसिकता, आणि प्रकरण 26 च्या entry अटींचे तीन भाग.')

# ---- exam ----
s = sl(R, 'E00'); s['subtitle_mr'] = f'30 मुख्य प्रश्न (10 विषय × 3) + प्रकरण 26 चे 5 · गुण-पातळी: {OURS}'
st = blk(s, 'stat')['items']; st[0] = {'value': '30 + 5', 'label': 'मुख्य प्रश्न + प्रकरण 26'}; st[2] = {'value': '≥ 24 / 30', 'label': f'उत्तम पातळी ({OURS})'}
s['speaker_notes_mr'] = ('अंतिम परीक्षेत तीस मुख्य प्रश्न आहेत, प्रत्येक विषयाचे तीन, आणि शेवटी प्रकरण 26 च्या entry अटींवर पाच प्रश्न. प्रत्येक बरोबर उत्तराला एक गुण. '
    'मुख्य तीस पैकी चोवीस किंवा जास्त गुण म्हणजे संकल्पना चांगल्या समजल्या आहेत; ही पातळी या कोर्सची गुणपद्धत आहे, बाजाराचा नियम नाही. उत्तरे सर्व प्रश्नांनंतर आहेत, म्हणून आधी सर्व उत्तरे लिहा.')
q = blk(sl(R, 'Q5'), 'quiz')['questions']; q[3]['q'] = star(q[3]['q']); q[4]['q'] = star(q[4]['q']); add_tag(sl(R, 'Q5'))
t = blk(sl(R, 'AN3'), 'table')['rows']; t[3][1] = star(t[3][1]); t[4][1] = star(t[4][1]); add_tag(sl(R, 'AN3'))

Q7 = dict(id='Q7', title_mr='परीक्षा · प्रश्न 31-35 · प्रकरण 26 (आपली पद्धत)', subtitle_mr='Entry च्या अटी',
          blocks=[dict(kind='quiz', questions=[
              {'q': '31. FUT volume डेटा उपलब्ध नसेल तर?', 'options': ['A. entry घ्या', 'B. spot volume वापरा', 'C. data problem: entry नाही', 'D. आकार अर्धा'], 'answer': 'C'},
              {'q': '32. Entry चा आवश्यक संच कोणता?', 'options': ['A. RSI डायव्हर्जन्स + फिबो', 'B. ट्रेंड बाजू + हस्तांतर + कमिटमेंट + 5M CHoCH', 'C. breakout + volume', 'D. फक्त कमिटमेंट कँडल'], 'answer': 'B'},
              {'q': '33. क्षेत्रात शोषण (absorption) दिसले तर?', 'options': ['A. लगेच entry', 'B. आकार दुप्पट', 'C. ट्रेड नाही; पुढचे क्षेत्र पाहा', 'D. breakout ची वाट'], 'answer': 'C'},
              {'q': '34. भाव क्षेत्रापलीकडे जाऊन स्विंगआधी आत परत आला. काय?', 'options': ['A. exit नाही: false break, क्षेत्र जिवंत', 'B. लगेच exit', 'C. उलटा ट्रेड', 'D. क्षेत्र मेले'], 'answer': 'A'},
              {'q': '35. आपल्या पद्धतीत breakout entry?', 'options': ['A. volume जास्त असेल तर', 'B. gap असेल तर', 'C. कधीच नाही', 'D. फक्त ORB'], 'answer': 'C'}])],
          speaker_notes_mr='हे पाच प्रश्न प्रकरण 26 मधील आपल्या पद्धतीच्या entry अटींवर आहेत. हे आपल्या पद्धतीचे नियम आहेत; प्रत्येक trader साठी नियम नाहीत. उत्तरे पुढच्या उत्तर स्लाइड्सनंतर आहेत.')
AN4 = dict(id='AN4', title_mr='उत्तरे 31-35 · प्रकरण 26', fill_chart='chart_a10.png', blocks=[dict(kind='table', headers=['प्र.', 'उत्तर', 'कारण (एका ओळीत)'], rows=[
              ['31', 'C. entry नाही', 'FUT volume नाही = data problem'],
              ['32', 'B. चारही आवश्यक', 'पुष्टी पुरावे फक्त यादीत, अट नाहीत'],
              ['33', 'C. ट्रेड नाही', 'पुढचे क्षेत्र आधीच armed'],
              ['34', 'A. exit नाही', 'पलीकडे स्विंग नाही = sweep'],
              ['35', 'C. कधीच नाही', 'फक्त pullback entry, क्षेत्रात']])],
          speaker_notes_mr='ही प्रकरण 26 च्या प्रश्नांची उत्तरे आहेत. चुकलेल्या प्रश्नासाठी प्रकरण 26 मधील संबंधित स्लाइड पुन्हा पाहा.')
SL.insert(SL.index(sl(R, 'Q6')) + 1, Q7)
SL.insert(SL.index(sl(R, 'AN3')) + 1, AN4)

# ---- practical test ----
pin = [c for c in F['q3_candles'] if c['pin']][0]; z3 = F['q3_zone']
s = sl(R, 'PQ3'); blk(s, 'bullets')['items'] = ['भाव दैनिक मागणी झोनमध्ये परत', 'क्रमांक 1-3 पैकी रिजेक्शन (pin) कँडल कोणती?', 'का? एक कारण लिहा']
s['speaker_notes_mr'] = 'हा NIFTY चा दैनिक चार्ट, भाव मागणी झोनमध्ये परत आला आहे. तीन क्रमांकित कँडलपैकी कोणती पुस्तकातील रिजेक्शन (pin) कँडल आहे ते ठरवा.'
s = sl(R, 'PA3'); s['subtitle_mr'] = 'तुमच्या खुणांशी तुलना करा · झोन: उदाहरण detector (parameters आपले)'
blk(s, 'bullets')['items'] = ['उत्तर: कँडल 2', f'खालची विक {pin["lower_wick"]}, body {pin["body"]} + वरची विक {pin["upper_wick"]}', f'लो {fn(pin["low"])} झोनमध्ये, क्लोज {fn(pin["close"])} वर', ENTRY_PTR]
s['speaker_notes_mr'] = (f'उत्तर: कँडल दोन. तिची खालची विक {pin["lower_wick"]} पॉइंट्स, तर body {pin["body"]} आणि वरची विक {pin["upper_wick"]} मिळून त्यापेक्षा कमी: हे पुस्तकातील रिजेक्शन, म्हणजे pin रूप. '
    f'भाव {fn(pin["low"])} पर्यंत झोनमध्ये गेला आणि {fn(pin["close"])} वर बंद झाला. कँडल एक मोठी लाल body असलेली, आणि कँडल तीन मध्ये कोणतीही लांब विक नाही. आपल्या पद्धतीच्या entry अटी प्रकरण 26 मध्ये आहेत.')
s = sl(R, 'PA2'); blk(s, 'bullets')['items'][2] = f'पहिल्या परताव्यानंतर −{fn(F["q2_reaction"])}'
s = sl(R, 'PA4'); it = blk(s, 'bullets')['items']
it[1] = f'50% ({fn(F["q4_fib"]["0.5"])}) आणि 61.8% ({fn(F["q4_fib"]["0.618"])}) मध्ये'; it[2] = 'ट्रिगर कँडलनंतर लो 47,841 तुटला'
s['speaker_notes_mr'] = s['speaker_notes_mr'].replace('कमिटमेंट कँडल', 'ट्रिगर कँडल')
r5 = F['q5_rsi']
s = sl(R, 'PA5'); blk(s, 'bullets')['items'] = ['हाय 2 > हाय 1 (भाव)', f'RSI {r5[0]} → {r5[1]} (कमी)', f'बेअरिश डायव्हर्जन्स: {fn(F["q5_fall"])} पॉइंट्स घसरण', 'इशारा आहे, हमी नाही']
s['speaker_notes_mr'] = (f'उत्तर: बेअरिश डायव्हर्जन्स. दोन हाय हे लागोपाठचे पक्के स्विंग आहेत, आणि प्रत्येक हायच्या कँडलवर RSI मोजला: भावाने उंच हाय केला पण RSI {r5[0]} वरून {r5[1]} वर आला. '
    f'त्यानंतर {fn(F["q5_fall"])} पॉइंट्स घसरण झाली, पण 31 ऑगस्टला एक मोठी उसळीही आली; डायव्हर्जन्स इशारा आहे, हमी नाही, आणि आपल्या पद्धतीत तो फक्त पुरावा आहे.')
q6 = F['q6']; s = sl(R, 'PA6'); it = blk(s, 'bullets')['items']
it[1] = f'रेंज लो {fn(q6["range_low"])} खाली {fn(q6["low"])}'; it[2] = f'क्लोज {fn(q6["close"])}: पुन्हा रेंजमध्ये'
s = sl(R, 'PA9'); it = blk(s, 'bullets')['items']; it[2] = f'C ≈ {F["q9_ratio"]:.2f} × A'
q8 = F['q8']
s = sl(R, 'PQ8'); blk(s, 'bullets')['items'] = ['भाव दैनिक मागणी झोनमध्ये', 'पुस्तकानुसार SL कुठे?', 'पहिले टार्गेट कुठे?']
s['speaker_notes_mr'] = 'हा NIFTY चा दैनिक चार्ट. भाव जुन्या मागणी झोनमध्ये परत आला आहे. पुस्तकाप्रमाणे स्टॉप कुठे आणि पहिले टार्गेट कुठे ठेवाल ते लिहा. Entry च्या अटी प्रकरण 26 मध्ये आहेत.'
s = sl(R, 'PA8'); blk(s, 'bullets')['items'] = [f'SL {fn(q8["sl"])}: झोनखाली', f'T1 {fn(q8["t1"])}: शेवटचा स्विंग हाय', 'Weekly विरुद्ध: आपली पद्धत: फक्त नकारात्मक पुरावा', 'पुस्तक: HTF विरुद्ध LTF ट्रेड कमी शक्यतेचा']
s['speaker_notes_mr'] = (f'उत्तर: स्टॉप झोनच्या डिस्टलखाली {fn(q8["sl"])}. पहिले टार्गेट शेवटचा स्विंग हाय {fn(q8["t1"])}, जो 31 जानेवारीला गाठला गेला. त्या वेळी साप्ताहिक कल खाली होता. '
    'पुस्तक म्हणते मोठ्या टाइमफ्रेमच्या क्षेत्राविरुद्धचा लहान टाइमफ्रेम ट्रेड शक्य, पण कमी शक्यतेचा. आपल्या पद्धतीत आजोबा degree विरुद्ध असणे फक्त नकारात्मक पुरावा; आकार grade आणि tier वरून, आणि टार्गेट व exits dashboard settings.')
a10 = F['q10_area']
s = sl(R, 'PQ10'); blk(s, 'bullets')['items'] = ['भाव पुरवठा क्षेत्राखाली', 'बेअर कॉल: कल्पना कुठे चुकते?', 'खरा ब्रेक कसा ओळखाल?']
s['speaker_notes_mr'] = 'हा BANKNIFTY चा दैनिक चार्ट. भाव पुरवठा क्षेत्राखाली आहे आणि मंदीचा अंदाज आहे. बेअर कॉल स्प्रेडसाठी कल्पना कुठे चुकते, आणि खरा ब्रेक कसा ओळखाल ते लिहा.'
s = sl(R, 'PA10'); blk(s, 'bullets')['items'] = [f'क्षेत्राची वरची कडा {fn(a10[1])}', 'खरा ब्रेक: पलीकडे close आणि पलीकडे स्विंग', 'एकच close आणि परत = false break: exit नाही',
                                               'वरचा call खरेदी: जोखीम मर्यादित; strike: प्रकरण 26']
s['speaker_notes_mr'] = (f'उत्तर: कल्पना क्षेत्राच्या वरच्या कडेपलीकडे, {fn(a10[1])} च्या वर, चुकते. पण एक close वर गेला म्हणजे लगेच ब्रेक नाही: खरा ब्रेक म्हणजे क्षेत्रापलीकडे close आणि पलीकडे स्विंग बनणे. '
    'एक close पलीकडे जाऊन भाव परत आत आला तर तो false break; त्यावर exit नाही. spread मध्ये वरचा call विकत घेतल्याने जोखीम मर्यादित राहते. strike कसा निवडायचा, म्हणजे invalidation पलीकडे आणि पुरेशा σ-अंतरावर, हे प्रकरण 26 मध्ये. '
    'बाहेर पडण्याचे आकडे dashboard settings आहेत. या चार्टनंतरचा निकाल आपल्या डेटात नाही; हा फक्त योजनेचा सराव आहे.')

# ---- result bands (default A) ----
s = sl(R, 'R00'); s['subtitle_mr'] = f'गुण-पातळ्या: {OURS} · स्वतःशी प्रामाणिक राहा'
c = blk(s, 'cards')['items']
c[0]['body'] = 'संकल्पना पक्क्या: आधी पेपर ट्रेडिंग आणि जर्नल; edge आहे का ते PAPER scorecard वरून.'
c[3]['body'] = 'खरे पैसे लावण्यापूर्वी जोखीम नियम लिहून ठेवा. प्रकरण 26 चे 5 पैकी 5 नसतील तर ते प्रकरण पुन्हा.'
s['speaker_notes_mr'] = s['speaker_notes_mr'].replace('ही पातळी संदर्भासाठी आहे;', 'या पातळ्या या कोर्सची गुणपद्धत आहेत, बाजाराचा नियम नाही;').replace('पुढची पायरी म्हणजे काही आठवडे पेपर ट्रेडिंग आणि प्रत्येक ट्रेडचे जर्नल.', 'पुढची पायरी म्हणजे पेपर ट्रेडिंग आणि प्रत्येक ट्रेडचे जर्नल; edge आहे की नाही हे PAPER scorecard दाखवते.')

s = sl(R, 'S99'); it = blk(s, 'bullets')['items']; it[0] = star(it[0]); it[1] = star(it[1])
it[2] = 'आकडे फक्त dashboard settings मध्ये (lots, SL, target, exits); NIFTY लॉट 65'
it.append(TAGLINE)
F['glossary_terms'] = n_terms; F['glossary_topics'] = NG
json.dump(F, open(D + 'charts/facts_v2.json', 'w'), indent=1, default=str)
save(R, D + 'content.json')
print('ok', n_terms, len(SL))
