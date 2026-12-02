# Chapter 2: AI Tools in Bookkeeping, and Their Limits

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

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Chart of accounts (use only these categories): [paste list with definitions]. For each transaction row below, return: Date, Description (unchanged), Suggested category, Confidence (High, Medium or Low), Reason in ten words. Mark Low when the description is unclear. Do not decide tax treatment. Rows: [paste with personal account numbers removed]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Prompt: Explain a difference (untested in this environment)

**Prompt (untested in this environment):**

```
Here are two totals from my records: bank statement total [amount] and ledger total [amount], for the period [dates]. Calculate the difference and show the arithmetic. List the types of item that commonly cause such a difference (for example, timing of payments, bank charges), without assuming which applies. Do not adjust any figure.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```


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

## Hypothetical example

*A hypothetical plumbing business tested its accounting software's categorisation on 50 transactions it had already categorised. Thirty-four matched, nine were wrong but flagged as Low confidence, and seven were wrong with High confidence. The owner decided to review every line below High confidence, and to correct the seven confident errors by adding a rule for the supplier involved. The test was repeated after the rule was added.*

## Checklist

- [ ] I know which AI tasks are allowed and which are not.
- [ ] I have tested a tool feature on known transactions before using it.
- [ ] I have checked the vendor's data-use terms on its own site, with the date.
- [ ] A person approves every entry that reaches the ledger.

## Common mistakes

- **Trusting a High confidence label without testing.**
- **Letting the tool post entries directly.**
- **Using AI to decide tax treatment.**
