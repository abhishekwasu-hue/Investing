# Chapter 5: Receivables and Collections

Money owed to you is only useful when it is collected. Receivables work covers invoicing accurately, tracking what is due, chasing late payments consistently and recording the result. AI can draft invoices and reminders from your data. It must not change amounts, dates or terms, and it must not decide to write off a debt. This chapter sets out a receivables routine and an aging report you can check by hand.

## Invoicing accuracy

An invoice is correct when its customer, items, quantities, prices, tax lines, total, due date and payment terms match the agreed quote and your records. Check these fields before sending. Use a template for invoice layout, and keep the numbering sequence unbroken.

Invoices must follow the invoicing rules that apply in your jurisdiction. Those rules may require particular information, numbering or tax details. Confirm them with your accountant or tax adviser.

## The aging report

An aging report groups unpaid invoices by how long they have been overdue. A simple version has four buckets: current, 1–30 days overdue, 31–60 days, and over 60 days. The report answers two questions: how much is owed, and how old is it.

The workbook supplied with this book (EB006_reconciliation_and_aging.xlsx) calculates days overdue and the bucket totals with formulas. Check the total equals the sum of the open invoices.

## Collection routine

1. Send the invoice on the day the work or milestone is accepted.
2. Send a friendly reminder one day after the due date.
3. Send a firm reminder at 7 days overdue, and phone at 14 days.
4. At 30 days overdue, stop automated reminders, send a final written notice and review the account personally.
5. Record every contact in the account's notes.

Reminders should state only facts from the invoice: number, amount, due date and payment method. Late fees or interest may be charged only if your written terms state them, and the rules on them vary by jurisdiction.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reminder for invoice [number], amount [amount and currency], due [date], [days] days overdue. Under 80 words. Use only these facts. Do not add late fees or interest unless these terms say so: [paste terms or NONE]. Use a polite, firm tone.
```

## Bad debts

A debt may be written off only when the decision is made by the owner, recorded with the reason, and treated as your accountant advises. The tool may list candidates by age, but the decision is not automated.


## Reading the aging report

The receivables sheet in the workbook ages five synthetic invoices against an as-of date. Totalled by bucket:

| Bucket | Amount | Share of total |
|---|---|---|
| Current (not yet due) | 450 | 13.8% |
| 1–30 days overdue | 500 | 15.4% |
| 31–60 days overdue | 1,200 | 36.9% |
| Over 60 days overdue | 1,100 | 33.8% |
| **Total** | **3,250** | **100%** |

*Synthetic data from the workbook; shares are rounded to one decimal, so they add to 99.9%.* More than a third of the money owed is over 60 days late. The owner's first action is not a general reminder to everyone, but a personal call about the two oldest invoices, recorded in the collection log.

## A collection routine with stages

| Days after due date | Action | Who |
|---|---|---|
| 1 | Friendly reminder with the invoice attached | Bookkeeper, from a template |
| 7 | Firm reminder; ask whether there is a problem with the invoice | Bookkeeper |
| 14 | Phone call; agree a payment date and record it | Owner or bookkeeper |
| 30 | Final written notice, stating the next step your terms allow | Owner |
| After 30 | Decide the next step with your adviser; stop further work if your terms allow | Owner |

*Hypothetical routine.* The stages, wording and any late-payment charges must follow your contract terms and the law where you trade. Check both before using them.


## An invoice that gets paid

Many late payments begin with an invoice that is hard to process. Check each invoice before sending against a short list; your local rules may require additional information, which your accountant can confirm.

- **Who and what:** the customer's correct legal or trading name and the name of the person who approves payment, if known; a clear description of what was delivered, matching the order or contract.
- **Numbers:** a unique, sequential invoice number; the customer's order or reference number if they use one; quantities, prices and totals that match the agreed quote.
- **Dates and terms:** the invoice date, the due date (not only "30 days"), and the payment terms agreed in the contract.
- **How to pay:** your payment details, with a note that they never change by email (Chapter 13).
- **Delivery:** sent to the address or inbox the customer specified for invoices.

Send invoices on the day the work or milestone is accepted. Each day an invoice waits to be sent is a day added to the time you wait for payment.

## Hypothetical example

*A hypothetical marketing agency ("Northstar Creative", a fictional name) found that a quarter of its receivables were over 60 days overdue. After introducing the collection routine, the agency's own aging report showed fewer invoices in the oldest bucket after three months. The owner also found that two invoices had been sent with the wrong customer name; the corrections were made as credit notes and reissued, following the process her accountant gave her.*

## Checklist

- [ ] Each invoice is checked against the agreed quote before it is sent.
- [ ] The aging report total equals the sum of open invoices and the receivables balance in the ledger on the same date.
- [ ] The reminder routine is written and followed.
- [ ] Write-off decisions are made by the owner and recorded.

## Common mistakes

- **Editing a sent invoice instead of issuing a credit note.**
- **Automated reminders for disputed invoices.**
- **Late fees not stated in the terms.**
