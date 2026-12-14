"""Generates the explanatory SVG diagrams for the Marathi Ashtavakra Gita book."""
import os
OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams")
F = "Noto Sans Devanagari, sans-serif"
C = dict(saffron="#E8772E", navy="#1B2A4A", royal="#2F5DBA", green="#1E8E5A", purple="#6B3FA0", gold="#D9A400", rose="#C2416B", sky="#DCEBFA", sea="#2B7BB9", light="#FFF6E9", grey="#5B6475")

def svg(w, h, body, title=""):
    t = f'<text x="{w/2}" y="34" text-anchor="middle" font-family="{F}" font-size="24" font-weight="700" fill="{C["navy"]}">{title}</text>' if title else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="#FFFFFF"/>{t}{body}</svg>'

def box(x, y, w, h, fill, text, color="#FFFFFF", size=20, rx=14, bold=True, stroke="none"):
    lines = text.split("\n"); n = len(lines); lh = size * 1.35
    ty = y + h / 2 - (n - 1) * lh / 2 + size * 0.35
    t = "".join(f'<text x="{x+w/2}" y="{ty+i*lh}" text-anchor="middle" font-family="{F}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{l}</text>' for i, l in enumerate(lines))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>' + t

def arrow(x1, y1, x2, y2, color=None, w=3):
    color = color or C["grey"]
    return (f'<defs><marker id="a{abs(hash((x1,y1,x2,y2)))}" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker></defs>'
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" marker-end="url(#a{abs(hash((x1,y1,x2,y2)))})"/>')

def text(x, y, s, size=18, color=None, anchor="middle", bold=False):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{F}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color or C["navy"]}">{s}</text>'

def save(name, s):
    open(os.path.join(OUT, name), "w").write(s)


W=800
# 1 katha flow: two rows of three
steps = [("१. शाप", "कहोडांचा शाप:\nआठ ठिकाणी वाकडा", C["rose"]),
         ("२. पराभव", "कहोड बंदीकडून\nवादात हरले", C["purple"]),
         ("३. सत्य उघड", "बाराव्या वर्षी\nआईने सांगितले", C["royal"]),
         ("४. यज्ञमंडप", "द्वारपाल व जनकाची\nपरीक्षा जिंकली", C["green"]),
         ("५. बंदीशी वाद", "तेराव्या संख्येवर\nबंदी निरुत्तर", C["saffron"]),
         ("६. समंगा स्नान", "वडील परत आले;\nअवयव सरळ झाले", C["gold"])]
b = ""
for i, (h, d, col) in enumerate(steps):
    r, c = divmod(i, 3); x = 20 + c * 265; y = 70 + r * 230
    b += box(x, y, 235, 66, col, h, size=26) + box(x, y + 76, 235, 110, "#F4F6FA", d, color=C["navy"], size=22, bold=False)
    if c < 2: b += arrow(x + 235, y + 33, x + 265, y + 33)
b += arrow(720, 256, 80, 300, C["grey"]) if False else ""
b += text(400, 545, "स्रोत: महाभारत, वनपर्व, अध्याय १३२–१३४", 20, C["grey"])
save("katha-flow.svg", svg(W, 570, b, "अष्टावक्र कथेचा प्रवाह"))

# 2 chapter map: horizontal bars
counts = [20, 25, 14, 6, 4, 4, 5, 4, 8, 8, 8, 8, 7, 4, 20, 11, 20, 100, 8, 14]
janaka = {2, 7, 12, 13, 14, 19, 20}
dn = "०१२३४५६७८९"; dev = lambda n: "".join(dn[int(c)] for c in str(n))
b = ""
for i, c in enumerate(counts):
    ch = i + 1; y = 110 + i * 38; w = c * 5.6
    col = C["green"] if ch in janaka else C["saffron"]
    b += text(70, y + 24, "प्रकरण " + dev(ch), 20, anchor="end") + f'<rect x="85" y="{y}" width="{w}" height="30" rx="6" fill="{col}"/>' + text(95 + w, y + 23, dev(c), 20, C["navy"], anchor="start", bold=True)
b += f'<rect x="420" y="60" width="26" height="26" rx="5" fill="{C["saffron"]}"/>' + text(456, 81, "अष्टावक्र (गुरू)", 22, anchor="start")
b += f'<rect x="600" y="60" width="26" height="26" rx="5" fill="{C["green"]}"/>' + text(636, 81, "जनक (शिष्य)", 22, anchor="start")
b += text(400, 900, "एकूण २९८ श्लोक • १.१ हा जनकाचा प्रश्न", 20, C["grey"])
save("chapter-map.svg", svg(W, 920, b, "प्रकरणवार श्लोकसंख्या आणि वक्ता"))

# 3 journey: vertical steps
st = [("जिज्ञासा", "१.१: तीन प्रश्न", C["royal"]), ("उपदेश", "प्रकरण १: तू साक्षी आहेस", C["saffron"]), ("अनुभव", "प्रकरण २: अहो, मी निरंजन!", C["green"]),
      ("परीक्षा", "प्रकरण ३: अजून आसक्ती का?", C["rose"]), ("स्थिरता", "प्रकरणे ४–१७: सखोल विवेचन", C["purple"]), ("शांती", "प्रकरण १८: शांतीचे शंभर श्लोक", C["gold"]), ("जीवनमुक्ती", "प्रकरणे १९–२०: काहीच उठत नाही", C["navy"])]
b = ""
for i, (h, r, col) in enumerate(st):
    y = 70 + i * 105; x = 40 + i * 30
    b += box(x, y, 210, 76, col, h, size=28) + text(x + 230, y + 48, r, 23, C["navy"], anchor="start")
    if i < 6: b += arrow(x + 105, y + 76, x + 135, y + 105)
save("journey.svg", svg(W, 830, b, "जिज्ञासेपासून जीवनमुक्तीपर्यंत"))

# 4 sakshi
b = ""
items = [("शरीर", 150, 150, C["rose"]), ("विचार", 650, 150, C["royal"]), ("भावना", 150, 450, C["purple"]), ("इंद्रिये व\nअनुभव", 650, 450, C["green"]), ("पंचमहाभूते (१.३)", 400, 580, C["saffron"])]
for t_, x, y, col in items:
    b += f'<line x1="400" y1="300" x2="{x}" y2="{y}" stroke="{C["gold"]}" stroke-width="4" stroke-dasharray="10 7"/>'
for t_, x, y, col in items:
    b += box(x - 120, y - 48, 240, 96, col, t_, size=26)
b += f'<circle cx="400" cy="300" r="92" fill="{C["gold"]}"/>' + text(400, 292, "साक्षी", 34, "#FFFFFF", bold=True) + text(400, 330, "(मी: चैतन्य)", 22, "#FFFFFF")
b += text(400, 680, "दिसणारे सर्व बदलते; पाहणारा बदलत नाही.", 24, C["navy"], bold=True) + text(400, 715, "\"तू सर्वांचा एकमेव द्रष्टा आहेस\" (१.७)", 22, C["royal"])
save("sakshi.svg", svg(W, 740, b, "साक्षी: पाहणारा आणि दिसणारे"))

# 5 rajju-sarpa
def rope(x, y, col, s=1):
    return (f'<path d="M{x},{y} C{x+50},{y-45} {x+100},{y+45} {x+150},{y} S{x+250},{y-35} {x+290},{y}" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>')
b = f'<rect x="30" y="60" width="740" height="280" rx="18" fill="#2A2F45"/>' + text(400, 100, "अंधुक प्रकाश = अज्ञान", 26, "#FFD9A0", bold=True)
b += rope(255, 200, "#8A6A33") + f'<circle cx="548" cy="198" r="15" fill="#8A6A33"/><circle cx="553" cy="194" r="4" fill="#FF4040"/>'
b += text(400, 300, "दिसतो साप → भीती, धडधड", 26, "#FFB3B3", bold=True)
b += arrow(400, 345, 400, 385, C["gold"], 6) + text(470, 372, "दिवा लावला", 22, C["gold"], anchor="start", bold=True)
b += f'<rect x="30" y="390" width="740" height="280" rx="18" fill="#FFF3C9"/>' + text(400, 430, "प्रकाश = ज्ञान", 26, C["navy"], bold=True)
b += f'<circle cx="710" cy="440" r="26" fill="{C["gold"]}"/>' + rope(255, 530, "#B08850")
b += text(400, 630, "दिसते फक्त दोरी → भीती नाहीशी", 26, C["green"], bold=True)
b += text(400, 715, "साप कधीच नव्हता; फक्त प्रकाश हवा होता (१.१०, २.७)", 23, C["navy"], bold=True)
save("rajju-sarpa.svg", svg(W, 740, b, "दोरी आणि साप: अध्यासाचे चित्र"))

# 6 ocean
b = box(30, 60, 340, 90, C["purple"], "वारा = मन (चित्तवात)\nवारा उठला → लाटा (२.२३)", size=22) + box(430, 60, 340, 90, C["green"], "वारा शांत झाला →\nजगरूपी जहाज नष्ट (२.२४)", size=22)
b += arrow(200, 150, 260, 230, C["purple"], 4)
b += f'<rect x="30" y="250" width="740" height="300" rx="14" fill="{C["sea"]}"/>'
for i in range(7):
    x = 40 + i * 105; hgt = [45, 80, 35, 95, 55, 85, 40][i]
    b += f'<path d="M{x},250 Q{x+26},{250-hgt} {x+52},250 Q{x+76},{250-hgt*0.6} {x+100},250 Z" fill="#5FA8DD"/>'
b += text(400, 350, "सागर = मी (अनंत चैतन्य)", 30, "#FFFFFF", bold=True) + text(400, 390, "वाढत नाही, घटत नाही (७.२)", 24, "#E6F2FF")
b += text(400, 460, "लाटा, फेस, बुडबुडे = विश्व व जीव", 26, "#FFFFFF", bold=True) + text(400, 500, "पाण्याहून वेगळे नाहीत (२.४)", 24, "#E6F2FF")
save("sagar-tarang.svg", svg(W, 580, b, "सागर आणि लाटा"))

# 7 akash-ghat
b = f'<rect x="30" y="60" width="740" height="560" rx="18" fill="{C["sky"]}"/>' + text(400, 105, "महाकाश (अनंत)", 28, C["royal"], bold=True)
def pot(x, y, broken=False):
    if broken:
        return f'<path d="M{x-90},{y+120} L{x-30},{y+80} L{x},{y+130} Z" fill="#C9772F"/><path d="M{x+10},{y+120} L{x+80},{y+95} L{x+70},{y+140} Z" fill="#A85F22"/><path d="M{x-45},{y+145} L{x+45},{y+145} L{x},{y+115} Z" fill="#C9772F"/>'
    return f'<path d="M{x-70},{y} Q{x-115},{y+80} {x-60},{y+140} L{x+60},{y+140} Q{x+115},{y+80} {x+70},{y} Z" fill="#C9772F"/><rect x="{x-50}" y="{y-22}" width="100" height="26" rx="6" fill="#A85F22"/>'
b += pot(200, 170) + text(200, 255, "घटाकाश", 24, "#FFFFFF", bold=True) + text(200, 355, "घडा बनला:", 22) + text(200, 385, "आकाश निर्माण झाले नाही", 22)
b += pot(600, 170, True) + text(600, 355, "घडा फुटला:", 22) + text(600, 385, "आकाश नष्ट झाले नाही", 22)
b += f'<path d="M330,470 q25,-35 50,0 t50,0 t50,0" stroke="#888" stroke-width="12" fill="none" opacity="0.6"/>' + text(400, 530, "धूर आकाशाला चिकटत नाही (४.३)", 24, C["grey"], bold=True)
b += text(400, 580, "\"मी आकाशासारखा अनंत; जग घटासारखे\" (६.१)", 24, C["navy"], bold=True)
save("akash-ghat.svg", svg(W, 640, b, "आकाश आणि घट"))

# 8 bandh-moksh
b = box(250, 60, 300, 80, C["navy"], "चित्त (मन)", size=30)
b += arrow(320, 140, 210, 200, C["rose"], 5) + arrow(480, 140, 590, 200, C["green"], 5)
b += box(20, 200, 370, 250, "#FCE4EA", "इच्छा • शोक\nपकडणे • सोडणे\nहर्ष • क्रोध\nदृश्यांत आसक्ती\n(८.१, ८.३)", color=C["rose"], size=24, stroke=C["rose"])
b += box(410, 200, 370, 250, "#E3F5EC", "इच्छा नाही • शोक नाही\nपकडणे-सोडणे नाही\nसर्व दृश्यांत\nअनासक्ती\n(८.२, ८.३)", color=C["green"], size=24, stroke=C["green"])
b += box(80, 470, 250, 70, C["rose"], "बंध", size=32) + box(470, 470, 250, 70, C["green"], "मोक्ष", size=32)
b += box(40, 570, 720, 110, C["gold"], "\"मी\" आहे → बंधन\n\"मी\" नाही → मोक्ष (८.४)", color=C["navy"], size=28)
save("bandh-moksh.svg", svg(W, 700, b, "बंध आणि मोक्ष"))

# 9 concept map
nodes = [("अध्यास\nदोरी-साप", 150, 150, C["royal"]), ("सागर-तरंग\nएकत्व", 650, 150, C["sea"]), ("आकाश-घट\nअलिप्तता", 120, 400, C["purple"]),
         ("वासना\nसंसाराचे मूळ", 680, 400, C["rose"]), ("कर्तृत्वाभिमान\nकाळा नाग", 170, 640, C["saffron"]), ("बंध-मोक्ष\nमनाची स्थिती", 630, 640, C["green"]), ("मती तशी गती\n(१.११)", 400, 720, C["navy"])]
b = ""
for t_, x, y, col in nodes: b += f'<line x1="400" y1="400" x2="{x}" y2="{y}" stroke="#C9CED8" stroke-width="4"/>'
for t_, x, y, col in nodes: b += box(x - 120, y - 52, 240, 104, col, t_, size=24)
b += f'<circle cx="400" cy="400" r="105" fill="{C["gold"]}"/>' + text(400, 392, "आत्मा", 36, "#FFFFFF", bold=True) + text(400, 432, "साक्षी चैतन्य", 22, "#FFFFFF")
save("concept-map.svg", svg(W, 800, b, "मुख्य संकल्पनांचा नकाशा"))
print("ok")

# 10 cinema screen
b = f'<rect x="60" y="70" width="680" height="380" rx="10" fill="#FFFFFF" stroke="{C["navy"]}" stroke-width="8"/>'
b += f'<rect x="90" y="100" width="300" height="150" rx="8" fill="#FFB3A7"/>' + text(240, 185, "आग", 30, "#8A1F00", bold=True)
b += f'<rect x="410" y="100" width="300" height="150" rx="8" fill="#9FD3F5"/>' + text(560, 185, "पूर", 30, "#004A80", bold=True)
b += f'<rect x="90" y="270" width="620" height="150" rx="8" fill="#FFE8A3"/>' + text(400, 345, "प्रेम, युद्ध, रडणे, हसणे", 28, "#7A4A00", bold=True)
b += text(400, 495, "पडद्यावर आग लागली तरी पडदा जळत नाही;", 26, C["navy"], bold=True)
b += text(400, 535, "पूर आला तरी पडदा भिजत नाही.", 26, C["navy"], bold=True)
b += box(80, 570, 640, 90, C["gold"], "पडदा = साक्षी चैतन्य (मी)\nचित्रे = विचार, भावना, घटना", color=C["navy"], size=25)
save("cinema.svg", svg(W, 690, b, "चित्रपटाचा पडदा: साक्षीचे सोपे उदाहरण"))

# 11 dream
b = box(40, 70, 330, 300, "#2A2F45", "स्वप्न\n\nवाघ पाठलाग करतो\nभीती, धाव\nस्वप्नातला \"मी\"", color="#FFD9A0", size=24)
b += arrow(370, 220, 430, 220, C["gold"], 6)
b += box(430, 70, 330, 300, "#FFF3C9", "जाग आली\n\nवाघ नव्हताच\nभीती गेली\nपाहणारा तोच होता", color=C["navy"], size=24)
b += text(400, 420, "स्वप्न पाहणारा स्वप्नातील घटनांनी बदलत नाही.", 25, C["navy"], bold=True)
b += text(400, 460, "\"बोध उदय होताच भ्रम स्वप्नासारखा होतो\" (१८.१)", 23, C["royal"])
save("dream.svg", svg(W, 490, b, "स्वप्न आणि जाग"))
print("ok2")
