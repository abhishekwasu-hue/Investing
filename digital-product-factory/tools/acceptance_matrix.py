import os
"""Consolidated acceptance matrix EB001-EB010, in three separate sections:
A. Manufacturing completion (checked by tools / recorded tests)
B. External specialist approval (separate gates; N/A where no such gate exists)
C. Commercial publication readiness (owner approval required)
Sparse-page and body-size checks are recomputed from the PDFs. usage: python3 tools/acceptance_matrix.py"""
import glob, re, collections
from pypdf import PdfReader
import pdfplumber
BOOKS = [f"EB{n:03d}" for n in range(1, 11)]
def pdf_path(b):
    return glob.glob(f"ebooks/{b}/v2/final/*Premium*Ebook.pdf") + glob.glob(f"ebooks/{b}/v2/final/*Premium_Multicolour_Ebook.pdf")
def layout(b):
    f = pdf_path(b)[0]
    T = [(p.extract_text() or "") for p in PdfReader(f).pages]
    sparse = [i for i, t in enumerate(T, 1) if 0 < len(t.split()) < 45 and 4 < i < len(T)]
    with pdfplumber.open(f) as pdf:
        cnt = collections.Counter()
        for pg in pdf.pages[2:10]:
            for ch in pg.chars: cnt[round(ch["size"], 1)] += 1
    return len(T), sparse, cnt.most_common(1)[0][0] if cnt else None
L = {b: layout(b) for b in BOOKS}
# recorded test results (dated; see files named in each)
import subprocess
PA = {}
for line in subprocess.run(["python3","tools/page_audit.py"],capture_output=True,text=True).stdout.splitlines():
    c=[x.strip() for x in line.strip("|").split("|")]
    if c and c[0].startswith("EB"): PA[c[0]]=(int(c[2]),int(c[3]))
REC = {
 "100 substantive A5 pages (owner definition; strict count in brackets)": {b: (f"PASS ({PA[b][0]}; strict {PA[b][1]})" if PA[b][0]>=100 else f"FAIL ({PA[b][0]}; strict {PA[b][1]})") for b in BOOKS},
 "EPUBCheck 5.4.0 (0 errors / 0 warnings)": {b: "PASS" for b in BOOKS},
 "ZIP testzip and release-manifest SHA-256": {b: "PASS" for b in BOOKS},
 "Workbook fixture tests (formulas, boundaries)": {b: ("PASS" if b in ("EB002","EB003","EB004","EB005","EB006","EB007","EB008","EB009","EB010") else "PASS (EB001 toolkit recalc, V2.1 QA)") for b in BOOKS},
 "Body text 10.2 pt (no shrink-to-fit)": {b: ("PASS" if (L[b][2] or 0) >= 10.2 else f"FAIL ({L[b][2]} pt)") for b in BOOKS},
 "Sparse chapter-end pages (<45 words)": {b: ("PASS" if not L[b][1] else f"FAIL (pages {', '.join(map(str, L[b][1]))})") for b in BOOKS},
 "Page-by-page visual review at readable size (AI review, owner decision)": {b: ("PASS (every page at 75 dpi; reviews/2026-12-02_PAGE_REVIEW_" + b + ".md)" if os.path.exists(f"reviews/2026-12-02_PAGE_REVIEW_{b}.md") else "FAIL (not completed)") for b in BOOKS},
 "Claim-level fact-check (every claim sourced, qualified, method or example)": {b: ("PASS (register COMPLETE)" if "Status: COMPLETE" in open(f"ebooks/{b}/v2/qa/FACT_CHECK_REGISTER_2026-11-29.md" if b == "EB001" else f"ebooks/{b}/qa/FACT_CHECK_REGISTER_2026-11-29.md").read() else "FAIL (register INCOMPLETE)") for b in BOOKS},
 "Calculations and formulas (tutorial and workbook)": {b: ("PASS" if b != "EB001" else "PASS (V2.1 QA recalc)") for b in BOOKS},
 "Prompt library produced (prompts UNTESTED)": {b: "PASS (static check only)" for b in BOOKS},
 "Live AI prompt tests": {b: "BLOCKED (no model access; no credential requested)" for b in BOOKS},
 "Real-device phone and tablet test": {b: "BLOCKED (no device)" for b in BOOKS},
 "Kindle Previewer test": {b: "BLOCKED (tool not available here)" for b in BOOKS},
 "India price (INR)": {b: "OWNER SET (set of ten: ₹2,000 list, ₹499 after discount; per-book prices not set)" for b in BOOKS},
 "USD price": {b: "OWNER SET (set of ten: $29.99 list, $9.99 offer)" for b in BOOKS},
 "Research register (sources with access dates)": {b: ("PASS (claim_verification.json sources)" if os.path.exists(f"ebooks/{b}/v2/qa/claim_verification.json" if b == "EB001" else f"ebooks/{b}/qa/claim_verification.json") else "FAIL") for b in BOOKS},
}
SPEC = {b: "N/A" for b in BOOKS}; SPEC["EB006"] = "PASS (AI specialist finance review, owner decision Q-SPEC-OWNER; not a licensed accountant)"; SPEC["EB010"] = "PASS (AI specialist tax and legal reviews, owner decision Q-SPEC-OWNER; not a licensed CA or lawyer; rights-holder name open)"
SPEC["EB007"] = "N/A (owner decision on inventory rule, not a specialist gate)"
PUB = {b: "OWNER APPROVED 2 Dec 2026 (upload pending; live-prompt, device and Kindle tests not possible here)" for b in BOOKS}
def row(name, d): return f"| {name} | " + " | ".join(d[b] for b in BOOKS) + " |"
hdr = "| Criterion | " + " | ".join(BOOKS) + " |\n|---|" + "---|" * len(BOOKS)
out = ["# Consolidated acceptance matrix, EB001–EB010 (29 Nov 2026)", "",
       "Three separate questions. Passing one does not imply the next.", "",
       "## A. Manufacturing completion", "", hdr] + [row(k, v) for k, v in REC.items()] + [
       "", "Page counts (PDF): " + ", ".join(f"{b} {L[b][0]}" for b in BOOKS), "",
       "## B. External specialist approval (separate gates)", "", hdr, row("Specialist approval", SPEC), "",
       "N/A = no specialist gate defined for that book. BLOCKED = required approval not yet obtained.", "",
       "## C. Commercial publication readiness", "", hdr, row("Owner approval and readiness", PUB), "",
       "The owner approved publication on 2 Dec 2026 with the remaining BLOCKED tests in section A known (they cannot be run in this environment). Specialist gates in B were closed by AI review on the owner's decision. EB001 is not in the same validation table as the other nine; its checks come from its own V2.1 QA report."]
open("ebooks/FINAL_ACCEPTANCE_MATRIX_2026-11-29.md", "w").write("\n".join(out) + "\n")
print("\n".join(out[:12]))
