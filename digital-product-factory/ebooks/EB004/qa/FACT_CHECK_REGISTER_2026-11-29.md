# EB004 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 27
- Hypothetical (labelled): 5
- Calculation-tested (tutorial figures): 3
- Vendor or legal statements, partly checked: 6
- Unverified: 13

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB004_measurement.xlsx, sheet Weekly measures | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** Division, IF, COUNT, AVERAGE, OR (IF and COUNT verified on Google's function list only for IF; AVERAGE is unverified) | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Expected output.** F2 = 5.00%; F12 (weeks 1-4) = 5.02%; F13 (weeks 5-8) = 5.50%; F14 = 0.48% (change in percentage points: 0.48). | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Limitations and unverified points.** Excel and Google Sheets not tested directly (LibreOffice only). | VENDOR-PARTLY (see note) |
| 6 | ap-A-tutorial.md | Google's AVERAGE, COUNT and OR are not confirmed on the function list in this review; check them on the function list before relying on the formulas in Google S... | VENDOR-PARTLY (see note) |
| 7 | ap-B-case-studies.md | **Original problem and existing process.** A hypothetical café planned a 20% discount on all drinks for a quiet month. | HYPOTHETICAL |
| 8 | ap-B-case-studies.md | **What the owner did.** Using an estimated gross margin of 40% on drinks, she applied the formula in Chapter 12 and saw that a 20% discount would require twice ... | UNVERIFIED |
| 9 | ch01-the-marketing-system.md | - [ ] I have chosen one primary channel for the next 90 days. | UNVERIFIED |
| 10 | ch05-channels-and-cadence.md | **Sustainability:** can you publish on the cadence you commit to for 90 days? | UNVERIFIED |
| 11 | ch06-claims-and-governance.md | Advertising standards, consumer-protection law and data-protection rules differ by country and sector. | VENDOR-PARTLY (see note) |
| 12 | ch07-measurement.md | *Synthetic data from the workbook; rates calculated from the totals.* Overall, 30 of 3,390 visits became customers, or 0.88%. | UNVERIFIED |
| 13 | ch09-brand-voice-and-review.md | *A hypothetical dental-supplies distributor ("Clearline Supply", a fictional name) found in a monthly drift review that four of five posts used the phrase "elev... | HYPOTHETICAL |
| 14 | ch10-the-90-day-playbook.md | **Exit check:** at least 80% of the planned cadence was published, every published claim is in the register, and the log is complete. | UNVERIFIED |
| 15 | ch10-the-90-day-playbook.md | Phase 2 reached 84% of the planned cadence, and her exit check passed. | UNVERIFIED |
| 16 | ch12-promotions-without-eroding-margin.md | A 10% discount reduces the price to 90, and the gross profit to 30. | UNVERIFIED |
| 17 | ch12-promotions-without-eroding-margin.md | The price fell by 10%, but the profit on each sale fell by 25%. | UNVERIFIED |
| 18 | ch12-promotions-without-eroding-margin.md | At a 40% margin, a 20% discount requires you to double your sales just to stand still. | UNVERIFIED |
| 19 | ch12-promotions-without-eroding-margin.md | At a 25% margin, even a 10% discount requires two-thirds more sales. | UNVERIFIED |
| 20 | ch12-promotions-without-eroding-margin.md | *A hypothetical independent tea shop with an estimated 40% gross margin planned a 20% discount for a month. | HYPOTHETICAL |
| 21 | ch12-promotions-without-eroding-margin.md | Instead she offered a free tasting sample with any purchase over a set amount, which cost her about 3% of the qualifying sales, and limited it to two quiet week... | UNVERIFIED |
| 22 | ch13-marketing-budget-and-annual-plan.md | *Worked example (hypothetical):* average order 60, four orders a year, three years, gross margin 40%: 60 × 4 × 3 × 0.40 = 288 of gross profit over the customer'... | HYPOTHETICAL |
| 23 | ch13-marketing-budget-and-annual-plan.md | Use your own records for each number, and be conservative where you are unsure. | VENDOR-PARTLY (see note) |
| 24 | ch15-retention-and-repeat-business.md | The repeat rate is 84 ÷ 240 = 35%. | UNVERIFIED |
| 25 | ch15-retention-and-repeat-business.md | **What a small change is worth.** If the repeat rate rose from 35% to 40% for the same 240 customers, that would be 12 more repeat customers (0.05 × 240). | UNVERIFIED |
| 26 | ch15-retention-and-repeat-business.md | *A hypothetical independent bike shop calculated its twelve-month repeat rate at 35% from its sales records. | HYPOTHETICAL |
| 27 | ch15-retention-and-repeat-business.md | Grouping customers showed a sizeable number of lapsed regulars: people who had serviced their bikes twice or more and then stopped. | VENDOR-PARTLY (see note) |
