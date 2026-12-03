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


*This is a sample. The full edition contains all chapters, references and the glossary.*