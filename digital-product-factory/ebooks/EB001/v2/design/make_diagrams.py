"""Generates the EB001 V2 diagram SVG sources (editable). Palette: navy, royal, emerald, purple, orange, gold, red, grey.
Charts use only figures read from primary sources; diagrams are conceptual."""
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "diagrams"; OUT.mkdir(parents=True, exist_ok=True)
C = dict(navy="#1B2A4A", royal="#2F5DBA", emerald="#1E8E5A", purple="#6B3FA0", orange="#E8772E", gold="#D9A400", red="#B3261E", grey="#F2F4F7", ink="#1E2433", mid="#4A5366")
TINT = dict(royal="#E8EFFB", emerald="#E7F5EE", purple="#F1EBFA", orange="#FDF0E6", gold="#FFF6DA", red="#FBE9E7", navy="#E6EAF2", grey="#F2F4F7")
def svg(name, w, h, body, title):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">\n<rect width="{w}" height="{h}" fill="#FFFFFF"/>\n<title>{title}</title>\n<style>text{{font-family:Arial,Helvetica,sans-serif;fill:{C["ink"]}}} .t{{font-size:15px;font-weight:700;fill:{C["navy"]}}} .s{{font-size:12px;fill:{C["mid"]}}} .b{{font-size:13px;font-weight:700}}</style>\n{body}\n</svg>\n'
    (OUT / f"{name}.svg").write_text(s); return name
def box(x, y, w, h, color, title, sub=""):
    t = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{TINT[color]}" stroke="{C[color]}" stroke-width="2"/>'
    tl = title.split("|")
    for j, tline in enumerate(tl):
        t += f'<text x="{x+w/2}" y="{y+22+j*16}" text-anchor="middle" class="b" fill="{C[color]}">{tline}</text>'
    if sub:
        for i, line in enumerate(sub.split("|")):
            t += f'<text x="{x+w/2}" y="{y+40+(len(tl)-1)*16+i*15}" text-anchor="middle" class="s">{line}</text>'
    return t
def arrow(x1, y1, x2, y2, color="mid"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{C[color] if color in C else color}" stroke-width="2" marker-end="url(#a)"/>'
DEFS = '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#4A5366"/></marker></defs>'
def head(t, sub): return f'<text x="20" y="32" class="t">{t}</text><text x="20" y="52" class="s">{sub}</text>'

# 1 Readiness: four factors -> sweet spot
b = DEFS + head("Where a first AI task fits", "Score each task 1–5 on four factors (Chapter 2)")
cols = [("royal","Time spent","Frequent, hours a week"),("emerald","Repeatability","Same structure each time"),("orange","Error cost","Low: harm is easy to fix"),("purple","Data sensitivity","Low: public information")]
for i,(c,t,s) in enumerate(cols): b += box(20+i*190, 80, 170, 80, c, t, s)
b += box(200, 215, 400, 90, "gold", "Best first task", "High time + high repeatability|Low error cost + low data sensitivity")
for i in range(4): b += arrow(105+i*190, 162, 300+ (i-1.5)*60 if False else 400, 213, "mid") if False else ""
b += f'<path d="M105 165 L400 212 M295 165 L400 212 M485 165 L400 212 M675 165 L400 212" stroke="{C["mid"]}" stroke-width="1.5" fill="none" stroke-dasharray="4 3"/>'
b += f'<text x="20" y="335" class="s">Tasks high on error cost or data sensitivity still have a place, but they need stricter review and should not be the first use.</text>'
svg("01-readiness-factors", 800, 360, b, "Readiness: four factors and the best first task")

# 2 Tool categories decision flow
b = DEFS + head("Choosing an AI tool category", "Answer four questions (Chapter 3)")
qs = [("royal","1. What task?","One sentence|from Chapter 2"),("purple","2. Which data?","Public, internal,|personal, sensitive"),("emerald","3. Who uses it?","One owner, a team,|or customers"),("orange","4. Connects to?","Email, sheet, accounts,|shop, or nothing")]
for i,(c,t,s) in enumerate(qs): b += box(20+i*195, 80, 180, 78, c, t, s)
cats = [("General chat|assistant","drafting, summaries"),("AI inside existing|software","summaries in tools"),("Customer chat or|helpdesk AI","answers from facts"),("Automation|platform","apps + AI step"),("Specialist tool","accounts, design,|invoicing")]
for i,(t,s) in enumerate(cats): b += box(20+i*156, 210, 146, 78, "navy", t, s)
b += f'<path d="M400 160 L400 185 L100 185 L100 208 M400 160 L400 185 L330 185 L330 208 M400 160 L400 185 L570 185 L570 208" stroke="{C["mid"]}" stroke-width="1.5" fill="none"/>'
b += f'<text x="20" y="330" class="s">The answers narrow the field. Check the vendor\'s data terms and current price on the day you decide.</text>'
svg("02-tool-selection", 800, 350, b, "Tool selection by four questions and five categories")

# 3 Prompt structure
b = DEFS + head("The five-part prompt", "Context and constraints matter most (Chapter 4)")
parts = [("royal","Role","Who the tool acts as"),("emerald","Context","Facts it needs"),("navy","Task","The exact job"),("red","Constraints","Limits and rules"),("purple","Format","How output looks")]
for i,(c,t,s) in enumerate(parts): b += box(20+i*156, 80, 146, 84, c, t, s)
b += box(20, 200, 760, 110, "gold", "Example (hypothetical shop)", "Role: customer-service assistant for a hardware shop.|Context: opening hours 9–6, returns within 14 days with receipt.|Task: reply to the message below. Constraints: under 120 words; do not promise refunds.|Format: plain email with greeting and sign-off.")
svg("03-prompt-structure", 800, 330, b, "Five-part prompt structure with an example")

# 4 Draft-check-decide cycle
b = DEFS + head("Draft, check, decide", "Every AI task in this book (Chapter 1)")
steps = [("royal","Draft","AI writes a first version"),("orange","Check","Person checks facts and claims"),("emerald","Decide","Person approves, edits or stops")]
for i,(c,t,s) in enumerate(steps): b += box(30+i*260, 100, 220, 90, c, t, s)
b += arrow(252, 145, 286, 145, "mid") + arrow(512, 145, 546, 145, "mid")
b += f'<path d="M660 192 L660 230 L140 230 L140 196" stroke="{C["red"]}" stroke-width="2" fill="none" stroke-dasharray="5 3" marker-end="url(#a)"/>'
b += f'<text x="400" y="250" text-anchor="middle" class="s">Rejected or unclear: return to draft with a better brief</text>'
svg("04-draft-check-decide", 800, 280, b, "Draft, check and decide cycle")

# 5 Sales pipeline stages
b = DEFS + head("Sales lead management in six stages", "Each stage has a clear next step (Chapter 7)")
st = ["Enquiry","First reply","Qualify","Quote","Follow-up","Decision"]
cc = ["royal","royal","purple","emerald","orange","navy"]
for i,(t,c) in enumerate(zip(st,cc)):
    b += box(20+i*128, 100, 116, 56, c, t, "")
    if i<5: b += arrow(136+i*128, 128, 146+i*128, 128, "mid")
b += f'<text x="20" y="200" class="s">Rule: a lead without a next step and a date is not in the pipeline. Review leads older than the agreed days each week.</text>'
svg("05-sales-pipeline", 800, 230, b, "Six-stage sales pipeline")

# 6 Support lanes
b = DEFS + head("Customer support: three lanes", "Who answers what (Chapter 8)")
lanes = [("emerald","Routine","Opening hours, delivery|status, standard steps","AI draft; person sends|or approves"),("orange","Judgement","Refund within policy,|changed order","AI drafts; person decides"),("red","Escalate","Complaint with legal or|safety words, data, distress","Person only, same day")]
for i,(c,t,s,r) in enumerate(lanes):
    b += box(20+i*260, 80, 240, 120, c, t, s + "|" + r)
b += f'<text x="20" y="230" class="s">The AI never decides the lane alone. The lane rules are written by the owner.</text>'
svg("06-support-lanes", 800, 250, b, "Three customer support lanes")

# 7 Cash flow formula
b = DEFS + head("Cash flow in one line", "Closing cash = opening cash + cash in − cash out (Chapter 9)")
b += box(20, 90, 170, 70, "navy", "Opening cash", "start of month")
b += box(215, 90, 170, 70, "emerald", "+ Cash in", "paid invoices")
b += box(410, 90, 170, 70, "red", "− Cash out", "costs paid")
b += box(605, 90, 175, 70, "royal", "= Closing cash", "start of next month")
b += f'<text x="20" y="200" class="s">Example (hypothetical, no currency): 6,000 + 4,200 − 3,100 = 7,100</text>'
svg("07-cashflow-formula", 800, 220, b, "Cash flow formula")

# 8 ROI logic
b = DEFS + head("AI ROI: from hours to net benefit", "Check checking time before you count the saving (Chapter 14)")
b += box(20, 80, 170, 80, "royal", "Hours before", "timed log, 2+ weeks")
b += box(215, 80, 170, 80, "red", "− Hours after", "includes checking time")
b += box(410, 80, 170, 80, "orange", "× Hourly value", "your own figure")
b += box(605, 80, 175, 80, "emerald", "= Weekly value", "then × 4.33 per month")
b += f'<text x="20" y="195" class="s">Monthly net benefit = weekly value × 4.33 − monthly tool cost − other costs</text>'
b += f'<text x="20" y="215" class="s">Report the net benefit in currency. The ROI ratio is a separate number (net benefit ÷ cost).</text>'
svg("08-roi-logic", 800, 240, b, "AI ROI logic")

# 9 Data classes
b = DEFS + head("Four data classes and the default rule", "Decide before pasting anything (Chapter 13)")
dc = [("emerald","Public","Published text,|opening hours| |Allowed, subject|to tool terms"),("royal","Internal","Unpublished prices,|SOPs| |Approved tools with|data controls only"),("orange","Personal","Names, phones,|addresses| |Remove identifiers|first, or do not use AI"),("red","Sensitive","Health, card data, IDs,|bank, passwords| |Do not paste into|general AI tools")]
for i,(c,t,s) in enumerate(dc): b += box(20+i*192, 80, 180, 170, c, t, s)
svg("09-data-classes", 800, 270, b, "Four data classes with default rules")

# 10 90-day roadmap
b = DEFS + head("The 90-day implementation roadmap", "One process at a time, with an exit check per phase (Chapter 15)")
ph = [("royal","Days 1–14","Assess and choose","Exit: one task,|one baseline, one tool"),("purple","Days 15–45","Pilot","Exit: error rate and|net time known"),("orange","Days 46–75","Operate and measure","Exit: continue / revise /|stop written"),("emerald","Days 76–90","Extend or stop","Exit: next process|chosen")]
for i,(c,t,s,e) in enumerate(ph): b += box(20+i*194, 90, 184, 130, c, t, s + "|" + e)
b += f'<line x1="20" y1="240" x2="780" y2="240" stroke="{C["mid"]}" stroke-width="2" marker-end="url(#a)"/>'
svg("10-roadmap-90-days", 800, 270, b, "90-day roadmap with four phases")

# 11 Chart: Bookipi function use (primary source, n=2,121, self-reported)
vals = [("Marketing",36.2),("Customer service",36.1),("Finance",16.4),("Inventory",10.9),("HR",6.4)]
b = DEFS + head("Where small businesses use AI today (Bookipi 2026)", "Share of 2,121 small businesses by business function, self-reported, October 2025 survey")
for i,(n,v) in enumerate(vals):
    y = 90 + i*44; wbar = v/40*420
    col = "royal" if i<2 else "navy"
    b += f'<text x="20" y="{y+18}" class="b">{n}</text><rect x="170" y="{y}" width="{wbar:.1f}" height="26" rx="4" fill="{C[col]}"/><text x="{178+wbar:.1f}" y="{y+18}" class="b">{v}%</text>'
b += f'<text x="20" y="330" class="s">Source: Bookipi, "The 2026 AI Adoption Report" (bookipi.com/ai-adoption, read 28 Nov 2026). Multiple-selection status not stated on the page.</text>'
svg("11-chart-function-use", 800, 345, b, "Bar chart: AI use by function, Bookipi 2026")

# 12 Chart: barriers (subset n=280)
vals = [("Cost or unclear ROI",22.9),("Integration with tools",18.2),("Data or privacy",12.1)]
b = DEFS + head("Biggest barrier to AI use (Bookipi 2026)", "Asked of a subset of 280 responses only (web, tech/media, retail, transport)")
for i,(n,v) in enumerate(vals):
    y = 90 + i*52; wbar = v/25*420
    b += f'<text x="20" y="{y+18}" class="b">{n}</text><rect x="230" y="{y}" width="{wbar:.1f}" height="28" rx="4" fill="{C["orange"]}"/><text x="{238+wbar:.1f}" y="{y+19}" class="b">{v}%</text>'
b += f'<text x="20" y="265" class="s">Source: Bookipi 2026 (read 28 Nov 2026). One answer per respondent. Not representative of all small businesses.</text>'
svg("12-chart-barriers", 800, 285, b, "Bar chart: barriers to AI use, subset n=280")
print("written:", sorted(p.name for p in OUT.glob('*.svg')))
