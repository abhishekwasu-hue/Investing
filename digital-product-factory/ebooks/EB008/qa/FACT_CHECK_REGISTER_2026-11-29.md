# EB008 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 17
- Hypothetical (labelled): 2
- Calculation-tested (tutorial figures): 6
- Vendor or legal statements, partly checked: 3
- Unverified: 6

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB008_time_audit.xlsx, sheets Time audit and Audit comparison | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** Division, SUM, IF (IF confirmed on Google's function list); SUM is not confirmed there in this review | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Share D2: `=IF($B$8=0,"",B2/$B$8)`; copy down to D7. | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Check D8 `=SUM(D2:D7)` shows 100%. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Check B9 and C9 each equal 1.00 (100%). | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Expected output.** B8 = 2,670 minutes; D2 = 46.07%; D8 = 100%. | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 8 | ap-A-tutorial.md | A share column that uses the wrong total (for example B7 instead of $B$8) gives wrong shares that still look plausible. | HYPOTHETICAL |
| 9 | ap-A-tutorial.md | Excel and Google Sheets not tested directly (LibreOffice only). | VENDOR-PARTLY (see note) |
| 10 | ch02-time-audit.md | *A hypothetical web developer ("Tomas Lindqvist", a fictional name) logged a week and found that email and messages took 18 percent of his logged time, with int... | HYPOTHETICAL |
| 11 | ch02-time-audit.md | Client development was 41 percent. | UNVERIFIED |
| 12 | ch03-the-capture-system.md | - [ ] AI grouping is done on a copy, and checked. | VENDOR-PARTLY (see note) |
| 13 | ch09-learning-and-skills.md | Pick one skill for the next 30 days, from a need you can name: a tool you must use, a method a client expects, or a gap you noticed in a project. | UNVERIFIED |
| 14 | ch09-learning-and-skills.md | At the end of the 30 days, test yourself on the goal. | UNVERIFIED |
| 15 | ch10-the-monthly-review-and-the-90-day-system.md | Exit check at day 90: the capture inbox is used every day, triage happens on at least 80 percent of working days, at least one focus block a day is recorded, an... | UNVERIFIED |
| 16 | ch10-the-monthly-review-and-the-90-day-system.md | His second audit showed messages falling from 21 percent to 12 percent of logged time. | UNVERIFIED |
| 17 | ch10-the-monthly-review-and-the-90-day-system.md | His exit check passed on all four points, with triage recorded on 84 percent of working days. | UNVERIFIED |
