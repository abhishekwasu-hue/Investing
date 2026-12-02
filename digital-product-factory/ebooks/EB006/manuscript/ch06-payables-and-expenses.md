# Chapter 6: Payables and Expenses

Payables are the bills you owe, and expenses are the costs you record. Payables work ensures you pay the right amount to the right supplier once, on time, after the goods or service have been confirmed. Expense work ensures staff and owners record spending with the evidence needed. AI can support both through matching and drafting. It must not approve payments or decide whether a business expense is allowed.

## The three-way check

Before paying a supplier invoice, check three documents against each other:

1. **The purchase order** (or the quote you agreed).
2. **The delivery or service confirmation** (goods received note, timesheet, or your written confirmation).
3. **The invoice.**

The item, quantity, price and total must agree. If one differs, the invoice is queried before payment, not after.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three documents. Purchase order: [paste lines]. Confirmation: [paste]. Invoice: [paste]. For each line, state MATCHED or the difference, with values and arithmetic. Do not approve any payment. Do not decide whether any cost is allowable.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Payment control

- Payments are made only against approved invoices.
- Bank details for a supplier are confirmed through a separate channel before the first payment and before any change.
- Payment runs are approved by a person other than the one who prepared them.
- Each payment is recorded against the invoice it settles.

## Expense claims

An expense claim should state the date, the purpose, the amount, the payment method and attach the receipt. The purpose matters: "client lunch with the contract signatory" is more useful than "lunch". Whether a particular expense is allowable for tax is a question for your tax adviser, not for this routine.

## Duplicate payment check

Check each invoice number against the payments already made, not only the supplier name and amount. Many duplicate payments come from the same invoice being sent twice.


## A payment run, step by step

Paying suppliers in a fixed run, rather than one at a time, makes control possible.

1. **List.** The bookkeeper lists invoices due before the next run, each matched to its order and delivery (the three-way check).
2. **Check.** Any invoice with a difference, a new supplier or a changed bank detail is moved to a "hold" list.
3. **Approve.** The owner reviews the list and the hold list, and approves the run.
4. **Pay.** Payments are made exactly as approved; nothing is added after approval.
5. **Record.** The payment run list, the approval and the bank confirmation are filed together.

## Changed bank details: the most important control

Requests to change a supplier's bank details are a common route for fraud: an email that appears to come from a real supplier asks you to pay a new account. Never act on a bank-detail change received only by email or message. Confirm it by calling the supplier on a number you already hold (not one given in the request), record who confirmed it and when, and have a second person approve the change before the next payment. Chapter 13 covers this and other fraud risks in more detail.

## The duplicate check, worked through

Before each run, sort the list by supplier and amount and look for pairs. *Synthetic example:* two lines for the same cleaning supplier, same amount, invoice numbers 2045 and 2045A. On checking, 2045A is a copy re-sent with a corrected address. One is removed from the run, and the duplicate is recorded in the payables log.


## A written expense-claim policy

A short written policy makes claims consistent and easier to review. A hypothetical outline:

1. **What can be claimed:** costs incurred for the business, in the categories listed, within any limits set by the owner.
2. **Evidence:** an itemised receipt for every claim; a note of the business purpose and, for meals or events, who attended.
3. **Approval:** claims approved by the owner (or by a second person for the owner's own claims).
4. **Timing:** claims submitted within a set number of days after the month in which the cost was incurred.
5. **Not claimable:** personal costs, fines, and anything without a receipt unless the owner approves an exception in writing.
6. **Payment:** approved claims paid in the normal payment run, never in cash from the till.

Whether a claimed cost is treated as a business expense for tax, and how, is a question for your accountant; the policy governs evidence and approval, not tax treatment.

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
