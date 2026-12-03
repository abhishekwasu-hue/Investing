# Chapter 15: Credit Control and Vendor Follow-Up

Late payment is one of the most common cash problems in a small business, on both sides: customers pay you late, and you may pay suppliers late. A routine for chasing receivables, and for planning payables, protects cash and relationships. AI tools can draft the messages and sort a list; a person decides whom to chase and how firmly, because the right tone depends on the customer, the history and the amount. This chapter gives a weekly routine with a computed ageing example. It does not state any law on interest, payment periods or recovery. Ask your accountant or lawyer which rules apply to your dealings before you rely on any of them in a message.

## The weekly credit routine

**When:** once a week, on a fixed day, by the person who keeps the order sheet.

**Steps:**

1. List every unpaid invoice with customer, amount, invoice date and agreed payment terms.
2. Compute the age of each invoice in days and its days overdue (age less terms).
3. Sort into buckets and total each bucket.
4. For each overdue invoice, decide the action from the ladder below, and write it next to the invoice.
5. Record every contact: date, channel, what was said, what was promised and by when.
6. Send the owner a one-page summary: totals by bucket, the three largest overdue items, disputes.

**Check:** the bucket totals add up to the total outstanding, and the total agrees with the ledger's receivables balance.

## An ageing table, computed

The example uses twelve invented invoices with payment terms of 30 days. The terms and amounts are invented.

| Customer (invented) | Amount (Rs) | Age (days) | Days overdue | Bucket |
|---------------|-------------:|-----------:|-------------:|-----------------|
| A | 18,500.00 | 12 | 0 | Not yet due |
| B | 6,200.00 | 28 | 0 | Not yet due |
| C | 22,000.00 | 35 | 5 | 1 to 15 days overdue |
| D | 4,750.00 | 41 | 11 | 1 to 15 days overdue |
| E | 9,900.00 | 47 | 17 | 16 to 30 days overdue |
| F | 31,000.00 | 52 | 22 | 16 to 30 days overdue |
| G | 2,600.00 | 63 | 33 | More than 30 days overdue |
| H | 14,400.00 | 75 | 45 | More than 30 days overdue |
| I | 7,300.00 | 20 | 0 | Not yet due |
| J | 11,250.00 | 33 | 3 | 1 to 15 days overdue |
| K | 3,900.00 | 90 | 60 | More than 30 days overdue |
| L | 8,800.00 | 58 | 28 | 16 to 30 days overdue |

| Bucket | Invoices | Amount (Rs) | Share of total |
|---------------------|-------------:|---------------:|-------------------:|
| Not yet due | 3 | 32,000.00 | 22.8% |
| 1 to 15 days overdue | 3 | 38,000.00 | 27.0% |
| 16 to 30 days overdue | 3 | 49,700.00 | 35.3% |
| More than 30 days overdue | 3 | 20,900.00 | 14.9% |
| **Total outstanding** | 12 | **1,40,600.00** | 100.0% |

Rs 1,08,600.00 of Rs 1,40,600.00 is overdue, which is 77.2%. The three largest invoices (F, C and A) add to Rs 71,500.00, which is 50.9% of everything outstanding. Look for concentration. Chasing five small overdue invoices of a few thousand each may take as long as one large one, but the large one matters more to cash. Also check that the largest items are not the ones with a dispute behind them, because the next step differs.

## The reminder ladder

Write the ladder down, so that every customer is treated the same way and nobody on the team improvises a threat. The days are examples; use your own terms.

| Stage | Trigger | Action | Tone |
|----------|----------------|-----------------------------|------------------|
| 1 | Due date reached | Friendly reminder with the invoice number, amount and how to pay | Neutral, helpful |
| 2 | 1 to 15 days overdue | Message that asks for a payment date; offer to resend the invoice | Polite, specific |
| 3 | 16 to 30 days overdue | Phone call by the owner or a senior person; record the promise | Firm, respectful |
| 4 | More than 30 days overdue | Written notice of the position; pause new credit orders; take advice before any further step | Formal; take professional advice |

Never send messages outside the hours your team has agreed, never contact someone who has asked you to stop, and never threaten action you have not been advised you may take. A tool must not be allowed to invent a deadline, a charge or a legal consequence. A reminder states the facts: invoice, amount, date due, and how to pay.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a payment reminder in [language] for ladder stage [1, 2 or 3]. Facts: invoice number [n], amount [a], due date [d], how to pay [method]. Stage 1 is a friendly reminder, stage 2 asks for a payment date, stage 3 is a short firm call script for a person to read. State only the facts given. Do not mention interest, fees, legal action or deadlines unless they appear in the facts. Under 70 words. 
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Disputes are not delays

If a customer says the goods were short, late or wrong, the invoice is in dispute and a reminder is the wrong message. Move it to a dispute log with the claim, the evidence and the owner of the resolution. Ask the customer which part of the invoice is disputed, and invite payment of the undisputed part. Keep the dispute separate from the ageing total so that it does not distort your picture of ordinary late payers.

## Payables: planning what you owe

The same discipline applies to what you owe suppliers. List each bill with its due day, total each week, and compare with the cash you expect. The example below has six invented bills for the next four weeks (due on days 6, 9, 12, 20, 25 and 28).

| Week | Payables falling due (Rs) |
|--------------------------------|-------------------------------------:|
| Week 1 | 28,000.00 |
| Week 2 | 19,700.00 |
| Week 3 | 9,750.00 |
| Week 4 | 24,400.00 |
| **Four weeks** | **81,850.00** |

If the week-1 and week-2 payables are larger than the cash you can expect, talk to the supplier before the due date, not after. Suppliers who hear early are more likely to agree a revised date. Record any agreed new date in writing. Ask your accountant whether any rule on payment periods applies to your supplier relationships, and do not quote one from a book or a chat tool.

## Worked example: a fictional supplier of school uniforms

*A fictional uniform supplier ("Sample Uniforms", an invented name) built the ageing table every Monday. In the third week the owner saw that two of the three largest overdue items were from schools whose payment cycles were slow but regular, while the third was a shop that had stopped answering. Instead of treating all three alike, the owner called the two schools to confirm payment dates and sent the shop a formal letter after taking advice. The owner added "customer type" to the list so that the pattern would be visible next season.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] The ageing list is built on a fixed weekday, with bucket totals agreeing to the ledger.
- [ ] Every overdue invoice has a written next action and a record of each contact.
- [ ] The ladder is written; no message states interest, charges or legal steps without advice.
- [ ] Disputes are logged separately from late payment.
- [ ] Payables are listed by week and compared with expected cash.

## Common mistakes

- **Sending the same message to every customer, whatever the history.**
- **Letting a tool invent a deadline or a consequence.**
- **Chasing a disputed invoice as if it were merely late.**
