# EB007 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 10
- Hypothetical (labelled): 0
- Calculation-tested (tutorial figures): 4
- Vendor or legal statements, partly checked: 4
- Unverified: 2

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB007_replenishment_worksheet.xlsx, sheets Replenishment and Count variance | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | Google's function list (verified verbatim in this review): IF, ABS. | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | AVERAGE, AND and ROUNDUP are NOT confirmed on that list in this review; check them there before use in Google Sheets. | VENDOR-PARTLY (see note) |
| 4 | ap-A-tutorial.md | Synthetic input preparation.** Invented item HM-101 (row 2): weekly sales B2:I2 = 10, 12, 9, 11, 12, 15, 9, 14; lead time K2 = 2 weeks; safety stock M2 = 6; ord... | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Count variance: in sheet Count variance, D3 = counted minus system; F3 = D3 times unit cost; G3 `=IF(ABS(F3)>$F$2,"YES","NO")`. | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Actual tested output.** LibreOffice headless recalculation of the packaged template, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Excel and Google Sheets were not tested directly. | VENDOR-PARTLY (see note) |
| 8 | ap-A-tutorial.md | ROUNDUP, AND and AVERAGE are not confirmed on Google's function list in this review. | VENDOR-PARTLY (see note) |
| 9 | ch03-demand-and-replenishment-basics.md | With a supplier lead time of 2 weeks, lead time demand is 12.5 × 2 = 25 units. | UNVERIFIED |
| 10 | ch10-governance-and-the-90-day-rollout.md | From this log of the first 60 days (automation name, runs, failures, errors reaching customers, approvals returned), produce a summary table with each measure, ... | UNVERIFIED |


## Update 8 Dec 2026 (expansion pass)
Primary or official sources opened on 8 Dec 2026: GS1 UK check-digit page (steps and worked example 501234567000 -> 3, confirmed); Google Sheets function list (AVERAGE, AND, ROUNDUP, ROUND, SUMPRODUCT, MEDIAN, SQRT, STDEV, SUMIF, COUNTIF, MAX, MIN, IF, ABS, SUM listed); FTC CAN-SPAM guide (opt-out system, 10 business days, no prior-consent requirement for commercial email); Your Europe returns page (14 days from delivery for goods, exceptions); GOV.UK online and distance selling (14 days after delivery; 12 months if not told). Reference pages (Wikipedia: Reorder point, Safety stock, ABC analysis, Economic order quantity) opened for formulas. The Google function rows above (2, 3, 8) are now VERIFIED. Not verified and not stated in the book: any price-reduction ("was/now") rule (EUR-Lex fetch returned empty), any tax rate, any statute number. Full claims table: docs/ai-review/EB007_EXPANSION_REPORT.md.
