# Chapter 3: How the Books Fit Together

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

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted figures only. Remove names, contact details and account numbers before pasting.
A cost of [amount] was paid on [date] and covers [number] months starting [month]. Create a table with one row per month: month, expense recognised, prepayment remaining. Show the division you used. Check that the final remaining balance is zero. Do not decide the number of months; use the number I gave.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Verify by adding the expense column: it must equal the amount paid. Recompute one row by hand.

## Worked example

*A hypothetical landscaping firm ("Green Row", fictional) paid a 2,400 annual software licence in month 1. The owner recorded the full 2,400 as a cost in month 1, so month 1 looked 2,200 worse than the following months. After spreading the cost as a prepayment of 200 a month, five months into the year the schedule shows 1,000 expensed and 1,400 still to run (2,400 - 5 x 200 = 1,400). Monthly profit became comparable from month to month.*

## Checklist

- [ ] I can explain which account is debited and credited for each routine event.
- [ ] A trial balance is run before reports are prepared, and its columns agree.
- [ ] Prepayments and accruals have a schedule or working kept with the entry.
- [ ] The accountant has told me which basis applies to my filings.

## Common mistakes

- **Treating an agreeing trial balance as proof that the books are right.**
- **Forcing the trial balance to agree with an unexplained entry.**
- **Recording an annual cost in a single month, which distorts that month.**
