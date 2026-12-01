# Chapter 4: UPI and Bank Reconciliation

Many Indian small businesses receive payments through UPI, bank transfers, cards and cash, often into more than one account. Each payment must match an invoice or sale, or be explained. Without that matching, cash appears to be missing, and disputes with customers take longer to resolve. This chapter applies the reconciliation method from EB006 to the payment mix common in Indian businesses, with checks that keep a person in control.

## The payment record

For every payment received, record: date, amount, payer name as shown, payment method (UPI, bank transfer, card, cash, cheque), the reference or transaction identifier, the invoice or order it settles, and the account it reached. Payment screens and transfer confirmations are the evidence; keep a copy with the record.

Cash must be recorded at the time it is received, and banked on a fixed schedule. Keep the cash book separate from the bank reconciliation, and reconcile the cash book to the amount banked.

## Matching payments to invoices

Matching is the first step, and AI can suggest matches, but the rule is the same as in EB006: the amount must agree, the date must fall within a set window, and the reference should be checked. A payer name that differs from the customer name is a query, not an automatic match, because a family member or an employer may pay on someone else's behalf.

**Prompt (untested in this environment):**

```
Match these received payments to open invoices. A match needs the same amount and a payment date within the window [number] days after the invoice date. Payer name may differ; flag it. For each payment, return the invoice number or "NO MATCH", the amounts (show difference), and any reason for a query. Do not change any record. Payments: [paste] Open invoices: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Reconciliation

Reconcile each bank account monthly as in EB006, Chapter 4: bank statement balance, adjusted for deposits in transit and outstanding payments, equals the ledger balance. Differences caused by payment gateway deductions, refunds and bank charges must each be recorded with the document that supports them. The gateway's statement is a document; ask your payment provider for it on your own account.

## Refunds and reversals

A refund sent back by UPI or transfer is a payment out, recorded against the original invoice. Do not net a refund against a new sale without a record. Failed or reversed payments must be recorded, not left unexplained.

## A hypothetical example

*A hypothetical sweet shop ("Mithai Corner", a fictional name) took UPI payments to one account and cash to another, banked daily. The owner's month-end reconciliation found a gap of 2,400 units of currency. The gap was traced to a day when cash was banked the next day and recorded twice in the cash book. The correction was recorded with the bank deposit slip, and the cash book routine was changed to bank on the same day.*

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
