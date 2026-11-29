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
