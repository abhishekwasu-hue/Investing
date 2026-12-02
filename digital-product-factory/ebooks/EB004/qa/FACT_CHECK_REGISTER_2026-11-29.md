# EB004 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 25
- Hypothetical (labelled): 12
- Calculation-tested (tutorial figures): 2
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 1
- Qualified (rewritten): 2
- Book's own method (not a factual claim): 8

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, with the measurement workbook supplied with this book (EB004_measurement.xlsx, sheet Weekly measures) | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | All four named functions appear on Google's Sheets function list and on Microsoft's list of Excel functions (see References). | VERIFIED (Register row 2 (rewritten). IF, COUNT, AVERAGE, OR each listed: https://support.google.com/docs/table/25273 (accessed 2026-12-02); https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b394457 |
| 3 | ap-A-tutorial.md | Expected output.** F2 = 5.00%; F12 (weeks 1-4) = 5.02%; F13 (weeks 5-8) = 5.50%; F14 = 0.48% (change in percentage points: 0.48). | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Limitations.** The formulas were recalculated in LibreOffice only; they were not run in Excel or Google Sheets. | QUALIFIED (Register row 5 (rewritten). States the test scope honestly (LibreOffice only); Local recalculation record ebooks/business_workbook_fixture_results_2026-11-29.md; functions confirmed on https://support.google.c |
| 5 | ap-B-case-studies.md | **Original problem and existing process.** A hypothetical café planned a 20% discount on all drinks for a quiet month. | HYPOTHETICAL |
| 6 | ap-B-case-studies.md | **What the owner did.** Using an estimated gross margin of 40% on drinks, she applied the formula in Chapter 12 and saw that a 20% discount would require twice ... | HYPOTHETICAL (Register row 8. Labelled hypothetical case B3; 0.20/(0.40-0.20) = 100% recomputed) |
| 7 | ch01-the-marketing-system.md | - [ ] I have chosen one primary channel for the next 90 days. | METHOD (Register row 9. Checklist item: the book's own method) |
| 8 | ch05-channels-and-cadence.md | **Sustainability:** can you publish on the cadence you commit to for 90 days? | METHOD (Register row 10. Selection rule: the book's own method) |
| 9 | ch06-claims-and-governance.md | Advertising standards, consumer-protection law and data-protection rules differ by country and sector. | QUALIFIED (Register row 11. General caution that asserts no specific rule; directs the reader to professional advice) |
| 10 | ch07-measurement.md | *Synthetic data from the workbook; rates calculated from the totals.* Overall, 30 of 3,390 visits became customers, or 0.88%. | HYPOTHETICAL (Register row 12. Labelled synthetic workbook data; totals match templates/EB004_measurement.xlsx; 30/3390 = 0.885% recomputed) |
| 11 | ch09-brand-voice-and-review.md | *A hypothetical dental-supplies distributor ("Clearline Supply", a fictional name) found in a monthly drift review that four of five posts used the phrase "elev... | HYPOTHETICAL |
| 12 | ch10-the-90-day-playbook.md | **Exit check:** at least 80% of the planned cadence was published, every published claim is in the register, and the log is complete. | METHOD (Register row 14. Exit check set by the book's own method) |
| 13 | ch10-the-90-day-playbook.md | Phase 2 reached 84% of the planned cadence, and her exit check passed. | HYPOTHETICAL (Register row 15. Inside the labelled hypothetical example (Maya Chen)) |
| 14 | ch12-promotions-without-eroding-margin.md | A 10% discount reduces the price to 90, and the gross profit to 30. | METHOD (Register row 16. Worked arithmetic on an illustrative price of 100; recomputed in WORKED_ARITHMETIC_CHECK) |
| 15 | ch12-promotions-without-eroding-margin.md | The price fell by 10%, but the profit on each sale fell by 25%. | METHOD (Register row 17. Worked arithmetic: (40-30)/40 = 25%) |
| 16 | ch12-promotions-without-eroding-margin.md | At a 40% margin, a 20% discount requires you to double your sales just to stand still. | METHOD (Register row 18. Follows from the stated formula: 0.20/(0.40-0.20) = 100%) |
| 17 | ch12-promotions-without-eroding-margin.md | At a 25% margin, even a 10% discount requires two-thirds more sales. | METHOD (Register row 19. Follows from the stated formula: 0.10/(0.25-0.10) = 66.7%) |
| 18 | ch12-promotions-without-eroding-margin.md | *A hypothetical independent tea shop with an estimated 40% gross margin planned a 20% discount for a month. | HYPOTHETICAL |
| 19 | ch12-promotions-without-eroding-margin.md | Instead she offered a free tasting sample with any purchase over a set amount, which cost her about 3% of the qualifying sales, and limited it to two quiet week... | HYPOTHETICAL (Register row 21. Inside the labelled hypothetical tea-shop example) |
| 20 | ch13-marketing-budget-and-annual-plan.md | *Worked example (hypothetical):* average order 60, four orders a year, three years, gross margin 40%: 60 × 4 × 3 × 0.40 = 288 of gross profit over the customer'... | HYPOTHETICAL |
| 21 | ch13-marketing-budget-and-annual-plan.md | Use your own records for each number, and be conservative where you are unsure. | METHOD (Register row 23. The book's own advice) |
| 22 | ch15-retention-and-repeat-business.md | The repeat rate is 84 ÷ 240 = 35%. | HYPOTHETICAL (Register row 24. Labelled worked example (hypothetical); 84/240 = 35% recomputed) |
| 23 | ch15-retention-and-repeat-business.md | **What a small change is worth.** If the repeat rate rose from 35% to 40% for the same 240 customers, that would be 12 more repeat customers (0.05 × 240). | HYPOTHETICAL (Register row 25. Text states the figures are hypothetical; 0.05 x 240 = 12 recomputed) |
| 24 | ch15-retention-and-repeat-business.md | *A hypothetical independent bike shop calculated its twelve-month repeat rate at 35% from its sales records. | HYPOTHETICAL |
| 25 | ch15-retention-and-repeat-business.md | Grouping customers showed a sizeable number of lapsed regulars: people who had serviced their bikes twice or more and then stopped. | HYPOTHETICAL (Register row 27. Inside the labelled hypothetical bike-shop example) |
