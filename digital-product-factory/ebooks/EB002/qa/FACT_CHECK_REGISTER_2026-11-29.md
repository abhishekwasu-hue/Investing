# EB002 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 55
- Hypothetical (labelled): 18
- Calculation-tested (tutorial figures): 2
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 4
- Qualified (rewritten): 1
- Book's own method (not a factual claim): 30

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, using the worksheet file supplied with this book (EB002_worksheets.xlsx in the worksheets folder), sheet Capacity | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | IF appears in both Google's Sheets function list and Microsoft's Excel help, with the form IF(test, value if true, value if false). | VERIFIED (Google lists IF(logical_expression, value_if_true, value_if_false): https://support.google.com/docs/table/25273 (accessed 2 Dec 2026); Microsoft gives IF(logical_test, value_if_true, [value_if_false]): https:// |
| 3 | ap-A-tutorial.md | Expected output.** B4 = 1,012 hours; B6 = 39.53 per hour (sellable-hours basis) (40000 / 1012 = 39.5257); B8 = 15.4 hours per week; B11 = 56.47 per hour if the ... | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Actual tested output.** The supplied worksheet was recalculated in LibreOffice Calc (not in Excel or Google Sheets). | METHOD (honest statement of the test performed (fixture report, 118/118)) |
| 5 | ap-A-tutorial.md | Limitations.** The worksheet has been recalculated in LibreOffice Calc only; it has not been run in Excel or Google Sheets, so check the four cases in step 7 in... | METHOD (Honest disclosure of the book's own test scope (LibreOffice recalculation recorded in the fixture report); no external fact asserted) |
| 6 | ap-B-case-studies.md | **Original problem and existing process.** A bookkeeper billed by the hour and kept 30% of time in reserve. | HYPOTHETICAL (Appendix B is labelled hypothetical throughout) |
| 7 | ch01-the-one-person-company.md | - **Money:** pricing, cash, tax registration and records, with professional help where needed. | METHOD (Scope statement that refers the reader to professionals; no factual claim) |
| 8 | ch01-the-one-person-company.md | **Filled example (hypothetical).** A freelance bookkeeper writes: *Customer* — small shops that fall behind on records; *Offer* — monthly bookkeeping package wi... | HYPOTHETICAL |
| 9 | ch01-the-one-person-company.md | She first measured her working week for a month: 32 billable hours, 9 hours on client emails, 4 hours on invoices, and 6 hours of unplanned fixes. | HYPOTHETICAL (Labelled hypothetical example ("Marta Lin", a fictional name)) |
| 10 | ch02-choosing-a-business-model.md | - The main bottleneck and how you would handle a 50% increase in demand | METHOD (Planning question for the reader, not a statistic) |
| 11 | ch02-choosing-a-business-model.md | *A designer plans a brand-starter package priced at 1,200, with 60 of direct costs (fonts and stock images) and 18 hours of delivery measured over three past pr... | HYPOTHETICAL (Labelled practical example (hypothetical); arithmetic in WORKED_ARITHMETIC_CHECK) |
| 12 | ch02-choosing-a-business-model.md | If each client takes one extra revision round of 4 hours, delivery rises to 22 hours and the effective rate falls to (1,200 − 60) ÷ 22 = 51.82, which is below t... | HYPOTHETICAL (Same labelled hypothetical example; 51.82 recomputed) |
| 13 | ch02-choosing-a-business-model.md | - [ ] I have chosen one primary model for the next 12 months. | METHOD (Reader checklist item) |
| 14 | ch03-designing-your-ai-team.md | - *Purpose:* tax, legal, insurance and other regulated advice. | METHOD (Job-card description directing regulated matters to a qualified person) |
| 15 | ch04-weekly-operating-routine.md | Plan only about 70% of your sellable hours. | METHOD (The book's own planning rule, not a factual claim) |
| 16 | ch04-weekly-operating-routine.md | Reserve to keep: 30%. | HYPOTHETICAL (value in the hypothetical sample week, matching the worksheet's synthetic input) |
| 17 | ch04-weekly-operating-routine.md | The example below assumes 22 sellable hours: 15 planned delivery hours (about 70%; 22 × 0.7 = 15.4) and the remaining 7 hours kept as reserve. | HYPOTHETICAL (Hypothetical schedule; sums recomputed (15 + 7 = 22) in WORKED_ARITHMETIC_CHECK) |
| 18 | ch04-weekly-operating-routine.md | - [ ] I plan no more than 70% of sellable hours. | METHOD (Reader checklist item applying the book's rule) |
| 19 | ch04-weekly-operating-routine.md | - **Planning 100% of your hours.** Any surprise breaks the week. | METHOD (Advice in the common-mistakes list) |
| 20 | ch06-quality-control-for-solo-work.md | **Step 2: find the few causes behind most errors.** Two categories, input missing and checklist gap, account for 7 of the 10 errors (70%). | HYPOTHETICAL (Labelled hypothetical log; 7/10 recomputed) |
| 21 | ch07-money-for-a-solo-operator.md | It does not give tax, accounting, legal or investment advice. | METHOD (Disclaimer) |
| 22 | ch07-money-for-a-solo-operator.md | Registration, invoicing rules, tax treatment, insurance and any retirement or investment decisions depend on your jurisdiction and your situation. | METHOD (Disclaimer directing the reader to a qualified professional) |
| 23 | ch07-money-for-a-solo-operator.md | **Operating:** money for running costs in the next 30 days. | METHOD (The book's own pool definition) |
| 24 | ch07-money-for-a-solo-operator.md | **Tax and obligations:** money set aside for amounts you may owe, to be confirmed by your professional adviser. | METHOD (Directs to professional adviser) |
| 25 | ch07-money-for-a-solo-operator.md | Do not recalculate tax. | METHOD (prompt instruction, not a factual claim) |
| 26 | ch07-money-for-a-solo-operator.md | - Registration for tax or sales tax, and what you must charge and report | METHOD (List of matters to take to a professional; no rule asserted) |
| 27 | ch07-money-for-a-solo-operator.md | With a 15% margin chosen by the owner, the price becomes 1,076.46 × 1.15 = 1,237.93, which the owner rounds to 1,240. | HYPOTHETICAL (Labelled practical example (hypothetical); 1,237.93 recomputed) |
| 28 | ch07-money-for-a-solo-operator.md | *Hypothetical figures.* The 25% is used only to show the arithmetic. | HYPOTHETICAL (Labelled hypothetical figures, explicitly not a tax rate) |
| 29 | ch07-money-for-a-solo-operator.md | It is not a tax rate and must not be copied; your obligations depend on your country, your registration and your income. | METHOD (Warning that directs to the reader's own obligations and adviser) |
| 30 | ch07-money-for-a-solo-operator.md | If 10% of average monthly receipts of 3,500 goes to the buffer, that is 350 a month, and the target takes about 27 months to reach (9,300 ÷ 350 = 26.6). | HYPOTHETICAL (Conditional worked example with stated inputs; 9,300 / 350 = 26.57 recomputed) |
| 31 | ch07-money-for-a-solo-operator.md | - [ ] I have named a qualified adviser for tax and contract questions. | METHOD (Reader checklist item) |
| 32 | ch09-boundaries-workload-and-burnout.md | **Planned capacity = sellable hours × (1 − reserve share).** With 22 sellable hours and a 30% reserve, planned capacity is 15.4 hours. | METHOD (The book's own formula; 22 × 0.7 = 15.4 recomputed) |
| 33 | ch09-boundaries-workload-and-burnout.md | *Hypothetical week.* Load = 16 ÷ 15.4 = 104% of planned capacity. | HYPOTHETICAL (Labelled hypothetical week; 103.9% recomputed) |
| 34 | ch09-boundaries-workload-and-burnout.md | Anything above 100% means the reserve is already being spent before the week starts. | METHOD (Follows by definition from the book's formula) |
| 35 | ch09-boundaries-workload-and-burnout.md | Three weeks in a row above 100% is a signal that capacity, price or scope needs to change, not that you should work longer evenings. | METHOD (The book's own decision rule) |
| 36 | ch10-admin-records-and-continuity.md | The periods depend on your country's rules and your contracts; confirm them with your accountant or lawyer. | METHOD (Directs reader to accountant or lawyer; no period asserted) |
| 37 | ch11-when-to-add-people-or-tools.md | Employment has legal and tax obligations that differ by country. | VERIFIED (UK employer duties (PAYE, minimum wage, employers' liability insurance): https://www.gov.uk/employing-staff (accessed 2 Dec 2026); US federal and state employer taxes and filings: https://www.sba.gov/business-g |
| 38 | ch11-when-to-add-people-or-tools.md | *A solo marketer spends 5 hours a week on social-media scheduling. | HYPOTHETICAL (Labelled practical example (hypothetical)) |
| 39 | ch11-when-to-add-people-or-tools.md | A contractor quotes 4 hours a week at 30 an hour, so 120 a week. | HYPOTHETICAL (Same labelled example; figures invented, no currency) |
| 40 | ch11-when-to-add-people-or-tools.md | Briefing and checking the contractor's work takes the marketer 1 hour a week, so the net time freed is 5 − 1 = 4 hours.* | HYPOTHETICAL (Same labelled example) |
| 41 | ch11-when-to-add-people-or-tools.md | *If the marketer can sell those 4 hours at the plannable rate of 56.47, they are worth 225.88 a week, and the net gain is 225.88 − 120 = 105.88 a week. | HYPOTHETICAL (Same labelled example; 225.88 and 105.88 recomputed) |
| 42 | ch12-the-twelve-month-review.md | (3) Stop one low-value service that used about 3 hours a week. | HYPOTHETICAL (Worked annual review with values stated as hypothetical) |
| 43 | ch13-finding-and-keeping-clients.md | List every entry whose next-action date has passed or is missing, then every entry in Proposal sent for more than 14 days. | METHOD (Instruction inside an untested prompt template) |
| 44 | ch14-contracts-risk-and-protection.md | A sole trader or sole proprietor is generally personally responsible for the business's debts; an incorporated company owned by one person may limit that respon... | VERIFIED (SBA: sole proprietors 'can be held personally liable for the debts and obligations of the business'; LLCs and corporations offer protection: https://www.sba.gov/business-guide/launch-your-business/choose-busine |
| 45 | ch14-contracts-risk-and-protection.md | Ask your lawyer or accountant which applies to you. | METHOD (Directs to professional) |
| 46 | ch14-contracts-risk-and-protection.md | This chapter explains the main areas of risk in plain terms and gives you the questions to take to a qualified lawyer, accountant or insurance adviser. | METHOD (Describes the chapter's content) |
| 47 | ch14-contracts-risk-and-protection.md | It is general educational guidance, not legal, tax or insurance advice. | METHOD (Disclaimer) |
| 48 | ch14-contracts-risk-and-protection.md | Ask your lawyer to help you prepare a standard agreement for your main offer, then reuse it. | METHOD (Advice directing to a lawyer) |
| 49 | ch14-contracts-risk-and-protection.md | The right-hand column gives questions to raise with your lawyer; it does not say what the answers should be. | METHOD (Describes the table) |
| 50 | ch14-contracts-risk-and-protection.md | Three practices reduce it, subject to what your contract and local law allow: take a deposit before starting new work; invoice on the day a milestone is accepte... | METHOD (The book's own practices, explicitly subject to contract and local law) |
| 51 | ch14-contracts-risk-and-protection.md | Tariq asked a lawyer to review a standard agreement based on his offer specification, added a change-approval clause and a deposit, and recorded his insurance r... | HYPOTHETICAL (Labelled practical example (hypothetical); character renamed from duplicate 'Kofi') |
| 52 | ch14-contracts-risk-and-protection.md | - [ ] My main offer uses a standard agreement reviewed by a qualified lawyer. | METHOD (Reader checklist item) |
| 53 | ch15-building-assets-that-work-without-you.md | Products bring new obligations: consumer-protection rules for digital goods, tax on digital sales, platform terms and refund policies. | QUALIFIED (general pointer listing areas to check with an adviser; no specific rule stated) |
| 54 | ch15-building-assets-that-work-without-you.md | Which rules apply depends on where you and your buyers are; in the European Union, for example, VAT on many cross-border sales to consumers is due in the buyer'... | VERIFIED (EU VAT One Stop Shop: place of supply for cross-border B2C services 'is in the Member State where the customer is established, has his permanent address or usually resides'; for distance sales of goods, where t |
| 55 | ch16-setting-up-in-ninety-days.md | - Prepare a standard agreement with a lawyer, based on the offer specification (Chapter 14). | METHOD (Setup task directing to a lawyer) |
