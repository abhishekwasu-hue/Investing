"""Builds a claim-level fact-check register for each book (EB001-EB010) from manuscript sources.
Status is assigned by rule, not by source checking:
  HYPOTHETICAL  - sentence is labelled hypothetical or an example
  CALC-TESTED   - tutorial figure covered by the fixture harness (ap-A-tutorial files)
  VENDOR-PARTLY - vendor/platform/legal statement; only the sources named in the report were read
  UNVERIFIED    - no source checked in this pass; needs a source or qualifying words
usage: python3 tools/fact_check_inventory.py"""
import glob, re, os
PAT = re.compile(r"(\d[\d,.]*\s?(%|per cent|percent|days|hours|weeks|months|years|INR|USD|\$|₹|rupees|pp|pages)|\$\d|₹\d|https?://|\b20\d\d\b|ChatGPT|Claude|Gemini|Copilot|Zapier|Make\.com|n8n|Google|Microsoft|OpenAI|Anthropic|WhatsApp|UPI|GST|DPDP|GDPR|tax|VAT|law|regulation)", re.I)
VENDOR = re.compile(r"\b(ChatGPT|Claude|Gemini|Copilot|Zapier|Make\.com|n8n|Google|Microsoft|OpenAI|Anthropic|WhatsApp|UPI|GST|DPDP|GDPR|tax|taxes|VAT|law|laws|regulation|regulations|regulated)\b", re.I)
def base(b): return f"ebooks/{b}/v2/manuscript" if b == "EB001" else f"ebooks/{b}/manuscript"
def outdir(b): return f"ebooks/{b}/v2/qa" if b == "EB001" else f"ebooks/{b}/qa"
os.makedirs("ebooks", exist_ok=True)
for b in [f"EB{n:03d}" for n in range(1, 11)]:
    rows = []
    for f in sorted(glob.glob(base(b) + "/*.md")):
        if "OUTLINE" in f or "references" in f: continue
        for line in open(f):
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("```") or line.startswith("|"): continue
            for sent in re.split(r"(?<=[.!?])\s+", line):
                if not PAT.search(sent): continue
                s = sent[:160] + ("..." if len(sent) > 160 else "")
                name = os.path.basename(f)
                if re.search(r"hypothetical|example|fictional", sent, re.I): st = "HYPOTHETICAL"
                elif "ap-A-tutorial" in name and re.search(r"\d", sent): st = "CALC-TESTED (see fixture report)"
                elif VENDOR.search(sent): st = "VENDOR-PARTLY (see note)"
                else: st = "UNVERIFIED"
                rows.append((name, s, st))
    counts = {k: sum(1 for r in rows if r[2].startswith(k)) for k in ["HYPOTHETICAL", "CALC-TESTED", "VENDOR-PARTLY", "UNVERIFIED"]}
    od = outdir(b); os.makedirs(od, exist_ok=True)
    lines = [f"# {b} fact-check register (claim-level), 29 Nov 2026", "",
             "**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**", "",
             "Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.", "",
             "## Counts", "", f"- Claim-bearing sentences: {len(rows)}",
             f"- Hypothetical (labelled): {counts['HYPOTHETICAL']}",
             f"- Calculation-tested (tutorial figures): {counts['CALC-TESTED']}",
             f"- Vendor or legal statements, partly checked: {counts['VENDOR-PARTLY']}",
             f"- Unverified: {counts['UNVERIFIED']}", "",
             "## Register", "", "| # | File | Sentence (excerpt) | Status |", "|---|---|---|---|"]
    for i, (n, s, st) in enumerate(rows, 1):
        s = s.replace("|", "/")
        lines.append(f"| {i} | {n} | {s} | {st} |")
    open(f"{od}/FACT_CHECK_REGISTER_2026-11-29.md", "w").write("\n".join(lines) + "\n")
    print(b, len(rows), counts)
