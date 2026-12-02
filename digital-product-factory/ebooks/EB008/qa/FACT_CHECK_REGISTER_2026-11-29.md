# EB008 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 44
- Hypothetical (labelled): 7
- Calculation-tested (tutorial figures): 6
- Vendor or legal statements, partly checked: 10
- Unverified: 21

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
| 10 | ap-B-case-studies.md | **Figures (hypothetical).** Before the change she kept 6 of 15 planned focus blocks, which is 40 percent. | HYPOTHETICAL |
| 11 | ap-B-case-studies.md | A month later she kept 12 of 15, which is 80 percent. | UNVERIFIED |
| 12 | ap-B-case-studies.md | **What he did.** At his quarterly plan (Chapter 13) he estimated the project hours each goal needed and compared them with his capacity of about 7 hours a week ... | UNVERIFIED |
| 13 | ap-B-case-studies.md | **Figures (hypothetical).** The six goals needed projects estimated at 40, 30, 25, 20, 15 and 10 hours: 140 in total, well over 84. | HYPOTHETICAL |
| 14 | ap-B-case-studies.md | He kept the 40-hour and 25-hour projects, which total 65, leaving 19 hours of margin, and wrote the other four on a "not this quarter" list. | UNVERIFIED |
| 15 | ch02-time-audit.md | The time-audit workbook supplied with this book contains one synthetic week of 2,670 logged minutes (44.5 hours): | UNVERIFIED |
| 16 | ch02-time-audit.md | Messages and email take almost a fifth of logged time, 8.5 hours, more than sales and marketing. | UNVERIFIED |
| 17 | ch02-time-audit.md | And learning gets 1.5 hours, which may be less than the owner intends. | UNVERIFIED |
| 18 | ch02-time-audit.md | *A hypothetical web developer ("Tomas Lindqvist", a fictional name) logged a week and found that email and messages took 18 percent of his logged time, with int... | HYPOTHETICAL |
| 19 | ch02-time-audit.md | Client development was 41 percent. | UNVERIFIED |
| 20 | ch03-the-capture-system.md | - [ ] AI grouping is done on a copy, and checked. | UNVERIFIED |
| 21 | ch05-focus-and-interruptions.md | Over five weeks she records whether each planned block happened: 14 of the 20 planned blocks took place, a 70% hit rate. | UNVERIFIED |
| 22 | ch09-learning-and-skills.md | Pick one skill for the next 30 days, from a need you can name: a tool you must use, a method a client expects, or a gap you noticed in a project. | UNVERIFIED |
| 23 | ch09-learning-and-skills.md | At the end of the 30 days, test yourself on the goal. | UNVERIFIED |
| 24 | ch10-the-monthly-review-and-the-90-day-system.md | Exit check at day 90: the capture inbox is used every day, triage happens on at least 80 percent of working days, at least one focus block a day is recorded, an... | UNVERIFIED |
| 25 | ch10-the-monthly-review-and-the-90-day-system.md | **Time:** messages and email fell from 21% to 12% of logged time, but unlogged interruptions rose (Chapter 2's comparison). | UNVERIFIED |
| 26 | ch10-the-monthly-review-and-the-90-day-system.md | His second audit showed messages falling from 21 percent to 12 percent of logged time. | UNVERIFIED |
| 27 | ch10-the-monthly-review-and-the-90-day-system.md | His exit check passed on all four points, with triage recorded on 84 percent of working days. | UNVERIFIED |
| 28 | ch13-weekly-and-quarterly-planning.md | *Hypothetical example:* an owner has about 8 hours a week for projects over a 12-week quarter, so roughly 96 hours. | HYPOTHETICAL |
| 29 | ch13-weekly-and-quarterly-planning.md | Her three goals need projects estimated at 60, 40 and 30 hours: 130 in total. | UNVERIFIED |
| 30 | ch14-making-better-decisions.md | For decisions involving contracts, tax, employment or significant money, step 4 includes asking a qualified adviser. | VENDOR-PARTLY (see note) |
| 31 | ch14-making-better-decisions.md | Do not recommend a choice and do not state facts about laws, taxes or markets; mark any such point as TO VERIFY. | VENDOR-PARTLY (see note) |
| 32 | ch15-delegating-to-people.md | Give feedback soon after the work, specifically and privately: what was right, what needs to change, and why. | UNVERIFIED |
| 33 | ch16-a-small-reliable-tool-stack.md | - **File names that sort well:** start with the date in year-month-day order, then a short description and a version: 2026-03-14_proposal_v2. | UNVERIFIED |
| 34 | ch18-admin-and-money-routines.md | It is not accounting, tax or legal advice; take that from a qualified professional in your country. | VENDOR-PARTLY (see note) |
| 35 | ch18-admin-and-money-routines.md | *Hypothetical example.* An owner's view shows cash of 4,200, invoices owed to her of 3,100, and bills due in the next 30 days of 2,600. | HYPOTHETICAL |
| 36 | ch18-admin-and-money-routines.md | They should not decide amounts, interpret tax rules or confirm what a contract means legally. | VENDOR-PARTLY (see note) |
| 37 | ch18-admin-and-money-routines.md | - [ ] AI tools draft admin text but never decide amounts or interpret tax or law. | VENDOR-PARTLY (see note) |
| 38 | ch19-running-a-project-from-brief-to-close.md | She adds a 20 percent margin, 30 × 0.20 = 6 hours, and plans for 36 hours over six weeks: an average of 6 hours a week, which fits her project capacity of 8. | UNVERIFIED |
| 39 | ch19-running-a-project-from-brief-to-close.md | *"Workshop: materials 60% drafted, on track for week 3; next action — draft exercises; risk — test client asked to move pilot by a week."* A month of status lin... | UNVERIFIED |
| 40 | ch20-protecting-data-when-using-ai-tools.md | Data protection laws, client contracts and professional rules vary by country and sector; this chapter is general guidance, and where your business handles pers... | VENDOR-PARTLY (see note) |
| 41 | ch20-protecting-data-when-using-ai-tools.md | You may also be bound by promises you made to clients about how their information is handled, and by laws on personal data. | VENDOR-PARTLY (see note) |
| 42 | ch20-protecting-data-when-using-ai-tools.md | **Assess** with your adviser whether the information was personal or confidential and whether you have a duty to tell the client or an authority; some laws set ... | VENDOR-PARTLY (see note) |
| 43 | ch21-routines-that-last.md | *Hypothetical example.* Over four weeks of 5 working days each, an owner's record shows daily triage on 17 of 20 days, which is 85 percent. | HYPOTHETICAL |
| 44 | ch22-clients-expectations-and-scope.md | She estimates 3 hours per page, 2 × 3 = 6 hours in total, and at her agreed hourly rate of 50 that is 6 × 50 = 300. | UNVERIFIED |
