# Chapter 4: Purchase Orders and Approvals

A purchase order is a commitment of money. Automating its drafting saves time; automating its approval removes the control that stops over-ordering and fraud. This chapter sets out how to draft purchase orders from reorder flags, how to check them against supplier terms and budget, and where the approval gate sits.

## From reorder flag to draft order

1. The replenishment worksheet flags items below reorder point (Chapter 3).
2. The order drafter groups flagged items by supplier.
3. The draft lists each item, quantity, agreed unit cost and delivery date.
4. The approver checks the draft against the budget and the supplier's minimum order.
5. Once approved, the order is sent and logged.

The tool may draft steps 2 and 3. Steps 4 and 5 belong to a person.

## Checks before approval

- Each unit cost matches the most recent agreed price, with its date.
- Quantities respect the supplier's minimum order and pack size.
- The total is calculated from quantity times unit cost, shown on the draft.
- The delivery date is within the lead time, and the shop can receive stock on that day.
- The order does not exceed the budget line you set for the period.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft purchase orders grouped by supplier from these flagged items: [paste item, quantity to order, agreed unit cost with date]. Supplier minimum orders: [paste]. For each supplier, show the line total (quantity times unit cost), the order total, and whether the minimum is met. Do not change quantities or prices. Mark any line missing a unit cost as MISSING.
```

## The approval gate

Set a rule about who approves what. A simple version:

- Orders up to an agreed amount are approved by the stock lead.
- Orders above that amount, or any order from a new supplier, are approved by the owner.
- No order is sent by automation without an approval record.

The approval record holds the name, date, the total approved, and any change made to the draft.

## Three-way check on receipt

When goods arrive, compare the delivery note with the purchase order and the supplier invoice before the invoice is paid (see the companion book EB006, which covers matching orders, receipts and invoices). Record any shortage or damage the same day.

Chapter 15 adds a supplier scorecard and a receiving routine for this check.

## Hypothetical example

*A hypothetical bicycle-accessories shop ("Spoke & Chain", a fictional name) drafted orders from its reorder flags. The draft for one supplier used a unit cost that was six weeks out of date. The approval check, which required the cost date to appear on the draft, caught it before the order was sent. The owner confirmed the new price with the supplier.*

## Checklist

- [ ] Drafts show unit cost with date, quantity and totals.
- [ ] Minimum orders and pack sizes are checked.
- [ ] The approval rule is written, with thresholds.
- [ ] Receipts are checked against orders and invoices.

## Common mistakes

- **Sending orders from drafts without approval.**
- **Using old unit costs in drafts.**
- **No record of changes made to a draft before approval.**
