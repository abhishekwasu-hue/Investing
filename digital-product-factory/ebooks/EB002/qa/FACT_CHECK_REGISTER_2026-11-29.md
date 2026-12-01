# EB002 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 55
- Hypothetical (labelled): 4
- Calculation-tested (tutorial figures): 3
- Vendor or legal statements, partly checked: 24
- Unverified: 24

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB002_worksheets.xlsx, sheet Capacity | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** Multiplication, division, subtraction, IF (IF is confirmed on Google's function list) | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Expected output.** B4 = 1,012 hours; B6 = 39.53 per hour (sellable-hours basis) (40000 / 1012 = 39.5257); B8 = 15.4 hours per week; B11 = 56.47 per hour if the ... | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation of the packaged template, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Limitations and unverified points.** Excel and Google Sheets were not tested directly; only LibreOffice recalculation was run. | VENDOR-PARTLY (see note) |
| 6 | ap-B-case-studies.md | **Original problem and existing process.** A bookkeeper billed by the hour and kept 30% of time in reserve. | UNVERIFIED |
| 7 | ch01-the-one-person-company.md | - **Money:** pricing, cash, tax registration and records, with professional help where needed. | VENDOR-PARTLY (see note) |
| 8 | ch01-the-one-person-company.md | **Filled example (hypothetical).** A freelance bookkeeper writes: *Customer* — small shops that fall behind on records; *Offer* — monthly bookkeeping package wi... | HYPOTHETICAL |
| 9 | ch01-the-one-person-company.md | She first measured her working week for a month: 32 billable hours, 9 hours on client emails, 4 hours on invoices, and 6 hours of unplanned fixes. | UNVERIFIED |
| 10 | ch02-choosing-a-business-model.md | Hours per week you can sell: total working hours minus admin and planning time (usually 30–40%). | UNVERIFIED |
| 11 | ch02-choosing-a-business-model.md | - The main bottleneck and how you would handle a 50% increase in demand | UNVERIFIED |
| 12 | ch02-choosing-a-business-model.md | *A designer plans a brand-starter package priced at 1,200, with 60 of direct costs (fonts and stock images) and 18 hours of delivery measured over three past pr... | UNVERIFIED |
| 13 | ch02-choosing-a-business-model.md | If each client takes one extra revision round of 4 hours, delivery rises to 22 hours and the effective rate falls to (1,200 − 60) ÷ 22 = 51.82, which is below t... | UNVERIFIED |
| 14 | ch02-choosing-a-business-model.md | - [ ] I have chosen one primary model for the next 12 months. | UNVERIFIED |
| 15 | ch03-designing-your-ai-team.md | - *Purpose:* tax, legal, insurance and other regulated advice. | VENDOR-PARTLY (see note) |
| 16 | ch04-weekly-operating-routine.md | Plan only about 70% of your sellable hours. | UNVERIFIED |
| 17 | ch04-weekly-operating-routine.md | Reserve to keep: 30%. | UNVERIFIED |
| 18 | ch04-weekly-operating-routine.md | The example below assumes 22 sellable hours and about 15 planned hours (70%), with the remainder kept as reserve. | HYPOTHETICAL |
| 19 | ch04-weekly-operating-routine.md | - [ ] I plan no more than 70% of sellable hours. | UNVERIFIED |
| 20 | ch04-weekly-operating-routine.md | - **Planning 100% of your hours.** Any surprise breaks the week. | UNVERIFIED |
| 21 | ch06-quality-control-for-solo-work.md | **Step 2: find the few causes behind most errors.** Two categories, input missing and checklist gap, account for 7 of the 10 errors (70%). | UNVERIFIED |
| 22 | ch07-money-for-a-solo-operator.md | It does not give tax, accounting, legal or investment advice. | VENDOR-PARTLY (see note) |
| 23 | ch07-money-for-a-solo-operator.md | Registration, invoicing rules, tax treatment, insurance and any retirement or investment decisions depend on your jurisdiction and your situation. | VENDOR-PARTLY (see note) |
| 24 | ch07-money-for-a-solo-operator.md | **Operating:** money for running costs in the next 30 days. | UNVERIFIED |
| 25 | ch07-money-for-a-solo-operator.md | **Tax and obligations:** money set aside for amounts you may owe, to be confirmed by your professional adviser. | VENDOR-PARTLY (see note) |
| 26 | ch07-money-for-a-solo-operator.md | Do not recalculate tax. | VENDOR-PARTLY (see note) |
| 27 | ch07-money-for-a-solo-operator.md | - Registration for tax or sales tax, and what you must charge and report | VENDOR-PARTLY (see note) |
| 28 | ch07-money-for-a-solo-operator.md | With a 15% margin chosen by the owner, the price becomes 1,076.46 × 1.15 = 1,237.93, which the owner rounds to 1,240. | UNVERIFIED |
| 29 | ch07-money-for-a-solo-operator.md | *Hypothetical figures.* The 25% is used only to show the arithmetic. | HYPOTHETICAL |
| 30 | ch07-money-for-a-solo-operator.md | It is not a tax rate and must not be copied; your obligations depend on your country, your registration and your income. | VENDOR-PARTLY (see note) |
| 31 | ch07-money-for-a-solo-operator.md | If 10% of average monthly receipts of 3,500 goes to the buffer, that is 350 a month, and the target takes about 27 months to reach (9,300 ÷ 350 = 26.6). | UNVERIFIED |
| 32 | ch07-money-for-a-solo-operator.md | - [ ] I have named a qualified adviser for tax and contract questions. | VENDOR-PARTLY (see note) |
| 33 | ch09-boundaries-workload-and-burnout.md | **Planned capacity = sellable hours × (1 − reserve share).** With 22 sellable hours and a 30% reserve, planned capacity is 15.4 hours. | UNVERIFIED |
| 34 | ch09-boundaries-workload-and-burnout.md | *Hypothetical week.* Load = 16 ÷ 15.4 = 104% of planned capacity. | HYPOTHETICAL |
| 35 | ch09-boundaries-workload-and-burnout.md | Anything above 100% means the reserve is already being spent before the week starts. | UNVERIFIED |
| 36 | ch09-boundaries-workload-and-burnout.md | Three weeks in a row above 100% is a signal that capacity, price or scope needs to change, not that you should work longer evenings. | UNVERIFIED |
| 37 | ch10-admin-records-and-continuity.md | The periods depend on your country's rules and your contracts; confirm them with your accountant or lawyer. | VENDOR-PARTLY (see note) |
| 38 | ch11-when-to-add-people-or-tools.md | Employment has legal and tax obligations that differ by country. | VENDOR-PARTLY (see note) |
| 39 | ch11-when-to-add-people-or-tools.md | *A solo marketer spends 5 hours a week on social-media scheduling. | UNVERIFIED |
| 40 | ch11-when-to-add-people-or-tools.md | A contractor quotes 4 hours a week at 30 an hour, so 120 a week. | UNVERIFIED |
| 41 | ch11-when-to-add-people-or-tools.md | Briefing and checking the contractor's work takes the marketer 1 hour a week, so the net time freed is 5 − 1 = 4 hours.* | UNVERIFIED |
| 42 | ch11-when-to-add-people-or-tools.md | *If the marketer can sell those 4 hours at the plannable rate of 56.47, they are worth 225.88 a week, and the net gain is 225.88 − 120 = 105.88 a week. | UNVERIFIED |
| 43 | ch12-the-twelve-month-review.md | (3) Stop one low-value service that used about 3 hours a week. | UNVERIFIED |
| 44 | ch13-finding-and-keeping-clients.md | List every entry whose next-action date has passed or is missing, then every entry in Proposal sent for more than 14 days. | UNVERIFIED |
| 45 | ch14-contracts-risk-and-protection.md | A sole trader or sole proprietor is generally personally responsible for the business's debts; an incorporated company owned by one person may limit that respon... | VENDOR-PARTLY (see note) |
| 46 | ch14-contracts-risk-and-protection.md | Ask your lawyer or accountant which applies to you. | VENDOR-PARTLY (see note) |
| 47 | ch14-contracts-risk-and-protection.md | This chapter explains the main areas of risk in plain terms and gives you the questions to take to a qualified lawyer, accountant or insurance adviser. | VENDOR-PARTLY (see note) |
| 48 | ch14-contracts-risk-and-protection.md | It is general educational guidance, not legal, tax or insurance advice. | VENDOR-PARTLY (see note) |
| 49 | ch14-contracts-risk-and-protection.md | Ask your lawyer to help you prepare a standard agreement for your main offer, then reuse it. | VENDOR-PARTLY (see note) |
| 50 | ch14-contracts-risk-and-protection.md | The right-hand column gives questions to raise with your lawyer; it does not say what the answers should be. | VENDOR-PARTLY (see note) |
| 51 | ch14-contracts-risk-and-protection.md | Three practices reduce it, subject to what your contract and local law allow: take a deposit before starting new work; invoice on the day a milestone is accepte... | VENDOR-PARTLY (see note) |
| 52 | ch14-contracts-risk-and-protection.md | Kofi asked a lawyer to review a standard agreement based on his offer specification, added a change-approval clause and a deposit, and recorded his insurance re... | VENDOR-PARTLY (see note) |
| 53 | ch14-contracts-risk-and-protection.md | - [ ] My main offer uses a standard agreement reviewed by a qualified lawyer. | VENDOR-PARTLY (see note) |
| 54 | ch15-building-assets-that-work-without-you.md | Products bring new obligations: consumer-protection rules for digital goods, tax on digital sales, platform terms and refund policies all vary by country. | VENDOR-PARTLY (see note) |
| 55 | ch16-setting-up-in-ninety-days.md | - Prepare a standard agreement with a lawyer, based on the offer specification (Chapter 14). | VENDOR-PARTLY (see note) |
