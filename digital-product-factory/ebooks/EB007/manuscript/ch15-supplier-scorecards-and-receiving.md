# Chapter 15: Supplier Scorecards and Receiving

Every reorder point rests on a promise from a supplier: this much, by this day. When the promise fails, safety stock covers the gap, and covering the gap costs money. A supplier scorecard turns your delivery records into a few numbers so that you can see which suppliers are keeping their promises, which need a conversation, and how much buffer their lateness is costing you. This chapter also sets out a receiving routine and a claim for shortages and damage. All figures are invented.

## What to record on every delivery

For each delivery, one line in a delivery log:

| Field | Why it matters |
|------------------------------------------------|-----------------------------------------------|
| Order number, supplier, SKU | Links the delivery to the order |
| Promised date, date received | Gives days late |
| Quantity ordered, quantity delivered | Gives shortage or excess |
| Quantity damaged or wrong | Gives usable quantity |
| Received by, date entered | Shows who checked it |
| Note | Anything the delivery note did not show |

The log is the source for everything below. A scorecard built from memory is an opinion.

## Four measures

- **On time:** the share of deliveries that arrived on or before the promised date. Decide before you start whether a delivery one day late counts as on time (a grace period). This example uses no grace period: any lateness counts.
- **In full and undamaged:** the share of deliveries where the quantity delivered equals the quantity ordered and nothing was damaged or wrong.
- **On time and in full:** the share of deliveries that meet both conditions.
- **Actual lead time:** the quoted lead time plus days late, averaged, with the spread (standard deviation) as a measure of how unpredictable it is.

A fifth figure, usable units divided by units ordered, shows the size of the loss rather than how often it happens.

## Three suppliers, ten deliveries each

| Supplier | On time | In full and undamaged | On time and in full | Usable units ÷ ordered | Mean actual lead time (days) | Std dev of lead time | Latest (days) |
|----------------------------------------------------------------------|-----------------------------:|--------------------------------------------------------:|-----------------------------:|---------------------------------------------:|----------------------------------------:|-----------------------------:|----------------------------------------:|
| Northfield Ceramics (quoted 14 days) | 7 of 10 | 7 of 10 | 5 of 10 | 98.9% | 14.4 | 0.70 | 2 |
| Brightwave Textiles (quoted 10 days) | 6 of 10 | 7 of 10 | 3 of 10 | 98.0% | 11.4 | 1.96 | 5 |
| Cornerstone Candles (quoted 7 days) | 0 of 10 | 7 of 10 | 0 of 10 | 96.5% | 11.1 | 1.66 | 7 |

Northfield delivered 7 of 10 on time, with 3 deliveries late by 1 to 2 days. Of its 10 deliveries, 7 were in full and undamaged. The two measures fail on different deliveries, which is why on time and in full is only 5 of 10, not 7. Its usable units were 98.9% of what was ordered. Brightwave delivered 6 of 10 on time and 7 in full and undamaged, with 3 of 10 meeting both. Cornerstone delivered none of its ten deliveries on time; its average lead time is 11.1 days against a quote of 7. In this invented comparison, Cornerstone is the one whose reorder points need rethinking before the shop changes anything else.

Read the table for patterns, not just totals. If most late deliveries come in a certain month, the cause may be seasonal, and a conversation with the supplier may fix it. If one supplier's shortages are always on the same product, the problem may be that product.

## What lateness costs in stock

A late delivery is covered by stock on the shelf. For an item that sells 3.4 units a day, the extra units needed to cover the latest delivery seen are:

| Supplier | Latest delivery (days late) | Extra units to cover it at 3.4 units a day |
|----------------------------------------------------------------------|---------------------------------------------------:|-----------------------------------:|
| Northfield Ceramics | 2 | 6.8 |
| Brightwave Textiles | 5 | 17.0 |
| Cornerstone Candles | 7 | 23.8 |

The numbers are small for one item and large across a range. Use the actual lead time in the worksheet (Chapter 12), not the quoted one. If a supplier's actual average lead time is 11.1 days against 7 quoted, a reorder point built on 7 will be too low. Conversely, a supplier who becomes more reliable lets you lower safety stock, but wait for several months of records before you do.

## A conversation with the supplier

A scorecard is not a threat. Use it to ask questions: what causes the lateness, what lead time can you reliably quote, can the minimum order or pack size change, is there a better delivery day. Write the agreed lead time and the date agreed in the product record (Chapter 2), and set a date to review it.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short, polite email to a supplier about delivery performance. Use only these facts: [paste supplier name placeholder, number of deliveries, number late, longest delay in days, number short or damaged]. State the facts, ask what caused them, ask what lead time the supplier can quote reliably, and propose a review date: [date]. Do not mention penalties, price changes or legal terms. Keep it under 120 words.
Check that every number in the email appears in my facts; mark anything else as NOT IN INPUT.
```

A person reads, edits and sends it. The email goes out under your name.

## Receiving routine

1. **Check the delivery note against the purchase order** before signing. Count cartons and look for outer damage.
2. **Open and count.** Count units, not only cartons. Check a sample of unit codes against the order.
3. **Record shortages and damage the same day**, with a photo of damage where practical.
4. **Quarantine** damaged or wrong items in a labelled place; they are not stock.
5. **Enter only what you accept** into the stock record, so the system matches the shelf.
6. **Raise a claim** with the supplier within the period in your terms of trade.
7. **Hold the invoice** until the quantities are agreed, then pay what was accepted (see EB006 on matching orders, receipts and invoices).

## A shortage and damage claim

A delivery of 96 cushion covers at a cost of 6.80 each arrived with 90 units, of which 2 were damaged.

| Line | Ordered | Delivered | Damaged | Short | Unit cost | Credit to request |
|-----------------------------------------|---------------------------------------------:|--------------------------------------------------------:|---------------------------------------------:|-----------------------------------:|-----------------------------:|---------------------------------------------:|
| LL-210 Cushion cover 45 cm | 96 | 90 | 2 | 6 | 6.80 | 40.80 |
| Damaged units (separate line) |  |  | 2 |  | 6.80 | 13.60 |
| **Total credit to request** |  |  |  |  |  | **54.40** |

The shortage is 96 − 90 = 6 units, 6 × 6.80 = 40.80. The damaged units are separate: 2 × 6.80 = 13.60. The credit to request is 54.40. Whether the supplier owes it depends on your terms of trade; the claim states the facts and asks.

## Hypothetical example

*A hypothetical shop ("Lantern Lane") built a delivery log for its three main suppliers. After three months, one supplier's lateness was clear in the log, not just in memory. The owner changed the lead time in the worksheet to the measured average, asked the supplier for a reliable day of the week, and agreed to review again in three months.*

## Checklist

- [ ] Every delivery is logged with promised date, received date, ordered, delivered and damaged quantities.
- [ ] The grace period for "on time" is decided before scoring.
- [ ] Actual lead times, not quoted ones, feed the reorder point.
- [ ] Shortage and damage claims are raised the same week with the facts.
- [ ] The stock record shows only what was accepted.

## Common mistakes

- **Scoring a supplier from memory.**
- **Using the quoted lead time after the log shows another one.**
- **Entering the ordered quantity as received.**
- **Paying an invoice before the delivery is checked.**
