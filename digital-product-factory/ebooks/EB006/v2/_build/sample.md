# About this edition

This guide shows how a small business can use AI tools to support its bookkeeping: capturing documents, drafting categories for review, checking arithmetic, preparing reconciliations, and setting up a month-end routine with controls and an audit trail.

**What this book does not do.** It gives no tax advice, no accounting standard interpretation, and no legal advice. Tax treatment, tax filings, statutory accounts, payroll and financial decisions must be handled or reviewed by a qualified professional in your jurisdiction. The AI tools in this book are assistants; they do not replace an accountant or the owner's judgement.

Later chapters cover budgets and variance, margin and break-even, fraud red flags and controls, preparing the year-end with your accountant, choosing and moving accounting software, payroll records and controls, stock and cost records, and a twelve-month finance calendar.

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

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results as you test them: the prompt, the date, the tool, the result and any corrections are enough.

# Copyright and disclaimer

Copyright © 2026 Sharayu Gaigole. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

General educational guidance only. Not tax, accounting, legal or financial advice. Tax rules, accounting standards and reporting obligations differ by jurisdiction and change. Consult a qualified accountant or tax adviser before filing, before preparing statutory accounts, and before any tax decision.

*Author: Sharayu Gaigole.*


::: {.part-royal}
::: {.chapter-open}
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

:::

Bookkeeping is the discipline of recording every money movement in your business accurately, consistently and in a way you can later prove. It is not the same as tax preparation, and it is not the same as financial analysis. Good bookkeeping makes both possible: it gives an accountant reliable records, and it gives you a true picture of cash and profit.

AI tools can help with the repetitive parts of bookkeeping. They should not be left to decide what a transaction is for, whether a cost is allowable for tax, or whether a record is complete. This chapter lays the foundations: the records you need, the chart of accounts that organises them, and the control rules that stop errors compounding.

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

## Two things to agree with your accountant

**Cash or accruals basis.** On a cash basis, income and costs are recorded when money is received or paid. On an accruals basis, they are recorded when they are earned or incurred, so a sale is recorded when it is invoiced and a bill when it is received, even if nothing has been paid yet. Which basis you may or must use depends on your business and the rules where you trade; agree it with your accountant and use it consistently.

**Double entry.** Accounting software records every transaction in two accounts so that the two sides always balance. A supplier bill, for example, raises a cost and raises the amount owed to the supplier; paying it lowers the amount owed and lowers the bank balance. You rarely make these entries by hand, but an error in one account usually has a matching error in another.

## Control rules for a small business

1. One person records transactions; a different person (or you) reviews them.
2. Every entry has a supporting document or bank line.
3. Unknown items are placed in an "Unknown" category, reviewed weekly, and never left at month-end.
4. Changes to a closed period are recorded as adjustments with a reason, not by editing the original.
5. Access to banking and accounting files is limited to people who need it.


## A starter chart of accounts

The chart below is a simple, generic starting point for a small service business. It shows the structure only. Which accounts you need, their names, and how each item is treated for tax are decisions for you and your accountant; do not adopt this list without that conversation.

| Group | Example accounts | What goes there |
|---|---|---|
| Income | Sales — services; Sales — products; Other income | Money earned from customers, by type |
| Direct costs | Materials; Subcontractors | Costs that rise and fall with each sale |
| Overheads | Rent; Software subscriptions; Insurance; Phone and internet; Professional fees; Travel | Running costs that do not depend on each sale |
| Assets | Bank account; Cash; Money owed by customers; Equipment | What the business owns or is owed |
| Liabilities | Money owed to suppliers; Loans; Taxes and other amounts owed | What the business owes |
| Equity | Owner's capital; Owner's drawings (for a company, share capital and retained profits instead) | The owner's stake in the business |

*Generic structure for illustration.* Write a one-line definition for every account, with two or three examples of what belongs in it. The definitions are what make categorisation consistent, whether a person or a tool suggests the category.

## One document behind every record

The rule "every entry has a source document" becomes practical when you know which document each kind of entry needs.

| Entry | Source document | Where it is kept |
|---|---|---|
| Sale | Invoice issued (with a sequential number) | Sales folder by month |
| Payment received | Bank statement line, matched to the invoice | Bank folder by month |
| Purchase | Supplier invoice or receipt | Purchases folder by month |
| Payment made | Bank statement line, matched to the supplier invoice | Bank folder by month |
| Expense claim | Claim form with receipts attached | Expenses folder by month |
| Adjustment | A short written note explaining it, approved by the owner | Adjustments folder |

An entry without a document is not a record; it is a guess. Mark it "document missing" and chase the document, rather than leaving it uncategorised.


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
::: {.chapter-open}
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



## Reading a confidence-level output

The categorisation prompt in this chapter asks for a suggested account and a confidence level. The table below shows how a reviewer reads the output, using synthetic transactions.

| Date | Description (from the bank) | Suggested account | Confidence | Reviewer action |
|---|---|---|---|---|
| 03 | Monthly design software | Software subscriptions | High | Spot-check against the invoice |
| 05 | Card payment, hardware store | Materials | Medium | Check the receipt: materials or equipment? |
| 08 | Transfer to owner | Owner's drawings | High | Ask the owner what it was (drawings, pay, a loan or a refund of expenses); the accountant confirms the account |
| 11 | Payment, unknown name | Not matched | Low | Find the document before categorising |
| 14 | Refund from supplier | Materials (refund) | Medium | Match to the original purchase |

*Synthetic transactions.* The reviewer decides every category. High-confidence suggestions still get spot-checks; low-confidence suggestions are not categorised until the document is found. Record the reviewer's decision, not the tool's suggestion, in the books.

## Evaluating a feature: a filled example

When an accounting system or tool offers an AI feature, test it on your own synthetic or historical data before relying on it. A hypothetical evaluation of an automatic categorisation feature:

| Question | Finding (hypothetical) |
|---|---|
| What exactly does the feature do? | Suggests a category from past entries for the same supplier |
| What data does it use, and where is it processed? | Checked on the vendor's page and recorded with the date |
| Can I see why it suggested a category? | Shows the matching past entries |
| Can I review before it posts? | Yes, if the review setting is on |
| Test result on 50 past transactions | Agreed with the bookkeeper's category in most cases; disagreements were mainly new suppliers |
| Decision | Use with review on; never auto-post; review new suppliers manually |

Record the test, the result and the decision, and repeat the test when the vendor changes the feature.


## A one-page AI-use policy for finance work

Write the rules for AI tools in your finance work on one page, agree them with everyone who keeps the books, and review them when tools or terms change. A hypothetical example:

1. **Approved tools.** Only the tools listed here may be used for finance work, each with the account type and the data settings checked on the date shown.
2. **Data allowed.** Synthetic or redacted data only, unless a tool is approved in writing for real financial data. Never paste full bank details, card numbers, identity numbers or payroll records.
3. **Tasks allowed.** Suggest categories for review; draft explanations from provided notes; compare lists and flag differences; draft routine messages.
4. **Tasks not allowed.** Decide tax treatment; post entries without review; approve payments; change bank details; give advice to customers or staff on tax or legal matters.
5. **Review.** Every tool output is checked by a named person before it affects the books, a payment or a message.
6. **Record.** Where a tool suggested a category or drafted an explanation, the record shows the reviewer's decision.
7. **Incidents.** If data is pasted in error or a wrong output reaches the books, stop, record it, correct it and tell the owner the same day.

Sign and date the policy, and keep it with the operating records.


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