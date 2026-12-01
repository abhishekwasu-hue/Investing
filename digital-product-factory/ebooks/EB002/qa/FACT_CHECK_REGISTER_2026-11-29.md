# EB002 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 23
- Hypothetical (labelled): 0
- Calculation-tested (tutorial figures): 3
- Vendor or legal statements, partly checked: 10
- Unverified: 10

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
| 8 | ch01-the-one-person-company.md | She first measured her working week for a month: 32 billable hours, 9 hours on client emails, 4 hours on invoices, and 6 hours of unplanned fixes. | UNVERIFIED |
| 9 | ch02-choosing-a-business-model.md | Hours per week you can sell: total working hours minus admin and planning time (usually 30–40%). | UNVERIFIED |
| 10 | ch02-choosing-a-business-model.md | - The main bottleneck and how you would handle a 50% increase in demand | UNVERIFIED |
| 11 | ch02-choosing-a-business-model.md | - [ ] I have chosen one primary model for the next 12 months. | UNVERIFIED |
| 12 | ch04-weekly-operating-routine.md | Plan only about 70% of your sellable hours. | UNVERIFIED |
| 13 | ch04-weekly-operating-routine.md | Reserve to keep: 30%. | UNVERIFIED |
| 14 | ch04-weekly-operating-routine.md | - [ ] I plan no more than 70% of sellable hours. | UNVERIFIED |
| 15 | ch04-weekly-operating-routine.md | - **Planning 100% of your hours.** Any surprise breaks the week. | UNVERIFIED |
| 16 | ch07-money-for-a-solo-operator.md | It does not give tax, accounting, legal or investment advice. | VENDOR-PARTLY (see note) |
| 17 | ch07-money-for-a-solo-operator.md | Registration, invoicing rules, tax treatment, insurance and any retirement or investment decisions depend on your jurisdiction and your situation. | VENDOR-PARTLY (see note) |
| 18 | ch07-money-for-a-solo-operator.md | **Operating:** money for running costs in the next 30 days. | UNVERIFIED |
| 19 | ch07-money-for-a-solo-operator.md | **Tax and obligations:** money set aside for amounts you may owe, to be confirmed by your professional adviser. | VENDOR-PARTLY (see note) |
| 20 | ch07-money-for-a-solo-operator.md | Do not recalculate tax. | VENDOR-PARTLY (see note) |
| 21 | ch07-money-for-a-solo-operator.md | - Registration for tax or sales tax, and what you must charge and report | VENDOR-PARTLY (see note) |
| 22 | ch07-money-for-a-solo-operator.md | - [ ] I have named a qualified adviser for tax and contract questions. | VENDOR-PARTLY (see note) |
| 23 | ch11-when-to-add-people-or-tools.md | Employment has legal and tax obligations that differ by country. | VENDOR-PARTLY (see note) |
