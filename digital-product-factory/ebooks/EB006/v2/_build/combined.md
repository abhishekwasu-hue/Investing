# About this edition

This guide shows how a small business can use AI tools to support its bookkeeping: capturing documents, drafting categories for review, checking arithmetic, preparing reconciliations, and setting up a month-end routine with controls and an audit trail.

**What this book does not do.** It gives no tax advice, no accounting standard interpretation, and no legal advice. Tax treatment, tax filings, statutory accounts, payroll and financial decisions must be handled or reviewed by a qualified professional in your jurisdiction. The AI tools in this book are assistants; they do not replace an accountant or the owner's judgement.

**How to use it.** Read Chapters 1–3 first, then set up the close routine in Chapter 11. Check every number the tools produce against its source before it reaches a ledger or a report.

## How to read the colour system

::: {.objectives}
::: {.box-title}
Learning objectives
:::

Gold: what you will be able to do by the end of the chapter.
:::

::: {.takeaway}
::: {.box-title}
Key takeaways
:::

Green: the points to keep, and practical examples.
:::

::: {.prompt}
::: {.box-title}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked untested unless a test record is given.
:::

::: {.warning}
::: {.box-title}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## Testing status of this edition

The prompts in this book have been checked for structure only. They were not run against live AI services by the author. Test each on synthetic data and record your own results before relying on it.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

General educational guidance only. Not accounting, tax, legal or financial advice. Not reviewed or endorsed by any accountancy body or tax authority. Tax rules, accounting standards and reporting obligations differ by jurisdiction and change. Consult a qualified accountant or tax adviser before filing, before preparing statutory accounts, and before any tax decision.

*Author: Sharayu Gaigole.*


::: {.part-royal}
# Chapter 1: Bookkeeping Foundations

::: {.chapter-tag}
PART I · CHAPTER 1
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- List the core records and keep each linked to a document.
- Write a chart of accounts with definitions.
- Apply five control rules.
:::


Bookkeeping is the discipline of recording every money movement in your business accurately, consistently and in a way you can later prove. It is not the same as tax preparation, and it is not the same as financial analysis. Good bookkeeping makes both possible: it gives an accountant reliable records, and it gives you a true picture of cash and profit.

AI tools can help with the repetitive parts of bookkeeping. They cannot decide what a transaction is for, whether a cost is allowable for tax, or whether a record is complete. This chapter lays the foundations: the records you need, the chart of accounts that organises them, and the control rules that stop errors compounding.

## The core records

Keep these records for every business, in one place:

- **Sales records:** invoices issued, receipts for cash sales, payment processor reports.
- **Purchase records:** supplier invoices, receipts, subscription statements.
- **Bank and card statements:** the source of truth for money in and out.
- **Payroll records:** if you have staff, these are handled under your payroll obligations, with professional advice.
- **Asset and loan records:** equipment purchased, loans taken, and repayments.
- **Documents supporting each entry:** the invoice or receipt, linked to the transaction.

The rule: every transaction in the books must be traceable to a document or a bank line.

## The chart of accounts

A chart of accounts is the list of categories used to group transactions. A simple version for a small service business might include: Sales, Cost of sales, Software, Rent, Utilities, Travel, Bank charges, Professional fees, Owner drawings, and Unknown. Your accountant may require a different structure; use theirs if they provide one.

Write the chart in one table with a short definition of each category. The definitions prevent the same cost being placed in different categories by different people.

### A sample chart of accounts

The table below is the chart used in the worked examples in this book. It belongs to a fictional small product business ("Meadowbrook Candles"). Treat it as a pattern to adapt, not as a required structure.

| Account | Type | What goes in | What does not go in |
|---------------------------------------|---------------------------------|----------------------------------------------------|----------------------------------------------------|
| Bank | Asset | Money in and out of the business account | Owner's personal spending |
| Receivables | Asset | Invoices issued and not yet paid | Cash sales already banked |
| Inventory | Asset | Stock held for sale, at cost | Items used up in the business itself |
| Prepayments | Asset | Costs paid in advance for later months | Costs that are already used up |
| Equipment | Asset | Items kept for use over several years | Small items used up quickly |
| Payables | Liability | Supplier bills received and not yet paid | Bills not yet received (see accruals) |
| Accrued expenses | Liability | Costs used but not yet billed | Bills already entered in Payables |
| Payroll liabilities | Liability | Amounts withheld or due to be paid over | Net pay already paid to staff |
| Loan | Liability | Principal still owed to the lender | Interest paid (an expense) |
| Owner equity | Equity | Money put in and profits kept | Day-to-day costs |
| Sales | Income | Revenue from customers | Loans received, owner's money put in |
| Cost of sales | Expense | Direct cost of the goods sold | Rent, wages of non-production staff |
| Operating costs (several accounts) | Expense | Rent, utilities, software, marketing and similar | Purchases of stock or equipment |
| Unknown | Temporary | Items awaiting a document or decision | Anything that has a known purpose |

The "Type" column matters later. Assets, liabilities and equity describe what the business owns, owes and is worth on a date. Income and expense accounts describe what happened over a period. Chapter 3 shows how the two groups connect.

### The weekly rhythm

A routine that runs weekly keeps the month-end close short. The table lists a minimum rhythm; adapt the frequency to the volume of your transactions.

| Task | How often | Who | Evidence |
|----------------------------------------------------|----------------------------|---------------------------------------|---------------------------------------|
| Collect and capture documents | Weekly | Bookkeeper | Capture log updated |
| Clear the Unknown category | Weekly | Bookkeeper, with owner for queries | Unknown balance shown as zero or itemised |
| Check bank balance against the bank's own record | Weekly | Owner | Dated note |
| Review overdue invoices | Weekly | Owner | Aging report with notes |
| Approve and pay supplier bills | Per payment run | Owner or second person | Approval recorded |

### Where to keep the books

Choose the tool after you have written the chart of accounts and the control rules, not before. Compare the options on questions you can check yourself:

1. **Can a second person review entries?** A single shared spreadsheet with no history gives weak evidence of who changed what.
2. **Can you attach or link a document to each entry?**
3. **Can a closed month be locked, or changes made only as dated adjustments?**
4. **Can your accountant read the records directly, or must you export them?**
5. **Can you export your complete data in a readable format?** You will need this if you change tools or if you are asked for records.

Read the vendor's own documentation for what a given product does; this book does not describe any product's features. Record the date you checked.

## Control rules for a small business

1. One person records transactions; a different person (or you) reviews them.
2. Every entry has a supporting document or bank line.
3. Unknown items are placed in an "Unknown" category, reviewed weekly, and never left at month-end.
4. Changes to a closed period are recorded as adjustments with a reason, not by editing the original.
5. Access to banking and accounting files is limited to people who need it.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical design studio ("Pixel & Pine", a fictional name) had its costs spread across four categories in different spreadsheets. After defining the chart and writing the control rules, the owner found that software subscriptions had been recorded under three different names. The chart resolved the naming, and the first clean month took less time to close than the previous one.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Core records are kept in one place, linked to transactions.
- [ ] A chart of accounts with definitions is written and agreed with the accountant.
- [ ] Control rules are written, including the review step.
- [ ] Unknown items have a weekly review.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Recording transactions without documents.**
- **Using categories that overlap.**
- **Editing closed periods silently.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every transaction traces to a document or a bank line.
- Unknown items are cleared weekly, never left to month-end.
- Closed periods change only through dated adjustments.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write your chart of accounts with definitions and check it with your accountant before use.
:::
:::
:::


::: {.part-royal}
# Chapter 2: AI Tools in Bookkeeping, and Their Limits

::: {.chapter-tag}
PART I · CHAPTER 2
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Separate AI tasks that are allowed from those that are not.
- Test a categorisation feature on known transactions.
- Read vendor data terms and record the date.
:::


Accounting software and AI assistants now include automated categorisation, document reading and reconciliation suggestions. These features can save real time. They also make confident errors, and in bookkeeping an error that is not caught can flow into reports, tax returns and decisions. This chapter explains what AI can responsibly do in bookkeeping, what it cannot do, and how to decide which tool features to use.

## What AI can responsibly do

- Read a receipt or invoice and draft its date, supplier, amounts and a suggested category, for a person to check.
- Suggest a category for a bank line from your chart of accounts, with a confidence rating.
- Recalculate totals, differences and balances that you have given it, showing the arithmetic.
- Draft a description or a query to a supplier for a missing invoice.
- Summarise a period's transactions for the owner's review.

## What AI must not do alone

- Decide the tax treatment of any item, or whether it is deductible.
- Post entries to the ledger without a person's approval.
- Close a period or change a closed period.
- Decide whether a document is genuine.
- Create or alter a document that will be used as evidence (for example, an invoice).

## Evaluating a tool feature

Before using a feature, test it:

1. Take 50 past transactions where you know the correct category.
2. Run the feature without showing it your answers.
3. Count the correct, incorrect and unknown results.
4. Decide which confidence levels you will accept without review.

Repeat the test after any change in the tool or the chart of accounts. Check the vendor's current documentation for what the feature does with your data, and whether data is used to train models; record the date you checked.

## Reading the test result

The fifty-line test is only useful if you read it by confidence label, not just in total. The next table extends the plumbing example in this chapter (all figures hypothetical): of the fifty lines, forty were labelled High and ten Low.

| Confidence label | Lines | Correct | Wrong | Wrong share |
|--------------------------------------------|--------------------------:|---------------------------------:|--------------------------:|--------------------------:|
| High | 40 | 33 | 7 | 17.5% |
| Low | 10 | 1 | 9 | 90.0% |
| **All** | **50** | **34** | **16** | **32.0%** |

Three things follow from the arithmetic, and none needs any assumption:

- **The overall result hides the risk.** Thirty-four of fifty correct is 68.0%, but the High label was wrong on 7 of 40 lines (17.5%). A label that is wrong more than one time in six cannot be accepted without review.
- **The Low label did its job.** It was wrong on 9 of 10 lines, so a person reviewing every Low line catches nearly all the errors that carry that label.
- **A small sample gives a rough guide only.** Fifty lines is a practical check, not a measurement of the tool's accuracy on all your future transactions. Repeat it when the tool, your chart or your supplier mix changes.

## Should AI do this task? Four questions

Use the four questions below for any task you are tempted to hand to an AI tool. If the answer to any question is "no", keep a person in the lead for that task.

| Question | If the answer is no |
|----------------------------------------------------|----------------------------------------------------|
| 1. Can a person check the output against a source document in less time than doing the task from scratch? | The tool saves no time; do not use it for this task |
| 2. Is the data safe to share, after redaction, under the tool's data terms? | Do not paste it; use a tool you control, or do the task by hand |
| 3. Would an error be caught before it reaches the ledger or a report? | Add a review step first |
| 4. Is the decision one that needs a professional or the owner (tax treatment, write-off, genuineness of a document)? | The tool may only prepare information for that person |

## A tool scorecard

When comparing two tools or two settings, score each on the same fifty-line test set so the comparison is fair. Record the date, the tool and version as shown in the product, and the settings used. A simple scorecard has five lines: lines tested, correct, wrong with High label, wrong with Low label, unknown. Keep each scorecard with your procedures, so that a later change in results can be traced to a change in the tool.

## Prompt: Categorise with confidence levels (untested in this environment)



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Chart of accounts (use only these categories): [paste list with definitions]. For each transaction row below, return: Date, Description (unchanged), Suggested category, Confidence (High, Medium or Low), Reason in ten words. Mark Low when the description is unclear. Do not decide tax treatment. Rows: [paste with personal account numbers removed]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Prompt: Explain a difference (untested in this environment)



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Here are two totals from my records: bank statement total [amount] and ledger total [amount], for the period [dates]. Calculate the difference and show the arithmetic. List the types of item that commonly cause such a difference (for example, timing of payments, bank charges), without assuming which applies. Do not adjust any figure.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical plumbing business tested its accounting software's categorisation on 50 transactions it had already categorised. Thirty-four matched, nine were wrong but flagged as Low confidence, and seven were wrong with High confidence. The owner decided to review every line below High confidence, and to correct the seven confident errors by adding a rule for the supplier involved. The test was repeated after the rule was added.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] I know which AI tasks are allowed and which are not.
- [ ] I have tested a tool feature on known transactions before using it.
- [ ] I have checked the vendor's data-use terms on its own site, with the date.
- [ ] A person approves every entry that reaches the ledger.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Trusting a High confidence label without testing.**
- **Letting the tool post entries directly.**
- **Using AI to decide tax treatment.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- AI drafts and checks arithmetic; it does not decide tax treatment.
- Test before trusting a confidence label.
- A person approves every entry that reaches the ledger.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Test one categorisation feature on fifty synthetic transactions with known categories and record correct, incorrect and unknown results.
:::
:::
:::


::: {.part-royal}
# Chapter 3: How the Books Fit Together

::: {.chapter-tag}
PART I · CHAPTER 3
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Explain double entry and which side each routine event uses.
- Run a trial balance and find a transposition from its difference.
- Calculate a prepayment release and an accrual with a stated working.
:::


Most small-business owners can record a sale or a payment. Fewer can say why the books balance, what a trial balance proves, or why a bill paid in January can belong partly to February. This chapter explains four ideas in plain language: double entry, the trial balance, prepayments and accruals. You need them to read the reconciliation, close and reporting chapters that follow, and to review what an AI tool drafts. The chapter explains concepts; it does not tell you which method your jurisdiction requires.

## Every transaction has two sides

Double entry means each transaction is recorded twice, in two accounts, for the same amount. If a customer pays you, the bank balance goes up and the amount the customer owes you goes down. Nothing is created or lost; money moves between accounts.

Each entry has a **debit** side and a **credit** side. The words are labels for the two sides, not good and bad. The working rule is:

- Assets and expenses increase with a debit and decrease with a credit.
- Liabilities, owner equity and income increase with a credit and decrease with a debit.

The table shows six common events (all figures fictional).

| Event | Debit | Credit | Amount |
|--------------------------------------|---------------------------------------|---------------------------------------|------------------------------:|
| Invoice a customer for goods | Receivables | Sales | 2,000 |
| Customer pays that invoice | Bank | Receivables | 2,000 |
| Buy stock on credit | Inventory | Payables | 1,500 |
| Pay the supplier | Payables | Bank | 1,500 |
| Pay the monthly rent | Rent | Bank | 800 |
| Owner puts in money | Bank | Owner equity | 5,000 |

Read each row aloud as "increase the debit account and increase the credit account" or, where the rule above says so, as a decrease. The customer's payment in row 2 debits Bank (an asset that rises) and credits Receivables (an asset that falls). For every entry, the debit amount equals the credit amount.

## The trial balance

A trial balance lists every account's closing balance in a debit or a credit column and adds each column. Because every entry has equal debits and credits, the two totals must agree. Chapter 11 shows a complete one for a fictional month.

A trial balance that agrees proves only that the arithmetic of the entries is consistent. It does **not** prove that:

- an amount was posted to the right account (a rent bill posted to Utilities still balances);
- a transaction was recorded at all (a missing invoice leaves both sides short by the same amount);
- an amount is correct if it is wrong on both sides;
- two errors have not cancelled each other out.

A trial balance that does not agree is a useful alarm. The next table is a deliberately wrong trial balance from a fictional business.

| Account | Debit | Credit |
|---------------------------------------|--------------------------:|------------------------------:|
| Bank | 11,450 |  |
| Receivables | 5,200 |  |
| Equipment | 6,000 |  |
| Payables |  | 3,800 |
| Loan |  | 4,000 |
| Owner equity |  | 9,800 |
| Sales |  | 14,500 |
| Rent | 2,400 |  |
| Wages | 5,600 |  |
| Other costs | 1,540 |  |
| **Totals** | **32,190** | **32,100** |

Debits total 32,190 and credits total 32,100, a difference of 90. Three steps find the cause:

1. **Divide the difference by 9.** 90 / 9 = 10. A difference divisible by nine often points to two swapped digits, but it is a clue, not proof.
2. **Look for a balance that could contain a swap.** "Other costs" is shown as 1,540. Checking the ledger shows the balance is 1,450; the digits 4 and 5 were swapped when the total was copied. Corrected, debits are 32,100 and the columns agree.
3. **Confirm against the document, then correct.** Fix the copied total, note the reason, and keep the original in the trail.

If dividing by nine had not pointed to anything, the next checks are: a missing entry for exactly the difference, an entry posted to only one side, and a balance copied to the wrong column. Do not force the totals to agree with an unexplained entry.

## Cash basis and accrual basis

Under a **cash basis**, income and costs are recorded when money moves. Under an **accrual basis**, they are recorded in the period they relate to, whether or not money has moved. Which basis you use for your tax filings, statutory accounts or a lender's report depends on your jurisdiction and your situation; ask your accountant. Management reporting can use the accrual idea because it shows the cost of each month more evenly. Two simple adjustments carry most of the idea: prepayments and accruals.

## Prepayments

A **prepayment** is a cost paid before the period it relates to. The payment is an asset until the period arrives; each month a slice moves from the asset to an expense.

Take a fictional annual business insurance premium of 1,800 paid at the start of the year. It covers twelve months, so each month's expense is 1,800 / 12 = 150. The balance falls as the months pass:

| Months elapsed | Prepayment left on balance sheet | Expense recognised to date |
|---------------------------------:|--------------------------------------------:|--------------------------------------------:|
| 0 | 1,800 | 0 |
| 3 | 1,350 | 450 |
| 6 | 900 | 900 |
| 9 | 450 | 1,350 |
| 12 | 0 | 1,800 |

Each month the entry debits Insurance (expense) 150 and credits Prepayments (asset) 150. Check the schedule yourself: the prepayment left plus the expense to date must always equal the 1,800 paid. In the table, 1,350 + 450 = 1,800 at month 3.

**Customers can prepay too.** If a customer pays 1,200 in advance for a six-month service, the business owes the service. It records a liability, then recognises 1,200 / 6 = 200 of income each month as the service is delivered. Ask your accountant how such receipts must be treated in your jurisdiction.

## Accruals

An **accrual** is a cost that belongs to a period but has not been billed. Suppose the electricity supplier's bill covers up to the 12th of each month, and the estimated monthly cost is 150. Usage from the 13th to the 30th, 18 days, has been consumed but not billed. The estimate for those days is 150 x 18 / 30 = 90.

The month-end entry debits Utilities 90 and credits Accrued expenses 90. When the real bill arrives, reverse the accrual and record the bill in full, so the cost is not counted twice. Keep the working for the estimate with the entry; an accrual is a documented estimate, not an invention.

## The monthly adjustment list

The adjustments that turn raw transactions into a reliable month are few. Write them as a list, with a document or working for each one:

| Adjustment | What it corrects | Working kept |
|--------------------------------------------|----------------------------------------------------|------------------------------------------|
| Prepayment release | Cost paid in advance, used this month | Schedule like the one above |
| Accrual | Cost used, not yet billed | Estimate and basis |
| Stock count adjustment | Cost of goods sold versus bought (Chapter 9) | Count sheet |
| Payroll posting | Gross pay, deductions and liabilities (Chapter 10) | Payroll provider's summary |
| Depreciation | Equipment used up over several years | Method set with your accountant |

Depreciation methods and rates are set by your accountant according to your jurisdiction; this book does not give any.

## Using AI for adjustments

AI can calculate a monthly release or an accrual from figures you give it, and can lay out a schedule. It cannot decide whether a cost should be spread, over how many months, or on which basis; those come from the contract and your accountant.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted figures only. Remove names, contact details and account numbers before pasting.
A cost of [amount] was paid on [date] and covers [number] months starting [month]. Create a table with one row per month: month, expense recognised, prepayment remaining. Show the division you used. Check that the final remaining balance is zero. Do not decide the number of months; use the number I gave.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


Verify by adding the expense column: it must equal the amount paid. Recompute one row by hand.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical landscaping firm ("Green Row", fictional) paid a 2,400 annual software licence in month 1. The owner recorded the full 2,400 as a cost in month 1, so month 1 looked 2,200 worse than the following months. After spreading the cost as a prepayment of 200 a month, five months into the year the schedule shows 1,000 expensed and 1,400 still to run (2,400 - 5 x 200 = 1,400). Monthly profit became comparable from month to month.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] I can explain which account is debited and credited for each routine event.
- [ ] A trial balance is run before reports are prepared, and its columns agree.
- [ ] Prepayments and accruals have a schedule or working kept with the entry.
- [ ] The accountant has told me which basis applies to my filings.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Treating an agreeing trial balance as proof that the books are right.**
- **Forcing the trial balance to agree with an unexplained entry.**
- **Recording an annual cost in a single month, which distorts that month.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every entry has equal debits and credits; an agreeing trial balance proves consistency, not accuracy.
- A prepayment moves a paid cost into later months; an accrual records a cost used but not billed.
- Keep the working for every estimate beside its entry.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Take a fictional annual cost of 3,600 paid in month 1 and write its twelve-month prepayment schedule; then compute an accrual for 12 unbilled days of a service estimated at 450 a month, showing each division.
:::
:::
:::


::: {.part-royal}
# Chapter 4: Document Capture and Review

::: {.chapter-tag}
PART I · CHAPTER 4
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run a weekly capture routine with a status for each document.
- Check drafted fields against the original document.
- Query missing evidence instead of guessing.
:::


Most bookkeeping errors start before anything reaches the ledger: a receipt is lost, an invoice is entered with the wrong date, or two copies of the same bill are recorded. A capture routine stops these errors at the source. This chapter sets out a simple intake process for documents, and a review step that uses AI for drafting and a person for approval.

## The intake routine

1. **Collect:** all documents go to one inbox or folder within a set time after receipt (for example, weekly).
2. **Name:** each file follows one pattern, such as YYYY-MM-DD_Supplier_Amount.
3. **Record:** each document is entered as a line in the capture log with a status: Captured, Drafted, Reviewed, Posted, or Query.
4. **Link:** the document is linked to its bank line or ledger entry when posted.

The capture log is the working record. It shows at any time which documents are waiting for review.

## Duplicates and missing documents

Check for duplicates before entering a document: same supplier, same amount, same date within a few days. A duplicate found after posting is an adjustment; prevent it in capture.

For a bank line with no document, record a Query, and ask the supplier or the person who made the payment for the document. Do not guess the purpose of the payment.

## Drafting and reviewing with AI

AI can read a document image or text and draft its fields. The reviewer checks each drafted field against the original document. The tool's output is never posted without that check.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
From the document text below, extract: Date, Supplier name, Invoice number, Net amount, Tax amount, Total, Currency. If a field is not visible, write "NOT VISIBLE". Check that net plus tax equals total; write YES or NO. Do not decide the category. Document text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```
:::


## The review rule

Every drafted entry is reviewed against its document for: date, supplier, amount, tax, currency, and category. The reviewer initials or ticks the capture log. Where the arithmetic check says NO, the entry goes to Query, not to posting.

The field list above is a general starting point. Add every field your local invoice rules require (for example tax registration numbers and tax breakdowns); ask your accountant for the list.

## A capture log in practice

The table is a small capture log for six supplier documents from a fictional business (all figures fictional; the tax amounts are copied from the documents as printed, and this book does not compute tax). Two checks are applied to every row before anything is posted: does net plus tax equal the total, and has the same supplier and invoice number been seen before?

| Doc | Supplier | Invoice no. | Net + tax (as printed) | Printed total | Net + tax = total? | Duplicate? |
|-------------------|-------------------------------------|---------------------------------|-------------------------------------|---------------------------------:|------------------------------|--------------------------------------------|
| D-01 | Wickfield | W-2207 | 900 + 90 | 990 | Yes | - |
| D-02 | Glasswerks | G-5531 | 640 + 64 | 704 | Yes | - |
| D-03 | Wickfield | W-2207 | 900 + 90 | 990 | Yes | Duplicate of D-01 |
| D-04 | BoxCo | B-118 | 350 + 35 | 395 | No (off by 10) | - |
| D-05 | Hale & Pike | HP-77 | 300 + 30 | 330 | Yes | - |
| D-06 | Glasswerks | G-5540 | 410 + 41 | 450 | No (off by 1) | - |

Read the result row by row:

- **D-03 is a duplicate of D-01.** Same supplier, same invoice number, same amounts. It is not posted. Note in the log that it is a duplicate, keep the file, and do not delete it, so the decision can be reviewed.
- **D-04 fails the arithmetic.** 350 + 35 = 385, but the total printed is 395, a difference of 10. Query the supplier; do not post either figure until the document is explained.
- **D-06 fails by 1.** 410 + 41 = 451, the total printed is 450. A difference this small can be a rounding rule on the document, a typing slip in the draft or an error by the supplier. Compare with the original image. If the original shows 451, correct the draft; if the original shows 450, query the supplier.

Notice that the duplicate check uses the supplier and the invoice number, not the amount alone. Two different invoices can carry the same amount; one invoice sent twice cannot carry two numbers.

## Status definitions

Give each status in the capture log a meaning that does not depend on who is reading it:

| Status | Meaning | Who moves it on | Exit condition |
|------------------------------|----------------------------------------------------|------------------------------------|----------------------------------------------------|
| Captured | File saved and named | Whoever received it | Fields entered or drafted |
| Drafted | Fields drafted by a person or a tool | Bookkeeper | Reviewer has compared with the original |
| Reviewed | Each field checked against the original | Reviewer, not the drafter | Posted to the ledger |
| Posted | Entered in the ledger, linked to its document | Bookkeeper | None; changes are adjustments |
| Query | Something is missing or inconsistent | Owner or bookkeeper | Answer recorded, then back to Drafted |

A document may sit in Query; it may not sit unrecorded. The age of the oldest Query is a useful number for the monthly close.

## When the document is not an invoice

Not every payment comes with an invoice. For each type, decide in advance what counts as evidence:

| Payment type | Evidence to keep | Note |
|------------------------------------------|----------------------------------------------------|----------------------------------------------------|
| Supplier invoice | The invoice | Check number and arithmetic |
| Till or card receipt | The receipt, with the purpose written on it | Faded receipts: photograph at once |
| Subscription | The vendor's invoice or statement for the period | A card line alone is not evidence of what was bought |
| Cash payment | Signed voucher and receipt (Chapter 8) | A voucher without a receipt is a Query |
| Transfer to a person | Written request or contract and the approval | Confirm bank details through a separate channel |
| Bank charge or interest | The bank statement line | The statement is the document |


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical cafe ("Two Spoons", a fictional name) collected receipts in a shoebox. After introducing a weekly collection, a naming pattern and the capture log, the owner found three duplicate supplier bills in the first month. The duplicates were caught at capture, not after posting. The first month's receipts took about an hour to capture, against several hours of catch-up work the previous quarter, in the owner's own estimate.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Documents are collected on a fixed schedule.
- [ ] One naming pattern is used.
- [ ] The capture log shows status for every document.
- [ ] Every drafted entry is checked against its original document.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Keeping receipts in a shoebox.**
- **Posting drafted entries without checking the document.**
- **Not recording Queries**, which hides missing evidence.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Capture on a fixed schedule.
- Net plus tax must equal total; otherwise query.
- Duplicates are prevented at capture.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Capture ten synthetic documents, draft the fields, and check each draft against its document, recording every correction.
:::
:::
:::


::: {.part-emerald}
# Chapter 5: Bank Reconciliation

::: {.chapter-tag}
PART II · CHAPTER 5
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Reconcile a bank account from statement to ledger.
- Check the reconciliation arithmetic by hand.
- Explain every difference with a document.
:::


A bank reconciliation proves that your books and your bank agree, or explains exactly why they do not. It is the single most useful control in a small business's bookkeeping. This chapter shows the method step by step, the arithmetic you should always check yourself, and how AI can help match items without deciding what is correct.

## The reconciliation method

Start from the bank statement closing balance and the ledger closing balance for the same date. Then:

1. **Start from the bank balance.** Add deposits in transit (recorded in the ledger, not yet in the bank).
2. **Subtract outstanding payments.** Subtract cheques or payments recorded in the ledger but not yet cleared at the bank.
3. **Compare the result with the ledger balance.** They must agree.
4. **If they do not agree,** list each difference with its cause and the document that proves it. Differences that cannot be explained are investigated before the period closes.

The reconciled balance is the adjusted bank balance. It must equal the adjusted ledger balance.

Items that the bank has recorded but your ledger has not (for example bank charges, interest or a bank error) are entered in the ledger, with their documents, until both sides agree; the worksheet in this package covers only the bank-side adjustments, so record ledger-side adjustments separately.

## The worksheet arithmetic

The reconciliation is a sum. For example, with hypothetical figures in no currency:

| Item | Amount |
|---------------------------------------|------------------------------|
| Bank statement closing balance | 12,400 |
| Add: deposits in transit | 800 |
| Less: outstanding payments | (1,150) |
| Adjusted bank balance | 12,050 |
| Ledger closing balance | 12,050 |
| Difference | 0 |

Check the subtraction yourself. A reconciliation whose difference is not zero is not complete, even if the tool reports that it is.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) recalculates the adjusted balance and the difference with formulas. Test it on your own statement before relying on it.

## Which side does the item belong to?

Before you start, sort every difference into one of two groups. The group tells you whether to adjust the bank side of the worksheet or to make an entry in the ledger.

| Reconciling item | Where it sits | What you do |
|----------------------------------------------------|--------------------------|----------------------------------------------------|
| Deposit in transit (recorded, not yet credited by the bank) | Bank side | Add to the bank balance on the worksheet |
| Outstanding payment (recorded, not yet cleared) | Bank side | Subtract from the bank balance on the worksheet |
| Bank charge or interest on the statement, not in the ledger | Ledger side | Enter in the ledger with the statement line as the document |
| Receipt on the statement with no ledger entry | Ledger side | Identify the payer from a document, then enter; if unidentified, hold in Unknown |
| Payment on the statement the ledger does not have | Ledger side | Find the document or ask who made it; never leave unexplained |
| Bank error | Bank side | Query the bank in writing; list the item until corrected |
| Ledger error (wrong amount or date) | Ledger side | Correct with a dated adjustment and a reason |

## A full worked reconciliation

The example uses the fictional business "Meadowbrook Candles", whose month is walked through in Chapter 11. All amounts are fictional and in one unnamed currency. The statement and ledger are as at the same date, the last day of the month.

**Step 1: the bank side.** The statement closing balance is 20,285. The ledger shows a deposit of shop takings of 400 made on the last day that the statement does not yet show, and two cheques that have not cleared: 1,150 to a wax supplier and 300 to a professional adviser.

| Step | Amount |
|----------------------------------------------------|------------------------------:|
| Bank statement closing balance | 20,285 |
| Add: deposit in transit (shop takings banked on the last day) | 400 |
| Less: cheque 1 not yet cleared | (1,150) |
| Less: cheque 2 not yet cleared | (300) |
| **Adjusted bank balance** | **19,235** |

**Step 2: the ledger side.** The ledger's own bank balance is 18,480. Comparing it with the statement line by line shows two items on the statement that the ledger does not have: a bank charge of 45, and a receipt of 800 from a customer who paid directly and sent no remittance advice.

| Step | Amount |
|----------------------------------------------------|------------------------------:|
| Ledger bank balance before reconciliation | 18,480 |
| Less: bank charges on the statement, not yet in the ledger | (45) |
| Add: customer receipt on the statement, not yet in the ledger | 800 |
| **Adjusted ledger balance** | **19,235** |
| Difference (adjusted bank minus adjusted ledger) | 0 |

**Step 3: compare.** Adjusted bank 19,235 equals adjusted ledger 19,235, so the difference is zero.

**Step 4: make the ledger entries.** The bank charge is entered as Debit Bank charges 45, Credit Bank 45, with the statement line as its document. The receipt is entered as Debit Bank 800, Credit Receivables 800, applied to the customer's oldest open invoice once the customer confirms which invoice it settles. Until the customer confirms, the receipt is held against the customer's account as an unallocated payment, not forced onto an invoice. Both entries carry a reference to the statement line and the date.

Test the arithmetic yourself: 20,285 + 400 - 1,150 - 300 = 19,235, and 18,480 - 45 + 800 = 19,235.

**What the reconciliation did not prove.** It proves that the bank and the ledger agree. It does not prove that the 400 deposit really is takings, or that the receipt of 800 belongs to the invoice you think. Those need their own documents.

## A reconciliation that does not close

Now a second, smaller example with a difference left over.

| Step | Amount |
|------------------------------------|------------------------------:|
| Bank statement closing balance | 20,350 |
| Add: deposit in transit | 600 |
| Less: cheque 1 | (420) |
| Less: cheque 2 | (975) |
| **Adjusted bank balance** | **19,555** |
| Ledger balance | 19,530 |
| **Difference** | **25** |

The difference is 25: the ledger is 25 lower than the adjusted bank balance. Do not adjust anything yet. Work through the causes in a fixed order:

1. **Re-add the worksheet.** 20,350 + 600 - 420 - 975 = 19,555. The arithmetic is right.
2. **Check each reconciling item against its document.** The deposit of 600 and both cheques are confirmed.
3. **Use the direction of the difference.** The ledger is *lower* than the bank. That points to money the bank has received that the ledger lacks, or to a payment the ledger recorded for more than the bank paid. A missing bank charge would point the other way: it would leave the ledger *higher* than the bank.
4. **Compare every statement line, one by one, with the ledger.** One statement line, a transfer of 25 from a customer settling a small balance, has no ledger entry.
5. **Enter it in the ledger** as Debit Bank 25, Credit Receivables 25, with the statement line as its document. The ledger becomes 19,530 + 25 = 19,555, and the difference is zero.

The size of the difference gave a clue, but the cause was found in the documents. If step 4 had found nothing, the difference stays open and is reported at the close as an unexplained item, not absorbed into another account.

## Transposition errors

Two swapped digits change a number by a multiple of nine. The table shows four fictional cases. Every difference divides by 9 exactly.

| Recorded | Should be | Difference | Difference / 9 | Pattern |
|-------------------------------------:|------------------------------:|--------------------------------------------:|--------------------------------------------:|---------------------------------|
| 1,890 | 1,980 | 90 | 10 | swap of two digits |
| 4,520 | 4,250 | 270 | 30 | swap of two digits |
| 731 | 713 | 18 | 2 | swap of two digits |
| 6,080 | 6,008 | 72 | 8 | swap of two digits |

The test is a clue. A difference divisible by 9 does not prove a swap (many unrelated differences are), and a swap that happens to produce a difference that is not shown here still needs the document. Use it to decide *where to look first*, never to adjust a figure.

## Items that stay open

An outstanding payment that has not cleared for several statements deserves attention. The payee may have lost it, or it may be recorded in the wrong period. Decide a review point (for example, any item older than one statement period is listed and queried) and write it into your procedure; the right period depends on your payment methods. Never delete a stale item to make a reconciliation close.

## The reconciliation sign-off

Each reconciliation carries a block that a reviewer can check in half a minute:

| Field | Entry |
|--------------------------------------------------|--------------------------------------|
| Account and statement date | Named and dated |
| Statement balance and ledger balance | Both shown |
| Reconciling items listed with their documents | Yes, each with a reference |
| Difference after adjustments | Zero, or the explained amount |
| Prepared by, date | Name and date |
| Reviewed by, date | A different person, where possible |

## Matching with AI

AI can suggest matches between bank lines and ledger lines by amount, date and description. Matching is a suggestion. A person confirms every match, and checks each unmatched line.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Match these bank lines to ledger lines. A match needs the same amount and a date within three days; the description may differ. For each bank line, give the matching ledger line ID, or write "NO MATCH" with the reason. Show the amounts for each proposed match. Do not adjust any balance. Bank lines: [paste]. Ledger lines: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## When the difference is not zero

Common causes include timing differences (a payment recorded on one day, cleared on another), bank charges not yet recorded, and transcription errors where digits are transposed. Find the cause from the document, not from the size of the difference. A difference that is an exact multiple of nine often indicates a transposition, but confirm it against the document before adjusting.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical landscaping business ("Green Row", a fictional name) reconciled its account and found a difference of 90. The owner checked the supplier invoice and found the amount was recorded as 1,890 in the ledger and 1,980 on the bank line. The ledger entry was corrected with a dated adjustment and the document reference added.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The reconciliation starts from the bank statement closing balance and the ledger balance for the same date.
- [ ] Each reconciling item has a document.
- [ ] The arithmetic is checked by a person.
- [ ] Any difference is explained before the period closes.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Forcing a reconciliation to zero with an unexplained adjustment.**
- **Accepting a tool's match without checking the amounts.**
- **Reconciling against the wrong date.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Start from the bank balance, adjust for timing items, and compare with the ledger.
- Never force a difference to zero.
- A difference that is a multiple of nine can indicate a transposition; confirm against the document.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Reconcile one synthetic statement with two timing items and one bank charge. Show every adjustment.
:::
:::
:::


::: {.part-emerald}
# Chapter 6: Receivables and Collections

::: {.chapter-tag}
PART II · CHAPTER 6
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the collection routine by stage.
- Build an aging report and check its total.
- Use credit notes instead of editing sent invoices.
:::


Money owed to you is only useful when it is collected. Receivables work covers invoicing accurately, tracking what is due, chasing late payments consistently and recording the result. AI can draft invoices and reminders from your data. It must not change amounts, dates or terms, and it must not decide to write off a debt. This chapter sets out a receivables routine and an aging report you can check by hand.

## Invoicing accuracy

An invoice is correct when its customer, items, quantities, prices, tax lines, total, due date and payment terms match the agreed quote and your records. Check these fields before sending. Use a template for invoice layout, and keep the numbering sequence unbroken.

Invoices must follow the invoicing rules that apply in your jurisdiction. Those rules may require particular information, numbering or tax details. Confirm them with your accountant or tax adviser.

## The aging report

An aging report groups unpaid invoices by how long they have been overdue. One common convention uses four buckets (it is a management convention, not a legal rule): current, 1–30 days overdue, 31–60 days, and over 60 days. "Current" means not yet due. The report answers two questions: how much is owed, and how old is it.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) calculates days overdue and the bucket totals with formulas. Check the total equals the sum of the open invoices.

### An aging report worked through

The open invoices of the fictional business "Meadowbrook Candles" at month end (30 September, fictional year) are listed below. Terms differ by customer: 14 or 30 days. Days overdue are counted from the due date to the as-of date, and an invoice not yet due is Current.

| Invoice | Issued | Terms (days) | Due | Days overdue at 30 Sep | Bucket | Open amount |
|---------------------------------|------------------------------|------------------------------:|-------------------|---------------------------------:|------------------------------|------------------------------:|
| INV-0912 | 12 Jun | 30 | 12 Jul | 80 | Over 60 | 1,000 |
| INV-0931 | 05 Aug | 14 | 19 Aug | 42 | 31-60 | 1,300 |
| INV-0958 | 03 Sep | 14 | 17 Sep | 13 | 1-30 | 1,800 |
| INV-0961 | 09 Sep | 14 | 23 Sep | 7 | 1-30 | 2,100 |
| INV-0966 | 16 Sep | 30 | 16 Oct | 0 | Current | 3,200 |
| INV-0970 | 22 Sep | 30 | 22 Oct | 0 | Current | 2,600 |
| INV-0974 | 28 Sep | 30 | 28 Oct | 0 | Current | 1,900 |

Group the open amounts by bucket and check that the groups add up to the total of the open invoices:

| Bucket | Amount | Share |
|------------------------------|------------------------------:|--------------------------:|
| Current | 7,700 | 55.4% |
| 1-30 | 3,900 | 28.1% |
| 31-60 | 1,300 | 9.4% |
| Over 60 | 1,000 | 7.2% |
| **Total** | **13,900** | **100.0%** |

Check by hand: 7,700 + 3,900 + 1,300 + 1,000 = 13,900, and the seven invoices also add to 13,900. The figure matches the receivables balance in the ledger. Two readings of the table are fair from the data alone:

- **Concentration.** The oldest bucket holds one invoice, INV-0912, of 1,000, 7.2% of the total. One conversation with one customer resolves it; a general campaign is not needed.
- **Mix of terms.** Three of the four overdue invoices were issued on 14-day terms, including the two that are only 7 and 13 days overdue. Whether 14-day terms suit those customers is a commercial decision; the report does not say.

The data does not show why any invoice is unpaid. Do not write a reason into the notes until the customer has given one.

## Customer statements and disputes

An aging report is an internal view. A **customer statement** lists the invoices, credits and payments on one customer's account and the balance. Send one monthly to customers with more than one open item. If the customer's records disagree, compare the lists line by line: an invoice they did not receive, a payment you have not matched, a credit note they have not applied. Record the dispute in the account notes, hold automated reminders for the disputed invoice only, and keep chasing the undisputed ones.

## Credit notes and refunds

A sent invoice is not edited. If it is wrong, or goods come back, you issue a **credit note**: a document that reduces what the customer owes, with its own number, referring to the invoice it corrects. Rules about the content, numbering and timing of credit notes differ by jurisdiction; ask your accountant.

Suppose a customer is invoiced 2,100 on INV-0961 and returns goods worth 450:

| Document | Amount |
|--------------------------------------------|------------------------------:|
| Original invoice INV-0961 | 2,100 |
| Goods returned: credit note CN-0007 | (450) |
| Net amount now owed | 1,650 |

If the customer has **not yet paid**, the credit note reduces the balance and the customer pays 1,650. If the customer **has already paid** 2,100, the credit note leaves the business owing the customer 450, which is either offset against a future invoice or refunded. The entries for the refunded case are:

| Step | Debit | Credit | Amount |
|-------------------------------------------------|---------------------------------------|---------------------------------------|------------------------------:|
| Customer pays INV-0961 in full | Bank | Receivables | 2,100 |
| Credit note issued for returned goods | Sales (reduce) | Receivables | 450 |
| Refund paid to the customer | Receivables | Bank | 450 |

After the three steps, Receivables for this invoice is 2,100 - 2,100 - 450 + 450 = 0, and the business has kept 1,650 net. Three checks apply to every refund: the credit note exists before the refund is paid; the refund goes back by the same route and to the same account the payment came from, not to new bank details received by email; and a second person approves it, because a refund is a payment out.

## Measuring collection speed

Days sales outstanding (DSO) is a common way to summarise how long customers take to pay. It is a *convention*: definitions vary, so write yours down and keep it fixed. One simple version divides receivables by credit sales for the period and multiplies by the days in the period.

| Measure | Working | Result |
|-----------------------------------------|--------------------------------------|------------------------------:|
| Receivables at month end | from the aging report | 13,900 |
| Credit sales in the month | from the sales ledger | 21,400 |
| Days in the period | calendar days in the month | 30 |
| **Days sales outstanding (DSO)** | 13,900 / 21,400 x 30 | **19.5 days** |

Check the arithmetic: 13,900 / 21,400 = 0.6495; x 30 = 19.5 days. Shop sales paid on the spot are excluded because they never create a receivable; including them would make collection look faster than it is. Compare DSO with your payment terms and with last month's figure computed the same way. One month is a snapshot: a single large invoice raised in the last days of the month raises the number without any customer paying late.

## Collection routine

A suggested schedule, to adapt to your terms and customers:

1. Send the invoice on the day it is issued.
2. Send a friendly reminder on the due date plus one day.
3. Send a firm reminder at 14 days overdue.
4. At 30 days overdue, stop automated reminders and review the account personally.
5. Record every contact in the account's notes.

Reminders should state only facts from the invoice: number, amount, due date and payment method. Late fees or interest should be stated in your written terms. In some jurisdictions the law also gives interest or other rights on late payment regardless of the terms (for example, in India the MSMED Act 2006 gives micro and small enterprise suppliers statutory interest on delayed payments, and late payment to such suppliers can have tax consequences). Ask your accountant which rules apply to you before adding or waiving charges.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reminder for invoice [number], amount [amount and currency], due [date], [days] days overdue. Under 80 words. Use only these facts. Do not add late fees or interest unless these terms say so: [paste terms or NONE]. Use a polite, firm tone.
```
:::


## Bad debts

A debt may be written off only when the decision is made by the owner, recorded with the reason, and treated as your accountant advises. The tool may list candidates by age, but the decision is not automated.

### A decision frame for a stuck invoice

Before the owner decides anything about an invoice that has not been paid, gather facts in this order. The checklist is information, not a rule about what to decide.

| Question | Where the answer comes from |
|----------------------------------------------------|----------------------------------------------------|
| Is the invoice correct and was it received? | Sent log, quote, customer reply |
| Is there a dispute or a credit note owed? | Account notes, delivery records |
| Has the customer paid by a route you have not matched? | Bank statement, unallocated receipts |
| What do the written terms say about late payment? | Terms and conditions accepted by the customer |
| What contact has been made, when and with what answer? | Account notes |
| What would your accountant advise on treatment? | Ask, and record the answer |

Only when these are answered does the owner decide whether to continue, agree instalments in writing, stop supply, pass the debt to a recovery route, or write it off. AI can prepare the table from your notes; it cannot decide.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical marketing agency ("Northstar Creative", a fictional name) found that a quarter of its receivables were over 60 days overdue. After introducing the collection routine, the agency's own aging report showed fewer invoices in the oldest bucket after three months. The owner also found that two invoices had been sent with the wrong customer name; the corrections were made as credit notes and reissued, following the process her accountant gave her.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each invoice is checked against the agreed quote before it is sent.
- [ ] The aging report total equals the sum of open invoices.
- [ ] The reminder routine is written and followed.
- [ ] Write-off decisions are made by the owner and recorded.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Editing a sent invoice instead of issuing a credit note.**
- **Automated reminders for disputed invoices.**
- **Late fees that are not in the terms, or that ignore local late-payment law.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Reminders state only facts from the invoice.
- Write-offs are the owner's decision and are recorded.
- State late fees in the written terms, and check local late-payment law.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build an aging report for ten synthetic invoices and check that the buckets add up to the open total.
:::
:::
:::


::: {.part-emerald}
# Chapter 7: Payables and Expenses

::: {.chapter-tag}
PART II · CHAPTER 7
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the three-way check before paying.
- Control payments and bank detail changes.
- Check invoice numbers for duplicate payments.
:::


Payables are the bills you owe, and expenses are the costs you record. Payables work ensures you pay the right amount to the right supplier once, on time, after the goods or service have been confirmed. Expense work ensures staff and owners record spending with the evidence needed. AI can support both through matching and drafting. It must not approve payments or decide whether a business expense is allowed.

## The three-way check

Before paying a supplier invoice, check three documents against each other:

1. **The purchase order** (or the quote you agreed).
2. **The delivery or service confirmation** (goods received note, timesheet, or your written confirmation).
3. **The invoice.**

The item, quantity, price and total must agree. If one differs, the invoice is queried before payment, not after.

Payment timing can have legal and tax effects. For example, in India, dues to micro and small enterprise suppliers have statutory time limits and consequences for late payment. Ask your accountant which payment-term rules apply before agreeing terms with suppliers.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three documents. Purchase order: [paste lines]. Confirmation: [paste]. Invoice: [paste]. For each line, state MATCHED or the difference, with values and arithmetic. Do not approve any payment. Do not decide whether any cost is allowable.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


### A three-way check with a mismatch

The three documents do not always agree. A fictional order, delivery and invoice for packaging boxes:

| Document | Quantity | Price each | Amount |
|-------------------------------------|-------------------------------------:|--------------------------:|------------------------------:|
| Purchase order | 50 | 12.00 | 600.00 |
| Goods received note | 46 | | |
| Supplier invoice | 50 | 12.00 | 600.00 |

The invoice agrees with the order but not with what arrived: four boxes are missing. The amount supported by all three documents is 46 x 12.00 = 552.00. The difference to query is 600.00 - 552.00 = 48.00 (4 x 12.00). Pay nothing until the supplier has replied in writing with one of three answers: the missing boxes will be delivered (hold the invoice), a credit note for 48.00 will be issued (pay the net 552.00 when it arrives), or the delivery count was wrong (correct the receiving record, with the evidence). Do not pay 600.00 in the hope that the box turns up.

## Supplier statements

Suppliers send monthly statements listing what they believe you owe. Reconcile each important supplier's statement to your ledger before paying from it. A statement is the supplier's record; it is not an invoice, and you do not pay from the statement alone.

The method matches the bank reconciliation: start from the supplier's balance, adjust for timing items, and compare with your own balance after entering any item you have missed. A fictional example (all amounts fictional):

| Step | Amount |
|----------------------------------------------------|------------------------------:|
| Supplier statement balance | 3,750 |
| Less: our payment sent on the last day, not yet on the statement | (250) |
| Less: credit note we hold for damaged boxes, not yet on the statement | (300) |
| **Statement balance adjusted** | **3,200** |
| Our ledger balance for this supplier | 2,300 |
| Add: invoice W-2231 on the statement, goods received, not yet entered | 900 |
| **Ledger balance adjusted** | **3,200** |
| Difference | 0 |

Each reconciling item has a document and an action:

- **Invoice W-2231 for 900** is on the statement and your goods received note confirms delivery, but nobody entered the invoice. Enter it (through the capture routine), and the ledger moves from 2,300 to 3,200.
- **Your payment of 250** left your bank on the last day and the supplier has not yet applied it. No entry is needed; keep the payment reference and expect it next month.
- **A credit note for 300** for damaged boxes was agreed and entered in your ledger, but the supplier has not yet issued it. Ask for the credit note document; without it the statement will stay 300 too high.

Check by hand: 3,750 - 250 - 300 = 3,200 and 2,300 + 900 = 3,200. Reconcile supplier statements at least for the suppliers you owe the most and for any supplier whose statement has surprised you before.

## Payment control

- Payments are made only against approved invoices.
- Bank details for a supplier are confirmed through a separate channel before the first payment and before any change.
- Payment runs are approved by a person other than the one who prepared them.
- Each payment is recorded against the invoice it settles.

## Expense claims

An expense claim should state the date, the purpose, the amount, the payment method and attach the receipt. The purpose matters: "client lunch with the contract signatory" is more useful than "lunch". Whether a particular expense is allowable for tax is a question for your tax adviser, not for this routine.

## Designing an expense policy

An expense policy turns "use your judgement" into rules people can follow. It should fit on two pages. Cover these headings:

1. **Who may spend, on what.** Name roles, not people.
2. **Approval limits.** Higher amounts need more approval and more evidence. The thresholds in the table are placeholders to show the structure; set yours with your accountant and your own appetite for risk.
3. **Evidence.** What must be attached to each claim, and what happens if a receipt is missing.
4. **Time limit.** How soon after spending a claim must be made.
5. **What is not reimbursed.** Personal items, fines, and anything the policy names.
6. **Who reviews claims, and who reviews the reviewer's own claims.** The owner's own expenses are reviewed by someone other than the owner, or by the accountant.

| Spend per item | Who may approve | Evidence needed | Second check |
|-------------------------------|---------------------------------|------------------------------------------------|----------------------------------------------------|
| Up to 100 | Budget holder | Receipt | Reviewed monthly in the close |
| 101 to 1,000 | Owner or manager | Receipt or invoice, with purpose | Reviewed weekly |
| 1,001 to 5,000 | Owner | Invoice plus order or quote | Second person approves the payment |
| Over 5,000 | Owner and a second named person | Quote, order, confirmation, invoice | Second person approves the payment; accountant informed if unusual |
| Any change of supplier bank details | Owner only | Call-back to a known number | Logged in the audit trail |

Two design points make the policy workable. First, the thresholds apply to the *item*, not the month, so a purchase cannot be split into small pieces to avoid review; add a rule that splitting an order to stay under a limit is a breach. Second, the last row concerns changes to supplier bank details, which is a fraud route, not a spending route, so it sits in the same table.

## Expense claim form

A claim needs seven fields. A person reviewing a claim checks each against the receipt:

| Field | What to check |
|------------------------------|----------------------------------------------------|
| Claimant and date of claim | Within the policy's time limit |
| Date of spend | Matches the receipt |
| Supplier or payee | Matches the receipt |
| Purpose | Specific enough that a stranger understands it |
| Amount and currency | Matches the receipt; arithmetic checked |
| Payment method | Business card, personal card (reimbursable) or cash |
| Receipt attached | Legible, with the supplier's name |

Whether an expense is allowable for tax is a separate question for your tax adviser. The review above checks that the claim is complete, consistent and within the policy.

## Recurring payments and subscriptions

Subscriptions are a quiet source of errors. Once a quarter, list every recurring card or bank payment and check each against a live need and a document:

| Check | Why |
|----------------------------------------------------|----------------------------------------------------|
| Is each recurring payment still used? | Cancelled projects leave subscriptions behind |
| Does the invoice or statement for the period exist in the capture log? | A card line is not evidence of what was bought |
| Did the amount change since last quarter? | Price changes often go unnoticed |
| Is the same service paid for twice (personal card and business card)? | Duplicates come from different payers |

## Prioritising a payment run

When cash is limited, a payment run is a choice among obligations. List what is due in the next fortnight, then sort by consequence of delay rather than by size. Consequences include a legal or contractual penalty, loss of supply from a critical supplier, and loss of goodwill. The owner makes the ordering decision; the bookkeeper prepares the list from the payables aging. Never pay an invoice earlier than its terms to clear a list if cash is tight, unless the supplier offers something in writing that is worth the cost to you.

## Duplicate payment check

Check each invoice number against the payments already made, not only the supplier name and amount. Many duplicate payments come from the same invoice being sent twice.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical print shop ("Ink Lane", a fictional name) found an invoice paid twice: the supplier had sent the same bill by email and by post, with different dates. The shop's payment check now compares invoice numbers across the payment record. The refund was requested from the supplier with both payment references.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each supplier invoice passes the three-way check.
- [ ] Bank detail changes are confirmed through a separate channel.
- [ ] Payment runs are approved by a second person.
- [ ] Expense claims attach receipts and state a purpose.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Paying on the invoice alone, without the confirmation.**
- **Checking the supplier name but not the invoice number.**
- **Deciding expense allowability in the claim approval.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Pay only against an approved invoice with a confirmation.
- Confirm bank detail changes through a separate channel.
- Check invoice numbers, not only supplier names.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run the three-way match on five synthetic invoices and check each payment record for duplicates by invoice number.
:::
:::
:::


::: {.part-emerald}
# Chapter 8: Cash Handling and Petty Cash

::: {.chapter-tag}
PART II · CHAPTER 8
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run a petty cash box on a fixed float and reconcile it before each top-up.
- Reconcile a till count and a card settlement by arithmetic.
- Set rules for cash differences and for banking takings.
:::


Cash is the easiest asset to lose and the hardest to trace. Even a business that is mostly paid by transfer usually has some of it: a petty cash box, a till, a float for markets. This chapter sets out a small set of controls for physical cash, a petty cash method you can check by arithmetic, a till count, and a way to reconcile card and payment-processor takings. AI can help lay out schedules and spot arithmetic errors. It does not count money, and it cannot tell you whether a receipt is genuine.

## The principle: count, record, bank

Three habits protect cash:

1. **Count it.** Counting is done by a person and, for amounts above a limit you set, by two people.
2. **Record it.** Every movement of cash has a document: a voucher for money out, a till report or receipt for money in.
3. **Bank it.** Takings are banked in full and promptly. Do not pay suppliers or wages out of takings before banking; the bank statement then shows the full picture.

Keep the cash somewhere locked, name who has the key, and keep the personal cash of staff and owner out of the box.

## Petty cash with a fixed float

Petty cash is a small fund for minor spending. The most checkable method is the **imprest system**: the box starts with a fixed amount (the float). At any time, vouchers plus cash must equal the float. When the cash runs low, the vouchers are totalled, reviewed, and the box is topped up by exactly the vouchers' total.

A fictional box has a float of 300.00. At the end of the period it holds ten vouchers:

| Voucher | Description | Amount |
|---------------------------------:|------------------------------------------------|------------------------------:|
| 1 | Stamps and packing tape | 18.40 |
| 2 | Window cleaner | 25.00 |
| 3 | Team tea and milk | 12.60 |
| 4 | Courier to local customer | 31.50 |
| 5 | Printer paper | 22.90 |
| 6 | Cleaning supplies | 14.20 |
| 7 | Parking for supplier visit | 8.80 |
| 8 | Light bulbs | 9.30 |
| 9 | Taxi after late order | 40.70 |
| 10 | Stationery | 21.20 |
|  | **Total vouchers** | **204.60** |

Add the vouchers: 18.40 + 25.00 + 12.60 + 31.50 + 22.90 + 14.20 + 8.80 + 9.30 + 40.70 + 21.20 = 204.60. The box should therefore hold 300.00 - 204.60 = 95.40. The cash counted is 95.00.

| Imprest check | Amount |
|----------------------------------------------|------------------------------:|
| Float (fixed amount) | 300.00 |
| Less: vouchers | (204.60) |
| Cash that should be in the box | 95.40 |
| Cash counted | 95.00 |
| **Shortage to explain** | **0.40** |
| Top-up needed to restore the float (equals vouchers) | 204.60 |

The shortage is 0.40. A small difference of this kind is common, but it is still recorded: write it on the reconciliation, do not hide it by adjusting a voucher, and make one person responsible for explaining a difference above a limit you set. The top-up of 204.60 is drawn from the bank against the reconciliation; the vouchers are then posted to their expense accounts, and the shortage of 0.40 is posted to a cash differences account so that it is visible.

Four rules keep the system honest:

- Every voucher is signed by the person who spent the money and approved by someone else.
- A receipt is attached. A voucher without a receipt is a Query, not an expense.
- The same person does not hold the box, approve its vouchers and reconcile it.
- Vouchers are marked as used, so they cannot be presented twice.

## A till or cash drawer

For a shop or market stall the check is similar. The drawer begins with a float. The till report (or your own sales tally) states the cash sales. Refunds paid in cash reduce the expected balance.

| Till count | Amount |
|------------------------------------------------|------------------------------:|
| Opening float | 150.00 |
| Cash sales on the till report | 1,480.00 |
| Less: cash refunds paid out | (35.00) |
| Expected cash in drawer | 1,595.00 |
| Cash counted | 1,593.20 |
| **Variance (counted minus expected)** | **(1.80)** |
| Banked: counted cash less the float retained | 1,443.20 |

Check the working: 150.00 + 1,480.00 - 35.00 = 1,595.00 is what should be in the drawer. The count is 1,593.20, so the variance is 1.80 short. Bank the counted cash less the float retained: 1,593.20 - 150.00 = 1,443.20. The bank deposit should match this figure, and the deposit slip or statement line is the evidence. If a bank deposit is lower than the count less float, find out why before the next day's takings are added.

What counts as a variance worth investigating is a policy for the owner. A pattern is more informative than one figure: the same drawer, short on the same shift, week after week, is a matter for a conversation, whatever the size of each difference.

## Card and payment-processor takings

Card payments reach the bank later and net of charges. The processor's report shows gross sales, refunds and fees; the bank shows the payout. Reconcile the two so that the ledger records gross sales and the fees separately.

| Line | Amount |
|------------------------------------|------------------------------:|
| Gross card sales for the settlement | 2,000 |
| Less: refunds | (100) |
| Less: processor fees | (30) |
| **Expected payout** | **1,870** |

The check is 2,000 - 100 - 30 = 1,870. If the bank receives 1,870, the settlement reconciles. If it receives less, find which line explains the difference. The ledger should show sales of 2,000, refunds of 100 and fees of 30, not just the 1,870 that arrived; otherwise sales are understated and fees are invisible. Fee structures and how they are charged are set out in your own agreement; this book does not describe any provider.

## Cash differences and losses

Decide in advance what happens when cash goes missing:

| Situation | Action |
|-----------------------------------------|----------------------------------------------------|
| Small difference below your limit | Record in the cash differences account; mention at the monthly review |
| Difference above the limit | Count again, with a second person; list the transactions since the last count; owner informed the same day |
| Suspected theft | Do not accuse; secure the records, tell the owner, and take advice on how to proceed in your jurisdiction |
| Repeated differences | Change the process (a second counter, a drop safe, shorter intervals), not just the individual |

## Using AI for cash records

AI can total a voucher list, flag a voucher without a receipt reference, or format a reconciliation. The risk is an unnoticed arithmetic or reading error.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Do not include names or account numbers.
Below is a petty cash float and a list of vouchers (number, description, amount). Calculate the total of the vouchers and show the addition. Calculate the cash that should remain (float minus vouchers). Compare with the cash counted and state the difference, short or over. List any voucher with no receipt reference or with an amount above [limit]. Do not decide whether any item is allowable. Float: [amount]. Vouchers: [paste]. Cash counted: [amount]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


Verify by adding the vouchers yourself on a calculator and comparing the total. A tool that miscounts a column is a good reason to keep your own check.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical market stall ("Saffron & Salt", a fictional name) found its Saturday takings varied between 40 short and 25 over with no pattern. After introducing a counted float, a two-person count at close and a rule to bank everything the next working day, the variances narrowed to under 5 in the owner's own record. The stall's change was to the method, not to the staff.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Cash is counted by a person and, above the set limit, by two people.
- [ ] Petty cash uses a fixed float, signed vouchers and receipts.
- [ ] The box is reconciled (vouchers plus cash equals the float) before each top-up.
- [ ] Takings are banked in full, and the deposit matches the count less the float.
- [ ] Card settlements are reconciled gross to payout, with fees recorded separately.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Paying suppliers or wages out of takings before banking.**
- **One person holding the box, approving vouchers and reconciling.**
- **Hiding a shortage by adjusting a voucher.**
- **Recording only the net card payout, so fees and refunds disappear.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Count, record, bank: every cash movement has a document and takings are banked in full.
- Vouchers plus cash must equal the float; record any shortage, never hide it.
- Record gross card sales, refunds and fees separately from the payout.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Reconcile a synthetic petty cash box with a 250.00 float and eight vouchers you invent, then reconcile a till with an opening float, cash sales, one refund and a counted amount.
:::
:::
:::


::: {.part-emerald}
# Chapter 9: Inventory and Cost of Sales

::: {.chapter-tag}
PART II · CHAPTER 9
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Calculate cost of sales from opening stock, purchases and closing stock.
- Compare first in, first out and weighted average costing on one data set.
- Run and value a stock count and investigate differences.
:::


If your business sells goods, the stock on your shelves is an asset until it is sold, and only then does its cost become an expense. Getting this right is the difference between a profit figure you can rely on and one that rises and falls with the timing of purchases. This chapter explains cost of sales in plain terms, two common ways of costing stock, how to run and value a stock count, and a few measures of stock health. All examples are fictional and computed. Which costing methods are permitted for your accounts and your tax filings depends on your jurisdiction; your accountant decides, and AI tools do not.

## Why purchases are not the same as cost of sales

Suppose you buy 7,800 of materials in a month, but the goods you sold used up 8,450 of stock, the difference being drawn from what you held at the start. The cost that belongs to this month's sales is not what you bought, but what you used. The standard working is:

> Opening stock + purchases - closing stock = cost of sales

Applied to the fictional Meadowbrook Candles month used throughout this book:

| Cost of sales working | Amount |
|-----------------------------------------------|------------------------------:|
| Opening stock at cost | 9,000 |
| Add: purchases in the month | 7,800 |
| Stock available for sale | 16,800 |
| Less: closing stock from the count | (8,350) |
| **Cost of sales** | **8,450** |

Check: 9,000 + 7,800 = 16,800; 16,800 - 8,350 = 8,450. The closing stock figure comes from a count at cost, not from the purchase ledger. If the closing count is wrong by 500, cost of sales and profit are both wrong by 500 in opposite directions. That is why the count matters.

The entry is Debit Cost of sales 8,450, Credit Inventory 8,450. Together with the purchases already debited to Inventory, the inventory balance becomes 9,000 + 7,800 - 8,450 = 8,350, the counted amount.

## Two ways of costing stock

When stock is bought at different prices, a method decides which prices are attached to the units sold. Two methods are common in small businesses:

- **First in, first out (FIFO).** The oldest units are assumed to be sold first, so cost of sales uses the earliest prices and the stock left is valued at the latest prices.
- **Weighted average.** Each unit is given the average cost of all units available: total cost divided by total units.

A fictional example: 100 units of wax were bought at 8.00, then 150 at 8.40, and 180 units were used.

| Item | First in, first out | Weighted average |
|------------------------------------|------------------------------|-------------------------------------|
| Units bought | 250 (100 at 8.00, 150 at 8.40) | 250 (100 at 8.00, 150 at 8.40) |
| Total cost of units bought | 2,060.00 | 2,060.00 |
| Units sold | 180 | 180 |
| Cost per unit used | 100 at 8.00, then 80 at 8.40 | 8.24 (2,060.00 / 250) |
| **Cost of sales** | **1,472.00** | **1,483.20** |
| **Closing stock (70 units)** | **588.00** | **576.80** |
| Check: cost of sales plus closing stock | 2,060.00 | 2,060.00 |

Work through the FIFO column: the 100 units at 8.00 are used first (800.00), then 80 of the 150 at 8.40 (672.00), totalling 1,472.00. The 70 units left are all from the 8.40 batch: 70 x 8.40 = 588.00. For the average: (800.00 + 1,260.00) / 250 = 8.24. 180 x 8.24 = 1,483.20 and 70 x 8.24 = 576.80.

Two lessons follow. First, in both methods cost of sales plus closing stock equals the total cost of units bought (2,060.00), a check you can run on any stock schedule. Second, the methods differ by 11.20 in this example only because prices changed during the period; with stable prices they would agree. Pick the method with your accountant, apply it consistently, and write it into your procedures. Changing method is a decision for your accountant, not a setting to flip.

## What goes into the cost of stock

The cost of stock can be more than the price on the supplier's invoice. Depending on the rules you follow, it may include costs such as delivery to you. Whether a given cost is included, and which costs must be excluded, depends on the rules you follow; ask your accountant for a written list. Whatever the list, apply it the same way every month. A simple illustration: an item priced 100 on the invoice with 12 delivery charged by the carrier has a landed cost of 100 + 12 = 112, if delivery is to be included.

## The stock count

A count compares what the records say you have with what is physically there.

1. **Plan.** Pick a count date; stop or log movements during the count; assign two people for each area (one counts, one records).
2. **Count blind.** The counter does not see the book quantity first, to avoid anchoring on it.
3. **Record.** Write quantity, location and any damaged, expired or unsold items found.
4. **Compare.** Put the count beside the book quantity and compute differences.
5. **Investigate.** Recount differences above your limit; check recent deliveries, returns and unrecorded breakages.
6. **Adjust.** Enter the net variance with a reason, after the owner has reviewed.

A fictional comparison, with cost per unit shown:

| Item | Book qty | Counted | Difference | Cost each | Value of difference |
|-------------------------------|-----------------------:|---------------------------------:|--------------------------------------------:|-----------------------:|--------------------------------------------:|
| Soy wax 5 kg bag | 40 | 38 | -2 | 22.50 | (45.00) |
| Glass jar 200 ml | 600 | 612 | 12 | 0.85 | 10.20 |
| Cotton wick (pack of 50) | 30 | 30 | 0 | 4.20 | 0.00 |
| Gift box | 220 | 205 | -15 | 1.10 | (16.50) |
| **Net stock count variance** |  |  |  |  | **(51.30)** |

Check each line: -2 x 22.50 = -45.00; 12 x 0.85 = 10.20; -15 x 1.10 = -16.50; the total is -45.00 + 10.20 + 0.00 - 16.50 = -51.30. The net loss of 51.30 is entered as a stock variance; ask your accountant which account it belongs in. Note the pattern: the jars are over by 12 and the gift boxes are under by 15, which suggests that some boxes may have been counted as jars or that a delivery of jars was mis-booked. Look at the paperwork before accepting the net figure; two offsetting errors can hide a real problem.

## Damaged, expired and slow-moving stock

Stock can be worth less than it cost: damaged, out of date, or unlikely to sell at its normal price. Whether to reduce its recorded value, and by how much, is an accounting judgement for your accountant. Your job is to give them the facts: a list of the items, their quantity, their cost, their condition, the date of the last sale if known, and any price at which you have actually sold similar items. Do not remove items from the books because they look old; keep a record of what you decided and why.

## Measures of stock health

Three simple measures, each defined and computed the same way every month:

| Measure | Working | Result |
|------------------------------------------------|------------------------------------------|------------------------------:|
| Days of stock held | 8,350 / 8,450 x 30 | 29.6 days |
| Stock count variance as a share of closing stock | 51.30 / 8,350 | 0.6% |
| Reorder point for jars | 6 per day x 5 days lead time + 12 safety stock | 42 units |

The first number says how many days of sales the stock covers at this month's rate of use. The second is a quality measure of the count. The third is a decision aid: with a usage of 6 jars a day, a supplier lead time of 5 days and a safety stock of 12 jars, reorder when the stock falls to 42. Usage, lead time and safety stock come from your own records; the formula only combines them.

## Using AI with stock records

AI can lay out a count sheet, compute value differences and list the items with the largest differences. It must not decide to write stock off.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted data only.
For each row below (item, book quantity, counted quantity, cost each), calculate the difference in quantity and the difference in value (counted minus book, times cost each). Show each calculation. Give the net total. List the three items with the largest absolute value difference. Do not suggest write-offs or adjustments. Rows: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table, then the net total, in plain text.
```
:::


Verify two rows by hand and the total with a calculator. If any line was altered, discard the output.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical soap maker ("Clear Water", a fictional name) valued its stock by taking the purchase total each month and counting no stock. Its monthly profit swung widely: months with large deliveries looked poor, months without them looked good. After counting stock at the month end and using opening stock plus purchases less closing stock, the cost of sales line followed sales, and the owner could compare months.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Cost of sales is opening stock plus purchases less closing stock, not purchases alone.
- [ ] A costing method is agreed with the accountant, written down and applied consistently.
- [ ] A count is done at least at each year end and, for important stock, more often.
- [ ] Count differences are investigated before they are adjusted.
- [ ] Damaged or slow-moving stock is listed for the accountant, not deleted.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Treating purchases as the cost of sales.**
- **Counting with the book figure in view.**
- **Writing off stock without a record of why.**
- **Changing the costing method without the accountant.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Cost of sales is what was used, not what was bought.
- Cost of sales plus closing stock always equals the cost of units available.
- Choose the costing method with your accountant and apply it consistently.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Using two purchase batches at different prices and a quantity sold, compute cost of sales and closing stock under both methods, then check that each method's figures add up to the total cost of units bought.
:::
:::
:::


::: {.part-emerald}
# Chapter 10: Payroll-Related Bookkeeping

::: {.chapter-tag}
PART II · CHAPTER 10
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Describe how gross pay, deductions withheld and employer costs enter the books.
- Reconcile the ledger to a payroll provider's summary.
- Keep payroll data out of general AI tools.
:::


Wages are usually the largest cost in a service business, and the area where mistakes are most costly and most personal. This chapter does not explain how to run payroll. Calculating pay, deductions, contributions, leave entitlements and filings is governed by the law of your jurisdiction and is done by a payroll provider, your accountant or a qualified professional. What a small business owner does need is to understand how payroll figures enter the books, to check that the books agree with the payroll provider's summary, and to keep payroll data away from tools that should not see it. All amounts in this chapter are fictional and no rate or threshold is stated or implied; the deduction and employer cost amounts are given as if copied from a provider's summary.

## The three groups of amounts

A payroll summary for a period contains amounts of three kinds:

1. **Gross pay:** what the employees earned before deductions.
2. **Deductions withheld from gross pay:** amounts the business holds back on behalf of authorities or other parties, as the rules in your jurisdiction require. The business does not keep this money; it owes it to someone else.
3. **Employer costs:** amounts the business itself must pay on top of gross pay, as the rules require.

Net pay is gross pay less the deductions withheld. It is what reaches the employees' bank accounts. The total cost of employing someone is gross pay plus employer costs.

Take a fictional month: gross pay 5,200, deductions withheld 780 and employer costs 400, all as stated by the payroll provider.

| Check | Working | Result |
|--------------------------------------|---------------------------------|------------------------------:|
| Net pay | 5,200 - 780 | 4,420 |
| Liability to be paid over | 780 + 400 | 1,180 |
| Total cost to the business | 5,200 + 400 | 5,600 |
| Cash paid to staff plus liability | 4,420 + 1,180 | 5,600 |

## How it is recorded

The payroll entry shows three things: the expense, the money paid to staff, and the amount now owed to others.

| Account | Debit | Credit |
|------------------------------------------------|--------------------------:|------------------------------:|
| Wages (gross pay) | 5,200 |  |
| Employer payroll costs | 400 |  |
| Bank (net pay to staff) |  | 4,420 |
| Payroll liabilities (deductions withheld 780 plus employer costs 400) |  | 1,180 |
| **Totals** | **5,600** | **5,600** |

The debits (5,600) equal the credits (4,420 + 1,180 = 5,600). The payroll liabilities line is a liability, not an expense: the business owes the 1,180 to the parties the rules name, and it is not a cost of the month beyond the 400 of employer costs already debited.

When the business pays over the 1,180 (on the dates the rules require, which your accountant or provider tells you), the entry is:

| Later event | Debit | Credit | Amount |
|-------------------------------------------|---------------------------------------|------------------------------|------------------------------:|
| Pay the authority the amount due | Payroll liabilities | Bank | 1,180 |

After this payment the Payroll liabilities account returns to zero (for this month's payroll). A payroll liabilities balance that does not fall back to zero after the due payments is a warning: something was withheld and not paid over, or paid but not recorded.

## Reconciling the books to the payroll summary

Do this check every period before the close:

| Check | Source A | Source B | Must agree |
|---------------------------------|---------------------------------|--------------------------------------------------|--------------------------|
| Wages expense | Ledger | Provider's gross pay total | Yes |
| Employer costs | Ledger | Provider's employer cost total | Yes |
| Net pay paid | Bank statement | Provider's net pay total | Yes |
| Liability account closing balance | Ledger | Amounts the provider says are due and unpaid | Yes |
| Number of staff paid | Payroll summary | Your own staff list | Yes |

The last row guards against someone being paid who does not work for you, or someone being left out. The owner (or someone independent of the person who processes pay) compares the names on the summary with the current staff list each month. Where a person has left, check that their pay stopped.

## Accruals that belong to payroll

Some payroll-related costs belong to a month although they are paid later: pay for days worked but not yet paid, and leave that employees have earned but not yet taken. The amount and the right treatment depend on the rules and employment terms in your jurisdiction. Ask your accountant to give you a written method for these accruals, and then apply it each month. Do not estimate them from your own memory of the rules.

## Employees, contractors and reimbursements

A person who works for you might be an employee or a self-employed contractor. The difference determines what you must withhold, report and pay. This is a legal question; the label you put on the arrangement does not decide it. Ask a professional before you set up an arrangement, and keep the contract and invoices as evidence.

Reimbursed expenses are not wages. Keep claims and reimbursements in the expense routine (Chapter 7) and out of the payroll summary, unless your professional says otherwise.

## Controls specific to payroll

| Control | What it prevents | Evidence |
|----------------------------------------------------|----------------------------------------------------|------------------------------------------|
| Staff list reviewed against the payroll summary each period | Payment to a person who does not work for you | Dated initials |
| Changes to pay rates or bank details confirmed with the employee through a separate channel | Redirected pay | Confirmation record |
| Payroll prepared by one person, approved by another | Unauthorised pay changes | Approval with date |
| Access to payroll records limited to named roles | Disclosure of personal information | Access list reviewed quarterly |
| Payments to authorities scheduled and checked | Late payment of amounts withheld | Payment confirmation against due list |

## Payroll data and AI tools

Payroll files hold names, identifiers, bank details and salaries. Do not paste them into a general AI tool, even to make a task faster. If a tool must help, give it figures with no names, no identifiers and no bank details, and use totals rather than a line per person.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted totals only. No names, no staff numbers, no payment details, no identifiers.
From these payroll totals for [month], calculate: net pay (gross minus deductions withheld); total cost to the business (gross plus employer costs); and the amount to be paid over (deductions withheld plus employer costs). Show each calculation. Then compare with these ledger figures and state any difference. Do not comment on whether any amount is correct under any law. Totals: gross [amount], deductions withheld [amount], employer costs [amount]. Ledger: wages [amount], employer costs [amount], payroll liabilities [amount]. Net pay paid per bank: [amount]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


Verify each calculation against the payroll provider's summary, and take any difference to the provider or your accountant.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical bakery ("Corner Loaf", fictional) paid staff on time but the owner noticed the payroll liabilities account never returned to zero. Comparing the ledger with the provider's summary showed that the amount paid over each month was recorded as a payment to a supplier, so the liability stayed open and an expense account was overstated by the same amount. The entries were corrected with a dated adjustment, and the payment to the authority is now coded to Payroll liabilities.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Payroll is calculated by a qualified provider or professional, not by this routine.
- [ ] The ledger agrees to the provider's summary for gross, employer costs, net pay and liabilities.
- [ ] The payroll liabilities account returns to zero after each payment to the authorities.
- [ ] Staff on the summary are compared with the current staff list each period.
- [ ] No payroll file with personal details goes into a general AI tool.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Booking the amounts paid to authorities as a supplier expense.**
- **Estimating payroll accruals from memory.**
- **Treating a contractor like an employee, or the reverse, without advice.**
- **Pasting payroll lists into an AI tool.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Payroll calculation belongs to a qualified provider; the books record and check it.
- The payroll liabilities account must return to zero after payment to the authorities.
- Compare the payroll summary with your staff list every period.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

From a synthetic payroll summary (gross, deductions withheld, employer costs) write the entry, show that it balances, and list the five checks you would run against the ledger and bank.
:::
:::
:::


::: {.part-orange}
# Chapter 11: The Month-End Close

::: {.chapter-tag}
PART III · CHAPTER 11
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the month-end close in two to three working days.
- Use a close checklist with owners and sign-off.
- Apply controls for separation of duties and locked periods.
:::


The month-end close is the routine that turns a month's transactions into a reliable set of books. Without a close routine, errors accumulate, and each month's reports disagree with the last. This chapter sets out a close checklist that a small business can run in two to three working days, with clear owners, controls and a sign-off.

## The close calendar

- **Day 1 (first working day):** collect all documents for the month; confirm the bank feeds are complete.
- **Day 2:** complete bank reconciliations; process payables and receivables; clear the Unknown category.
- **Day 3:** review the reports; prepare the management summary; the owner signs off.

Set the calendar in advance and assign one owner per task.

## The close checklist

- [ ] All bank and card accounts reconciled to the statement, with differences explained.
- [ ] Receivables aging report reviewed; reminders issued per the routine.
- [ ] Payables: all approved invoices recorded; no unrecorded bills known.
- [ ] Unknown category cleared, or each remaining item has a documented query.
- [ ] Accruals and prepayments considered with the accountant, where relevant.
- [ ] Payroll and tax items handled by the appropriate professional (not in this routine).
- [ ] Management summary prepared from reconciled figures only.
- [ ] Owner signs and dates the close.

## Controls that matter most

1. **Separation of duties.** The person who records payments is not the only person who approves them.
2. **Reconciliation evidence.** Each reconciliation is signed and dated, with its difference explained.
3. **Locked periods.** Once a month is closed and signed, changes are made as dated adjustments, with reasons.
4. **Review of adjustments.** Every adjustment made after close is reviewed by the owner.

## The management summary

A management summary states, for the month: revenue, costs by main category, cash at the start and end, receivables over 30 days, payables due, and the three items the owner must decide. Use only reconciled figures. Compare with the same month last year, or the budget, using the same definitions.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these reconciled figures for [month], write a one-page management summary: revenue, costs by category, opening and closing cash, receivables over 30 days, payables due in the next 14 days, and three items for the owner to decide. Show arithmetic for each total. Do not recommend a decision. Figures: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


Check every total yourself against the source reports.

## A full month-end walkthrough

This section follows one fictional month for "Meadowbrook Candles", a small business that makes and sells candles through a shop and on credit to local stores. Every figure was computed from the entries described, and the totals are checked at each step. Amounts are in one unnamed currency and exclude any sales tax, which is outside the example. The fictional month ends on 30 September.

### Opening position

At the start of the month the business had: bank 18,500; receivables 6,200; stock 9,000; prepayments 600; equipment 7,000; payables 4,100; a loan of 5,000; and owner equity of 32,200 (assets 41,300 less liabilities 9,100).

### What happened in the month

- Credit sales invoiced: 21,400. Shop takings banked: 3,600.
- Customer receipts recorded: 3,900 against opening invoices and 9,000 against this month's invoices.
- Stock purchased on credit: 7,800. Suppliers paid: 4,100 (opening payables) and 3,000 (this month's purchases).
- Costs paid by bank: rent 2,400, utilities 410, software 180, marketing 650, delivery 520, professional fees 300.
- Payroll: gross 5,200, deductions withheld 780, employer costs 400, net pay paid 4,420 (see Chapter 10).
- Loan repaid: principal 500, interest 40.

### Day 1: collect and capture

All documents for the month are gathered and the capture log is checked: every bank line has a document or a Query. Two documents are missing, a cheque stub and a courier receipt; both go to Query with an owner and a date. The bank statement is downloaded from the bank itself.

### Day 2: reconcile and adjust

The bank reconciliation (Chapter 5) finds a deposit in transit of 400, two uncleared cheques of 1,150 and 300, a bank charge of 45, and a customer receipt of 800 that was never recorded. After the two ledger entries the bank balance is 19,235 and agrees with the adjusted statement balance.

Then the month's adjustments (Chapter 3) are posted, each with its working:

| Adjustment | Entry | Amount | Working |
|----------------------------------------------------|----------------------------------------------------|------------------------------:|---------------------------------|
| Release of insurance prepayment | Debit Insurance, credit Prepayments | 150 | Annual 1,800 / 12 |
| Accrual for electricity used and not billed | Debit Utilities, credit Accrued expenses | 90 | 150 x 18 / 30 |
| Cost of sales from the stock count | Debit Cost of sales, credit Inventory | 8,450 | 9,000 + 7,800 - 8,350 |

### Day 3: trial balance, reports and review

The trial balance is run first. Debits and credits must agree before any report is prepared.

| Account | Debit | Credit |
|------------------------------------------|--------------------------:|------------------------------:|
| Bank | 19,235 |  |
| Receivables | 13,900 |  |
| Inventory | 8,350 |  |
| Prepayments | 450 |  |
| Equipment (net) | 7,000 |  |
| Payables |  | 4,800 |
| Accrued expenses |  | 90 |
| Payroll liabilities |  | 1,180 |
| Loan |  | 4,500 |
| Owner equity (opening) |  | 32,200 |
| Sales |  | 25,000 |
| Cost of sales | 8,450 |  |
| Rent | 2,400 |  |
| Utilities | 500 |  |
| Software | 180 |  |
| Wages | 5,200 |  |
| Employer payroll costs | 400 |  |
| Marketing | 650 |  |
| Delivery | 520 |  |
| Insurance | 150 |  |
| Professional fees | 300 |  |
| Bank charges | 45 |  |
| Loan interest | 40 |  |
| **Totals** | **67,770** | **67,770** |

Both columns total 67,770. Only then are the reports drawn from it. The profit and loss for the month:

| Line | Amount | % of sales |
|------------------------------------------|------------------------------:|--------------------------:|
| Sales | 25,000 | 100.0% |
| Cost of sales | (8,450) | 33.8% |
| **Gross profit** | **16,550** | **66.2%** |
| Rent | (2,400) | 9.6% |
| Utilities | (500) | 2.0% |
| Software | (180) | 0.7% |
| Wages | (5,200) | 20.8% |
| Employer payroll costs | (400) | 1.6% |
| Marketing | (650) | 2.6% |
| Delivery | (520) | 2.1% |
| Insurance | (150) | 0.6% |
| Professional fees | (300) | 1.2% |
| Bank charges | (45) | 0.2% |
| Loan interest | (40) | 0.2% |
| **Total operating costs** | **(10,385)** | **41.5%** |
| **Profit for the month** | **6,165** | **24.7%** |

Check: sales 25,000 less cost of sales 8,450 is 16,550. Costs of 10,385 leave a profit of 6,165. Operating costs add up as 2,400 + 500 + 180 + 5,200 + 400 + 650 + 520 + 150 + 300 + 45 + 40 = 10,385.

The balance sheet at the month end, with the opening position beside it:

| Item | Opening | Closing |
|---------------------------------------|---------------------------------:|---------------------------------:|
| Bank | 18,500 | 19,235 |
| Receivables | 6,200 | 13,900 |
| Inventory | 9,000 | 8,350 |
| Prepayments | 600 | 450 |
| Equipment (net) | 7,000 | 7,000 |
| **Total assets** | **41,300** | **48,935** |
| Payables | 4,100 | 4,800 |
| Accrued expenses | 0 | 90 |
| Payroll liabilities | 0 | 1,180 |
| Loan | 5,000 | 4,500 |
| **Total liabilities** | **9,100** | **10,570** |
| Owner equity (opening equity plus the month's profit) | 32,200 | 38,365 |
| **Liabilities plus equity** | **41,300** | **48,935** |

Assets of 48,935 equal liabilities of 10,570 plus equity of 38,365. The owner equity increased by exactly the month's profit (32,200 + 6,165 = 38,365).

### Profit and cash are different numbers

Profit was 6,165 but the bank balance rose only 735 (from 18,500 to 19,235). The bridge explains the gap, line by line, from the balance sheet movements:

| Profit-to-cash bridge | Amount |
|-----------------------------------------------------------|------------------------------:|
| Profit for the month | 6,165 |
| Increase in receivables (sales not yet collected) | (7,700) |
| Decrease in inventory (cost of sales exceeded purchases) | 650 |
| Decrease in prepayments (insurance released, no cash out) | 150 |
| Increase in payables (bought on credit, not yet paid) | 700 |
| Increase in accrued expenses (utilities not yet paid) | 90 |
| Increase in payroll liabilities (not yet paid over) | 1,180 |
| Loan principal repaid | (500) |
| **Change in bank balance** | **735** |

The largest line is the increase in receivables of 7,700: sales were made but not yet collected. The bridge adds up: 6,165 - 7,700 + 650 + 150 + 700 + 90 + 1,180 - 500 = 735. The cash movement table from the bank agrees:

| Cash movement | Amount |
|----------------------------------------------------|------------------------------:|
| Opening bank balance | 18,500 |
| Shop takings | 3,600 |
| Customer receipts (opening invoices 3,900; current invoices 9,000; unrecorded receipt 800) | 13,700 |
| **Cash in** | **17,300** |
| Suppliers (opening payables 4,100; current purchases 3,000) | (7,100) |
| Rent, utilities, software, marketing, delivery, professional fees | (4,460) |
| Net pay to staff | (4,420) |
| Loan repayment (principal 500, interest 40) | (540) |
| Bank charges | (45) |
| **Cash out** | **(16,565)** |
| **Closing bank balance** | **19,235** |

Cash in of 17,300 less cash out of 16,565 is 735, the same figure as the bridge. Two independent routes to the same number is the check that nothing is missing.

### Review and sign-off

The owner reviews the trial balance, the reports, the reconciliation, the open Queries and the aging report (Chapter 6), signs and dates the close, and records any decision. Here the owner notes three items: receivables over 30 days overdue of 2,300 (1,300 + 1,000), the two Queries still open, and the payroll amount of 1,180 due to be paid over next month. From this day, any change to the month is a dated adjustment with a reason.

### What the walkthrough teaches

- The close is a sequence: documents, reconciliation, adjustments, trial balance, reports, review. Each step relies on the one before it.
- A trial balance that agrees is the gate to reporting. It is not proof of accuracy (Chapter 3).
- The profit figure alone would have hidden that the business collected little of what it sold.
- Every number in the reports can be traced to an entry, and every entry to a document.

## A close task table

Assign each task an owner, a due day and its evidence. The times are a planning guide for a small business and depend on the volume of transactions.

| Task | Owner | Day | Evidence | Typical time |
|--------------------------------------------------|------------------------------------|-------------------|-----------------------------------------------|---------------------------------|
| Bank and card statements downloaded | Bookkeeper | 1 | Statement files saved | 15 minutes |
| Capture log cleared or queried | Bookkeeper | 1 | Log with no unstatused items | 1 to 2 hours |
| Bank reconciliations | Bookkeeper | 2 | Signed reconciliation sheets | 1 hour per account |
| Receivables aging reviewed | Owner | 2 | Aging report with notes | 30 minutes |
| Supplier statements reconciled | Bookkeeper | 2 | Reconciliation for key suppliers | 1 hour |
| Adjustments posted | Bookkeeper | 2 | Schedule with working | 1 hour |
| Trial balance agrees | Bookkeeper | 3 | Totals shown | 15 minutes |
| Reports reviewed | Owner | 3 | Pack with questions noted | 1 hour |
| Close signed | Owner | 3 | Signature and date | 10 minutes |

The times are an estimate to plan with, not a measurement from any real business; record your own and replace them.

## When the close goes wrong

| Problem | First response |
|----------------------------------------------------|----------------------------------------------------|
| Reconciliation will not agree | Do not close; follow Chapter 5; report the unexplained amount at the sign-off |
| Trial balance does not agree | Check for one-sided entries and transposed digits (Chapter 3) before running reports |
| A key document is missing | Record a Query with an owner; use an accrual only if the amount can be estimated and documented |
| A mistake is found after sign-off | Post a dated adjustment with a reason; owner reviews it; do not edit the closed month |
| The close takes much longer than planned | Record where the time went; the cause is usually unfinished weekly capture |


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical dental laboratory ("Crown Works", a fictional name) took nine working days to close each month. The close checklist and calendar cut this to three days in its own record over four months. The biggest time saving came from clearing the Unknown category weekly instead of at month-end.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The close calendar is set and each task has an owner.
- [ ] The checklist is completed and signed each month.
- [ ] Controls are in place for separation of duties and locked periods.
- [ ] The management summary uses reconciled figures only.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Closing with unreconciled accounts.**
- **Leaving the Unknown category until month-end.**
- **Reports prepared before reconciliation.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Clear the Unknown category weekly.
- No reports before reconciliation.
- Sign and date each close.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run a close on a synthetic month using the checklist and record the day each task was completed.
:::
:::
:::


::: {.part-orange}
# Chapter 12: Reporting and the Cash View

::: {.chapter-tag}
PART III · CHAPTER 12
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Build a four-page reporting pack with defined figures.
- Report cash movement as well as profit.
- Write commentary that quotes its figures.
:::


Reports turn bookkeeping into decisions. A profit figure tells you whether the business earns more than it spends in a period; a cash view tells you whether it can pay its bills next month. Small businesses often watch one and miss the other. This chapter sets out a short reporting pack and the cash view, with AI used to draft commentary on figures you have already checked.

## The reporting pack

Keep the pack to four pages:

1. **Profit and loss for the month and year to date**, compared with the same period last year or the budget.
2. **Cash movement:** cash in, cash out and closing cash by month.
3. **Receivables and payables:** totals and aging.
4. **Key notes:** the three items that changed most, with the reason, and any open queries.

Define each figure once and keep the definition in the pack. Changing a definition without a note breaks the comparison.

## The cash view

Cash is not profit. An invoice raised this month may be paid next month; a large purchase may be paid before any sale is recorded. A cash view shows what actually moved through the bank. Use it for planning payments and for the owner's personal decisions about drawings, with professional advice where needed.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) includes a monthly cash-movement table with formulas. Check the closing balance formula by hand for the first month.

## Commentary with AI

AI can help draft commentary from the figures. The commentary must quote the figures it uses, and it must not state causes that are not in the records.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the figures below (for two months, with arithmetic already checked), write three sentences of commentary: the largest change in profit, the largest change in cash, and the receivable balance over 30 days. Do not state causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## Ratios worth tracking

A few measures, defined once and computed the same way every month, tell you more than a long list. The definitions below are common conventions, not rules; write the definition you use in the pack. The figures come from the fictional Meadowbrook Candles month in Chapter 11.

| Measure | Working | Result |
|---------------------------------------|---------------------------------|------------------------------:|
| Gross margin | 16,550 / 25,000 | 66.2% |
| Operating margin | 6,165 / 25,000 | 24.7% |
| Days sales outstanding | 13,900 / 21,400 x 30 | 19.5 days |
| Days payables outstanding | 4,800 / 7,800 x 30 | 18.5 days |
| Days of stock held | 8,350 / 8,450 x 30 | 29.6 days |

How to read each, using only what the arithmetic shows:

- **Gross margin** is the share of each unit of sales left after the direct cost of the goods: (25,000 - 8,450) / 25,000 = 66.2%. Compare it with the previous months in your own records; a fall points you to costs or prices, but it does not say which.
- **Operating margin** is profit after operating costs as a share of sales: 6,165 / 25,000 = 24.7%. In this example it includes every cost listed in the profit and loss.
- **Days sales outstanding** uses credit sales only (21,400), because shop sales do not create a receivable. 13,900 / 21,400 x 30 = 19.5 days.
- **Days payables outstanding** compares what you owe suppliers with what you bought on credit: 4,800 / 7,800 x 30 = 18.5 days.
- **Days of stock held**: 8,350 / 8,450 x 30 = 29.6 days.

### Margin and markup are different

People mix these up, and the confusion leads to underpricing. Margin is profit as a share of the *selling price*; markup is profit as a share of the *cost*. If an item costs 60 and sells for 100, the profit is 40. Margin is 40 / 100 = 40.0%. Markup is 40 / 60 = 66.7%. A 40% markup on a cost of 60 gives a price of 84 and a margin of 24 / 84 = 28.6%, not 40%. State which one your pricing and reports use.

### Burn and runway

For a business that spends more cash than it receives, two figures matter: the average monthly cash burn and the runway, which is how many months the cash will last at that rate. The calculation is simple, so the discipline lies in using actual cash movements rather than profit. A fictional example with three months of cash flows:

| Month | Cash in | Cash out | Net movement | Closing cash |
|--------------------------|-----------------------:|------------------------------:|-------------------------------------:|---------------------------------:|
| Month 1 | 9,000 | (14,200) | (5,200) | 18,800 |
| Month 2 | 9,500 | (14,600) | (5,100) | 13,700 |
| Month 3 | 8,800 | (14,100) | (5,300) | 8,400 |

Net cash movements are -5,200, -5,100 and -5,300, a total of -15,600; average burn is 15,600 / 3 = 5,200 a month. Closing cash is 8,400, so runway at that burn is 8,400 / 5,200 = 1.6 months. At the start, with 24,000, the same burn gave 24,000 / 5,200 = 4.6 months, which shows how quickly the figure falls. Runway is a projection from past movement: it does not account for payments you have promised but not made, for receipts you expect, or for any change in plan. Use it as an early warning, then build a forecast (Chapter 13).

## A four-page pack, page by page

| Page | Contents | Check before it goes out |
|---------------------------------------|----------------------------------------------------|----------------------------------------------------|
| 1. Profit and loss | Month and year to date, with comparison | Sales less costs equals profit; comparison uses the same definitions |
| 2. Cash | Opening, cash in, cash out, closing; bridge from profit | Closing cash equals the reconciled bank balance |
| 3. Receivables and payables | Totals and aging for each | Buckets add to the ledger balances |
| 4. Notes | Three biggest changes; open queries; decisions | Each note quotes its figures |

## Commentary that stays inside the data

A good note states what changed, by how much, and what the records show, and stops there. Using the walkthrough figures:

- **Acceptable:** "Profit was 6,165, 24.7% of sales. Cash rose by 735. Receivables rose by 7,700 to 13,900, of which 2,300 is more than 30 days overdue."
- **Not acceptable without evidence:** "Customers are paying slower because of the season." The records show the balance; they do not show the reason. Ask the customers or state "reason not yet known".

## Reporting traps

| Trap | Why it misleads | Remedy |
|------------------------------------------------|--------------------------------------------------|----------------------------------------------|
| Comparing a month with a quarter | Different lengths | Compare like with like |
| Changing a definition | Breaks the comparison | Note the change; restate the earlier figure |
| Reporting before reconciliation | The figures may move | Report from the closed month only |
| One large item hides a trend | A single invoice distorts the month | Show the item separately |
| Percentages without amounts | A 19% rise in a small cost is not important | Show both |

## The questions a report should answer

- Did the business make a profit this month, and is it larger or smaller than last year?
- Did cash go up or down, and by how much?
- How much is owed to us, and how old is it?
- How much do we owe, and when is it due?
- What must the owner decide before next month?


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical bakery ("Morning Crust", a fictional name) had a profit in three consecutive months but ran short of cash twice. Its cash view showed that large supplier payments fell due before a major customer paid. The owner moved one supplier to fortnightly payment terms agreed in writing, and added the cash view to the monthly pack.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The reporting pack has four pages with defined figures.
- [ ] Profit and cash are both reported each month.
- [ ] Commentary quotes its figures and does not state causes.
- [ ] Figures in the pack come from the reconciled close.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Reporting profit alone.**
- **Commentary that explains causes the records do not show.**
- **Changing definitions silently.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Profit and cash answer different questions.
- Commentary does not state causes the records do not show.
- Keep definitions fixed so comparisons hold.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build a four-page synthetic pack from two months of figures and write three sentences of commentary with the arithmetic shown.
:::
:::
:::


::: {.part-orange}
# Chapter 13: Budgets, Variances and Cash Forecasts

::: {.chapter-tag}
PART III · CHAPTER 13
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Set a simple monthly budget with a recorded assumption per line.
- Read a variance with a fixed sign convention and flex it for volume.
- Build a three-month cash forecast from stated drivers and test a slower case.
:::


A budget is a plan expressed in numbers; a forecast is a best estimate of what will happen. Neither is a prediction you can be blamed for missing, and both are useful because the gap between plan and result prompts questions while there is still time to act. This chapter shows how to set a simple monthly budget, read the variance between budget and actual, separate a volume effect from a rate effect, and build a three-month cash forecast with stated assumptions. AI can help lay out tables and compute variances. The assumptions are yours, and every number in a forecast is only as good as the assumption behind it. All figures are fictional and computed.

## A simple monthly budget

Start from last year's actual figures or from the last few reconciled months, then adjust for known changes: a price rise, a new hire, a seasonal pattern you can document. Keep the budget on the same chart of accounts as the actuals, so that each line compares directly. Write down, beside every line, the assumption behind it. A budget with no recorded assumptions cannot be learned from.

## Reading the variance

A variance is actual minus budget, but whether it is good or bad depends on the line. State the convention at the top of the report and keep it fixed. The convention used here: a positive variance *helps profit* (more income than planned, or less cost than planned), a negative variance (shown in brackets) *hurts profit*.

The fictional Meadowbrook Candles month from Chapter 11 against its budget:

| Line | Budget | Actual | Variance | Effect on profit | Actual vs budget (%) |
|------------------------------------------|------------------------------:|------------------------------:|-------------------------------------:|------------------------------------|------------------------------:|
| Sales | 24,000 | 25,000 | 1,000 | Favourable | +4.2% |
| Cost of sales | 8,200 | 8,450 | (250) | Adverse | +3.0% |
| Rent | 2,400 | 2,400 | 0 | - | +0.0% |
| Utilities | 420 | 500 | (80) | Adverse | +19.0% |
| Software | 180 | 180 | 0 | - | +0.0% |
| Wages | 5,200 | 5,200 | 0 | - | +0.0% |
| Employer payroll costs | 400 | 400 | 0 | - | +0.0% |
| Marketing | 800 | 650 | 150 | Favourable | -18.8% |
| Delivery | 450 | 520 | (70) | Adverse | +15.6% |
| Insurance | 150 | 150 | 0 | - | +0.0% |
| Professional fees | 300 | 300 | 0 | - | +0.0% |
| Bank charges | 40 | 45 | (5) | Adverse | +12.5% |
| Loan interest | 40 | 40 | 0 | - | +0.0% |
| **Profit** | **5,420** | **6,165** | **745** | **Favourable** | **+13.7%** |

Check the profit rows: budget 24,000 - 8,200 - 2,400 - 420 - 180 - 5,200 - 400 - 800 - 450 - 150 - 300 - 40 - 40 = 5,420. Actual profit is 6,165. The variance is 6,165 - 5,420 = 745, favourable, which is 13.7% of the budgeted profit.

Reading the table from the data alone:

- Sales were 1,000 above budget (4.2%). Higher sales brought higher cost of sales (an adverse 250) in the same direction. Do not read the 250 as a cost problem without first allowing for the volume.
- **Utilities** were 80 over (19.0%). The percentage is large, the amount small. A rule of thumb many owners adopt is to investigate a variance when it is large in *both* amount and percentage; set your own thresholds and write them down.
- **Marketing** was 150 under budget. A favourable variance is not automatically good: if the budgeted campaign did not run, the saving may cost sales later. The records do not say; ask.
- Seven lines had no variance. Fixed costs such as rent and software usually do not.

## Flexing the budget for volume

When sales differ from budget, a fair comparison adjusts the budgeted variable costs to the actual level of sales. The budget assumed that cost of sales would be 8,200 on sales of 24,000. If that ratio held, the cost on 25,000 of sales would have been 8,200 / 24,000 x 25,000.

| Step | Working | Amount |
|----------------------------------------------------|---------------------------------|------------------------------:|
| Budget cost of sales | from the budget | 8,200 |
| Budget cost of sales as a share of budget sales | 8,200 / 24,000 | 34.17% |
| Cost of sales expected at actual sales | 8,200 / 24,000 x 25,000 | 8,541.67 |
| Part of the variance explained by higher sales volume | 8,541.67 - 8,200 | 341.67 |
| Actual cost of sales | from the ledger | 8,450 |
| Cost of sales below the flexed expectation | 8,541.67 - 8,450 | 91.67 |

Of the adverse 250 on cost of sales, 341.67 is explained by selling more. At the actual sales level the cost came in 91.67 *lower* than the budget ratio would have given. Reading it this way, cost of sales was not out of control; the business sold more. The percentages here are exact fractions, so figures are shown to two decimals. Flexing is an analytical tool for your own review; it does not replace the budget, and it assumes the budgeted cost ratio is a fair benchmark.

## A three-month cash forecast

A forecast of cash answers a practical question: will the bank balance stay above what I need? Build it from drivers you can state, not from a total pulled out of the air. The fictional drivers for Meadowbrook Candles, starting from a closing bank balance of 19,235:

| Driver | Assumption |
|---------------------------------------|----------------------------------------------------|
| Credit sales | 20,000, 20,000 and 22,000 in the three months |
| Shop takings | 3,600 a month, banked in the month |
| Collection pattern | 50% of credit sales collected in the month of sale, the rest the next month |
| Opening receivables | 13,900, of which 1,000 (INV-0912) is assumed not collected within the three months |
| Purchases | 7,000 a month, paid in the following month; opening payables of 4,800 paid in month 1 |
| Net pay | 4,420 a month, paid in the month |
| Payroll liabilities | 1,180 paid each month |
| Other regular costs | 5,045 a month (rent 2,400, utilities 410, software 180, marketing 650, delivery 520, professional fees 300, loan 540, bank charges 45) |
| One-off | Insurance renewal of 1,800 in month 2 |

The result:

| Month | Opening cash | Cash in | Cash out | Net | Closing cash |
|--------------------------|---------------------------------:|-------------------------:|------------------------------:|-------------------------:|---------------------------------:|
| Month +1 | 19,235 | 26,500 | (15,445) | 11,055 | 30,290 |
| Month +2 | 30,290 | 23,600 | (19,445) | 4,155 | 34,445 |
| Month +3 | 34,445 | 24,600 | (17,645) | 6,955 | 41,400 |

Check month 1: cash in 3,600 + 10,000 + 12,900 = 26,500; cash out 4,800 + 5,045 + 4,420 + 1,180 = 15,445; net 11,055; closing 19,235 + 11,055 = 30,290. The forecast shows no cash shortage under these drivers, which says only that the drivers produce no shortage.

## Testing the forecast against a slower customer base

The next table changes one assumption: customers pay more slowly, so that only 30% of credit sales are collected in the month of sale.

| Month | Opening cash | Cash in | Cash out | Net | Closing cash |
|--------------------------|---------------------------------:|-------------------------:|------------------------------:|----------------------:|---------------------------------:|
| Month +1 | 19,235 | 22,500 | (15,445) | 7,055 | 26,290 |
| Month +2 | 26,290 | 23,600 | (19,445) | 4,155 | 30,445 |
| Month +3 | 30,445 | 24,200 | (17,645) | 6,555 | 37,000 |

Month 1 closing cash is 26,290 instead of 30,290, a difference of 4,000 (20% of 20,000 shifted out of month 1). The business remains well above zero in this example, but the gap compared with the base case is a measure of how sensitive the forecast is to collection speed. Run the forecast with your own tight case, and decide in advance what you would do if the low point fell below the cash you need.

## Keeping the forecast alive

- **Update it monthly** from the reconciled actuals, and roll it forward so it always looks three months ahead.
- **Compare forecast with actual** for the month that has just closed. Errors in the drivers are the useful output.
- **Keep versions.** Save each month's version, with the date and the assumptions, so a later review can see what you believed.
- **Separate certain from uncertain.** Payments you are committed to (rent, loan, payroll) are certain; receipts from customers are not.

## Using AI with budgets

AI can compute variances, flag lines beyond your thresholds and draft a first note. It cannot know why a variance arose.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted figures only. No names or account numbers.
Below is a budget and actual table (line, budget, actual, type: income or cost). For each line, compute the variance as actual minus budget for income and budget minus actual for cost, so that a positive result helps profit. Show the arithmetic. Mark lines where both the absolute variance is above [amount] and the percentage is above [percent]. Then compute total profit for budget and actual and the difference. Do not suggest causes. Table: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


Verify the total profit by adding the table yourself.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical plant nursery ("Fernhill", a fictional name) found that its profit looked healthy while its bank balance fell each spring. Its forecast, built from stated drivers, showed that stock purchases were paid a month before the main selling period. The owner arranged the payment dates for two suppliers in writing and added a minimum cash line to the monthly pack. The example is hypothetical and illustrates the method.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The budget uses the same accounts as the actuals, with an assumption written beside each line.
- [ ] The variance sign convention is stated and kept fixed.
- [ ] Investigation thresholds are written and cover both amount and percentage.
- [ ] The cash forecast shows its drivers and a tight case.
- [ ] Forecast and budget are updated and saved each month.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **A budget with no recorded assumptions.**
- **Treating every favourable variance as good news.**
- **Forecasting a total instead of its drivers.**
- **Never comparing the forecast with what happened.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A budget without assumptions cannot be learned from.
- A favourable or adverse variance is a question, not an answer.
- Forecast drivers, not totals, and compare the forecast with what happened.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build a three-line budget and actual comparison with the sign convention stated, flex one cost line for volume, and write a six-line cash forecast with drivers and one tight case.
:::
:::
:::


::: {.part-orange}
# Chapter 14: Working with Your Accountant

::: {.chapter-tag}
PART III · CHAPTER 14
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Send the accountant a consistent monthly pack.
- Write questions and record the answers.
- Know which data must not go into AI tools.
:::


An accountant or tax adviser does what this book cannot: they interpret the rules that apply to your business, prepare filings, and advise on decisions with legal and financial consequences. The most effective owners use their accountant well, which means giving them clean records, asking clear questions, and not expecting AI tools to replace the advice. This chapter explains the handover, the questions to ask, and what to keep out of AI tools.

## What to send each month

- The reconciled bank statements for each account.
- The capture log, with each document's status.
- The management pack (Chapter 12) and the notes on the three items that changed.
- Open queries, with the documents you have and the ones you have not.

Send the same structure each month. Consistency saves the accountant time and reduces the questions they must ask.

## The monthly pack in detail

A consistent pack lets your accountant spend time on advice rather than on finding things. Use one cover sheet and the same order every month:

| Item | Format | Check before sending |
|--------------------------------------------------|----------------------------------------------------|------------------------------------------------|
| Cover note | One page: period, who prepared it, open queries, decisions needed | Names and dates present |
| Trial balance | Account, debit, credit | Columns agree |
| Bank reconciliations | One per account, signed and dated | Difference explained or zero |
| Aging reports | Receivables and payables, as at the month end | Totals agree to the ledger |
| Adjustments schedule | Prepayments, accruals, stock, payroll | Working for each line |
| Capture log extract | Documents in Query, with age | Each has an owner |
| Questions | Numbered, one per issue | Each states the facts and the decision needed |

Send it by the secure method you agreed with your accountant, and keep a copy with the date and who received it.

## Writing a good question

A vague question gets a vague answer. A good question has five parts:

1. **The facts**, with the document reference.
2. **What you did in the books so far**, and why.
3. **What you are unsure about**, in one sentence.
4. **The decision or entry that depends on the answer**, and the date it is needed.
5. **What you have already checked**, such as the contract or your terms.

An example question, fictional: "Invoice W-2231 for 900 relates to goods received on the 28th and invoiced on the 3rd of next month. I have accrued 900 at the month end, supported by the goods received note. Is that treatment right for our accounts? I need to know before I sign the close on the 3rd." This tells the accountant what was done and what answer is needed. The question does not ask the accountant to *do* the books, only to confirm a treatment.

## Preparing for a meeting

- Send the pack and the numbered questions at least a few days before, so the accountant can read them.
- Bring the three decisions you face, with the options you see.
- Take notes of the advice in the words the accountant used, and send them back within a day for confirmation: "My understanding of what you advised is... please correct me." Keep the confirmed note with the procedures.
- Ask what documents the advice relies on, and what would change it.

## Year-end information request

At the end of a financial year the accountant usually asks for more than the monthly pack. Ask in advance for their list, and prepare these standard items from your records:

| Item | Source |
|----------------------------------------------------|------------------------------|
| Twelve monthly closes, signed | Close files |
| Bank statements for every account, and each reconciliation | Bank, close files |
| Final receivables and payables lists, with ages | Aging reports |
| Stock count sheets and valuation workings | Count files |
| Loan statements and agreements | Lender |
| Asset purchases and disposals, with documents | Capture log |
| Payroll year-end summaries from the provider | Provider |
| List of owner transactions (money in, drawings) | Bank, ledger |
| Contracts that changed in the year | Contract folder |
| Open disputes and unresolved Queries | Query list |

What the accountant needs, and the deadlines that apply to your filings, depend on your jurisdiction. Ask for them in writing, and put the dates in your calendar from the start of the year.

## Using AI to prepare, not to answer

AI can turn your notes into a clear, short email, and can check that a question has all five parts. It must not supply the accounting answer. If you ask a tool "is this deductible", whatever it says is not advice, and you should not act on it.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details, tax identifiers and account numbers.
Rewrite the note below as a short email to my accountant. Keep it under 150 words. Structure it as: facts, what I did in the books, what I am unsure about, the decision that depends on the answer and the date needed. Use only the facts in my note. Do not add legal or tax conclusions. Note: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


Verify that every number and date in the email matches your note before you send it, and replace any placeholder text.

## Questions to ask

- Which of our expense categories need a different treatment, and why?
- What records must we keep, and for how long, in our jurisdiction?
- What invoicing details must appear on our invoices?
- What should we set aside for obligations, and how do we calculate the amount?
- Which decisions should we discuss before we make them?

Write the answers in your procedures document with the date. Advice given in a meeting is only useful if it is recorded.

## What not to send to AI tools

Do not paste into a general AI tool:

- complete tax returns or filings;
- payroll data with identifying details;
- bank account numbers, card numbers or passwords;
- client personal data beyond what is needed for a specific, approved task;
- full contracts without a check of the tool's data terms.

Where a tool is used on confidential data, check its data-use terms on the vendor's own site, record the date, and follow your data-protection rules.

## Disagreements between AI output and your accountant

When an AI tool and your accountant disagree, the accountant's advice prevails for tax and accounting matters. Record the disagreement, the question, and the answer. If the tool was wrong, update your test records and your rules for that feature.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical consultancy ("Harbour Advisory", a fictional name) started sending its accountant a standard monthly pack, with a list of three questions. The accountant's review time fell in the following quarter, in the owner's estimate, and the list of questions was saved as a procedures note so the answers would not need repeating.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The monthly pack has the same structure each time.
- [ ] Questions to the accountant are written and answers recorded.
- [ ] A list of data that must not go into AI tools is in our procedures.
- [ ] Disagreements between tools and advisers are recorded.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Asking an AI tool to replace the accountant's advice.**
- **Sending unreconciled or incomplete records.**
- **Advice given verbally and never written down.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Consistency reduces the accountant's questions.
- Advice given verbally must be written down.
- Disagreements between a tool and the accountant go to the accountant.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the monthly pack structure and five questions for your accountant, then record the answers in your procedures.
:::
:::
:::


::: {.part-navy}
# Chapter 15: Controls, Audit Trail and Privacy

::: {.chapter-tag}
PART IV · CHAPTER 15
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write a control set with evidence for each control.
- Keep an audit trail with reasons.
- Redact documents before AI use.
:::


Controls are the checks that stop errors and fraud from going unnoticed. An audit trail is the record that lets someone else see who did what, when, and why. Privacy is the discipline of limiting who sees financial data and what leaves your business. Together they make your books credible. This chapter sets out a practical control set for a small business, an audit trail standard, and data-handling rules for AI use.

## A control set for a small business

| Control | What it prevents | How to evidence it |
|-----------------------------------------------|------------------------------------------|----------------------------------------------------|
| Two-person review of payments | Unauthorised or duplicate payment | Approval recorded with name and date |
| Monthly reconciliation | Unexplained differences | Signed reconciliation with explanations |
| Bank detail change check | Payment fraud | Confirmation record through a separate channel |
| Locked closed periods | Silent changes | Adjustment log with reasons |
| Access review | Former staff or unneeded access | Quarterly list of users and roles, reviewed |
| Backup and restore test | Data loss | Dated test record |

Start with the first three. Add the rest as the business grows.

## Who does what in a small team

In a business with two or three people, full separation of duties is not possible, so assign tasks to keep the most dangerous combinations apart. The matrix shows a fictional split between an owner, a bookkeeper and a part-time assistant. A tick means the person may do it; the final column says what the owner reviews to compensate.

| Task | Owner | Bookkeeper | Assistant | Compensating review |
|--------------------------------------------------|:--------------------------:|:--------------------------------------------:|:-----------------------------------------:|----------------------------------------------------|
| Open post and capture documents | | | Yes | Capture log reviewed by bookkeeper |
| Enter invoices and payments in the ledger | | Yes | | Owner reviews the payments list |
| Approve a payment | Yes | | | Owner is the approver; the bookkeeper cannot approve own entries |
| Release the payment at the bank | Yes | | | Bank approval needs the owner |
| Add or change a supplier's bank details | Yes | | | Call-back to a known number; log entry |
| Reconcile the bank | | | | Prepared by the bookkeeper; reviewed and signed by the owner |
| Hold petty cash | | | Yes | Bookkeeper reconciles the box |
| Post adjustments after close | | Yes | | Owner reviews every one |

The principle: the person who can *enter* a payment should not be the only person who can *approve and release* it, and the person who reconciles should not be the person who handles the cash being reconciled.

## Common fraud patterns and the control that answers each

Describing a pattern does not mean it is likely in your business. It means a control exists for a reason.

| Pattern | How it appears in the records | Control that answers it |
|------------------------------------------------|----------------------------------------------------|----------------------------------------------------|
| Fake supplier or changed bank details | New payee, or a bank detail change shortly before a payment | Confirm through a known number; second approval; log the change |
| Duplicate invoice paid | Same supplier and invoice number twice, or amount repeated with a changed number | Check by invoice number; payments list reviewed |
| Invoice split to stay under a limit | Several invoices from one supplier, each just under an approval limit | Limits apply to the order, not the invoice; review a list by supplier |
| Personal spending as business | Receipts with a vague purpose; items outside the business | Purpose field; review of claims by someone other than the claimant |
| Cash not banked | Gaps between the till report and deposits | Count-and-bank routine; compare deposits with reports |
| Payroll to a person who has left | A name on the payroll summary not on the staff list | Monthly comparison of the summary with the staff list |
| Altered documents | Digits that do not fit the font, totals that do not add | Arithmetic check; query the supplier for a fresh copy |

If a record shows one of these, the response is to stop and ask, not to accuse. There can be an innocent explanation, and in any event the next step (preserve the records, inform the owner, take advice on how to proceed) should not be improvised.

## When something goes wrong

1. **Stop and preserve.** Do not delete, edit or tidy the records involved.
2. **Write down what is known.** Facts and dates only; mark guesses as guesses.
3. **Tell the owner the same day**, and the accountant promptly.
4. **Limit further loss.** For a payment fraud, contact the bank immediately; speed matters, and your bank can tell you what is possible.
5. **Take advice** on reporting duties and on insurance, which depend on your jurisdiction and policy.
6. **After the event, change the control**, not only the person.

## The audit trail standard

For each entry that matters (payments, adjustments, reconciliations, changes to bank details), record:

- what changed;
- who made the change;
- when it was made;
- why (in one sentence, with a document reference);
- who reviewed it, where review applies.

A tool's activity log can be part of the trail, but it does not replace your own reasons and reviews. Keep the trail with the records it describes.

## Privacy and data handling

Financial data is sensitive. Decide:

- who may see bank and payroll details (name the roles);
- how documents are shared with the accountant and by what secure method;
- how long records are kept, as your accountant advises;
- what is removed from documents before they go into any AI tool;
- which data-protection law applies to the personal data you hold (in India, the Digital Personal Data Protection Act 2023 and its Rules); ask a qualified adviser what it requires of your business.

Redact account numbers, card numbers, personal identifiers and any health or payroll details that are not needed for the task. Keep an original copy of unredacted documents where your records rules require it, stored securely.

Redaction is best done manually or with a tool that runs on your own device, BEFORE any text reaches a cloud AI tool. If you use an AI tool to help, test it only on synthetic text containing fake numbers, never on real documents.

Manual redaction checklist: remove bank account numbers, card numbers, national identification numbers, email addresses, phone numbers and salary figures. Re-read the redacted text yourself, because any automated scanning can miss items.

## Review of the controls

Every quarter, check each control against its evidence. A control that has no evidence for a quarter has not operated; record that and fix it.

## Scoring your controls

A simple self-check keeps the control set honest. List each control; for each one, ask whether you have evidence of it operating in the last quarter. Score one for yes, zero for no. A fictional business scored its eight controls:

| Control | Evidence in the last quarter? | Score |
|-----------------------------------------------|--------------------------------------------------|:--------------------------:|
| Two-person review of payments | Yes, approvals recorded | 1 |
| Monthly reconciliation | Yes, signed sheets | 1 |
| Bank detail change check | Yes, one change, confirmed by phone | 1 |
| Locked closed periods | Yes, adjustment log kept | 1 |
| Access review | No, not done this quarter | 0 |
| Backup and restore test | No, backups run but never restored | 0 |
| Petty cash reconciliation | Yes, three reconciliations | 1 |
| Payroll staff list check | Yes, three months | 1 |
| **Total** | | **6 of 8** |

The score is 6 / 8 = 75%. The number is less useful than the two zeros: an access review and a restore test are due. A control without evidence has not operated, so the owner schedules both for the next month and records the date they were done. Do not average the score away; each control is meant to work on its own.

## Backup and restore

Data you cannot get back is a risk. A backup that has never been restored is a hope, not a control. Once a quarter, restore a copy to a separate location and check that you can open it and that the key totals agree with the live records; record the date, who did it and the result. Keep at least one copy somewhere other than the device you work on. Decide who may restore and how access to backups is protected, because a backup contains the same sensitive data as the original.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical wholesale florist ("Stem & Stock", a fictional name) found that a supplier's bank details had been changed by email. The control requiring confirmation through a separate channel stopped the payment; the owner phoned the supplier using the number from the original contract, and the change was found to be fraudulent. The example is hypothetical and illustrates the control, not a claim about any particular case.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The control set is written, with evidence for each control.
- [ ] Payments and bank detail changes are checked by a second person.
- [ ] The audit trail records what, who, when and why.
- [ ] Redaction happens before any document goes to an AI tool.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Controls without evidence.**
- **Changing bank details on an email request alone.**
- **Sending unredacted financial documents to general tools.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A control without evidence has not operated.
- Bank detail changes are checked through a separate channel.
- Redaction happens before any document reaches a tool.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the control set for your business, with evidence for each control, and redact one synthetic document before any AI use.
:::
:::
:::


::: {.part-navy}
# Chapter 16: Audit-, Lender- and Year-End-Ready Records

::: {.chapter-tag}
PART IV · CHAPTER 16
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Build a records index and roll-forwards for receivables and payables.
- Test your own records by sampling with a fixed interval.
- Prepare records for a lender or reviewer without overstating their status.
:::


At some point someone outside the business will want to see your records: an accountant preparing year-end accounts, a lender considering a loan, a tax authority asking a question, an auditor if one is required, or a buyer if you sell. Whether any of these applies to you, and what each may ask for, depends on your jurisdiction, your size and your contracts. This chapter does not tell you what is required. It shows how to keep records so that any such request can be answered from files you already have, and how to test your own records the way a reviewer might. Nothing here makes your books audited, reviewed or certified; only a qualified professional can provide such an opinion.

## What "ready" means

Records are ready when a stranger could follow a transaction from the report to the document without asking you. Four properties make that possible:

1. **Traceable.** Every figure in a report leads to a ledger entry, and every entry to a document or bank line.
2. **Complete.** Nothing known is missing; open Queries are listed, with ages.
3. **Consistent.** Definitions, charts and methods are the same from month to month, with changes noted.
4. **Explained.** Adjustments, estimates and judgements carry a reason and a working.

## A records index

An index lists every category of record, where it lives, who is responsible and how long you keep it. The retention period is set by your accountant and the rules that apply to you; this book does not give one. A fictional index:

| Record | Where kept | Owner | Retention (as advised) | Last checked |
|----------------------------------------------------|--------------------------------------------|------------------------------------|------------------------------------------|---------------------------------|
| Sales invoices and credit notes | Accounting file and capture folder | Bookkeeper | Per accountant | Monthly close |
| Supplier invoices and receipts | Capture folder, linked to ledger | Bookkeeper | Per accountant | Monthly close |
| Bank and card statements | Statements folder | Bookkeeper | Per accountant | Monthly close |
| Reconciliations and close sign-offs | Close folder by month | Owner | Per accountant | Monthly close |
| Payroll summaries and filings | Payroll provider and a restricted folder | Owner | Per accountant | Quarterly |
| Contracts, loan agreements, leases | Contracts folder | Owner | For the life of the contract and beyond, as advised | Annually |
| Stock count sheets | Count folder | Bookkeeper | Per accountant | At each count |
| Procedures, policies and advice notes | Procedures folder | Owner | Current plus superseded versions | Annually |

Store records so they are readable when needed. A file in a format you can no longer open is not a record. Keep personal data secure and dispose of it as your data-protection obligations and your accountant advise.

## Roll-forwards

A roll-forward explains how a balance moved from opening to closing, using only the movements. It is the most efficient way to show that a balance is complete, and an easy check on yourself. Using the fictional month in Chapter 11:

| Receivables roll-forward | Amount |
|----------------------------------------------------|------------------------------:|
| Opening balance | 6,200 |
| Add: invoices issued | 21,400 |
| Less: receipts applied (3,900 + 9,000 + 800) | (13,700) |
| **Closing balance** | **13,900** |

| Payables roll-forward | Amount |
|----------------------------------------------------|------------------------------:|
| Opening balance | 4,100 |
| Add: purchases invoiced | 7,800 |
| Less: payments made | (7,100) |
| **Closing balance** | **4,800** |

Check: 6,200 + 21,400 - 13,700 = 13,900, which agrees to the aging report. 4,100 + 7,800 - 7,100 = 4,800, which agrees to the payables list. When a roll-forward does not land on the ledger balance, there is an entry missing or misposted; find it before the year-end pack goes out.

## Testing your own records by sampling

A reviewer cannot check every transaction, so reviewers sample. You can do the same. The method:

1. **Define the population.** For example, all payments made in the quarter. Count them.
2. **Choose a sample size** that you can finish; ten to twenty items is a practical start for a small business. This book does not claim a size gives any statistical confidence.
3. **Choose the items without bias.** One simple way is a fixed interval with a random start: divide the population by the sample size to get the interval, pick a start at random between one and the interval, and take every item at that interval.
4. **Trace each item** from the ledger to the document, and from the document to the bank line.
5. **Record the result** item by item, with the reason for any exception.

A fictional population of 240 payments and a sample of 12:

| Population | Sample size | Interval | Random start | Items selected (position in list) |
|--------------------------------------------:|------------------------------:|-------------------------------------|------------------------------:|----------------------------------------------------|
| 240 | 12 | 240 / 12 = 20 | 7 | 7, 27, 47, 67, 87, 107, 127, 147, 167, 187, 207, 227 |

The interval is 240 / 12 = 20, and starting at position 7 selects positions 7, 27, 47 and so on up to 227. Check that the last item, 227, is within the 240 positions and that the next one (247) would fall outside. For each of the twelve, ask:

| Test | Pass if |
|--------------------------------------------|----------------------------------------------------|
| Document exists and is legible | You can open it and read the key fields |
| Amount agrees | Ledger, document and bank line show the same amount |
| Date is in the right period | Posted in the period the document relates to |
| Supplier and invoice number are right | Match the document |
| Approved by the right person | Approval is recorded and within the limit |
| Coded sensibly | Category matches the document |

Count exceptions and list them. If two of twelve fail, you cannot conclude the whole population has a 17% failure rate, but you have found two real problems and a reason to look more closely. Fix the cause (the missing approval, the miscoding habit) as well as the items.

## Preparing for a lender

A lender decides on its own criteria, and asks for its own list. Ask for that list before preparing anything. Records that may help the conversation, whatever the lender asks for, include: bank statements and the reconciliations, the closed monthly reports, aging lists, a cash forecast with its assumptions (Chapter 13), loan statements for existing borrowing, and a short explanation of any unusual item. Present figures from the closed months only, say how they were prepared, and never describe unreviewed figures as audited or reviewed. If the figures are not yet reconciled, say so.

## Preparing for an audit or review

If your jurisdiction or a contract requires an audit or a review, the auditor or reviewer will say what they need. Ask early and ask for the request list in writing. Preparation often includes (follow the actual request list): the year's closes, a trial balance, supporting schedules (roll-forwards, aging lists, stock count, loan and asset schedules), contracts, minutes or owner decisions, and the answers to questions about unusual entries. Answer only what is asked, with a document; do not offer opinions that you cannot support.

## Year-end readiness checklist

| Step | Done by | Evidence |
|----------------------------------------------------|------------------------------------------|-------------------------------------|
| Last month closed and signed | Owner | Close file |
| All twelve reconciliations in one folder | Bookkeeper | Folder index |
| Roll-forwards for receivables, payables and any loan | Bookkeeper | Schedules |
| Stock count at year end and valuation working | Owner, with accountant's guidance | Count sheets |
| Open Queries cleared or listed | Owner | Query list with ages |
| Accountant's information request answered | Bookkeeper | Cover note |
| Procedures and advice notes up to date | Owner | Dated notes |

## Using AI for index and checklist work

AI can turn a folder listing into an index table and can draft a sampling worksheet. It cannot check that a document supports an entry. That is your trace.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted lists only. No names, account numbers or personal data.
Below is a numbered list of [number] payments (position, date, amount). Select a sample of [size] using a fixed interval: interval equals the list length divided by the sample size, rounded down; start at position [start]. List the selected positions and show the arithmetic for the interval. Then create a blank table with one row per selected item and columns: Position, Document found, Amount agrees, Period right, Approved, Notes. Do not mark any cell as passed. List: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


Verify the selected positions with a calculator, and fill the table yourself from the documents.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical landscaping firm ("Green Row", fictional) was asked by a lender for the last six months of records. Because each month had a signed close folder, an index and roll-forwards, the owner assembled the request in an afternoon, and a missing approval found in her own sample of twelve payments was fixed before anyone else looked. The example is hypothetical and shows the method.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] A records index lists each record, its location, owner and retention advice.
- [ ] Roll-forwards for receivables and payables agree to the ledger.
- [ ] A sample of payments is traced from ledger to document to bank at least once a year.
- [ ] Requests from lenders and reviewers are answered from closed months only.
- [ ] Figures are never described as audited or reviewed unless a professional has said so in writing.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Waiting for the request before assembling the records.**
- **Describing unreviewed figures as audited or reviewed.**
- **Fixing an exception in the sample but not its cause.**
- **Giving a lender figures from an unreconciled month.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Records are ready when a stranger can trace a figure to its document.
- A roll-forward that does not land on the ledger balance means an entry is missing or misposted.
- Never describe unreviewed figures as audited or reviewed.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a records index for your business, build a roll-forward for one balance from synthetic figures, and select a twelve-item sample from a synthetic list of 240 payments.
:::
:::
:::


::: {.part-navy}
# Chapter 17: AI Prompt Recipes and Test Records

::: {.chapter-tag}
PART IV · CHAPTER 17
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Class data as synthetic, redacted or restricted before any prompt is used.
- Adapt a recipe with an input safety line, an output rule and a verification step.
- Test a prompt on synthetic cases and keep a dated test record.
:::


The earlier chapters each include one or two prompts tied to a task. This chapter collects the method behind them: what makes a bookkeeping prompt safe and checkable, ten further recipes you can adapt, and a way to test and record how a prompt behaves, so that you rely on evidence and not on how confident the answer sounds. No prompt in this book has been run against a live AI service by the author; each is labelled untested, and the test record in this chapter is how you change that for your own tool and data.

## Rules before any prompt

### Data classes

Decide what class a piece of data belongs to before it goes near a tool.

| Class | Examples | Rule |
|------------------------------------|----------------------------------------------------|----------------------------------------------------|
| Synthetic | Invented transactions, test lists, made-up names | May be used freely; label as synthetic |
| Redacted | Real figures with names, identifiers and account numbers removed and checked by a person | May be used in a tool whose data terms you have read, dated and accepted |
| Restricted | Bank and card numbers, passwords, identifiers, payroll lists, full contracts, tax filings | Never pasted into a general AI tool |

If you are unsure, treat the data as restricted. Redaction is done by a person, before pasting, and the redacted text is re-read (Chapter 15). A prompt that asks the tool to redact data for you has already received the restricted data.

### Five parts of a checkable prompt

1. **Input safety line:** what must be removed before pasting.
2. **The task in one sentence,** with the facts supplied in the prompt.
3. **The rule for the output:** columns, labels, length.
4. **What not to do:** decide tax treatment, adjust balances, add facts.
5. **Marker for unsupported statements:** "Mark any statement you cannot match to the input above as NOT IN INPUT."

### Verify before use

Every output has a verification step before it touches the books. The commonest are: recompute the totals; check two rows against the original; confirm that no row was added, dropped or altered; and read every number that matters against its source. If a tool returns a figure you cannot trace to the input, discard that output and do not retry until you know why.

## Ten recipes

Each recipe has the same layout: purpose, prompt, how to verify, and the limit.

### Recipe 1: Normalise supplier names

**Purpose:** The same supplier appears under several names in bank lines, making reports unreliable.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove account numbers and personal names.
Below is a list of payee descriptions from bank lines. Group descriptions that appear to be the same business. For each group, propose one standard name and list the original descriptions under it. If two descriptions might be different businesses, list them separately and write UNSURE. Do not merge anything you cannot support from the text. Descriptions: [paste]
Return the answer as short labelled groups, in plain text.
```
:::


**Verify:** Read each group against the original lines. A wrong merge hides a payment. **Limit:** the tool groups by wording; only your records show whether two names are one business.

### Recipe 2: Flag possible duplicate entries

**Purpose:** Find lines worth a second look.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted rows only. Remove names and account numbers.
From the rows below (date, supplier, invoice number, amount), list pairs that share the same supplier and either the same invoice number or the same amount within [number] days. For each pair, show the two row numbers and the reason. Do not delete, merge or correct any row. Rows: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


**Verify:** Open each pair in the capture log and compare with the documents. **Limit:** a pair is a lead, not a finding. Genuine repeat purchases share suppliers and amounts.

### Recipe 3: Draft a query for a missing invoice

**Purpose:** Ask a supplier for a document without guessing.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. No account numbers.
Write a polite email, under 90 words, asking a supplier for a copy of the invoice for a payment I made. Use only these facts: payment date [date], amount [amount and currency], payment reference [reference]. Ask them to reply with the invoice number and a copy. Do not state what the payment was for. Do not add any fact I did not give you.
Return the answer as an email with a subject line, in plain text.
```
:::


**Verify:** Check every fact against your bank line. **Limit:** the email must not say what the payment was for if you do not know.

### Recipe 4: Turn a policy into a checklist

**Purpose:** Convert your own written rule into steps people can tick.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use redacted text only. Remove names.
Convert the policy text below into a numbered checklist of at most ten steps. Keep each step to one action. Use only the actions the policy states; do not add steps. If the policy is unclear on a point, write a step labelled UNCLEAR with the sentence it comes from. Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a numbered list.
```
:::


**Verify:** Read every step against a sentence in the policy. **Limit:** a checklist from a bad policy is a bad checklist.

### Recipe 5: Compare two months

**Purpose:** Surface large movements for review.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted figures only.
Below are two columns of totals by account, for the previous month and the current month. For each account, calculate the change and the percentage change; show the arithmetic. List the accounts where the change exceeds [amount] and the percentage exceeds [percent]. Do not suggest causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


**Verify:** Recompute three changes by hand. **Limit:** the list shows where to look; it does not say what happened.

### Recipe 6: Draft chart-of-accounts definitions

**Purpose:** A first draft of "what goes in, what does not" for each account, to be approved by your accountant.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted account names only; no figures and no names of people.
For each account name below, write a one-sentence definition of what goes in and a one-sentence note of what does not go in. Use ordinary bookkeeping meaning. Do not mention any tax treatment. Do not add accounts I did not list. Accounts: [paste list]
Return the answer as a table with the columns Account, Goes in, Does not go in.
```
:::


**Verify:** Read each definition against how your business uses the account, then take the list to your accountant. **Limit:** a definition is only useful if it matches your business.

### Recipe 7: Order the close tasks

**Purpose:** Turn your own list of close tasks into a calendar draft.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use task names only, no figures or names.
Below is my list of month-end tasks with the person responsible (by role). Arrange them into three working days so that each task comes after the tasks it depends on. Show the dependency you assumed for each task. Do not add tasks. Tasks: [paste]
Return the answer as a table with the columns Day, Task, Role, Depends on.
```
:::


**Verify:** Check each dependency: reconciliation before reports, trial balance before reports. **Limit:** you know your volumes; adjust the days.

### Recipe 8: Create a synthetic test set

**Purpose:** Make safe data for testing a categorisation feature (Chapter 2).



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Generate 50 fictional bank transaction lines for a small candle business. Columns: Date, Description, Amount, Correct category. Use only these categories: [paste your chart]. Make about ten descriptions deliberately vague. Use fictional supplier names only. Do not invent real brands, people or account numbers.
Return the answer as a table in plain text.
```
:::


**Verify:** Read every row; correct any wrong category yourself, since you are creating the answer key. **Limit:** synthetic lines may be too tidy; add some messy descriptions of your own.

### Recipe 9: Turn meeting notes into actions

**Purpose:** Record advice from your accountant as dated actions.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use redacted notes only. Remove names, tax identifiers and amounts you do not need.
From the notes below, list: decisions made, actions with an owner and a date if stated, and questions still open. Use only what is written; write NOT STATED for any missing owner or date. Notes: [paste]
Return the answer as three short labelled lists, in plain text.
```
:::


**Verify:** Send the result back to your accountant for confirmation, as in Chapter 14. **Limit:** it is not a record until the adviser confirms it.

### Recipe 10: Match two lists by invoice number

**Purpose:** First pass at a supplier statement reconciliation (Chapter 7).



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted lists only. No bank details or personal names.
List A is a supplier statement (invoice number, date, amount): [paste]. List B is my ledger for the same supplier (invoice number, date, amount): [paste]. Match by invoice number. Output three lists: matched with equal amounts; matched with different amounts, showing both; in one list only, naming which. Show the total of each list. Do not decide which side is right.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


**Verify:** The totals of matched plus unmatched must equal each list's original total; recheck two lines. **Limit:** timing items (payments in transit) need your judgement.

## Testing a prompt and recording the result

A prompt becomes trustworthy through evidence. The test method:

1. **Choose 10 to 20 synthetic cases** where you know the right answer, including some awkward ones.
2. **Run the prompt** and save the output unedited.
3. **Score each case** against your answer key.
4. **Record the tool, version as shown in the product, date, and the exact prompt text.**
5. **Decide the use rule:** what you will accept without review (often nothing), what you will check, what you will not use it for.
6. **Repeat after any change** in the tool, the prompt or your data.

A fictional test of Recipe 2 on 12 synthetic rows, where the answer key contains three true duplicate pairs:

| Measure | Count |
|----------------------------------------------------|--------------------------:|
| True duplicate pairs in the answer key | 3 |
| Pairs the tool listed | 4 |
| Listed pairs that are true duplicates | 3 |
| Listed pairs that are not duplicates | 1 |
| True duplicate pairs the tool missed | 0 |

Of the 4 pairs listed, 3 were true: 3 / 4 = 75%. Of the 3 true pairs, the tool found 3 / 3 = 100%. The result says what happened on twelve rows; it does not say the tool will find every duplicate in your real data, and the one false pair is the reason the output is a lead to review and not a list to act on. The test record keeps this as evidence and as a baseline for the next test.

### A test record template

| Field | Entry |
|---------------------------------------------|--------------------------|
| Prompt name and version | |
| Tool, version and settings | |
| Date tested and by whom | |
| Data used (synthetic set reference) | |
| Cases, correct, wrong, unsupported statements | |
| Notes on errors | |
| Use rule decided | |
| Next test due | |

## Keeping a prompt library

Keep your tested prompts in one document with a version, the date of the last test and the use rule. When you find a prompt that failed, keep it, with a note, so no one reuses it. Review the library each quarter and retire prompts that no longer serve.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical consultancy ("Harbour Advisory", fictional) tested its duplicate-flagging prompt on twelve synthetic rows and found one false pair out of four listed. Its use rule: the list goes to the bookkeeper as leads only, every pair is opened against the documents, and no entry is changed on the strength of the list. The record, and the date for the next test, went into the procedures file.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Data is classed as synthetic, redacted or restricted before any prompt is used.
- [ ] Each prompt carries an input safety line, an output format and a marker for unsupported statements.
- [ ] Every output is verified against its source before it touches the books.
- [ ] Each prompt has a test record with a date, a result and a use rule.
- [ ] Tested prompts and failed prompts are kept in one library.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Pasting restricted data to make a task quicker.**
- **Reusing a prompt without re-testing after a tool change.**
- **Accepting a prompt's output because it sounds confident.**
- **Not keeping a record of failed prompts.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Restricted data never goes into a general AI tool.
- Verify every output against its source before it touches the books.
- A prompt is trusted by evidence: a dated test record and a use rule.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Choose one recipe, build a 12-row synthetic test set with a known answer, run it, score the result and complete the test record template.
:::
:::
:::


# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![The month-end close](/home/user/Investing/digital-product-factory/ebooks/EB006/v2/diagrams/eb006-month-end-close.svg)

![Three-way match before payment](/home/user/Investing/digital-product-factory/ebooks/EB006/v2/diagrams/eb006-three-way-match.svg)

![Document capture routine](/home/user/Investing/digital-product-factory/ebooks/EB006/v2/diagrams/eb006-capture-routine.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file worksheets/EB006_reconciliation_and_aging.xlsx (in your download package), sheets Reconciliation, Receivables aging, Cash movement

**Functions used:** addition, subtraction, IF, COUNT, ROUND, MAX and SUMIF. All are standard functions in Excel and Google Sheets.

**1. Business objective.** Reconcile the bank statement to the ledger for one date, age receivables, and check the monthly cash movement.

**2. Required tools.** The tool above, and the worksheet in the worksheets folder of your download package.

**3. Synthetic input preparation.** Synthetic (one currency, no symbol): B2 bank closing 12400; B3 deposits in transit 800; B4 outstanding payments 1150 (enter as positive); B6 ledger closing 12050. Aging as-of date H2 = 30 Nov 2026. Five invoices INV-1001 to INV-1005 (see the sheet). Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Enter the four reconciliation inputs in B2, B3, B4 and B6, in the same currency and to two decimals.
2. Adjusted bank balance B5: `=B2+B3-B4`.
3. Difference B7: `=B5-B6`. It must be 0.
4. Status B8: `=IF(COUNT(B2:B4,B6)<4,"INCOMPLETE INPUT",IF(ROUND(B7,2)=0,"Reconciled","Explain differences"))`. A blank input can never show Reconciled.
5. Aging: days overdue E = `=MAX(0,$H$2-C2)`; bucket F uses the IF ladder on E. Totals per bucket use SUMIF on F.
6. Check D13 must show YES (bucket totals equal the invoice total).
7. Cash movement: closing cash = opening + cash in - cash out, copied down the month rows.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B5 = 12,050; B7 = 0; B8 = Reconciled. Aging buckets: Current 450 (INV-1004); 1-30 days 500 (INV-1001); 31-60 days 1,200 (INV-1002); over 60 days 1,100 (INV-1003 and INV-1005); total 3,250; check YES. Cash movement closing month 3 = 10,600. (Expected values are calculated by hand.)

**7. Tested output.** The worksheet was recalculated with these synthetic inputs in LibreOffice. The results matched the expected values above for the normal case, and a blank deposit-in-transit input correctly shows INCOMPLETE INPUT. Test the worksheet again in your own spreadsheet program before relying on it.

**8. Common errors and edge cases.** Entering outstanding payments as negative makes B5 wrong: enter them as positive. A difference that is not zero must be explained item by item with its document, not forced to zero. Dates typed as text give 0 days overdue for every invoice.

**9. Business implementation guidance.** Reconcile on the same date each month. Keep the statement and the ledger export with the sheet. Ask an accountant to review the method before it is used for tax or for any filing.

**10. Limitations.** This method is a general bookkeeping check, not tax or accounting advice. The worksheet uses hypothetical figures and was tested in LibreOffice; check it in Excel or Google Sheets before use. Whether the method satisfies the record-keeping rules in your country is a question for your accountant. A tolerance for small differences (the worksheet uses none) is a policy for you and your accountant to set.


# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the method and do not describe real results.

## B1. A small café closes its month in three days

**Original problem and existing process.** A hypothetical café reconciled each bank account in the first two days and cleared its unknown category weekly. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Close time fell over four months, in the owner's own log (hypothetical).

**Risks and limitations.** Tax questions still went to the accountant; the close does not replace advice.

**Human verification.** A named person checks each output against its source before use.

## B2. A landscaping business queries each supplier mismatch

**Original problem and existing process.** A hypothetical business matched invoices to orders and queried every mismatch before payment. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Duplicate payments were stopped at the match step in the owner's record.

**Risks and limitations.** A supplier who does not respond stops the match; a query log is needed.

**Human verification.** A named person checks each output against its source before use.



# Appendix C: Exercises and Answer Key

All businesses, documents and figures in these exercises are fictional and in one unnamed currency, with no tax computed. Work each exercise on paper or in your own spreadsheet before you read the answer. Every answer shows its working so that you can find where your own working differs. If you disagree with an answer, recompute it; the figures were calculated and checked in a script before publication.

## Part 1: Reconciliation and records

**Exercise 1: Bank reconciliation.** A statement closes at 8,450. The ledger shows a deposit in transit of 1,200 and three cheques not yet cleared: 640, 285 and 90. The ledger bank balance is 8,610. Calculate the adjusted bank balance and the difference. Say, from the direction of the difference, what kind of item you would look for.

**Exercise 2: Aging buckets.** Six open invoices with days overdue (a negative number means not yet due): A-1 40 days, 800; A-2 12 days, 650; A-3 0 days (due today), 1,200; A-4 75 days, 400; A-5 31 days, 950; A-6 -5 days, 500. Use the buckets Current, 1 to 30, 31 to 60 and over 60 days. Total each bucket and check the grand total.

**Exercise 3: Transposition.** A supplier invoice is recorded in the ledger as 3,870 but the document says 3,780. Calculate the difference. Is it divisible by nine? What does that tell you, and what does it not tell you?

**Exercise 4: Capture check.** A document shows net 520, tax 52 and a printed total of 527. Does net plus tax equal the total? What is the difference, and what action does the capture routine require?

**Exercise 5: Trial balance.** A trial balance shows debits of 20,400 and credits of 19,900. Is the difference divisible by nine? Name two other checks.

**Exercise 6: Supplier match.** A purchase order is for 80 units at 7.50. The goods received note shows 72 units arrived. The invoice is for 80 units at 7.50. What amount do all three documents support, and what amount do you query?

## Part 2: Adjustments and costing

**Exercise 7: Prepayment.** An annual software licence of 2,400 was paid at the start of the year and covers twelve equal months. Five months have passed. What expense has been recognised, and what prepayment remains?

**Exercise 8: Accrual.** The estimated monthly cost of a service is 360. At the month end, 20 days of a 30-day month have been used and not billed. What is the accrual?

**Exercise 9: Stock costing.** A business bought 80 units at 5.00, then 120 units at 5.50. It sold 150 units. Calculate cost of sales and closing stock by first in, first out and by weighted average. Check that each method's two figures add up to the total cost of the units bought.

**Exercise 10: Payroll entry.** A payroll provider's summary shows gross pay 3,000, deductions withheld 450 and employer costs 250. Calculate net pay, the liability to be paid over, and the total cost to the business. Show that the entry balances.

**Exercise 11: Credit note and refund.** A customer is invoiced 1,800 and pays in full. Goods worth 360 are then returned. What is the net amount the business keeps, and what is refunded?

**Exercise 12: Card settlement.** The processor's report shows gross card sales of 3,500, refunds of 120 and fees of 52. What payout should reach the bank?

## Part 3: Reading the numbers

**Exercise 13: DSO.** Receivables at month end are 18,000. Credit sales in the 30-day month were 45,000. Calculate days sales outstanding.

**Exercise 14: Variance.** Budget sales are 30,000 and actual are 27,600. Budget cost of sales is 18,000 and actual is 17,100. Calculate each variance (positive helps profit) and the net effect on profit. Then flex the cost of sales to actual sales at the budget ratio and compare again.

**Exercise 15: Runway.** Cash is 18,000. Average monthly cash in is 6,500 and cash out is 11,000. Calculate the monthly burn and the runway.

**Exercise 16: Margin and markup.** An item costs 80 and sells for 120. Calculate the margin and the markup.

**Exercise 17: Petty cash.** The float is 200.00. Vouchers are 38.50, 22.00, 61.25 and 14.75. The cash counted is 61.00. What should be in the box, and what is the difference?

**Exercise 18: Sample.** A population of 150 payments is to be sampled with 10 items using a fixed interval and a random start of 4. Which positions are selected?

## Part 4: Judgement

**Exercise 19: May AI do this alone?** For each task, answer yes, no, or "prepare only, a person decides": (a) draft a reminder email from the invoice facts; (b) decide a cost is tax deductible; (c) list possible duplicate bills for a person to check; (d) approve a supplier payment run; (e) calculate totals in a table you supplied; (f) decide to write off an old debt.

**Exercise 20: Data class.** Sort each into synthetic, redacted or restricted: (a) a list of invented transactions; (b) a bank statement with the account number and names removed and checked by you; (c) a payroll list with names and salaries; (d) your login for the bank; (e) a contract with client names shown; (f) account names from your chart of accounts.

## Answer key

**Answer 1.** Adjusted bank balance = 8,450 + 1,200 - (640 + 285 + 90) = 8,450 + 1,200 - 1,015 = 8,635. Difference = 8,635 - 8,610 = 25: the ledger is 25 lower than the adjusted bank. Look for money the bank has received that the ledger lacks, or a payment recorded for more than the bank paid. A missing bank charge would make the ledger *higher*, so it is not the first suspect. Find the cause in the statement and documents; do not adjust to zero.

**Answer 2.** Current: A-3 and A-6 = 1,200 + 500 = 1,700. 1 to 30 days: A-2 = 650. 31 to 60 days: A-1 and A-5 = 800 + 950 = 1,750. Over 60 days: A-4 = 400. Total = 1,700 + 650 + 1,750 + 400 = 4,500, which equals the sum of the six invoices (800 + 650 + 1,200 + 400 + 950 + 500 = 4,500). A-3 is due today, so it is not yet overdue.

**Answer 3.** The difference is 3,870 - 3,780 = 90. 90 / 9 = 10, so it is divisible by nine, which is consistent with two swapped digits (here the 8 and 7). It does not prove a swap: many differences are multiples of nine for other reasons. Check the document and the ledger entry before correcting, and post a dated correction with the reason.

**Answer 4.** 520 + 52 = 572, not 527. The difference is 572 - 527 = 45, which is 9 x 5, so a digit swap in the printed or typed total is likely. The routine requires the entry to go to Query, not to posting: compare with the original image, and if the original shows 572 correct the draft; if the original shows 527 ask the supplier.

**Answer 5.** 20,400 - 19,900 = 500, and 500 / 9 is not a whole number, so a transposition is not indicated. Check (a) for an entry of exactly 500 posted to only one side, and (b) for an entry of 250 posted to the wrong side, which produces a difference of twice its amount (2 x 250 = 500). Also check that no balance was copied to the wrong column.

**Answer 6.** All three documents support 72 x 7.50 = 540.00. The invoice is for 80 x 7.50 = 600.00. Query 600.00 - 540.00 = 60.00 (8 units at 7.50). Do not pay until the supplier replies in writing.

**Answer 7.** Monthly expense = 2,400 / 12 = 200. After five months, expense recognised = 5 x 200 = 1,000. Prepayment remaining = 2,400 - 1,000 = 1,400.

**Answer 8.** 360 x 20 / 30 = 240. The entry debits the expense and credits Accrued expenses by 240. When the bill arrives the accrual is reversed and the bill recorded in full.

**Answer 9.** Total cost = 80 x 5.00 + 120 x 5.50 = 400.00 + 660.00 = 1,060.00 for 200 units. FIFO: cost of sales = 80 x 5.00 + 70 x 5.50 = 400.00 + 385.00 = 785.00; closing stock = 50 x 5.50 = 275.00; 785.00 + 275.00 = 1,060.00. Weighted average: 1,060.00 / 200 = 5.30 per unit; cost of sales = 150 x 5.30 = 795.00; closing stock = 50 x 5.30 = 265.00; 795.00 + 265.00 = 1,060.00. The methods differ by 10.00 because the purchase price changed.

**Answer 10.** Net pay = 3,000 - 450 = 2,550. Liability to be paid over = 450 + 250 = 700. Total cost to the business = 3,000 + 250 = 3,250. Entry: debit Wages 3,000 and Employer payroll costs 250 (total 3,250); credit Bank 2,550 and Payroll liabilities 700 (total 3,250). Debits equal credits.

**Answer 11.** The business keeps 1,800 - 360 = 1,440 and refunds 360, through the same route the payment arrived by, after the credit note is issued and a second person approves.

**Answer 12.** 3,500 - 120 - 52 = 3,328. Record sales of 3,500, refunds of 120 and fees of 52, not only the 3,328.

**Answer 13.** 18,000 / 45,000 x 30 = 12.0 days.

**Answer 14.** Sales variance = 27,600 - 30,000 = -2,400 (adverse, -8.0%). Cost of sales variance = 18,000 - 17,100 = +900 (favourable). Net effect on profit = -2,400 + 900 = -1,500. Flexed: the budget ratio is 18,000 / 30,000 = 60.0%, so at actual sales the expected cost is 60.0% x 27,600 = 16,560. Actual cost was 17,100, which is 540 *higher* than expected for that level of sales. Selling less would by itself have lowered the expected cost by 1,440 (18,000 - 16,560); the actual saving was only 900, so at the actual volume costs ran 540 over the budget ratio.

**Answer 15.** Burn = 11,000 - 6,500 = 4,500 a month. Runway = 18,000 / 4,500 = 4.0 months, at that rate and with no change in plan.

**Answer 16.** Profit = 120 - 80 = 40. Margin = 40 / 120 = 33.3%. Markup = 40 / 80 = 50.0%.

**Answer 17.** Vouchers = 38.50 + 22.00 + 61.25 + 14.75 = 136.50. Cash that should be in the box = 200.00 - 136.50 = 63.50. Counted 61.00, so the box is 2.50 short. Record the shortage; do not alter a voucher to hide it.

**Answer 18.** Interval = 150 / 10 = 15. With a start of 4 the positions are 4, 19, 34, 49, 64, 79, 94, 109, 124 and 139. The next, 154, is outside the 150 positions.

**Answer 19.** (a) Yes, as a draft for a person to read and send. (b) No: tax treatment is for a professional. (c) Prepare only: the person opens each pair and decides. (d) No: a person approves payments. (e) Yes, then a person rechecks the totals. (f) No: the owner decides and records the reason, and the accountant advises on treatment; a tool may list candidates by age.

**Answer 20.** (a) Synthetic. (b) Redacted, once a person has re-read it, and only in a tool whose data terms you accept. (c) Restricted. (d) Restricted. (e) Restricted unless the names and other identifying details are removed and the tool's terms permit it; treat a full contract as restricted. (f) Synthetic or redacted class: account names reveal no figure or person, so they are safe to use once you have checked that none contains a person's name.


# Appendix D: Templates as Tables

These are plain tables you can copy into a spreadsheet or a document and adapt. They contain no data. The example rows show the level of detail to aim for; replace them with your own, and keep your completed versions with the records they describe. They are not legal forms, and they do not replace the advice of your accountant.

## D1. Chart of accounts definitions

Use one row per account. Agree the list with your accountant before you rely on it.

| Account | Type | Goes in | Does not go in | Agreed with accountant (date) |
|---------------------------------|----------------------------|--------------------------------------------|---------------------------------|--------------------------------------------|
| Software | Expense | Subscriptions and licences for business software | Hardware, one-off equipment | |
| | | | | |
| | | | | |

## D2. Month-end close sheet

| Task | Owner | Due | Done (date) | Evidence reference | Reviewed by |
|--------------------------------------------------|--------------------------|-------------------|------------------------------|-----------------------------------------|-------------------------------------|
| Statements downloaded | | Day 1 | | | |
| Capture log cleared or queried | | Day 1 | | | |
| Bank reconciliations signed | | Day 2 | | | |
| Supplier statements reconciled | | Day 2 | | | |
| Adjustments posted with workings | | Day 2 | | | |
| Trial balance agrees | | Day 3 | | | |
| Reports reviewed; questions noted | | Day 3 | | | |
| Close signed and dated | | Day 3 | | | |

## D3. Bank reconciliation sheet

| Line | Amount | Document reference |
|--------------------------------------------------|------------------------------:|-----------------------------------------|
| Bank statement closing balance | | |
| Add: deposits in transit | | |
| Less: outstanding payments | | |
| Adjusted bank balance | | |
| Ledger balance before adjustments | | |
| Ledger-side items entered (list each) | | |
| Adjusted ledger balance | | |
| Difference (must be zero or explained) | | |
| Prepared by and date | | |
| Reviewed by and date | | |

## D4. Query log

| No. | Date raised | Item and amount | What is missing | Who will answer | Date due | Answer and date | Closed |
|----------------------|------------------------------|------------------------------|---------------------------------|------------------------------|-----------------------|------------------------------|------------------------------|
| Q-001 | | | | | | | |

## D5. Expense claim

| Field | Entry |
|------------------------------------|--------------------------|
| Claimant and date of claim | |
| Date of spend | |
| Supplier or payee | |
| Purpose (specific) | |
| Amount and currency | |
| Payment method | |
| Receipt attached (yes or no) | |
| Approved by and date | |

## D6. Adjustment log (after close)

| Date | Account | Amount | Reason | Document reference | Entered by | Reviewed by owner |
|-----------------------|---------------------------------|------------------------------:|------------------------------|-----------------------------------------|---------------------------------|-------------------------------------|
| | | | | | | |

## D7. Control register

| Control | What it prevents | Evidence | Responsible | Last operated | Evidence seen (yes or no) |
|-----------------------------------------------|------------------------------------------|-------------------------------------|------------------------------------------------|-------------------------------------|-------------------------------------|
| Two-person review of payments | Wrong or duplicate payment | Approval record | | | |
| Monthly reconciliation | Unexplained differences | Signed sheet | | | |
| Bank detail change check | Payment fraud | Call-back record | | | |

## D8. Questions for the accountant

| No. | Date asked | Facts and document | What I did in the books | Decision needed and date | Answer, date and source |
|-------------------|--------------------------|-------------------------------------|--------------------------|-------------------------------------|---------------------------------|
| 1 | | | | | |

## D9. Prompt test record

| Field | Entry |
|----------------------------------------------------|--------------------------|
| Prompt name and version | |
| Tool, version shown in the product, settings | |
| Date and tester | |
| Synthetic data set used | |
| Cases, correct, wrong, unsupported statements | |
| Use rule decided (accept, check, never use for) | |
| Next test due | |

## D10. Weekly routine tracker

| Week | Documents captured | Unknown cleared | Overdue invoices reviewed | Bank balance checked | Initials |
|-----------------------|-----------------------------------------|---------------------------------|-------------------------------------|---------------------------------|-------------------------------------|
| | | | | | |


# References

Accessed 28 November 2026. This book contains no market statistics and no tax, legal or accounting-standard citations. Tax rules, invoicing rules, record-keeping periods and reporting obligations differ by jurisdiction; obtain them from a qualified professional or the official tax authority for your country before acting on them.

# Glossary

**Accrual.** An adjustment that records an expense or income in the period it relates to, rather than when cash moves. Decide with your accountant.

**Aging report.** A list of unpaid invoices grouped by how long they have been overdue.

**Audit trail.** A record of who changed what, when, and why, kept with the records it describes.

**Bank reconciliation.** A comparison of the bank statement balance and the ledger balance for the same date, with each difference explained.

**Chart of accounts.** The list of categories used to group transactions, with a definition for each.

**Credit note.** A document that reduces the amount a customer owes, with its own number, referring to the invoice it corrects. A sent invoice is not edited.

**Days sales outstanding (DSO).** A convention for how long customers take to pay: receivables divided by credit sales for the period, multiplied by the days in the period. Write down your definition and keep it fixed.

**Debit and credit.** The two sides of every double-entry record. Assets and expenses increase with a debit; liabilities, equity and income increase with a credit. The words are labels, not judgements.

**Deposits in transit.** Money recorded in the ledger but not yet credited by the bank on the statement date.

**Double entry.** Recording each transaction in two accounts for the same amount, so that total debits equal total credits.

**First in, first out (FIFO).** A way of costing stock that assumes the oldest units are sold first. Which methods are permitted depends on your jurisdiction; your accountant decides.

**Imprest.** A petty cash method with a fixed float: vouchers plus cash must always equal the float, and the box is topped up by the vouchers' total.

**Outstanding payments.** Payments recorded in the ledger but not yet cleared by the bank on the statement date.

**Prepayment.** A cost paid before the period it relates to, held as an asset and released to expense over the periods it covers.

**Roll-forward.** A schedule that explains how a balance moved from opening to closing using only the movements (for example opening receivables plus invoices less receipts).

**Runway.** The number of months the cash balance would last at the recent average monthly cash burn. A projection from past movement, not a forecast.

**Three-way match.** A check that a supplier invoice agrees with the purchase order and the confirmation of goods or services.

**Trial balance.** A list of every account's closing balance in a debit or a credit column. The columns must agree, which shows consistency of entries but not their accuracy.

**Unknown category.** A temporary holding category for transactions whose purpose is not yet documented; it must be cleared before month-end close.

**Variance.** Actual minus budget for a line. State the sign convention (for example, positive helps profit) and keep it fixed.

**Weighted average cost.** A way of costing stock that gives each unit the average cost of all units available: total cost divided by total units.
