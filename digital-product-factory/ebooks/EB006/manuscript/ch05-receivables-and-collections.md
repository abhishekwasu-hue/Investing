# Chapter 5: Receivables and Collections

Money owed to you is only useful when it is collected. Receivables work covers invoicing accurately, tracking what is due, chasing late payments consistently and recording the result. AI can draft invoices and reminders from your data. It must not change amounts, dates or terms, and it must not decide to write off a debt. This chapter sets out a receivables routine and an aging report you can check by hand.

## Invoicing accuracy

An invoice is correct when its customer, items, quantities, prices, tax lines, total, due date and payment terms match the agreed quote and your records. Check these fields before sending. Use a template for invoice layout, and keep the numbering sequence unbroken.

Invoices must follow the invoicing rules that apply in your jurisdiction. Those rules may require particular information, numbering or tax details. Confirm them with your accountant or tax adviser.

## The aging report

An aging report groups unpaid invoices by how long they have been overdue. One common convention uses four buckets (it is a management convention, not a legal rule): current, 1–30 days overdue, 31–60 days, and over 60 days. "Current" means not yet due. The report answers two questions: how much is owed, and how old is it.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) calculates days overdue and the bucket totals with formulas. Check the total equals the sum of the open invoices.

## Collection routine

A suggested schedule, to adapt to your terms and customers:

1. Send the invoice on the day it is issued.
2. Send a friendly reminder on the due date plus one day.
3. Send a firm reminder at 14 days overdue.
4. At 30 days overdue, stop automated reminders and review the account personally.
5. Record every contact in the account's notes.

Reminders should state only facts from the invoice: number, amount, due date and payment method. Late fees or interest should be stated in your written terms. In some jurisdictions the law also gives interest or other rights on late payment regardless of the terms (for example, in India the MSMED Act 2006 gives micro and small enterprise suppliers statutory interest on delayed payments, and late payment to such suppliers can have tax consequences). Ask your accountant which rules apply to you before adding or waiving charges.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reminder for invoice [number], amount [amount and currency], due [date], [days] days overdue. Under 80 words. Use only these facts. Do not add late fees or interest unless these terms say so: [paste terms or NONE]. Use a polite, firm tone.
```

## Bad debts

A debt may be written off only when the decision is made by the owner, recorded with the reason, and treated as your accountant advises. The tool may list candidates by age, but the decision is not automated.

## Hypothetical example

*A hypothetical marketing agency ("Northstar Creative", a fictional name) found that a quarter of its receivables were over 60 days overdue. After introducing the collection routine, the agency's own aging report showed fewer invoices in the oldest bucket after three months. The owner also found that two invoices had been sent with the wrong customer name; the corrections were made as credit notes and reissued, following the process her accountant gave her.*

## Checklist

- [ ] Each invoice is checked against the agreed quote before it is sent.
- [ ] The aging report total equals the sum of open invoices.
- [ ] The reminder routine is written and followed.
- [ ] Write-off decisions are made by the owner and recorded.

## Common mistakes

- **Editing a sent invoice instead of issuing a credit note.**
- **Automated reminders for disputed invoices.**
- **Late fees that are not in the terms, or that ignore local late-payment law.**
