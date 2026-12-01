# Chapter 9: AI Financial Management

Finance is the least common AI use in the Bookipi survey (16.4%), which suggests many owners are cautious about it, and they are right to be. Money decisions carry legal and tax consequences. This chapter is **general educational guidance only**. It is not tax, accounting, legal or investment advice. Bookkeeping, tax and accounting automation are covered in more depth in EB006, and you should involve a qualified accountant for filings and tax positions.

## What AI can responsibly help with

- Turning a bank export into a categorised list for a bookkeeper to review
- Explaining an unfamiliar invoice line in plain language
- Building a cash-flow forecast template and testing "what if" scenarios you define
- Drafting a payment reminder for an overdue invoice you have verified
- Summarising a monthly profit-and-loss statement for an owner's meeting

## What AI must not decide alone

- Tax treatment of any expense, or which tax rate applies
- Whether an expense is deductible
- Payroll amounts and statutory deductions
- Loan, insurance or investment decisions
- Anything that changes the books without human approval

## Step 1: Build a cash-flow view

Use a simple table you can check by hand:

| Week | Opening cash | Money in (expected) | Money out (committed) | Closing cash |
|---|---|---|---|---|
| 1 | 5,000 | 2,000 | 3,200 | 3,800 |
| 2 | 3,800 | 1,500 | 2,000 | 3,300 |

*Example figures are hypothetical and in no currency. Closing cash = opening + in − out.*

The closing-cash formula is simple enough to check on a calculator. If an AI tool gives a different number, the tool is wrong, not the arithmetic.

## Prompt: Categorise a bank export for review

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Categories (use only these): Sales, Supplies, Rent, Utilities, Software, Travel, Bank charges, Owner transfer, Unknown.
For each transaction row below, return: Date, Description (unchanged), Suggested category, Confidence (High/Medium/Low), Reason in 10 words.
Mark Low confidence whenever the description is unclear. Do not decide tax treatment.
Rows:
[paste rows with personal account details removed]
```

**Check:** a bookkeeper or you must review every Low and Medium line. Remove account numbers and personal identifiers before pasting.

## Prompt: Plain-language invoice explanation

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Explain this supplier invoice line in plain language for a non-accountant. Do not state whether it is tax deductible.
Line: [paste with personal details removed]
If a term is unclear, say what you need to check with the supplier.
```

## Prompt: Overdue payment reminder

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Customer name: [name]. Invoice number: [number]. Amount due: [amount, currency]. Due date: [date]. Days overdue: [number].
Write a polite reminder under 90 words. Do not add late fees or interest unless the terms below state them: [paste payment terms or write NONE].
Include the payment method from: [paste].
```

## Monthly review routine

1. Export the month's bank transactions.
2. Use the categorisation prompt and review all Low and Medium lines.
3. Reconcile the total with the bank statement (must match to the cent).
4. Record unusual items for your accountant.
5. Ask the summary prompt for a one-page profit-and-loss read-out, and check each total against your reconciled figures.

## Hypothetical example

*A hypothetical café owner categorised one month of bank transactions with AI. Of 212 lines, the tool gave High confidence to 170; the owner checked all 42 Medium and Low lines, correcting 9 category errors, including a payment to a delivery app marked as Supplies. The bookkeeper reviewed the corrected list before filing. This is a hypothetical example of the review step; the counts are illustrative.*

## Checklist

- [ ] Personal and account identifiers are removed before any upload.
- [ ] Every Low and Medium category is reviewed by a person.
- [ ] Totals reconcile to the bank statement.
- [ ] Tax and legal questions go to a qualified professional.

## Common mistakes

- **Trusting AI totals without reconciliation.**
- **Asking AI whether an expense is deductible** and acting on the answer.
- **Pasting full bank details** into a tool.
