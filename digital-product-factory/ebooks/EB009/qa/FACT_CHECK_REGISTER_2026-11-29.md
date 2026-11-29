# EB009 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 6
- Hypothetical (labelled): 0
- Calculation-tested (tutorial figures): 4
- Vendor or legal statements, partly checked: 2
- Unverified: 0

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB009_cost_and_test_log.xlsx. | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** Division, IF, MAX, SUM (IF confirmed on Google's function list; MAX and SUM not confirmed there in this review) | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Synthetic input preparation.** Synthetic running cost: runs per day B2 = 20; days per month B3 = 22; billable steps per run B4 = 4; included units B6 = 2000; pl... | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Enquiry intake failure rate = 1.11%; availability exception rate = 11.67%; H4 = YES. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Google's MAX and SUM were not confirmed on the function list in this review. | VENDOR-PARTLY (see note) |
