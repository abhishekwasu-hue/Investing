# EB003 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 30
- Hypothetical (labelled): 1
- Calculation-tested (tutorial figures): 6
- Vendor or legal statements, partly checked: 15
- Unverified: 8

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | Synthetic input preparation.** Synthetic policy paragraph (invented): 'A client may move an appointment up to 24 hours before its start time at no charge. | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | Later changes are charged 50% of the session fee. | CALC-TESTED (see fixture report) |
| 3 | ap-A-tutorial.md | I am asking 3 hours before it starts.' Second synthetic enquiry for the escalation test: 'Can I get a refund for a no-show?' Use synthetic values first. | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Data setting: OpenAI's ChatGPT Business overview (help.openai.com/en/articles/8792828-chatgpt-business-overview, read 29 Nov 2026) says: "OpenAI won't train on ... | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Missing-policy test: delete BOTH rescheduling sentences from the policy (the 24-hour sentence and the 50% late-change sentence), so the policy no longer answers... | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Expected output.** Test 1 (first enquiry): the reply uses the 24-hour and 50% facts, and the checklist cites both sentences. | CALC-TESTED (see fixture report) |
| 7 | ch01-admin-and-office.md | Every one ends with a human check, because administrative errors often reach a client, a supplier or a tax file before anyone notices. | VENDOR-PARTLY (see note) |
| 8 | ch01-admin-and-office.md | **Measure:** number of open issues older than 30 days. | UNVERIFIED |
| 9 | ch01-admin-and-office.md | **Measure:** minutes to locate clauses before a lawyer review. | VENDOR-PARTLY (see note) |
| 10 | ch01-admin-and-office.md | In the contract text below, find clauses about: payment terms, termination, liability limits, and governing law. | VENDOR-PARTLY (see note) |
| 11 | ch02-sales.md | **Measure:** share of calls with a recorded next step within 24 hours. | UNVERIFIED |
| 12 | ch04-customer-service.md | **Measure:** share of reschedules confirmed within 24 hours. | UNVERIFIED |
| 13 | ch05-finance.md | They do not decide tax treatment, payroll, credit or investment. | VENDOR-PARTLY (see note) |
| 14 | ch05-finance.md | **Steps:** 1) Set your reminder days (for example, 1, 7 and 14 days after due). | HYPOTHETICAL |
| 15 | ch05-finance.md | Stage 1 friendly (after 1 day), Stage 2 firm (after 7 days), Stage 3 final notice (after 14 days). | UNVERIFIED |
| 16 | ch05-finance.md | Do not decide tax treatment. | VENDOR-PARTLY (see note) |
| 17 | ch05-finance.md | Create two scenarios: (A) one customer pays 30 days late, (B) a cost rises by 10%. | UNVERIFIED |
| 18 | ch05-finance.md | 2) Ask for date, supplier, net amount, tax amount and total in columns. | VENDOR-PARTLY (see note) |
| 19 | ch05-finance.md | 3) Check that net plus tax equals total for every row. | VENDOR-PARTLY (see note) |
| 20 | ch05-finance.md | **Check:** net plus tax equals total; any row that does not match is flagged. | VENDOR-PARTLY (see note) |
| 21 | ch05-finance.md | Extract from each receipt: date, supplier name, net amount, tax amount, total. | VENDOR-PARTLY (see note) |
| 22 | ch05-finance.md | Add a column "Check" showing YES if net + tax = total, otherwise NO. | VENDOR-PARTLY (see note) |
| 23 | ch05-finance.md | Name any line where actual exceeds budget by more than 10%. | UNVERIFIED |
| 24 | ch06-operations-and-inventory.md | **Steps:** 1) Write the steps yourself from observation. | VENDOR-PARTLY (see note) |
| 25 | ch10-strategy-and-planning.md | **Steps:** 1) Ask for a checklist covering the questions to answer before entry: legal, tax, payments, language, delivery, support. | VENDOR-PARTLY (see note) |
| 26 | ch10-strategy-and-planning.md | **Check:** the checklist is a list of questions, not answers; no legal or tax answer is taken from the tool. | VENDOR-PARTLY (see note) |
| 27 | ch10-strategy-and-planning.md | List the questions to answer in these areas: legal, tax, payments, language, delivery, support. | VENDOR-PARTLY (see note) |
| 28 | ch10-strategy-and-planning.md | Do not state any legal or tax position. | VENDOR-PARTLY (see note) |
| 29 | ch11-workflow-chains.md | Before the chain, her own records for the last ten paid jobs showed a median of 31 days. | UNVERIFIED |
| 30 | ch11-workflow-chains.md | After three months, her records for the next ten paid jobs showed a median of 22 days. | UNVERIFIED |
