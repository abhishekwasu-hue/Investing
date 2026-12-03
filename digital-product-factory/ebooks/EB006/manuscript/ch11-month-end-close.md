# Chapter 11: The Month-End Close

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

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these reconciled figures for [month], write a one-page management summary: revenue, costs by category, opening and closing cash, receivables over 30 days, payables due in the next 14 days, and three items for the owner to decide. Show arithmetic for each total. Do not recommend a decision. Figures: [paste]
Return the answer as short labelled sections, in plain text.
```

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

## Hypothetical example

*A hypothetical dental laboratory ("Crown Works", a fictional name) took nine working days to close each month. The close checklist and calendar cut this to three days in its own record over four months. The biggest time saving came from clearing the Unknown category weekly instead of at month-end.*

## Checklist

- [ ] The close calendar is set and each task has an owner.
- [ ] The checklist is completed and signed each month.
- [ ] Controls are in place for separation of duties and locked periods.
- [ ] The management summary uses reconciled figures only.

## Common mistakes

- **Closing with unreconciled accounts.**
- **Leaving the Unknown category until month-end.**
- **Reports prepared before reconciliation.**
