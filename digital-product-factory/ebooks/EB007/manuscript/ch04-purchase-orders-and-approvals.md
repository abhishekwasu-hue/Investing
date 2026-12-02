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

When goods arrive, compare the delivery note with the purchase order and the supplier invoice before the invoice is paid (see *AI for Accounting & Business Finance*, Chapter 6, on payables). Record any shortage or damage the same day.


## Checking a draft order, line by line

Before approving, the approver checks each line of the draft against four sources. A hypothetical draft for one supplier:

| Item | Quantity (from the worksheet) | Unit cost (agreed list) | Line total | Checks |
|---|---|---|---|---|
| HM-101 | 24 | 12.50 | 300.00 | Quantity matches the worksheet; cost matches the agreed list |
| HM-205 | 14 | 4.00 | 56.00 | As above |
| **Total** | | | **356.00** | Above the supplier's minimum order; within the month's budget |

*Hypothetical draft.* If the total is below the supplier's minimum order, the approver decides whether to add items that are close to their reorder point, wait for the next cycle, or accept a delivery charge. That is a judgement for a person; the worksheet does not add quantities to meet a minimum.

## When the delivery does not match

On receipt, compare the goods and the delivery note with the order; the supplier invoice is the third part of the three-way check. Record any difference in the receiving log: short delivery, wrong item, damaged goods. Do not update stock for goods not received, and hold the supplier invoice until the difference is resolved (*AI for Accounting & Business Finance*, Chapter 6, covers the payment side).


## The receiving log

Record every delivery in one log, so that differences are visible and suppliers can be scored (Chapter 11). Each delivery is one entry with these fields; a hypothetical entry:

| Field | Example entry |
|---|---|
| Date | (date of delivery) |
| Supplier | Supplier A |
| Order reference | PO-0142 |
| Delivery note reference | DN-8831 |
| Lines ordered | 6 |
| Lines received complete | 5 |
| Differences | 2 units short on one line |
| Action | Supplier queried; invoice held |
| Received by | Initials of the person who checked the goods |

Stock is updated only for goods actually received. The log, the delivery note and the order are kept together as the record of the delivery.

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
