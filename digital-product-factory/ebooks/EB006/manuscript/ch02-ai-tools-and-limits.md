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
