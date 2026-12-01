# EB006 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 35
- Hypothetical (labelled): 1
- Calculation-tested (tutorial figures): 6
- Vendor or legal statements, partly checked: 22
- Unverified: 6

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB006_reconciliation_and_aging.xlsx, sheets Reconciliation, Receivables aging, Cash movement | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | SUMIF and ROUND are not confirmed on the Google function list in this review. | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Aging as-of date H2 = 30 Nov 2026. | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Aging: days overdue E = `=MAX(0,$H$2-C2)`; bucket F uses the IF ladder on E. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Aging buckets: Current 450 (INV-1004); 1-30 days 500 (INV-1001); 31-60 days 1,200 (INV-1002); over 60 days 1,100 (INV-1003 and INV-1005); total 3,250; check YES... | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Dates typed as text give 0 days overdue for every invoice. | CALC-TESTED (see fixture report) |
| 8 | ap-A-tutorial.md | Ask an accountant to review the method before it is used for tax or for any filing. | VENDOR-PARTLY (see note) |
| 9 | ap-A-tutorial.md | Excel and Google Sheets not tested directly. | VENDOR-PARTLY (see note) |
| 10 | ap-A-tutorial.md | Google's SUMIF and ROUND were not confirmed on the function list in this review. | VENDOR-PARTLY (see note) |
| 11 | ap-B-case-studies.md | **Risks and limitations.** Tax questions still went to the accountant; the close does not replace advice. | VENDOR-PARTLY (see note) |
| 12 | ch01-bookkeeping-foundations.md | It is not the same as tax preparation, and it is not the same as financial analysis. | VENDOR-PARTLY (see note) |
| 13 | ch01-bookkeeping-foundations.md | They cannot decide what a transaction is for, whether a cost is allowable for tax, or whether a record is complete. | VENDOR-PARTLY (see note) |
| 14 | ch02-ai-tools-and-limits.md | They also make confident errors, and in bookkeeping an error that is not caught can flow into reports, tax returns and decisions. | VENDOR-PARTLY (see note) |
| 15 | ch02-ai-tools-and-limits.md | - Decide the tax treatment of any item, or whether it is deductible. | VENDOR-PARTLY (see note) |
| 16 | ch02-ai-tools-and-limits.md | Do not decide tax treatment. | VENDOR-PARTLY (see note) |
| 17 | ch02-ai-tools-and-limits.md | - **Using AI to decide tax treatment.** | VENDOR-PARTLY (see note) |
| 18 | ch03-document-capture-and-review.md | From the document text below, extract: Date, Supplier name, Invoice number, Net amount, Tax amount, Total, Currency. | VENDOR-PARTLY (see note) |
| 19 | ch03-document-capture-and-review.md | Check that net plus tax equals total; write YES or NO. | VENDOR-PARTLY (see note) |
| 20 | ch03-document-capture-and-review.md | Every drafted entry is reviewed against its document for: date, supplier, amount, tax, currency, and category. | VENDOR-PARTLY (see note) |
| 21 | ch05-receivables-and-collections.md | An invoice is correct when its customer, items, quantities, prices, tax lines, total, due date and payment terms match the agreed quote and your records. | VENDOR-PARTLY (see note) |
| 22 | ch05-receivables-and-collections.md | Those rules may require particular information, numbering or tax details. | VENDOR-PARTLY (see note) |
| 23 | ch05-receivables-and-collections.md | Confirm them with your accountant or tax adviser. | VENDOR-PARTLY (see note) |
| 24 | ch05-receivables-and-collections.md | A simple version has four buckets: current, 1–30 days overdue, 31–60 days, and over 60 days. | UNVERIFIED |
| 25 | ch05-receivables-and-collections.md | Send a firm reminder at 14 days overdue. | UNVERIFIED |
| 26 | ch05-receivables-and-collections.md | At 30 days overdue, stop automated reminders and review the account personally. | UNVERIFIED |
| 27 | ch05-receivables-and-collections.md | *A hypothetical marketing agency ("Northstar Creative", a fictional name) found that a quarter of its receivables were over 60 days overdue. | HYPOTHETICAL |
| 28 | ch06-payables-and-expenses.md | Whether a particular expense is allowable for tax is a question for your tax adviser, not for this routine. | VENDOR-PARTLY (see note) |
| 29 | ch07-month-end-close.md | - [ ] Payroll and tax items handled by the appropriate professional (not in this routine). | VENDOR-PARTLY (see note) |
| 30 | ch07-month-end-close.md | A management summary states, for the month: revenue, costs by main category, cash at the start and end, receivables over 30 days, payables due, and the three it... | UNVERIFIED |
| 31 | ch07-month-end-close.md | From these reconciled figures for [month], write a one-page management summary: revenue, costs by category, opening and closing cash, receivables over 30 days, ... | UNVERIFIED |
| 32 | ch08-reporting-and-cash-view.md | Using only the figures below (for two months, with arithmetic already checked), write three sentences of commentary: the largest change in profit, the largest c... | UNVERIFIED |
| 33 | ch09-working-with-your-accountant.md | An accountant or tax adviser does what this book cannot: they interpret the rules that apply to your business, prepare filings, and advise on decisions with leg... | VENDOR-PARTLY (see note) |
| 34 | ch09-working-with-your-accountant.md | - complete tax returns or filings; | VENDOR-PARTLY (see note) |
| 35 | ch09-working-with-your-accountant.md | When an AI tool and your accountant disagree, the accountant's advice prevails for tax and accounting matters. | VENDOR-PARTLY (see note) |
