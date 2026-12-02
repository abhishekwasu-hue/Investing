# Chapter 9: AI Financial Management

Finance is a less common AI use in the Bookipi survey (16.4%, against 36.2% for marketing and 36.1% for customer service). Caution is right here. Money decisions carry legal and tax consequences. This chapter is **general educational guidance only**. It is not tax, accounting, legal or investment advice. Bookkeeping, tax and accounting automation are covered in more depth in the companion title *AI for Accounting & Business Finance*, and you should involve a qualified accountant for filings and tax positions.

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
Categories (use only these): Sales, Supplies, Rent, Utilities, Software, Travel, Bank charges, Owner transfer, Unknown.
For each transaction row below, return: Date, Description (unchanged), Suggested category, Confidence (High/Medium/Low), Reason in 10 words.
Mark Low confidence whenever the description is unclear. Do not decide tax treatment.
Rows:
[paste rows with personal account details removed]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

**Check:** a bookkeeper or you must review every Low and Medium line. Remove account numbers and personal identifiers before pasting.

## Prompt: Plain-language invoice explanation

**Prompt (untested in this environment):**

```
Explain this supplier invoice line in plain language for a non-accountant. Do not state whether it is tax deductible.
Line: [paste with personal details removed]
If a term is unclear, say what you need to check with the supplier.
```

## Prompt: Overdue payment reminder

**Prompt (untested in this environment):**

```
Customer name: [name]. Invoice number: [number]. Amount due: [amount, currency]. Due date: [date]. Days overdue: [number].
Write a polite reminder under 90 words. Do not add late fees or interest unless the terms below state them: [paste payment terms or write NONE].
Include the payment method from: [paste].
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## Monthly review routine

1. Export the month's bank transactions.
2. Use the categorisation prompt and review all Low and Medium lines.
3. Reconcile the total with the bank statement (must match to the cent).
4. Record unusual items for your accountant.
5. Ask the summary prompt for a one-page profit-and-loss read-out, and check each total against your reconciled figures.

## Hypothetical example

*A hypothetical café owner categorised one month of bank transactions with AI. Of 212 lines, the tool gave High confidence to 170; the owner checked all 42 Medium and Low lines, correcting 9 category errors, including a payment to a delivery app marked as Supplies. The bookkeeper reviewed the corrected list before filing. This is a hypothetical example of the review step; the counts are illustrative.*

## When to bring in your accountant

Some situations should not be settled by the monthly routine. Use this table to decide when a person with professional responsibility must review.

| Situation | Action | Why |
|---|---|---|
| A transaction you cannot categorise after checking the document | Mark Unknown and ask the accountant at month-end | Wrong categories change the tax position |
| A payment to a new supplier above your agreed threshold | Owner approves and the bookkeeper checks the invoice | Protects against duplicate or fraudulent payments |
| The cash balance falls below the buffer you set | Review the next 30 days with your accountant | Early warning gives more options |
| A tax deadline or filing question | Accountant only | Rules and dates belong to a professional |
| Any loan, insurance or investment decision | Discuss before deciding | Commitments last beyond a single month |

## A worked check you can repeat each month

Suppose the bank statement shows a closing balance of 12,400, the ledger shows 12,050, deposits in transit are 800 and outstanding payments are 1,150. The adjusted bank balance is 12,400 + 800 − 1,150 = 12,050. It equals the ledger, so the difference is 0 and the month can be closed. If the figures had given 12,070, the difference of 20 would need a document before closing. This is hypothetical arithmetic, shown to make the method concrete.

## Checklist

- [ ] Personal and account identifiers are removed before any upload.
- [ ] Every Low and Medium category is reviewed by a person.
- [ ] Totals reconcile to the bank statement.
- [ ] Tax and legal questions go to a qualified professional.

## Common mistakes

- **Trusting AI totals without reconciliation.**
- **Asking AI whether an expense is deductible** and acting on the answer.
- **Pasting full bank details** into a tool.
