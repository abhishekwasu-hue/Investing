"""Creates diagrams_hi/ and diagrams_en/ from the Marathi SVGs by translating each text line.
usage: python3 tools/diagram_i18n.py  (run after tools/make_diagrams.py)"""
import os, re, html
B = os.path.join(os.path.dirname(__file__), "..")
T = {  # Marathi line: (Hindi, English)
"१. शाप": ("१. शाप", "1. The curse"), "कहोडांचा शाप:": ("कहोड का शाप:", "Kahoda's curse:"), "आठ ठिकाणी वाकडा": ("आठ जगह से टेढ़ा", "crooked in eight places"),
"२. पराभव": ("२. पराजय", "2. Defeat"), "कहोड बंदीकडून": ("कहोड बंदी से", "Kahoda loses"), "वादात हरले": ("शास्त्रार्थ में हारे", "to Vandin in debate"),
"३. सत्य उघड": ("३. सत्य का पता", "3. Truth revealed"), "बाराव्या वर्षी": ("बारहवें वर्ष में", "In his twelfth year"), "आईने सांगितले": ("माँ ने बताया", "his mother tells him"),
"४. यज्ञमंडप": ("४. यज्ञमंडप", "4. The yajna"), "द्वारपाल व जनकाची": ("द्वारपाल और जनक की", "Passes the tests of"), "परीक्षा जिंकली": ("परीक्षा जीती", "warder and Janaka"),
"५. बंदीशी वाद": ("५. बंदी से वाद", "5. The debate"), "तेराव्या संख्येवर": ("तेरहवीं संख्या पर", "At number thirteen"), "बंदी निरुत्तर": ("बंदी निरुत्तर", "Vandin falls silent"),
"६. समंगा स्नान": ("६. समंगा स्नान", "6. Samanga"), "वडील परत आले;": ("पिता लौट आए;", "Father returns;"), "अवयव सरळ झाले": ("अंग सीधे हो गए", "his limbs straighten"),
"स्रोत: महाभारत, वनपर्व, अध्याय १३२–१३४": ("स्रोत: महाभारत, वनपर्व, अध्याय १३२–१३४", "Source: Mahabharata, Vana Parva, sections 132–134"),
"अष्टावक्र कथेचा प्रवाह": ("अष्टावक्र कथा का प्रवाह", "The story of Ashtavakra"),
"अष्टावक्र (गुरू)": ("अष्टावक्र (गुरु)", "Ashtavakra"), "जनक (शिष्य)": ("जनक (शिष्य)", "Janaka"),
"एकूण २९८ श्लोक • १.१ हा जनकाचा प्रश्न": ("कुल २९८ श्लोक • १.१ जनक का प्रश्न है", "298 verses in all • 1.1 is Janaka's question"),
"प्रकरणवार श्लोकसंख्या आणि वक्ता": ("अध्यायवार श्लोक संख्या और वक्ता", "Verses per chapter and speaker"),
"जिज्ञासा": ("जिज्ञासा", "Enquiry"), "१.१: तीन प्रश्न": ("१.१: तीन प्रश्न", "1.1: three questions"), "उपदेश": ("उपदेश", "Teaching"),
"प्रकरण १: तू साक्षी आहेस": ("अध्याय १: तुम साक्षी हो", "Ch. 1: you are the witness"), "अनुभव": ("अनुभव", "Experience"),
"प्रकरण २: अहो, मी निरंजन!": ("अध्याय २: अहो, मैं निरंजन!", "Ch. 2: Wonderful, I am stainless!"), "परीक्षा": ("परीक्षा", "Test"),
"प्रकरण ३: अजून आसक्ती का?": ("अध्याय ३: अब भी आसक्ति क्यों?", "Ch. 3: why still attached?"), "स्थिरता": ("स्थिरता", "Steadiness"),
"प्रकरणे ४–१७: सखोल विवेचन": ("अध्याय ४–१७: गहन विवेचन", "Ch. 4–17: deeper teaching"), "शांती": ("शांति", "Peace"),
"प्रकरण १८: शांतीचे शंभर श्लोक": ("अध्याय १८: शांति के सौ श्लोक", "Ch. 18: a hundred verses on peace"), "जीवनमुक्ती": ("जीवन्मुक्ति", "Liberation"),
"प्रकरणे १९–२०: काहीच उठत नाही": ("अध्याय १९–२०: कुछ भी नहीं उठता", "Ch. 19–20: nothing arises"),
"जिज्ञासेपासून जीवनमुक्तीपर्यंत": ("जिज्ञासा से जीवन्मुक्ति तक", "From enquiry to liberation"),
"शरीर": ("शरीर", "Body"), "विचार": ("विचार", "Thoughts"), "भावना": ("भावनाएँ", "Feelings"), "इंद्रिये व": ("इंद्रियाँ और", "Senses and"), "अनुभव ": ("अनुभव", "experiences"),
"पंचमहाभूते (१.३)": ("पंचमहाभूत (१.३)", "5 elements (1.3)"), "साक्षी": ("साक्षी", "Witness"), "(मी: चैतन्य)": ("(मैं: चैतन्य)", "(I: awareness)"),
"दिसणारे सर्व बदलते; पाहणारा बदलत नाही.": ("जो दिखता है वह बदलता है; देखने वाला नहीं बदलता।", "All that is seen changes; the seer does not."),
"\"तू सर्वांचा एकमेव द्रष्टा आहेस\" (१.७)": ("\"तुम सबके एकमात्र द्रष्टा हो\" (१.७)", "\"You are the one seer of all\" (1.7)"),
"साक्षी: पाहणारा आणि दिसणारे": ("साक्षी: देखने वाला और दृश्य", "The witness: the seer and the seen"),
"अंधुक प्रकाश = अज्ञान": ("धुंधला प्रकाश = अज्ञान", "Dim light = ignorance"), "दिसतो साप → भीती, धडधड": ("साँप दिखता है → भय, धड़कन", "A snake appears → fear, racing heart"),
"दिवा लावला": ("दीया जलाया", "A lamp is lit"), "प्रकाश = ज्ञान": ("प्रकाश = ज्ञान", "Light = knowledge"),
"दिसते फक्त दोरी → भीती नाहीशी": ("केवल रस्सी दिखती है → भय गायब", "Only a rope is seen → fear gone"),
"साप कधीच नव्हता; फक्त प्रकाश हवा होता (१.१०, २.७)": ("साँप कभी था ही नहीं; केवल प्रकाश चाहिए था (१.१०, २.७)", "There never was a snake; only light was needed (1.10, 2.7)"),
"दोरी आणि साप: अध्यासाचे चित्र": ("रस्सी और साँप: अध्यास का चित्र", "Rope and snake: how superimposition works"),
"वारा = मन (चित्तवात)": ("हवा = मन (चित्तवात)", "Wind = the mind"), "वारा उठला → लाटा (२.२३)": ("हवा उठी → लहरें (२.२३)", "Wind rises → waves (2.23)"),
"वारा शांत झाला →": ("हवा शांत हुई →", "Wind falls still →"), "जगरूपी जहाज नष्ट (२.२४)": ("जगत-रूपी जहाज नष्ट (२.२४)", "world-ship perishes (2.24)"),
"सागर = मी (अनंत चैतन्य)": ("सागर = मैं (अनंत चैतन्य)", "Ocean = I (infinite awareness)"), "वाढत नाही, घटत नाही (७.२)": ("न बढ़ता है, न घटता है (७.२)", "neither grows nor shrinks (7.2)"),
"लाटा, फेस, बुडबुडे = विश्व व जीव": ("लहरें, झाग, बुलबुले = विश्व और जीव", "Waves, foam, bubbles = world and beings"),
"पाण्याहून वेगळे नाहीत (२.४)": ("पानी से अलग नहीं (२.४)", "not different from water (2.4)"), "सागर आणि लाटा": ("सागर और लहरें", "The ocean and the waves"),
"महाकाश (अनंत)": ("महाकाश (अनंत)", "Infinite space"), "घटाकाश": ("घटाकाश", "Pot-space"), "घडा बनला:": ("घड़ा बना:", "Pot made:"),
"आकाश निर्माण झाले नाही": ("आकाश पैदा नहीं हुआ", "space was not created"), "घडा फुटला:": ("घड़ा टूटा:", "Pot broken:"), "आकाश नष्ट झाले नाही": ("आकाश नष्ट नहीं हुआ", "space was not destroyed"),
"धूर आकाशाला चिकटत नाही (४.३)": ("धुआँ आकाश को नहीं छूता (४.३)", "Smoke does not stain the sky (4.3)"),
"\"मी आकाशासारखा अनंत; जग घटासारखे\" (६.१)": ("\"मैं आकाश जैसा अनंत; जगत घड़े जैसा\" (६.१)", "\"I am infinite like space; the world is like a pot\" (6.1)"),
"आकाश आणि घट": ("आकाश और घट", "Space and the pot"), "चित्त (मन)": ("चित्त (मन)", "The mind"),
"इच्छा • शोक": ("इच्छा • शोक", "Desire • grief"), "पकडणे • सोडणे": ("पकड़ना • छोड़ना", "Grasping • rejecting"), "हर्ष • क्रोध": ("हर्ष • क्रोध", "Delight • anger"),
"दृश्यांत आसक्ती": ("दृश्यों में आसक्ति", "Attached to the seen"), "(८.१, ८.३)": ("(८.१, ८.३)", "(8.1, 8.3)"),
"इच्छा नाही • शोक नाही": ("इच्छा नहीं • शोक नहीं", "No desire • no grief"), "पकडणे-सोडणे नाही": ("पकड़ना-छोड़ना नहीं", "No grasping or rejecting"),
"सर्व दृश्यांत": ("सभी दृश्यों में", "Unattached to"), "अनासक्ती": ("अनासक्ति", "all that is seen"), "(८.२, ८.३)": ("(८.२, ८.३)", "(8.2, 8.3)"),
"बंध": ("बंधन", "Bondage"), "मोक्ष": ("मोक्ष", "Liberation"),
"\"मी\" आहे → बंधन": ("\"मैं\" है → बंधन", "\"I\" present → bondage"), "\"मी\" नाही → मोक्ष (८.४)": ("\"मैं\" नहीं → मोक्ष (८.४)", "\"I\" absent → liberation (8.4)"),
"बंध आणि मोक्ष": ("बंधन और मोक्ष", "Bondage and liberation"), "अध्यास": ("अध्यास", "Superimposition"), "दोरी-साप": ("रस्सी-साँप", "rope and snake"),
"सागर-तरंग": ("सागर-तरंग", "Ocean and waves"), "एकत्व": ("एकत्व", "oneness"), "आकाश-घट": ("आकाश-घट", "Space and pot"), "अलिप्तता": ("निर्लिप्तता", "untouched"),
"वासना": ("वासना", "Desires"), "संसाराचे मूळ": ("संसार की जड़", "root of samsara"), "कर्तृत्वाभिमान": ("कर्तापन का अभिमान", "Doership"), "काळा नाग": ("काला नाग", "the black cobra"),
"बंध-मोक्ष": ("बंधन-मोक्ष", "Bondage-freedom"), "मनाची स्थिती": ("मन की स्थिति", "states of mind"), "मती तशी गती": ("जैसी मति वैसी गति", "Thought = fate"), "(१.११)": ("(१.११)", "(1.11)"),
"आत्मा": ("आत्मा", "The Self"), "साक्षी चैतन्य": ("साक्षी चैतन्य", "witness-awareness"), "मुख्य संकल्पनांचा नकाशा": ("मुख्य अवधारणाओं का नक्शा", "Map of the key ideas"),
"आग": ("आग", "Fire"), "पूर": ("बाढ़", "Flood"), "प्रेम, युद्ध, रडणे, हसणे": ("प्रेम, युद्ध, रोना, हँसना", "Love, war, tears, laughter"),
"पडद्यावर आग लागली तरी पडदा जळत नाही;": ("परदे पर आग लगे, तब भी परदा नहीं जलता;", "Fire on the screen does not burn the screen;"),
"पूर आला तरी पडदा भिजत नाही.": ("बाढ़ आए, तब भी परदा नहीं भीगता।", "a flood on it does not wet it."),
"पडदा = साक्षी चैतन्य (मी)": ("परदा = साक्षी चैतन्य (मैं)", "Screen = witness-awareness (I)"), "चित्रे = विचार, भावना, घटना": ("चित्र = विचार, भावनाएँ, घटनाएँ", "Pictures = thoughts, feelings, events"),
"चित्रपटाचा पडदा: साक्षीचे सोपे उदाहरण": ("सिनेमा का परदा: साक्षी का सरल उदाहरण", "The cinema screen: a simple picture of the witness"),
"स्वप्न": ("स्वप्न", "Dream"), "वाघ पाठलाग करतो": ("बाघ पीछा करता है", "A tiger gives chase"), "भीती, धाव": ("डर, भागना", "fear, running"), "स्वप्नातला \"मी\"": ("स्वप्न का \"मैं\"", "the dream \"I\""),
"जाग आली": ("नींद खुली", "Waking up"), "वाघ नव्हताच": ("बाघ था ही नहीं", "There was no tiger"), "भीती गेली": ("डर गया", "fear is gone"), "पाहणारा तोच होता": ("देखने वाला वही था", "the seer was the same"),
"स्वप्न पाहणारा स्वप्नातील घटनांनी बदलत नाही.": ("स्वप्न देखने वाला स्वप्न की घटनाओं से नहीं बदलता।", "The dreamer is not changed by what happens in the dream."),
"\"बोध उदय होताच भ्रम स्वप्नासारखा होतो\" (१८.१)": ("\"बोध के उदय से भ्रम स्वप्न-सा हो जाता है\" (१८.१)", "\"When awareness dawns, illusion becomes like a dream\" (18.1)"),
"स्वप्न आणि जाग": ("स्वप्न और जागना", "Dream and waking"),
}
DEV = str.maketrans("०१२३४५६७८९", "0123456789")
for li, lang in ((0, "hi"), (1, "en")):
    out = os.path.join(B, f"diagrams_{lang}"); os.makedirs(out, exist_ok=True); miss = set()
    for f in os.listdir(os.path.join(B, "diagrams")):
        s = open(os.path.join(B, "diagrams", f)).read()
        def rep(m):
            raw = html.unescape(m.group(2)).strip()
            if raw in T: new = T[raw][li]
            elif raw.startswith("प्रकरण ") and len(raw) <= 12: new = ("अ. " if lang == "hi" else "Ch. ") + raw[7:]
            elif not re.search(r"[ऀ-ॿ]", raw) or re.fullmatch(r"[०-९]+", raw): new = raw
            else: miss.add(raw); new = raw
            if lang == "en": new = new.translate(DEV)
            return m.group(1) + html.escape(new, quote=False) + m.group(3)
        s = re.sub(r"(<text[^>]*>)([^<]*)(</text>)", rep, s)
        open(os.path.join(out, f), "w").write(s)
    print(lang, "untranslated:", sorted(miss))
