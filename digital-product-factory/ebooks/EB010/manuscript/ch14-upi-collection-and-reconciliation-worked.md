# Chapter 14: UPI Collection and Reconciliation, Worked Through

Chapter 4 set the rules: record each payment with its reference, match on amount, date window and reference together, query payer names that differ, and reconcile every account monthly. This chapter works through one invented month so that you can follow each step and repeat it on your own records. All names, amounts and the fee rate are invented. The fee rate is not any provider's rate. Use your own statements, and ask your accountant how to record each adjustment.

## The month in outline

A fictional small supplier issued ten invoices in the month. The ledger and the bank statement both began the month at Rs 50,000.00.

| Invoice | Customer (invented) | Amount (Rs) | Day |
|-----------------|-----------------------|---------------------:|-------:|
| INV-101 | Ravi Traders | 4,200.00 | 1 |
| INV-102 | Meena Stores | 1,850.00 | 2 |
| INV-103 | Joshi and Sons | 12,600.00 | 3 |
| INV-104 | Anita Boutique | 3,300.00 | 5 |
| INV-105 | Kiran Agency | 7,450.00 | 6 |
| INV-106 | Patil Mess | 2,150.00 | 8 |
| INV-107 | Shah Hardware | 9,800.00 | 9 |
| INV-108 | Deepa Tailors | 5,600.00 | 12 |
| INV-109 | Sunrise Clinic | 15,000.00 | 14 |
| INV-110 | Mohan Garage | 2,750.00 | 15 |

The bank statement showed these receipts. Each is a UPI or transfer credit, in the order received, with the day of the month in brackets. The references are left out to save space; in your own record, the reference is mandatory.

| Credit (day) | Payer as shown | Amount (Rs) | Invoice | Finding and action |
|-----------------|------------------|-------------:|------------|--------------------------|
| P1 (day 2) | RAVI T | 4,200.00 | INV-101 | Exact match. Matched. |
| P2 (day 3) | Meena S | 1,850.00 | INV-102 | Exact match. Matched. |
| P3 (day 5) | Suresh Joshi | 12,600.00 | INV-103 | Amount matches; payer name differs from customer. Query: ask who paid and why. |
| P4 (day 7) | Anita B | 3,000.00 | INV-104 | 300.00 short of invoice. Part payment; balance open. |
| P5 (day 7) | Kiran Agency | 7,450.00 | INV-105 | Exact match. Matched. |
| P6 (day 9) | Patil M | 2,150.00 | INV-106 | Exact match. Matched. |
| P7 (day 10) | Shah Hardware | 9,800.00 | INV-107 | Exact match. Matched. |
| P8 (day 10) | Shah Hardware | 9,800.00 | (none) | Same amount, different reference, INV-107 already settled. Duplicate; refund after approval. |
| P9 (day 13) | Unknown payer | 5,000.00 | (none) | No open invoice of 5,000.00. Suspense; ask the payer. |
| P10 (day 16) | Mohan G | 2,750.00 | INV-110 | Exact match. Matched. |
| P11 (day 17) | Anita B | 300.00 | INV-104 | Settles the balance of INV-104. Matched. |

## Step by step

**When:** at the end of each month, or weekly if payments are frequent.

**Steps:**

1. List the credits from the statement for each account, with the payer name as shown and the reference.
2. List the open invoices, with the amount and date.
3. Match each credit to an invoice only when the amount agrees, the date falls in your agreed window after the invoice date, and the reference is consistent. An AI tool may suggest a match; a person decides.
4. For every credit that does not match cleanly, write the finding and the action: query, part payment, duplicate, or unknown.
5. List the debits: refunds, fees and charges. Match each to the document that supports it.
6. Prepare the reconciliation (below), explain the whole difference, and only then post the adjustments.

**Check:** the sum of the explained items equals the difference between bank and books, to the paisa. A remaining unexplained amount means the work is not finished.

## The findings

Of eleven credits, seven were matched without a query (P1, P2, P5, P6, P7, P10 and P11). P3 matched on amount but not on the payer: the invoice was in the name of the company, and the payer was a person. Do not assume; ask the customer who paid and why, and keep the reply. P4 was Rs 300.00 short; the later credit P11 completed it, so INV-104 is settled in two payments, each recorded against the invoice. P8 was a second payment for INV-107, already settled by P7. It cannot be kept as income; the customer is told, and a refund is made after approval and recorded against the original invoice. P9 matches nothing; it is held in a suspense line, not booked as sales, until the payer says what it was for.

Two invoices remain open: INV-108 and INV-109, together Rs 20,600.00. They go to the credit routine in Chapter 15.

## The reconciliation

The statement also shows a card settlement for Rs 8,000.00 of card sales, credited net of a gateway fee. At the invented rate of 2.00% the fee is Rs 160.00 and the credit is Rs 7,840.00. The books booked those card sales at the gross figure. Fees and bank charges are not income, and each needs its supporting document: the gateway statement and the bank's charge advice.

| Line | Amount (Rs) |
|-------------------------------------------------|--------------------:|
| Bank statement: opening balance | 50,000.00 |
| Add: UPI and transfer credits P1 to P11 | 58,900.00 |
| Add: card settlement credited, net of fee (8,000.00 less 160.00) | 7,840.00 |
| Less: refund of duplicate payment P8 | -9,800.00 |
| Less: bank charge | -118.00 |
| **Bank statement: closing balance** | **1,06,822.00** |
| Books before reconciliation: opening 50,000.00 plus receipts booked against invoices 44,100.00 plus card sales booked at gross 8,000.00 | 1,02,100.00 |
| **Difference to explain** | **4,722.00** |

The explanation of the difference of Rs 4,722.00:

| Reconciling item | Amount (Rs) |
|-------------------------------------------------|--------------------:|
| Unmatched credit P9 (to suspense) | 5,000.00 |
| Duplicate credit P8 | 9,800.00 |
| Refund of P8 (bank debit) | -9,800.00 |
| Card gateway fee (2.00% of 8,000.00, invented rate) | -160.00 |
| Bank charge (invented amount) | -118.00 |
| **Total of items** | **4,722.00** |

The items add to the difference exactly. The adjustments to post are: move P9 to suspense; record the fee and the bank charge as expenses; record P8 and its refund as a pair that nets to zero in the books. After posting, the books agree with the bank. If the sum of items had not equalled the difference, you would keep looking: a wrong digit, a missed credit, or a timing item such as a deposit in transit.

## Using AI in this routine

AI is useful for listing and for the first-pass matching in step 3, and for drafting the query message to a customer. It is not the place to settle a doubt. If a tool says two items match and the reference does not support it, the reference wins.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short message in [language] asking a customer to confirm a payment we received. Facts: amount [amount], date [day], payer name as shown [name], invoice [number]. Say what we found, ask one question, and do not accuse the customer of anything. Do not mention any refund unless the facts include one. Keep it under 60 words.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: the weekly five-minute check

*A fictional two-person wholesaler ("Sample Wholesale", an invented name) found at month end that reconciliation took half a day because credits had piled up. The owner introduced a Friday five-minute pass: list the week's credits, tick matched ones, mark each query. At month end only the queries and the fee lines remained. The owner kept a simple log of how long the month-end took, to judge whether the Friday habit was worth the time, rather than assuming it was.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] Every credit has a payer name as shown, a reference and a finding.
- [ ] Name mismatches, part payments and duplicates have a written action.
- [ ] Unknown credits are held in suspense, not booked as sales.
- [ ] Fees and charges are supported by the gateway statement or bank advice.
- [ ] The explained items equal the difference to the paisa before any adjustment is posted.

## Common mistakes

- **Booking card sales at gross and ignoring the fee.**
- **Treating an unknown credit as sales to make the books agree.**
- **Refunding a duplicate without a record against the original invoice.**
