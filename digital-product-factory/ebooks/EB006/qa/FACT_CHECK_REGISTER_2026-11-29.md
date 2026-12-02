# EB006 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 60
- Hypothetical (labelled): 6
- Calculation-tested (tutorial figures): 5
- Vendor or legal statements, partly checked: 34
- Unverified: 15

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB006_reconciliation_and_aging.xlsx, sheets Reconciliation, Receivables aging, Cash movement | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | All five named functions appear in Google Sheets' official function list, and SUMIF is documented for current versions of Excel. | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Aging as-of date H2 = 30 Nov 2026. | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Aging: days overdue E = `=MAX(0,$H$2-C2)`; bucket F uses the IF ladder on E. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Aging buckets: Current 450 (INV-1004); 1-30 days 500 (INV-1001); 31-60 days 1,200 (INV-1002); over 60 days 1,100 (INV-1003 and INV-1005); total 3,250; check YES... | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Ask an accountant to review the method before it is used for tax or for any filing. | VENDOR-PARTLY (see note) |
| 8 | ap-A-tutorial.md | Ask your own accountant to confirm it before you rely on it for tax or any filing. | VENDOR-PARTLY (see note) |
| 9 | ap-A-tutorial.md | Excel and Google Sheets were not tested directly, although every function it uses (IF, COUNT, ROUND, MAX and SUMIF) appears in Google Sheets' official function ... | VENDOR-PARTLY (see note) |
| 10 | ap-B-case-studies.md | None of them is tax, accounting or legal advice. | VENDOR-PARTLY (see note) |
| 11 | ap-B-case-studies.md | **What the owner did.** The owner built a budget from the previous year's records (Chapter 11), set a 10% variance threshold, and explained every line above it ... | UNVERIFIED |
| 12 | ch01-bookkeeping-foundations.md | It is not the same as tax preparation, and it is not the same as financial analysis. | VENDOR-PARTLY (see note) |
| 13 | ch01-bookkeeping-foundations.md | They cannot decide what a transaction is for, whether a cost is allowable for tax, or whether a record is complete. | VENDOR-PARTLY (see note) |
| 14 | ch01-bookkeeping-foundations.md | Which accounts you need, their names, and how each item is treated for tax are decisions for you and your accountant; do not adopt this list without that conver... | VENDOR-PARTLY (see note) |
| 15 | ch02-ai-tools-and-limits.md | They also make confident errors, and in bookkeeping an error that is not caught can flow into reports, tax returns and decisions. | VENDOR-PARTLY (see note) |
| 16 | ch02-ai-tools-and-limits.md | - Decide the tax treatment of any item, or whether it is deductible. | VENDOR-PARTLY (see note) |
| 17 | ch02-ai-tools-and-limits.md | Do not decide tax treatment. | VENDOR-PARTLY (see note) |
| 18 | ch02-ai-tools-and-limits.md | **Tasks not allowed.** Decide tax treatment; post entries without review; approve payments; change bank details; give advice to customers or staff on tax or leg... | VENDOR-PARTLY (see note) |
| 19 | ch02-ai-tools-and-limits.md | - **Using AI to decide tax treatment.** | VENDOR-PARTLY (see note) |
| 20 | ch03-document-capture-and-review.md | From the document text below, extract: Date, Supplier name, Invoice number, Net amount, Tax amount, Total, Currency. | VENDOR-PARTLY (see note) |
| 21 | ch03-document-capture-and-review.md | Check that net plus tax equals total; write YES or NO. | VENDOR-PARTLY (see note) |
| 22 | ch03-document-capture-and-review.md | Every drafted entry is reviewed against its document for: date, supplier, amount, tax, currency, and category. | VENDOR-PARTLY (see note) |
| 23 | ch05-receivables-and-collections.md | An invoice is correct when its customer, items, quantities, prices, tax lines, total, due date and payment terms match the agreed quote and your records. | VENDOR-PARTLY (see note) |
| 24 | ch05-receivables-and-collections.md | Those rules may require particular information, numbering or tax details. | VENDOR-PARTLY (see note) |
| 25 | ch05-receivables-and-collections.md | Confirm them with your accountant or tax adviser. | VENDOR-PARTLY (see note) |
| 26 | ch05-receivables-and-collections.md | A simple version has four buckets: current, 1–30 days overdue, 31–60 days, and over 60 days. | UNVERIFIED |
| 27 | ch05-receivables-and-collections.md | Send a firm reminder at 7 days overdue, and phone at 14 days. | UNVERIFIED |
| 28 | ch05-receivables-and-collections.md | At 30 days overdue, stop automated reminders, send a final written notice and review the account personally. | UNVERIFIED |
| 29 | ch05-receivables-and-collections.md | *Synthetic data from the workbook.* More than a third of the money owed is over 60 days late. | UNVERIFIED |
| 30 | ch05-receivables-and-collections.md | *Hypothetical routine.* The stages, wording and any late-payment charges must follow your contract terms and the law where you trade. | HYPOTHETICAL |
| 31 | ch05-receivables-and-collections.md | - **Dates and terms:** the invoice date, the due date (not only "30 days"), and the payment terms agreed in the contract. | UNVERIFIED |
| 32 | ch05-receivables-and-collections.md | *A hypothetical marketing agency ("Northstar Creative", a fictional name) found that a quarter of its receivables were over 60 days overdue. | HYPOTHETICAL |
| 33 | ch06-payables-and-expenses.md | Whether a particular expense is allowable for tax is a question for your tax adviser, not for this routine. | VENDOR-PARTLY (see note) |
| 34 | ch06-payables-and-expenses.md | *Synthetic example:* two lines for the same cleaning supplier, same amount, invoice numbers 2045 and 2045A. | HYPOTHETICAL |
| 35 | ch06-payables-and-expenses.md | Whether a claimed cost is treated as a business expense for tax, and how, is a question for your accountant; the policy governs evidence and approval, not tax t... | VENDOR-PARTLY (see note) |
| 36 | ch07-month-end-close.md | - [ ] Other balances checked: aged receivables and payables totals agree with the ledger, and loan, tax and payroll balances agree with the lender's statement o... | VENDOR-PARTLY (see note) |
| 37 | ch07-month-end-close.md | - [ ] Payroll and tax items handled by the appropriate professional (not in this routine). | VENDOR-PARTLY (see note) |
| 38 | ch07-month-end-close.md | A management summary states, for the month: revenue, costs by main category, cash at the start and end, receivables over 30 days, payables due, and the three it... | UNVERIFIED |
| 39 | ch07-month-end-close.md | From these reconciled figures for [month], write a one-page management summary: revenue, costs by category, opening and closing cash, receivables over 30 days, ... | UNVERIFIED |
| 40 | ch08-reporting-and-cash-view.md | Using only the figures below (for two months, with arithmetic already checked), write three sentences of commentary: the largest change in profit, the largest c... | UNVERIFIED |
| 41 | ch08-reporting-and-cash-view.md | Extend the same table forward: for each of the next three months, enter expected cash in from invoices already issued and regular customers, and expected cash o... | VENDOR-PARTLY (see note) |
| 42 | ch08-reporting-and-cash-view.md | Two causes: a quarterly insurance payment of 1,500 fell in this month (timing), and receipts were lower because two large invoices are now over 30 days overdue ... | UNVERIFIED |
| 43 | ch09-working-with-your-accountant.md | An accountant or tax adviser does what this book cannot: they interpret the rules that apply to your business, prepare filings, and advise on decisions with leg... | VENDOR-PARTLY (see note) |
| 44 | ch09-working-with-your-accountant.md | - complete tax returns or filings; | VENDOR-PARTLY (see note) |
| 45 | ch09-working-with-your-accountant.md | When an AI tool and your accountant disagree, the accountant's advice prevails for tax and accounting matters. | VENDOR-PARTLY (see note) |
| 46 | ch11-budgets-and-variance.md | If you have no history, build the budget from known commitments (rent, subscriptions, insurance) and conservative estimates for income, and mark the estimates c... | UNVERIFIED |
| 47 | ch11-budgets-and-variance.md | Decide a threshold in advance — for example, any line more than 10% above or below budget — and explain every line that crosses it. | HYPOTHETICAL |
| 48 | ch11-budgets-and-variance.md | Do not suggest tax treatment. | VENDOR-PARTLY (see note) |
| 49 | ch11-budgets-and-variance.md | In the first quarter, software subscriptions ran 15% over budget. | UNVERIFIED |
| 50 | ch12-margin-and-break-even.md | Gross profit is 20,000 and the gross margin is 20,000 ÷ 50,000 = 40%. | UNVERIFIED |
| 51 | ch12-margin-and-break-even.md | **Operating profit = gross profit − overheads = 20,000 − 12,000 = 8,000,** which is 16% of sales. | UNVERIFIED |
| 52 | ch12-margin-and-break-even.md | Statutory accounts, tax calculations and the treatment of items such as equipment, loans and owner's drawings follow rules that differ by country; your accounta... | VENDOR-PARTLY (see note) |
| 53 | ch12-margin-and-break-even.md | Use the management view to understand the business, not as a tax figure. | VENDOR-PARTLY (see note) |
| 54 | ch12-margin-and-break-even.md | In this book's simple example, the direct costs (materials and subcontractors) are treated as fully variable and the overheads as fully fixed, so the contributi... | HYPOTHETICAL |
| 55 | ch12-margin-and-break-even.md | *A hypothetical catering business calculated its overall gross margin at about 40% and was surprised to find, when it split the figures, that weddings ran at a ... | HYPOTHETICAL |
| 56 | ch12-margin-and-break-even.md | - [ ] I treat these figures as a management view, not as tax or statutory figures. | VENDOR-PARTLY (see note) |
| 57 | ch13-fraud-red-flags-and-controls.md | From the payment list below, list for human review: (1) payments to suppliers not in the approved supplier list, (2) pairs of payments to the same supplier with... | UNVERIFIED |
| 58 | ch16-payroll-records-and-controls.md | Pay calculations, deductions, filings and payment dates are governed by employment and tax rules that vary by country and change often. | VENDOR-PARTLY (see note) |
| 59 | ch16-payroll-records-and-controls.md | This chapter does not explain those rules and gives no payroll, tax or employment advice. | VENDOR-PARTLY (see note) |
| 60 | ch16-payroll-records-and-controls.md | Retention periods for payroll records are set by law in many countries; confirm them with your adviser and record them in your records table. | VENDOR-PARTLY (see note) |
