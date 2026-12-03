# Chapter 8: Cash Handling and Petty Cash

Cash is the easiest asset to lose and the hardest to trace. Even a business that is mostly paid by transfer usually has some of it: a petty cash box, a till, a float for markets. This chapter sets out a small set of controls for physical cash, a petty cash method you can check by arithmetic, a till count, and a way to reconcile card and payment-processor takings. AI can help lay out schedules and spot arithmetic errors. It does not count money, and it cannot tell you whether a receipt is genuine.

## The principle: count, record, bank

Three habits protect cash:

1. **Count it.** Counting is done by a person and, for amounts above a limit you set, by two people.
2. **Record it.** Every movement of cash has a document: a voucher for money out, a till report or receipt for money in.
3. **Bank it.** Takings are banked in full and promptly. Do not pay suppliers or wages out of takings before banking; the bank statement then shows the full picture.

Keep the cash somewhere locked, name who has the key, and keep the personal cash of staff and owner out of the box.

## Petty cash with a fixed float

Petty cash is a small fund for minor spending. The most checkable method is the **imprest system**: the box starts with a fixed amount (the float). At any time, vouchers plus cash must equal the float. When the cash runs low, the vouchers are totalled, reviewed, and the box is topped up by exactly the vouchers' total.

A fictional box has a float of 300.00. At the end of the period it holds ten vouchers:

| Voucher | Description | Amount |
|---------------------------------:|------------------------------------------------|------------------------------:|
| 1 | Stamps and packing tape | 18.40 |
| 2 | Window cleaner | 25.00 |
| 3 | Team tea and milk | 12.60 |
| 4 | Courier to local customer | 31.50 |
| 5 | Printer paper | 22.90 |
| 6 | Cleaning supplies | 14.20 |
| 7 | Parking for supplier visit | 8.80 |
| 8 | Light bulbs | 9.30 |
| 9 | Taxi after late order | 40.70 |
| 10 | Stationery | 21.20 |
|  | **Total vouchers** | **204.60** |

Add the vouchers: 18.40 + 25.00 + 12.60 + 31.50 + 22.90 + 14.20 + 8.80 + 9.30 + 40.70 + 21.20 = 204.60. The box should therefore hold 300.00 - 204.60 = 95.40. The cash counted is 95.00.

| Imprest check | Amount |
|----------------------------------------------|------------------------------:|
| Float (fixed amount) | 300.00 |
| Less: vouchers | (204.60) |
| Cash that should be in the box | 95.40 |
| Cash counted | 95.00 |
| **Shortage to explain** | **0.40** |
| Top-up needed to restore the float (equals vouchers) | 204.60 |

The shortage is 0.40. A small difference of this kind is common, but it is still recorded: write it on the reconciliation, do not hide it by adjusting a voucher, and make one person responsible for explaining a difference above a limit you set. The top-up of 204.60 is drawn from the bank against the reconciliation; the vouchers are then posted to their expense accounts, and the shortage of 0.40 is posted to a cash differences account so that it is visible.

Four rules keep the system honest:

- Every voucher is signed by the person who spent the money and approved by someone else.
- A receipt is attached. A voucher without a receipt is a Query, not an expense.
- The same person does not hold the box, approve its vouchers and reconcile it.
- Vouchers are marked as used, so they cannot be presented twice.

## A till or cash drawer

For a shop or market stall the check is similar. The drawer begins with a float. The till report (or your own sales tally) states the cash sales. Refunds paid in cash reduce the expected balance.

| Till count | Amount |
|------------------------------------------------|------------------------------:|
| Opening float | 150.00 |
| Cash sales on the till report | 1,480.00 |
| Less: cash refunds paid out | (35.00) |
| Expected cash in drawer | 1,595.00 |
| Cash counted | 1,593.20 |
| **Variance (counted minus expected)** | **(1.80)** |
| Banked: counted cash less the float retained | 1,443.20 |

Check the working: 150.00 + 1,480.00 - 35.00 = 1,595.00 is what should be in the drawer. The count is 1,593.20, so the variance is 1.80 short. Bank the counted cash less the float retained: 1,593.20 - 150.00 = 1,443.20. The bank deposit should match this figure, and the deposit slip or statement line is the evidence. If a bank deposit is lower than the count less float, find out why before the next day's takings are added.

What counts as a variance worth investigating is a policy for the owner. A pattern is more informative than one figure: the same drawer, short on the same shift, week after week, is a matter for a conversation, whatever the size of each difference.

## Card and payment-processor takings

Card payments reach the bank later and net of charges. The processor's report shows gross sales, refunds and fees; the bank shows the payout. Reconcile the two so that the ledger records gross sales and the fees separately.

| Line | Amount |
|------------------------------------|------------------------------:|
| Gross card sales for the settlement | 2,000 |
| Less: refunds | (100) |
| Less: processor fees | (30) |
| **Expected payout** | **1,870** |

The check is 2,000 - 100 - 30 = 1,870. If the bank receives 1,870, the settlement reconciles. If it receives less, find which line explains the difference. The ledger should show sales of 2,000, refunds of 100 and fees of 30, not just the 1,870 that arrived; otherwise sales are understated and fees are invisible. Fee structures and how they are charged are set out in your own agreement; this book does not describe any provider.

## Cash differences and losses

Decide in advance what happens when cash goes missing:

| Situation | Action |
|-----------------------------------------|----------------------------------------------------|
| Small difference below your limit | Record in the cash differences account; mention at the monthly review |
| Difference above the limit | Count again, with a second person; list the transactions since the last count; owner informed the same day |
| Suspected theft | Do not accuse; secure the records, tell the owner, and take advice on how to proceed in your jurisdiction |
| Repeated differences | Change the process (a second counter, a drop safe, shorter intervals), not just the individual |

## Using AI for cash records

AI can total a voucher list, flag a voucher without a receipt reference, or format a reconciliation. The risk is an unnoticed arithmetic or reading error.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not include names or account numbers.
Below is a petty cash float and a list of vouchers (number, description, amount). Calculate the total of the vouchers and show the addition. Calculate the cash that should remain (float minus vouchers). Compare with the cash counted and state the difference, short or over. List any voucher with no receipt reference or with an amount above [limit]. Do not decide whether any item is allowable. Float: [amount]. Vouchers: [paste]. Cash counted: [amount]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Verify by adding the vouchers yourself on a calculator and comparing the total. A tool that miscounts a column is a good reason to keep your own check.

## Worked example

*A hypothetical market stall ("Saffron & Salt", a fictional name) found its Saturday takings varied between 40 short and 25 over with no pattern. After introducing a counted float, a two-person count at close and a rule to bank everything the next working day, the variances narrowed to under 5 in the owner's own record. The stall's change was to the method, not to the staff.*

## Checklist

- [ ] Cash is counted by a person and, above the set limit, by two people.
- [ ] Petty cash uses a fixed float, signed vouchers and receipts.
- [ ] The box is reconciled (vouchers plus cash equals the float) before each top-up.
- [ ] Takings are banked in full, and the deposit matches the count less the float.
- [ ] Card settlements are reconciled gross to payout, with fees recorded separately.

## Common mistakes

- **Paying suppliers or wages out of takings before banking.**
- **One person holding the box, approving vouchers and reconciling.**
- **Hiding a shortage by adjusting a voucher.**
- **Recording only the net card payout, so fees and refunds disappear.**
