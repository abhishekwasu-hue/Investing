# EB004 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 12
- Hypothetical (labelled): 1
- Calculation-tested (tutorial figures): 3
- Vendor or legal statements, partly checked: 4
- Unverified: 4

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB004_measurement.xlsx, sheet Weekly measures | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** Division, IF, COUNT, AVERAGE, OR (IF and COUNT verified on Google's function list only for IF; AVERAGE is unverified) | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Expected output.** F2 = 5.00%; F12 (weeks 1-4) = 5.02%; F13 (weeks 5-8) = 5.50%; F14 = 0.48% (change in percentage points: 0.48). | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Limitations and unverified points.** Excel and Google Sheets not tested directly (LibreOffice only). | VENDOR-PARTLY (see note) |
| 6 | ap-A-tutorial.md | Google's AVERAGE, COUNT and OR are not confirmed on the function list in this review; check them on the function list before relying on the formulas in Google S... | VENDOR-PARTLY (see note) |
| 7 | ch01-the-marketing-system.md | - [ ] I have chosen one primary channel for the next 90 days. | UNVERIFIED |
| 8 | ch05-channels-and-cadence.md | **Sustainability:** can you publish on the cadence you commit to for 90 days? | UNVERIFIED |
| 9 | ch06-claims-and-governance.md | Advertising standards, consumer-protection law and data-protection rules differ by country and sector. | VENDOR-PARTLY (see note) |
| 10 | ch09-brand-voice-and-review.md | *A hypothetical dental-supplies distributor ("Clearline Supply", a fictional name) found in a monthly drift review that four of five posts used the phrase "elev... | HYPOTHETICAL |
| 11 | ch10-the-90-day-playbook.md | **Exit check:** at least 80% of the planned cadence was published, every published claim is in the register, and the log is complete. | UNVERIFIED |
| 12 | ch10-the-90-day-playbook.md | Phase 2 reached 84% of the planned cadence, and her exit check passed. | UNVERIFIED |
