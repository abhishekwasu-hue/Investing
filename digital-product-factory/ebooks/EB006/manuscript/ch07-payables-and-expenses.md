# Chapter 7: Payables and Expenses

Payables are the bills you owe, and expenses are the costs you record. Payables work ensures you pay the right amount to the right supplier once, on time, after the goods or service have been confirmed. Expense work ensures staff and owners record spending with the evidence needed. AI can support both through matching and drafting. It must not approve payments or decide whether a business expense is allowed.

## The three-way check

Before paying a supplier invoice, check three documents against each other:

1. **The purchase order** (or the quote you agreed).
2. **The delivery or service confirmation** (goods received note, timesheet, or your written confirmation).
3. **The invoice.**

The item, quantity, price and total must agree. If one differs, the invoice is queried before payment, not after.

Payment timing can have legal and tax effects. For example, in India, dues to micro and small enterprise suppliers have statutory time limits and consequences for late payment. Ask your accountant which payment-term rules apply before agreeing terms with suppliers.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three documents. Purchase order: [paste lines]. Confirmation: [paste]. Invoice: [paste]. For each line, state MATCHED or the difference, with values and arithmetic. Do not approve any payment. Do not decide whether any cost is allowable.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

### A three-way check with a mismatch

The three documents do not always agree. A fictional order, delivery and invoice for packaging boxes:

| Document | Quantity | Price each | Amount |
|-------------------------------------|-------------------------------------:|--------------------------:|------------------------------:|
| Purchase order | 50 | 12.00 | 600.00 |
| Goods received note | 46 | | |
| Supplier invoice | 50 | 12.00 | 600.00 |

The invoice agrees with the order but not with what arrived: four boxes are missing. The amount supported by all three documents is 46 x 12.00 = 552.00. The difference to query is 600.00 - 552.00 = 48.00 (4 x 12.00). Pay nothing until the supplier has replied in writing with one of three answers: the missing boxes will be delivered (hold the invoice), a credit note for 48.00 will be issued (pay the net 552.00 when it arrives), or the delivery count was wrong (correct the receiving record, with the evidence). Do not pay 600.00 in the hope that the box turns up.

## Supplier statements

Suppliers send monthly statements listing what they believe you owe. Reconcile each important supplier's statement to your ledger before paying from it. A statement is the supplier's record; it is not an invoice, and you do not pay from the statement alone.

The method matches the bank reconciliation: start from the supplier's balance, adjust for timing items, and compare with your own balance after entering any item you have missed. A fictional example (all amounts fictional):

| Step | Amount |
|----------------------------------------------------|------------------------------:|
| Supplier statement balance | 3,750 |
| Less: our payment sent on the last day, not yet on the statement | (250) |
| Less: credit note we hold for damaged boxes, not yet on the statement | (300) |
| **Statement balance adjusted** | **3,200** |
| Our ledger balance for this supplier | 2,300 |
| Add: invoice W-2231 on the statement, goods received, not yet entered | 900 |
| **Ledger balance adjusted** | **3,200** |
| Difference | 0 |

Each reconciling item has a document and an action:

- **Invoice W-2231 for 900** is on the statement and your goods received note confirms delivery, but nobody entered the invoice. Enter it (through the capture routine), and the ledger moves from 2,300 to 3,200.
- **Your payment of 250** left your bank on the last day and the supplier has not yet applied it. No entry is needed; keep the payment reference and expect it next month.
- **A credit note for 300** for damaged boxes was agreed and entered in your ledger, but the supplier has not yet issued it. Ask for the credit note document; without it the statement will stay 300 too high.

Check by hand: 3,750 - 250 - 300 = 3,200 and 2,300 + 900 = 3,200. Reconcile supplier statements at least for the suppliers you owe the most and for any supplier whose statement has surprised you before.

## Payment control

- Payments are made only against approved invoices.
- Bank details for a supplier are confirmed through a separate channel before the first payment and before any change.
- Payment runs are approved by a person other than the one who prepared them.
- Each payment is recorded against the invoice it settles.

## Expense claims

An expense claim should state the date, the purpose, the amount, the payment method and attach the receipt. The purpose matters: "client lunch with the contract signatory" is more useful than "lunch". Whether a particular expense is allowable for tax is a question for your tax adviser, not for this routine.

## Designing an expense policy

An expense policy turns "use your judgement" into rules people can follow. It should fit on two pages. Cover these headings:

1. **Who may spend, on what.** Name roles, not people.
2. **Approval limits.** Higher amounts need more approval and more evidence. The thresholds in the table are placeholders to show the structure; set yours with your accountant and your own appetite for risk.
3. **Evidence.** What must be attached to each claim, and what happens if a receipt is missing.
4. **Time limit.** How soon after spending a claim must be made.
5. **What is not reimbursed.** Personal items, fines, and anything the policy names.
6. **Who reviews claims, and who reviews the reviewer's own claims.** The owner's own expenses are reviewed by someone other than the owner, or by the accountant.

| Spend per item | Who may approve | Evidence needed | Second check |
|-------------------------------|---------------------------------|------------------------------------------------|----------------------------------------------------|
| Up to 100 | Budget holder | Receipt | Reviewed monthly in the close |
| 101 to 1,000 | Owner or manager | Receipt or invoice, with purpose | Reviewed weekly |
| 1,001 to 5,000 | Owner | Invoice plus order or quote | Second person approves the payment |
| Over 5,000 | Owner and a second named person | Quote, order, confirmation, invoice | Second person approves the payment; accountant informed if unusual |
| Any change of supplier bank details | Owner only | Call-back to a known number | Logged in the audit trail |

Two design points make the policy workable. First, the thresholds apply to the *item*, not the month, so a purchase cannot be split into small pieces to avoid review; add a rule that splitting an order to stay under a limit is a breach. Second, the last row concerns changes to supplier bank details, which is a fraud route, not a spending route, so it sits in the same table.

## Expense claim form

A claim needs seven fields. A person reviewing a claim checks each against the receipt:

| Field | What to check |
|------------------------------|----------------------------------------------------|
| Claimant and date of claim | Within the policy's time limit |
| Date of spend | Matches the receipt |
| Supplier or payee | Matches the receipt |
| Purpose | Specific enough that a stranger understands it |
| Amount and currency | Matches the receipt; arithmetic checked |
| Payment method | Business card, personal card (reimbursable) or cash |
| Receipt attached | Legible, with the supplier's name |

Whether an expense is allowable for tax is a separate question for your tax adviser. The review above checks that the claim is complete, consistent and within the policy.

## Recurring payments and subscriptions

Subscriptions are a quiet source of errors. Once a quarter, list every recurring card or bank payment and check each against a live need and a document:

| Check | Why |
|----------------------------------------------------|----------------------------------------------------|
| Is each recurring payment still used? | Cancelled projects leave subscriptions behind |
| Does the invoice or statement for the period exist in the capture log? | A card line is not evidence of what was bought |
| Did the amount change since last quarter? | Price changes often go unnoticed |
| Is the same service paid for twice (personal card and business card)? | Duplicates come from different payers |

## Prioritising a payment run

When cash is limited, a payment run is a choice among obligations. List what is due in the next fortnight, then sort by consequence of delay rather than by size. Consequences include a legal or contractual penalty, loss of supply from a critical supplier, and loss of goodwill. The owner makes the ordering decision; the bookkeeper prepares the list from the payables aging. Never pay an invoice earlier than its terms to clear a list if cash is tight, unless the supplier offers something in writing that is worth the cost to you.

## Duplicate payment check

Check each invoice number against the payments already made, not only the supplier name and amount. Many duplicate payments come from the same invoice being sent twice.

## Hypothetical example

*A hypothetical print shop ("Ink Lane", a fictional name) found an invoice paid twice: the supplier had sent the same bill by email and by post, with different dates. The shop's payment check now compares invoice numbers across the payment record. The refund was requested from the supplier with both payment references.*

## Checklist

- [ ] Each supplier invoice passes the three-way check.
- [ ] Bank detail changes are confirmed through a separate channel.
- [ ] Payment runs are approved by a second person.
- [ ] Expense claims attach receipts and state a purpose.

## Common mistakes

- **Paying on the invoice alone, without the confirmation.**
- **Checking the supplier name but not the invoice number.**
- **Deciding expense allowability in the claim approval.**
