# Chapter 6: Receivables and Collections

Money owed to you is only useful when it is collected. Receivables work covers invoicing accurately, tracking what is due, chasing late payments consistently and recording the result. AI can draft invoices and reminders from your data. It must not change amounts, dates or terms, and it must not decide to write off a debt. This chapter sets out a receivables routine and an aging report you can check by hand.

## Invoicing accuracy

An invoice is correct when its customer, items, quantities, prices, tax lines, total, due date and payment terms match the agreed quote and your records. Check these fields before sending. Use a template for invoice layout, and keep the numbering sequence unbroken.

Invoices must follow the invoicing rules that apply in your jurisdiction. Those rules may require particular information, numbering or tax details. Confirm them with your accountant or tax adviser.

## The aging report

An aging report groups unpaid invoices by how long they have been overdue. One common convention uses four buckets (it is a management convention, not a legal rule): current, 1–30 days overdue, 31–60 days, and over 60 days. "Current" means not yet due. The report answers two questions: how much is owed, and how old is it.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) calculates days overdue and the bucket totals with formulas. Check the total equals the sum of the open invoices.

### An aging report worked through

The open invoices of the fictional business "Meadowbrook Candles" at month end (30 September, fictional year) are listed below. Terms differ by customer: 14 or 30 days. Days overdue are counted from the due date to the as-of date, and an invoice not yet due is Current.

| Invoice | Issued | Terms (days) | Due | Days overdue at 30 Sep | Bucket | Open amount |
|---------------------------------|------------------------------|------------------------------:|-------------------|---------------------------------:|------------------------------|------------------------------:|
| INV-0912 | 12 Jun | 30 | 12 Jul | 80 | Over 60 | 1,000 |
| INV-0931 | 05 Aug | 14 | 19 Aug | 42 | 31-60 | 1,300 |
| INV-0958 | 03 Sep | 14 | 17 Sep | 13 | 1-30 | 1,800 |
| INV-0961 | 09 Sep | 14 | 23 Sep | 7 | 1-30 | 2,100 |
| INV-0966 | 16 Sep | 30 | 16 Oct | 0 | Current | 3,200 |
| INV-0970 | 22 Sep | 30 | 22 Oct | 0 | Current | 2,600 |
| INV-0974 | 28 Sep | 30 | 28 Oct | 0 | Current | 1,900 |

Group the open amounts by bucket and check that the groups add up to the total of the open invoices:

| Bucket | Amount | Share |
|------------------------------|------------------------------:|--------------------------:|
| Current | 7,700 | 55.4% |
| 1-30 | 3,900 | 28.1% |
| 31-60 | 1,300 | 9.4% |
| Over 60 | 1,000 | 7.2% |
| **Total** | **13,900** | **100.0%** |

Check by hand: 7,700 + 3,900 + 1,300 + 1,000 = 13,900, and the seven invoices also add to 13,900. The figure matches the receivables balance in the ledger. Two readings of the table are fair from the data alone:

- **Concentration.** The oldest bucket holds one invoice, INV-0912, of 1,000, 7.2% of the total. One conversation with one customer resolves it; a general campaign is not needed.
- **Mix of terms.** Three of the four overdue invoices were issued on 14-day terms, including the two that are only 7 and 13 days overdue. Whether 14-day terms suit those customers is a commercial decision; the report does not say.

The data does not show why any invoice is unpaid. Do not write a reason into the notes until the customer has given one.

## Customer statements and disputes

An aging report is an internal view. A **customer statement** lists the invoices, credits and payments on one customer's account and the balance. Send one monthly to customers with more than one open item. If the customer's records disagree, compare the lists line by line: an invoice they did not receive, a payment you have not matched, a credit note they have not applied. Record the dispute in the account notes, hold automated reminders for the disputed invoice only, and keep chasing the undisputed ones.

## Credit notes and refunds

A sent invoice is not edited. If it is wrong, or goods come back, you issue a **credit note**: a document that reduces what the customer owes, with its own number, referring to the invoice it corrects. Rules about the content, numbering and timing of credit notes differ by jurisdiction; ask your accountant.

Suppose a customer is invoiced 2,100 on INV-0961 and returns goods worth 450:

| Document | Amount |
|--------------------------------------------|------------------------------:|
| Original invoice INV-0961 | 2,100 |
| Goods returned: credit note CN-0007 | (450) |
| Net amount now owed | 1,650 |

If the customer has **not yet paid**, the credit note reduces the balance and the customer pays 1,650. If the customer **has already paid** 2,100, the credit note leaves the business owing the customer 450, which is either offset against a future invoice or refunded. The entries for the refunded case are:

| Step | Debit | Credit | Amount |
|-------------------------------------------------|---------------------------------------|---------------------------------------|------------------------------:|
| Customer pays INV-0961 in full | Bank | Receivables | 2,100 |
| Credit note issued for returned goods | Sales (reduce) | Receivables | 450 |
| Refund paid to the customer | Receivables | Bank | 450 |

After the three steps, Receivables for this invoice is 2,100 - 2,100 - 450 + 450 = 0, and the business has kept 1,650 net. Three checks apply to every refund: the credit note exists before the refund is paid; the refund goes back by the same route and to the same account the payment came from, not to new bank details received by email; and a second person approves it, because a refund is a payment out.

## Measuring collection speed

Days sales outstanding (DSO) is a common way to summarise how long customers take to pay. It is a *convention*: definitions vary, so write yours down and keep it fixed. One simple version divides receivables by credit sales for the period and multiplies by the days in the period.

| Measure | Working | Result |
|-----------------------------------------|--------------------------------------|------------------------------:|
| Receivables at month end | from the aging report | 13,900 |
| Credit sales in the month | from the sales ledger | 21,400 |
| Days in the period | calendar days in the month | 30 |
| **Days sales outstanding (DSO)** | 13,900 / 21,400 x 30 | **19.5 days** |

Check the arithmetic: 13,900 / 21,400 = 0.6495; x 30 = 19.5 days. Shop sales paid on the spot are excluded because they never create a receivable; including them would make collection look faster than it is. Compare DSO with your payment terms and with last month's figure computed the same way. One month is a snapshot: a single large invoice raised in the last days of the month raises the number without any customer paying late.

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

### A decision frame for a stuck invoice

Before the owner decides anything about an invoice that has not been paid, gather facts in this order. The checklist is information, not a rule about what to decide.

| Question | Where the answer comes from |
|----------------------------------------------------|----------------------------------------------------|
| Is the invoice correct and was it received? | Sent log, quote, customer reply |
| Is there a dispute or a credit note owed? | Account notes, delivery records |
| Has the customer paid by a route you have not matched? | Bank statement, unallocated receipts |
| What do the written terms say about late payment? | Terms and conditions accepted by the customer |
| What contact has been made, when and with what answer? | Account notes |
| What would your accountant advise on treatment? | Ask, and record the answer |

Only when these are answered does the owner decide whether to continue, agree instalments in writing, stop supply, pass the debt to a recovery route, or write it off. AI can prepare the table from your notes; it cannot decide.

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
