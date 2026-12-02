# About this edition

This guide shows how a small business can use AI tools to support its bookkeeping: capturing documents, drafting categories for review, checking arithmetic, preparing reconciliations, and setting up a month-end routine with controls and an audit trail.

**What this book does not do.** It gives no tax advice, no accounting standard interpretation, and no legal advice. Tax treatment, tax filings, statutory accounts, payroll and financial decisions must be handled or reviewed by a qualified professional in your jurisdiction. The AI tools in this book are assistants; they do not replace an accountant or the owner's judgement.

**How to use it.** Read Chapters 1–2 first, then set up the close routine in Chapter 7. Check every number the tools produce against its source before it reaches a ledger or a report.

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
# Chapter 3: Document Capture and Review

::: {.chapter-tag}
PART I · CHAPTER 3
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
# Chapter 4: Bank Reconciliation

::: {.chapter-tag}
PART II · CHAPTER 4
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
|---|---|
| Bank statement closing balance | 12,400 |
| Add: deposits in transit | 800 |
| Less: outstanding payments | (1,150) |
| Adjusted bank balance | 12,050 |
| Ledger closing balance | 12,050 |
| Difference | 0 |

Check the subtraction yourself. A reconciliation whose difference is not zero is not complete, even if the tool reports that it is.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) recalculates the adjusted balance and the difference with formulas. Test it on your own statement before relying on it.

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
# Chapter 5: Receivables and Collections

::: {.chapter-tag}
PART II · CHAPTER 5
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
# Chapter 6: Payables and Expenses

::: {.chapter-tag}
PART II · CHAPTER 6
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


## Payment control

- Payments are made only against approved invoices.
- Bank details for a supplier are confirmed through a separate channel before the first payment and before any change.
- Payment runs are approved by a person other than the one who prepared them.
- Each payment is recorded against the invoice it settles.

## Expense claims

An expense claim should state the date, the purpose, the amount, the payment method and attach the receipt. The purpose matters: "client lunch with the contract signatory" is more useful than "lunch". Whether a particular expense is allowable for tax is a question for your tax adviser, not for this routine.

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


::: {.part-orange}
# Chapter 7: The Month-End Close

::: {.chapter-tag}
PART III · CHAPTER 7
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
# Chapter 8: Reporting and the Cash View

::: {.chapter-tag}
PART III · CHAPTER 8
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
# Chapter 9: Working with Your Accountant

::: {.chapter-tag}
PART III · CHAPTER 9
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
- The management pack (Chapter 8) and the notes on the three items that changed.
- Open queries, with the documents you have and the ones you have not.

Send the same structure each month. Consistency saves the accountant time and reduces the questions they must ask.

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
# Chapter 10: Controls, Audit Trail and Privacy

::: {.chapter-tag}
PART IV · CHAPTER 10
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
|---|---|---|
| Two-person review of payments | Unauthorised or duplicate payment | Approval recorded with name and date |
| Monthly reconciliation | Unexplained differences | Signed reconciliation with explanations |
| Bank detail change check | Payment fraud | Confirmation record through a separate channel |
| Locked closed periods | Silent changes | Adjustment log with reasons |
| Access review | Former staff or unneeded access | Quarterly list of users and roles, reviewed |
| Backup and restore test | Data loss | Dated test record |

Start with the first three. Add the rest as the business grows.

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



# References

Accessed 28 November 2026. This book contains no market statistics and no tax, legal or accounting-standard citations. Tax rules, invoicing rules, record-keeping periods and reporting obligations differ by jurisdiction; obtain them from a qualified professional or the official tax authority for your country before acting on them.

# Glossary

**Accrual.** An adjustment that records an expense or income in the period it relates to, rather than when cash moves. Decide with your accountant.

**Aging report.** A list of unpaid invoices grouped by how long they have been overdue.

**Audit trail.** A record of who changed what, when, and why, kept with the records it describes.

**Bank reconciliation.** A comparison of the bank statement balance and the ledger balance for the same date, with each difference explained.

**Chart of accounts.** The list of categories used to group transactions, with a definition for each.

**Deposits in transit.** Money recorded in the ledger but not yet credited by the bank on the statement date.

**Outstanding payments.** Payments recorded in the ledger but not yet cleared by the bank on the statement date.

**Three-way match.** A check that a supplier invoice agrees with the purchase order and the confirmation of goods or services.

**Unknown category.** A temporary holding category for transactions whose purpose is not yet documented; it must be cleared before month-end close.
