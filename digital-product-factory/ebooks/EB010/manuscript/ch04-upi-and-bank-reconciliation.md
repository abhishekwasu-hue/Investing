# Chapter 4: UPI and Bank Reconciliation

A small business in India may receive payments through UPI, bank transfers, cards and cash, sometimes into more than one account. Each payment must match an invoice or sale, or be explained. Without that matching, cash appears to be missing, and disputes with customers take longer to resolve. This chapter applies the reconciliation method from *AI for Accounting & Business Finance* (Chapter 4) to the payment mix common in Indian businesses, with checks that keep a person in control.

## The payment record

For every payment received, record: date, amount, payer name as shown, payment method (UPI, bank transfer, card, cash, cheque), the reference or transaction identifier, the invoice or order it settles, and the account it reached. Payment screens and transfer confirmations are the evidence; keep a copy with the record.

Cash must be recorded at the time it is received, and banked on a fixed schedule. Keep the cash book separate from the bank reconciliation, and reconcile the cash book to the amount banked.

Income-tax law restricts some large cash receipts and some cash payments. Ask your accountant which limits apply to your business before you accept or pay a large amount in cash.

## Matching payments to invoices

Matching is the first step, and AI can suggest matches, but the rule is the same as in *AI for Accounting & Business Finance*: the amount must agree, the date must fall within a set window, and the reference should be checked. A payer name that differs from the customer name is a query, not an automatic match, because a family member or an employer may pay on someone else's behalf.

**Prompt (untested in this environment):**

```
Match these received payments to open invoices. A match needs the same amount and a payment date within the window [number] days after the invoice date. Payer name may differ; flag it. For each payment, return the invoice number or "NO MATCH", the amounts (show difference), and any reason for a query. Do not change any record. Payments: [paste] Open invoices: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Reconciliation

Reconcile each bank account monthly as in *AI for Accounting & Business Finance*, Chapter 4: bank statement balance, adjusted for deposits in transit and outstanding payments, equals the ledger balance. Differences caused by payment gateway deductions, refunds and bank charges must each be recorded with the document that supports them. The gateway's statement is a document; ask your payment provider for it on your own account.

## Refunds and reversals

A refund sent back by UPI or transfer is a payment out, recorded against the original invoice. Do not net a refund against a new sale without a record. Failed or reversed payments must be recorded, not left unexplained. If the refund is for returned goods, a price reduction or a deficient service, ask your accountant whether a credit note must be issued; the refund and the credit note are then recorded together.

## Matching, worked

*Hypothetical example.* Six payments received in a week, matched against open invoices with a window of 10 days:

| Payment | Amount (₹) | Method | Payer name | Invoice | Result |
|---|---|---|---|---|---|
| P1 | 4,720 | UPI | Matches customer | 1311 (₹4,720) | Matched |
| P2 | 12,000 | Bank transfer | Matches customer | 1315 (₹12,500) | Query: short by ₹500 |
| P3 | 2,360 | UPI | Different name | 1318 (₹2,360) | Query: payer name |
| P4 | 8,850 | UPI | Matches customer | 1302 (₹8,850), invoice dated 18 days earlier | Query: outside the window |
| P5 | 1,180 | Card | Matches customer | 1320 (₹1,180) | Matched |
| P6 | 3,540 | UPI | Unknown | None | No match |

Two payments match outright. P4 probably belongs to invoice 1302, but the date is outside the window, so a person confirms it with the customer before marking it paid. P6 is held as unidentified until the payer is traced.

A short payment from a business customer, such as P2, may be tax deducted at source by the customer. Ask the customer for the deduction details, record it separately from the unpaid balance, and give it to your accountant, who checks it against your tax credit statement.

## Reconciliation, worked

*Hypothetical example.* At the month end:

| Item | Amount (₹) |
|---|---|
| Balance on the bank statement | 1,24,500 |
| Add: deposit made on the last day, not yet on the statement | 8,000 |
| Less: cheque issued, not yet presented | 12,300 |
| Adjusted bank balance | 1,20,200 |
| Balance in the ledger before adjustments | 1,20,450 |
| Less: bank charges on the statement, not yet in the ledger | 250 |
| Adjusted ledger balance | 1,20,200 |

The two adjusted balances agree. The bank charges are entered in the ledger with the statement as the document.

## A hypothetical example

*A hypothetical sweet shop ("Mithai Corner", a fictional name) took UPI payments to one account and cash to another, banked daily. The owner's month-end reconciliation found a gap of ₹2,400. The gap was traced to a day when cash was banked the next day and recorded twice in the cash book. The correction was recorded with the bank deposit slip, and the cash book routine was changed to bank on the same day.*

The figures are hypothetical.

## Checklist

- [ ] Each payment is recorded with method, reference and invoice.
- [ ] Payer names that differ from customers are queried, not matched automatically.
- [ ] Each bank account is reconciled monthly, with differences explained.
- [ ] Refunds and reversals are recorded against their original invoices.

## Common mistakes

- **Matching only on amount.**
- **Netting refunds against new sales.**
- **Cash banked later than recorded.**
