# EB009 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 19
- Hypothetical (labelled): 4
- Calculation-tested (tutorial figures): 4
- Vendor or legal statements, partly checked: 4
- Unverified: 7

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB009_cost_and_test_log.xlsx. | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** Division, IF, MAX, SUM (IF confirmed on Google's function list; MAX and SUM not confirmed there in this review) | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Synthetic input preparation.** Synthetic running cost: runs per day B2 = 20; days per month B3 = 22; billable steps per run B4 = 4; included units B6 = 2000; pl... | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Enquiry intake failure rate = 1.11%; availability exception rate = 11.67%; H4 = YES. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Google's MAX and SUM were not confirmed on the function list in this review. | VENDOR-PARTLY (see note) |
| 7 | ap-B-case-studies.md | **Figures (hypothetical).** First test: 26 of 30 correct (86.7%), 2 incorrect, 2 unclear. | HYPOTHETICAL |
| 8 | ap-B-case-studies.md | Second test: 28 of 30 correct (93.3%), 0 incorrect, 2 unclear routed to review. | UNVERIFIED |
| 9 | ch01-what-no-code-automation-is.md | *Hypothetical example:* 110 enquiries in a week at about 3 minutes each is 330 minutes, or 5.5 hours. | HYPOTHETICAL |
| 10 | ch05-ai-steps-with-validation.md | 26 of 30 correct is 86.7 percent. | UNVERIFIED |
| 11 | ch07-errors-logs-and-alerts.md | *Hypothetical example:* the intake's exception rate was about 5 percent in its first month, so the owner sets an alert if the weekly rate exceeds 10 percent, or... | HYPOTHETICAL |
| 12 | ch08-credentials-and-running-cost.md | *Hypothetical example.* The enquiry intake replaced about 3 minutes of hand copying for each of 440 enquiries a month: 1,320 minutes, or 22 hours. | HYPOTHETICAL |
| 13 | ch08-credentials-and-running-cost.md | The net time saved is 1,320 − 170 = 1,150 minutes, about 19.2 hours a month, against a monthly platform cost from the calculation above. | UNVERIFIED |
| 14 | ch17-approvals-and-human-steps.md | The approve-unchanged rate was 96 ÷ 120 = 80 percent before the change; the owner will compare it the following month. | UNVERIFIED |
| 15 | ch17-approvals-and-human-steps.md | - grouping similar items so they can be checked together. | UNVERIFIED |
| 16 | ch18-privacy-and-data-protection.md | Data protection laws in many countries set duties for how personal data is collected, used, shared, kept and deleted. | VENDOR-PARTLY (see note) |
| 17 | ch18-privacy-and-data-protection.md | Some laws set short time limits for notification. | VENDOR-PARTLY (see note) |
| 18 | ch21-measuring-value.md | Time saved is 360 − 120 = 240 minutes, or 4 hours a month. | UNVERIFIED |
| 19 | ch21-measuring-value.md | Late reminders fell from 30 percent (18 ÷ 60) to about 3 percent (2 ÷ 60). | UNVERIFIED |
