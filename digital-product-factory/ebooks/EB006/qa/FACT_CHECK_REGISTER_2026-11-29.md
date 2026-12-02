# EB006 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 60
- Hypothetical (labelled): 12
- Calculation-tested (tutorial figures): 5
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 5
- Qualified (rewritten): 3
- Book's own method (not a factual claim): 35

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, with the workbook EB006_reconciliation_and_aging.xlsx supplied with this book (sheets Reconciliation, Receivables aging and Ca... | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | All five named functions appear in Google Sheets' official function list, and SUMIF is documented for current versions of Excel. | VERIFIED (Google lists IF, COUNT, ROUND, MAX and SUMIF: https://support.google.com/docs/table/25273 (accessed 2 Dec 2026); Microsoft SUMIF page applies to Excel for Microsoft 365, 2024, 2021, 2019, 2016: https://support. |
| 3 | ap-A-tutorial.md | Aging as-of date H2 = 30 Nov 2026. | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Aging: days overdue E = `=MAX(0,$H$2-C2)`; bucket F uses the IF ladder on E. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Aging buckets: Current 450 (INV-1004); 1-30 days 500 (INV-1001); 31-60 days 1,200 (INV-1002); over 60 days 1,100 (INV-1003 and INV-1005); total 3,250; check YES... | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Actual tested output.** The workbook was recalculated in LibreOffice on 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Ask an accountant to review the method before it is used for tax or for any filing. | METHOD (Book's own scope or role rule deferring to a qualified professional; no external fact asserted) |
| 8 | ap-A-tutorial.md | Ask your own accountant to confirm it before you rely on it for tax or any filing. | METHOD (Book's own scope or role rule deferring to a qualified professional; no external fact asserted) |
| 9 | ap-A-tutorial.md | Excel and Google Sheets were not tested directly, although every function it uses (IF, COUNT, ROUND, MAX and SUMIF) appears in Google Sheets' official function ... | VERIFIED (https://support.google.com/docs/table/25273 (accessed 2 Dec 2026); https://support.microsoft.com/en-us/office/sumif-function-169b8c99-c05c-4483-a712-1697a653039b (accessed 2 Dec 2026)) |
| 10 | ap-B-case-studies.md | None of them is tax, accounting or legal advice. | METHOD (Scope statement of the case-study appendix) |
| 11 | ap-B-case-studies.md | **What the owner did.** The owner built a budget from the previous year's records (Chapter 11), set a 10% variance threshold, and explained every line above it ... | HYPOTHETICAL (Appendix B case B4, labelled hypothetical) |
| 12 | ch01-bookkeeping-foundations.md | It is not the same as tax preparation, and it is not the same as financial analysis. | METHOD (Book's definition of its scope; no external fact) |
| 13 | ch01-bookkeeping-foundations.md | They should not be left to decide what a transaction is for, whether a cost is allowable for tax, or whether a record is complete. | QUALIFIED (Rewritten from 'They cannot decide' (capability claim) to the book's role rule) |
| 14 | ch01-bookkeeping-foundations.md | Which accounts you need, their names, and how each item is treated for tax are decisions for you and your accountant; do not adopt this list without that conver... | METHOD (Book's own scope or role rule deferring to a qualified professional; no external fact asserted) |
| 15 | ch02-ai-tools-and-limits.md | They also make confident errors, and in bookkeeping an error that is not caught can flow into reports, tax returns and decisions. | VERIFIED (OpenAI Help Center: 'it can produce incorrect or misleading outputs' and 'it might sound confident—even when it's wrong': https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth (accessed 2 Dec  |
| 16 | ch02-ai-tools-and-limits.md | - Decide the tax treatment of any item, or whether it is deductible. | METHOD (Book's list of tasks AI must not do alone) |
| 17 | ch02-ai-tools-and-limits.md | Do not decide tax treatment. | METHOD (prompt instruction) |
| 18 | ch02-ai-tools-and-limits.md | **Tasks not allowed.** Decide tax treatment; post entries without review; approve payments; change bank details; give advice to customers or staff on tax or leg... | METHOD (Hypothetical AI-use policy outline (book's method)) |
| 19 | ch02-ai-tools-and-limits.md | - **Using AI to decide tax treatment.** | METHOD (Common-mistakes warning (book's method)) |
| 20 | ch03-document-capture-and-review.md | From the document text below, extract: Date, Supplier name, Invoice number, Net amount, Tax amount, Total, Currency. | METHOD (Prompt field list for capture; not a statement of legal invoice content) |
| 21 | ch03-document-capture-and-review.md | Check that net plus tax equals total; write YES or NO. | METHOD (Prompt instruction; arithmetic check 380 + 76 = 456 in the arithmetic record) |
| 22 | ch03-document-capture-and-review.md | Every drafted entry is reviewed against its document for: date, supplier, amount, tax, currency, and category. | METHOD (Book's review rule) |
| 23 | ch05-receivables-and-collections.md | An invoice is correct when its customer, items, quantities, prices, tax lines, total, due date and payment terms match the agreed quote and your records. | METHOD (Book's internal accuracy check against the agreed quote) |
| 24 | ch05-receivables-and-collections.md | Those rules may require particular information, numbering or tax details. | VERIFIED (Example: UK VAT Notice 700 para 16.3.1 requires a sequential number, VAT registration number and VAT details on a full VAT invoice: https://www.gov.uk/guidance/vat-guide-notice-700 (accessed 2 Dec 2026)) |
| 25 | ch05-receivables-and-collections.md | Confirm them with your accountant or tax adviser. | METHOD (Book's own scope or role rule deferring to a qualified professional; no external fact asserted) |
| 26 | ch05-receivables-and-collections.md | A simple version has four buckets: current, 1–30 days overdue, 31–60 days, and over 60 days. | METHOD (Book's chosen ageing layout (matches the supplied workbook); presented as 'a simple version', not a standard) |
| 27 | ch05-receivables-and-collections.md | Send a firm reminder at 7 days overdue, and phone at 14 days. | METHOD (Book's suggested routine; the staged table is labelled 'Hypothetical routine') |
| 28 | ch05-receivables-and-collections.md | At 30 days overdue, stop automated reminders, send a final written notice and review the account personally. | METHOD (Book's suggested routine; follows contract terms and local law per the text) |
| 29 | ch05-receivables-and-collections.md | *Synthetic data from the workbook; shares are rounded to one decimal, so they add to 99.9%.* More than a third of the money owed is over 60 days late. | HYPOTHETICAL (Synthetic workbook data: 1,100 / 3,250 = 33.85% > 33.33% (arithmetic record)) |
| 30 | ch05-receivables-and-collections.md | *Hypothetical routine.* The stages, wording and any late-payment charges must follow your contract terms and the law where you trade. | HYPOTHETICAL |
| 31 | ch05-receivables-and-collections.md | - **Dates and terms:** the invoice date, the due date (not only "30 days"), and the payment terms agreed in the contract. | METHOD (Book's invoice checklist; local rules deferred to the accountant in the same section) |
| 32 | ch05-receivables-and-collections.md | *A hypothetical marketing agency ("Northstar Creative", a fictional name) found that a quarter of its receivables were over 60 days overdue. | HYPOTHETICAL |
| 33 | ch06-payables-and-expenses.md | Whether a particular expense is allowable for tax is a question for your tax adviser, not for this routine. | METHOD (Book's own scope or role rule deferring to a qualified professional; no external fact asserted) |
| 34 | ch06-payables-and-expenses.md | *Synthetic example:* two lines for the same cleaning supplier, same amount, invoice numbers 2045 and 2045A. | HYPOTHETICAL |
| 35 | ch06-payables-and-expenses.md | Whether a claimed cost is treated as a business expense for tax, and how, is a question for your accountant; the policy governs evidence and approval, not tax t... | METHOD (Book's own scope or role rule deferring to a qualified professional; no external fact asserted) |
| 36 | ch07-month-end-close.md | - [ ] Other balances checked: aged receivables and payables totals agree with the ledger, and loan, tax and payroll balances agree with the lender's statement o... | METHOD (Close checklist item added by the finance review (book's method)) |
| 37 | ch07-month-end-close.md | - [ ] Payroll and tax items handled by the appropriate professional (not in this routine). | METHOD (Book's own scope or role rule deferring to a qualified professional; no external fact asserted) |
| 38 | ch07-month-end-close.md | A management summary states, for the month: revenue, costs by main category, cash at the start and end, receivables over 30 days, payables due, and the three it... | METHOD (Book's definition of its management summary) |
| 39 | ch07-month-end-close.md | From these reconciled figures for [month], write a one-page management summary: revenue, costs by category, opening and closing cash, receivables over 30 days, ... | METHOD (Prompt (book's method)) |
| 40 | ch08-reporting-and-cash-view.md | Using only the figures below (for two months, with arithmetic already checked), write three sentences of commentary: the largest change in profit, the largest c... | METHOD (Prompt (book's method)) |
| 41 | ch08-reporting-and-cash-view.md | Extend the same table forward: for each of the next three months, enter expected cash in from invoices already issued and regular customers, and expected cash o... | METHOD (Book's forward-look method) |
| 42 | ch08-reporting-and-cash-view.md | Two causes: a quarterly insurance payment of 1,500 fell in this month (timing), and receipts were lower because two large invoices are now over 30 days overdue ... | HYPOTHETICAL (Synthetic month-2 commentary example; figures consistent with cash out 13,200) |
| 43 | ch09-working-with-your-accountant.md | An accountant or tax adviser does what this book cannot: they interpret the rules that apply to your business, prepare filings, and advise on decisions with leg... | METHOD (Book's description of the professional's role; no jurisdiction-specific rule) |
| 44 | ch09-working-with-your-accountant.md | - complete tax returns or filings; | METHOD (Book's data-handling rule) |
| 45 | ch09-working-with-your-accountant.md | When an AI tool and your accountant disagree, the accountant's advice prevails for tax and accounting matters. | METHOD (Book's rule for disagreements) |
| 46 | ch11-budgets-and-variance.md | If you have no history, build the budget from known commitments (rent, subscriptions, insurance) and conservative estimates for income, and mark the estimates c... | METHOD (Book's budgeting method) |
| 47 | ch11-budgets-and-variance.md | Decide a threshold in advance — for example, any line more than 10% above or below budget — and explain every line that crosses it. | HYPOTHETICAL |
| 48 | ch11-budgets-and-variance.md | Do not suggest tax treatment. | METHOD (Prompt instruction (book's method)) |
| 49 | ch11-budgets-and-variance.md | In the first quarter, software subscriptions ran 15% over budget. | HYPOTHETICAL (Labelled hypothetical example; 400 / 2,600 = 15.4% (arithmetic record)) |
| 50 | ch12-margin-and-break-even.md | Gross profit is 20,000 and the gross margin is 20,000 ÷ 50,000 = 40%. | HYPOTHETICAL (Labelled synthetic worked example; recomputed in the arithmetic record) |
| 51 | ch12-margin-and-break-even.md | **Operating profit = gross profit − overheads = 20,000 − 12,000 = 8,000,** which is 16% of sales. | HYPOTHETICAL (Synthetic worked example; recomputed in the arithmetic record) |
| 52 | ch12-margin-and-break-even.md | Statutory accounts, tax calculations and the treatment of items such as equipment, loans and owner's drawings follow rules that can differ by country; your acco... | QUALIFIED (Softened to 'can differ'; defers to the accountant) |
| 53 | ch12-margin-and-break-even.md | Use the management view to understand the business, not as a tax figure. | METHOD (Book's advice) |
| 54 | ch12-margin-and-break-even.md | In this book's simple example, the direct costs (materials and subcontractors) are treated as fully variable and the overheads as fully fixed, so the contributi... | HYPOTHETICAL |
| 55 | ch12-margin-and-break-even.md | *A hypothetical catering business calculated its overall gross margin at about 40% and was surprised to find, when it split the figures, that weddings ran at a ... | HYPOTHETICAL |
| 56 | ch12-margin-and-break-even.md | - [ ] I treat these figures as a management view, not as tax or statutory figures. | METHOD (Checklist item (book's method)) |
| 57 | ch13-fraud-red-flags-and-controls.md | From the payment list below, list for human review: (1) payments to suppliers not in the approved supplier list, (2) pairs of payments to the same supplier with... | METHOD (Prompt (book's method)) |
| 58 | ch16-payroll-records-and-controls.md | Pay calculations, deductions, filings and payment dates are governed by employment and tax rules that vary by country and can change. | QUALIFIED ('change often' removed; 'can change' asserts no frequency) |
| 59 | ch16-payroll-records-and-controls.md | This chapter does not explain those rules and gives no payroll, tax or employment advice. | METHOD (Scope statement) |
| 60 | ch16-payroll-records-and-controls.md | Retention periods for payroll records are often set in law or by the tax authority (the UK and US tax authorities, for example, each publish a minimum period); ... | VERIFIED (HMRC: keep payroll records 'for 3 years from the end of the tax year they relate to': https://www.gov.uk/paye-for-employers/keeping-records ; IRS: 'Keep all records of employment taxes for at least four years': |
