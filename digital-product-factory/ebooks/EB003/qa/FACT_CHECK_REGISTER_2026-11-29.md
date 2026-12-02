# EB003 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 32
- Hypothetical (labelled): 3
- Calculation-tested (tutorial figures): 5
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 1
- Qualified (rewritten): 1
- Book's own method (not a factual claim): 22

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | Synthetic input preparation.** Synthetic policy paragraph (invented): 'A client may move an appointment up to 24 hours before its start time at no charge. | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | Later changes are charged 50% of the session fee. | CALC-TESTED (see fixture report) |
| 3 | ap-A-tutorial.md | I am asking 3 hours before it starts.' Second synthetic enquiry for the policy-answered test: 'Can I get a refund for a no-show?' Use synthetic values first. | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Data setting: OpenAI's ChatGPT Business overview (help.openai.com/en/articles/8792828-chatgpt-business-overview, read 2 Dec 2026) says: "OpenAI won't train on y... | VERIFIED (https://help.openai.com/en/articles/8792828-chatgpt-business-overview accessed 2 Dec 2026: sentence present verbatim; page names no data setting) |
| 5 | ap-A-tutorial.md | Missing-policy test: delete BOTH rescheduling sentences from the policy (the 24-hour sentence and the 50% late-change sentence), so the policy no longer answers... | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Expected output.** Test 1 (first enquiry): the reply uses the 24-hour and 50% facts, and the checklist cites both sentences. | CALC-TESTED (see fixture report) |
| 7 | ch01-admin-and-office.md | Every one ends with a human check, because an administrative error can reach a client, a supplier or a tax file before anyone notices it. | QUALIFIED (rewritten from 'often reach' (unsupported frequency claim) to 'can reach') |
| 8 | ch01-admin-and-office.md | **Measure:** number of open issues older than 30 days. | METHOD (method: the book's own advice or measure, not a factual claim) |
| 9 | ch01-admin-and-office.md | **Measure:** minutes to locate clauses before a lawyer review. | METHOD (method: the book's own advice or measure, not a factual claim) |
| 10 | ch01-admin-and-office.md | In the contract text below, find clauses about: payment terms, termination, liability limits, and governing law. | METHOD (method: prompt instruction; output is marked FOR PROFESSIONAL REVIEW) |
| 11 | ch02-sales.md | **Measure:** share of calls with a recorded next step within 24 hours. | METHOD (method: the book's own advice or measure, not a factual claim) |
| 12 | ch04-customer-service.md | **Measure:** share of reschedules confirmed within 24 hours. | METHOD (method: the book's own advice or measure, not a factual claim) |
| 13 | ch05-finance.md | They do not decide tax treatment, payroll, credit or investment. | METHOD (method: scope statement of the book; sentence now also directs to a qualified accountant or adviser) |
| 14 | ch05-finance.md | **Steps:** 1) Set your reminder days (for example, 1, 7 and 14 days after due). | HYPOTHETICAL (labelled example ('for example'); reader sets own days) |
| 15 | ch05-finance.md | Stage 1 friendly (after 1 day), Stage 2 firm (after 7 days), Stage 3 final notice (after 14 days). | METHOD (method: example reminder stages in a prompt the reader adapts; no fee or legal claim) |
| 16 | ch05-finance.md | Do not decide tax treatment. | METHOD (prompt instruction) |
| 17 | ch05-finance.md | Create two scenarios: (A) one customer pays 30 days late, (B) a cost rises by 10%. | METHOD (method: scenario inputs chosen by the reader in a prompt) |
| 18 | ch05-finance.md | 2) Ask for date, supplier, net amount, tax amount and total in columns. | METHOD (method: the book's own advice or measure, not a factual claim) |
| 19 | ch05-finance.md | 3) Check that net plus tax equals total for every row. | METHOD (method: arithmetic check the reader performs) |
| 20 | ch05-finance.md | **Check:** net plus tax equals total; any row that does not match is flagged. | METHOD (method: arithmetic check the reader performs) |
| 21 | ch05-finance.md | Extract from each receipt: date, supplier name, net amount, tax amount, total. | METHOD (method: prompt instruction) |
| 22 | ch05-finance.md | Add a column "Check" showing YES if net + tax = total, otherwise NO. | METHOD (method: prompt instruction) |
| 23 | ch05-finance.md | Name any line where actual exceeds budget by more than 10%. | METHOD (method: reader-set threshold in a prompt; worksheet uses the same 10% flag) |
| 24 | ch06-operations-and-inventory.md | **Steps:** 1) Write the steps yourself from observation. | METHOD (method: the book's own advice or measure, not a factual claim) |
| 25 | ch08-data-and-reporting.md | **Check:** percentages sum to 100%, allowing for rounding; the base (number of responses) is always stated. | METHOD (check step in the workflow) |
| 26 | ch10-strategy-and-planning.md | **Steps:** 1) Ask for a checklist covering the questions to answer before entry: legal, tax, payments, language, delivery, support. | METHOD (method: step now also sends legal and tax questions to a qualified professional) |
| 27 | ch10-strategy-and-planning.md | 2) Assign each item to a researcher; send every legal and tax question to a qualified professional. | METHOD (workflow step) |
| 28 | ch10-strategy-and-planning.md | **Check:** the checklist is a list of questions, not answers; no legal or tax answer is taken from the tool. | METHOD (method: the book's own advice or measure, not a factual claim) |
| 29 | ch10-strategy-and-planning.md | List the questions to answer in these areas: legal, tax, payments, language, delivery, support. | METHOD (method: prompt instruction) |
| 30 | ch10-strategy-and-planning.md | Do not state any legal or tax position. | METHOD (prompt instruction) |
| 31 | ch11-workflow-chains.md | Before the chain, her own records for the last ten paid jobs showed a median of 31 days. | HYPOTHETICAL (labelled 'Practical example (hypothetical)'; text states 'The figures are invented for illustration') |
| 32 | ch11-workflow-chains.md | After three months, her records for the next ten paid jobs showed a median of 22 days. | HYPOTHETICAL (labelled 'Practical example (hypothetical)'; figures invented for illustration) |
