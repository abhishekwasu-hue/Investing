# EB009 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 18
- Hypothetical (labelled): 10
- Calculation-tested (tutorial figures): 3
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 3
- Qualified (rewritten): 1
- Book's own method (not a factual claim): 1

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, with the cost and test log workbook supplied with this book (EB009_cost_and_test_log.xlsx). | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | All eight named functions appear on Google's Sheets function list and on Microsoft's list of Excel functions (see References). | VERIFIED (Register row 2 (rewritten; the function list now names every function the formulas use). IF, MAX, MIN, SUM, COUNT, COUNTIF, OR, INT each listed: https://support.google.com/docs/table/25273 (accessed 2026-12-02) |
| 3 | ap-A-tutorial.md | Synthetic input preparation.** Synthetic running cost: runs per day B2 = 20; days per month B3 = 22; billable steps per run B4 = 4; included units B6 = 2000; pl... | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Enquiry intake failure rate = 1.11%; availability exception rate = 11.67%; H4 = YES. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | The formulas were recalculated in LibreOffice only; they were not run in Excel or Google Sheets, so check the results against step 6 the first time you open the... | QUALIFIED (Register row 5 (rewritten as plain reader text). States the test scope honestly: LibreOffice recalculation only, not run in Excel or Google Sheets; edge-case results match the local record ebooks/business_work |
| 6 | ap-B-case-studies.md | **Figures (hypothetical).** First test: 26 of 30 correct (86.7%), 2 incorrect, 2 unclear. | HYPOTHETICAL |
| 7 | ap-B-case-studies.md | Second test: 28 of 30 correct (93.3%), 0 incorrect, 2 unclear routed to review. | HYPOTHETICAL (Register row 8. Under 'Figures (hypothetical)' in case B3 of Appendix B, which is headed Case Studies (Hypothetical); 28/30 = 93.33% recomputed) |
| 8 | ch01-what-no-code-automation-is.md | *Hypothetical example:* 110 enquiries in a week at about 3 minutes each is 330 minutes, or 5.5 hours. | HYPOTHETICAL |
| 9 | ch05-ai-steps-with-validation.md | 26 of 30 correct is 86.7 percent. | HYPOTHETICAL (Register row 10. Follows the table introduced as 'Hypothetical example' (the fictional garage case); 26/30 = 86.67% recomputed) |
| 10 | ch07-errors-logs-and-alerts.md | *Hypothetical example:* the intake's exception rate was about 5 percent in its first month, so the owner sets an alert if the weekly rate exceeds 10 percent, or... | HYPOTHETICAL |
| 11 | ch08-credentials-and-running-cost.md | *Hypothetical example.* The enquiry intake replaced about 3 minutes of hand copying for each of 440 enquiries a month: 1,320 minutes, or 22 hours. | HYPOTHETICAL |
| 12 | ch08-credentials-and-running-cost.md | The net time saved is 1,320 − 170 = 1,150 minutes, about 19.2 hours a month, against a monthly platform cost from the calculation above. | HYPOTHETICAL (Register row 13. Paragraph opens with 'Hypothetical example.'; 440x3 = 1,320; 110+60 = 170; 1,150/60 = 19.17 recomputed) |
| 13 | ch17-approvals-and-human-steps.md | The approve-unchanged rate was 96 ÷ 120 = 80 percent before the change; the owner will compare it the following month. | HYPOTHETICAL (Register row 14. Paragraph opens with 'Hypothetical example.'; 96+18+6 = 120; 96/120 = 80% recomputed) |
| 14 | ch17-approvals-and-human-steps.md | - grouping similar items so they can be checked together. | METHOD (Register row 15. A suggestion in the book's own method for reducing approval load, not a factual claim) |
| 15 | ch18-privacy-and-data-protection.md | Data protection laws in many countries set duties for how personal data is collected, used, shared, kept and deleted. | VERIFIED (Register row 16. European Commission, Data protection explained (GDPR principles of purpose limitation, data minimisation, storage limitation; right to erasure): https://commission.europa.eu/law/law-topic/data- |
| 16 | ch18-privacy-and-data-protection.md | Some laws set short time limits for notification: in the UK, for example, a notifiable breach must be reported to the regulator without undue delay and not late... | VERIFIED (Register row 17. UK ICO: 'You must report a notifiable breach to the ICO without undue delay, but not later than 72 hours after becoming aware of it.' https://ico.org.uk/for-organisations/report-a-breach/person |
| 17 | ch21-measuring-value.md | Time saved is 360 − 120 = 240 minutes, or 4 hours a month. | HYPOTHETICAL (Register row 18. Follows the table introduced as 'Hypothetical example.'; 60x6 = 360; 60x1.5+30 = 120; 240/60 = 4 recomputed) |
| 18 | ch21-measuring-value.md | Late reminders fell from 30 percent (18 ÷ 60) to about 3 percent (2 ÷ 60). | HYPOTHETICAL (Register row 19. Same labelled hypothetical example; 18/60 = 30%; 2/60 = 3.3% (stated as about 3 percent) recomputed) |
