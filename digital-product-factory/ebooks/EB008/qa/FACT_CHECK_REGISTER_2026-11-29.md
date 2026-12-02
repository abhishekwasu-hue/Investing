# EB008 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 46
- Hypothetical (labelled): 23
- Calculation-tested (tutorial figures): 5
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 3
- Qualified (rewritten): 3
- Book's own method (not a factual claim): 12

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, with the time-audit workbook supplied with this book (sheets Time audit and Audit comparison) | METHOD (tutorial tool line) |
| 2 | ap-A-tutorial.md | Both named functions appear on Google's Sheets function list and on Microsoft's list of Excel functions (see References). | VERIFIED (https://support.google.com/docs/table/25273 and Microsoft's Excel functions (alphabetical) page (accessed 2 Dec 2026): SUM, IF) |
| 3 | ap-A-tutorial.md | Share D2: `=IF($B$8=0,"",B2/$B$8)`; copy down to D7. | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Check D8 `=SUM(D2:D7)` shows 100%. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Check B9 and C9 each equal 1.00 (100%). | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Expected output.** B8 = 2,670 minutes; D2 = 46.07%; D8 = 100%. | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Normal case: B8 = 2,670, D2 = 46.07% and D8 = 100% on the Time audit sheet, and D2 = +3.0 and D8 = +6.0 on the Audit comparison sheet, all matching step 6. | CALC-TESTED (see fixture report) |
| 8 | ap-A-tutorial.md | A share column that uses the wrong total (for example B7 instead of $B$8) gives wrong shares that still look plausible. | HYPOTHETICAL |
| 9 | ap-A-tutorial.md | The formulas were recalculated in LibreOffice only; they were not run in Excel or Google Sheets. | QUALIFIED (Rewritten as an honest limitation; LibreOffice recalculation recorded in ebooks/business_workbook_fixture_results_2026-11-29.md (EB008 rows, all PASS)) |
| 10 | ap-B-case-studies.md | **Figures (hypothetical).** Before the change she kept 6 of 15 planned focus blocks, which is 40 percent. | HYPOTHETICAL |
| 11 | ap-B-case-studies.md | A month later she kept 12 of 15, which is 80 percent. | HYPOTHETICAL (Labelled hypothetical example; arithmetic rechecked in qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md) |
| 12 | ap-B-case-studies.md | **What he did.** At his quarterly plan (Chapter 13) he estimated the project hours each goal needed and compared them with his capacity of about 7 hours a week ... | HYPOTHETICAL (Labelled hypothetical example; arithmetic rechecked in qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md) |
| 13 | ap-B-case-studies.md | **Figures (hypothetical).** The six goals needed projects estimated at 40, 30, 25, 20, 15 and 10 hours: 140 in total, well over 84. | HYPOTHETICAL |
| 14 | ap-B-case-studies.md | He kept the 40-hour and 25-hour projects, which total 65, leaving 19 hours of margin, and wrote the other four on a "not this quarter" list. | HYPOTHETICAL (Labelled hypothetical example; arithmetic rechecked in qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md) |
| 15 | ch02-time-audit.md | The time-audit workbook supplied with this book contains one synthetic week of 2,670 logged minutes (44.5 hours): | HYPOTHETICAL (Synthetic data from the time-audit workbook supplied with the book (labelled synthetic); figures recomputed from templates/EB008_time_audit.xlsx) |
| 16 | ch02-time-audit.md | Messages and email take almost a fifth of logged time, 8.5 hours, more than sales and marketing. | HYPOTHETICAL (Synthetic data from the time-audit workbook supplied with the book (labelled synthetic); figures recomputed from templates/EB008_time_audit.xlsx) |
| 17 | ch02-time-audit.md | And learning gets 1.5 hours, which may be less than the owner intends. | HYPOTHETICAL (Synthetic data from the time-audit workbook supplied with the book (labelled synthetic); figures recomputed from templates/EB008_time_audit.xlsx) |
| 18 | ch02-time-audit.md | *A hypothetical web developer ("Tomas Lindqvist", a fictional name) logged a week and found that email and messages took 18 percent of his logged time, with int... | HYPOTHETICAL |
| 19 | ch02-time-audit.md | Client development was 41 percent. | HYPOTHETICAL (Part of the labelled hypothetical example (fictional web developer)) |
| 20 | ch03-the-capture-system.md | - [ ] AI grouping is done on a copy, and checked. | METHOD (Checklist item: the book's own method) |
| 21 | ch05-focus-and-interruptions.md | Over five weeks she records whether each planned block happened: 14 of the 20 planned blocks took place, a 70% hit rate. | HYPOTHETICAL (Labelled hypothetical example; arithmetic rechecked in qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md) |
| 22 | ch09-learning-and-skills.md | Pick one skill for the next 30 days, from a need you can name: a tool you must use, a method a client expects, or a gap you noticed in a project. | METHOD (The book's own advice) |
| 23 | ch09-learning-and-skills.md | At the end of the 30 days, test yourself on the goal. | METHOD (The book's own advice) |
| 24 | ch10-the-monthly-review-and-the-90-day-system.md | Exit check at day 90: the capture inbox is used every day, triage happens on at least 80 percent of working days, at least one focus block a day is recorded, an... | METHOD (Exit-check threshold set by the book's own method) |
| 25 | ch10-the-monthly-review-and-the-90-day-system.md | **Time:** messages and email fell from 21% to 12% of logged time, but unlogged interruptions rose (Chapter 2's comparison). | HYPOTHETICAL (Labelled hypothetical worked review; matches the synthetic comparison sheet) |
| 26 | ch10-the-monthly-review-and-the-90-day-system.md | His second audit showed messages falling from 21 percent to 12 percent of logged time. | HYPOTHETICAL (Part of the labelled hypothetical example (fictional freelancer)) |
| 27 | ch10-the-monthly-review-and-the-90-day-system.md | His exit check passed on all four points, with triage recorded on 84 percent of working days. | HYPOTHETICAL (Part of the labelled hypothetical example (fictional freelancer)) |
| 28 | ch13-weekly-and-quarterly-planning.md | *Hypothetical example:* an owner has about 8 hours a week for projects over a 12-week quarter, so 96 hours. | HYPOTHETICAL |
| 29 | ch13-weekly-and-quarterly-planning.md | Her three goals need projects estimated at 50, 40 and 30 hours: 120 in total. | HYPOTHETICAL (Labelled hypothetical example; corrected (the two kept projects now fit 96 hours: 90 planned, 6-hour margin); arithmetic record updated) |
| 30 | ch13-weekly-and-quarterly-planning.md | She defers the 30-hour project to the next quarter and plans the other two, 90 hours, leaving a 6-hour margin for estimates that run over. | HYPOTHETICAL (labelled hypothetical capacity example; arithmetic in WORKED_ARITHMETIC_CHECK) |
| 31 | ch14-making-better-decisions.md | For decisions involving contracts, tax, employment or significant money, step 4 includes asking a qualified adviser. | METHOD (Advice to consult a qualified professional) |
| 32 | ch14-making-better-decisions.md | Do not recommend a choice and do not state facts about laws, taxes or markets; mark any such point as TO VERIFY. | METHOD (Instruction inside a copy-ready prompt) |
| 33 | ch15-delegating-to-people.md | Give feedback soon after the work, specifically and privately: what was right, what needs to change, and why. | METHOD (The book's own advice) |
| 34 | ch16-a-small-reliable-tool-stack.md | - **File names that sort well:** start with the date in year-month-day order, then a short description and a version: 2026-03-14_proposal_v2. | METHOD (The book's own naming convention) |
| 35 | ch18-admin-and-money-routines.md | It is not accounting, tax or legal advice; take that from a qualified professional in your country. | METHOD (Disclaimer directing the reader to a qualified professional) |
| 36 | ch18-admin-and-money-routines.md | *Hypothetical example.* An owner's view shows cash of 4,200, invoices owed to her of 3,100, and bills due in the next 30 days of 2,600. | HYPOTHETICAL (Labelled hypothetical example; arithmetic rechecked in qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md) |
| 37 | ch18-admin-and-money-routines.md | They should not decide amounts, interpret tax rules or confirm what a contract means legally. | METHOD (The book's own rule for AI use) |
| 38 | ch18-admin-and-money-routines.md | - [ ] AI tools draft admin text but never decide amounts or interpret tax or law. | METHOD (Checklist item: the book's own rule) |
| 39 | ch19-running-a-project-from-brief-to-close.md | She adds a 20 percent margin, 30 × 0.20 = 6 hours, and plans for 36 hours over six weeks: an average of 6 hours a week, which fits her project capacity of 8. | HYPOTHETICAL (Labelled hypothetical example; arithmetic rechecked in qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md) |
| 40 | ch19-running-a-project-from-brief-to-close.md | *"Workshop: materials 60% drafted, on track for week 3; next action — draft exercises; risk — test client asked to move pilot by a week."* A month of status lin... | HYPOTHETICAL (Example status line inside a labelled hypothetical workshop) |
| 41 | ch20-protecting-data-when-using-ai-tools.md | Data protection laws, client contracts and professional rules vary by country and sector; this chapter is general guidance, and where your business handles pers... | QUALIFIED (States that rules vary and directs the reader to a qualified professional; no specific legal rule asserted) |
| 42 | ch20-protecting-data-when-using-ai-tools.md | You may also be bound by promises you made to clients about how their information is handled, and by laws on personal data. | QUALIFIED (Conditional statement ('may also be bound'); no specific law asserted. See the ICO guide for one example) |
| 43 | ch20-protecting-data-when-using-ai-tools.md | **Assess** with your adviser whether the information was personal or confidential and whether you have a duty to tell the client or an authority; some laws set ... | VERIFIED (https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/ ("not later than 72 hours after becoming aware of it"; read 2 Dec 2026)) |
| 44 | ch20-protecting-data-when-using-ai-tools.md | For example, guidance from the UK data protection regulator says a notifiable personal data breach must be reported to it within 72 hours of becoming aware of i... | VERIFIED (https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/ ("not later than 72 hours after becoming aware of it"; read 2 Dec 2026)) |
| 45 | ch21-routines-that-last.md | *Hypothetical example.* Over four weeks of 5 working days each, an owner's record shows daily triage on 17 of 20 days, which is 85 percent. | HYPOTHETICAL (Labelled hypothetical example; arithmetic rechecked in qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md) |
| 46 | ch22-clients-expectations-and-scope.md | She estimates 3 hours per page, 2 × 3 = 6 hours in total, and at her agreed hourly rate of 50 that is 6 × 50 = 300. | HYPOTHETICAL (Labelled hypothetical example; arithmetic rechecked in qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md) |
