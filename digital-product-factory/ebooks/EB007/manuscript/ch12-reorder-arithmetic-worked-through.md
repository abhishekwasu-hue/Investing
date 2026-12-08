# Chapter 12: Reorder Arithmetic, Worked Through

Chapter 3 defined the reorder point, and Appendix A showed the workbook formulas. This chapter works through the whole chain for three items: how to choose safety stock, how the reorder point and the order-up-to level follow, how supplier pack sizes change the order, and what happens when the lead time moves. The numbers are invented. The method is the same one the replenishment workbook uses: the reorder point is the trigger, the order-up-to level is the target, and the quantity brings the position up to the target. Every value for safety stock and order cycle is a per-item input that the owner sets; the book does not recommend universal values.

## Four terms

- **Position:** stock on hand plus stock on order.
- **Lead-time demand:** average weekly demand times the lead time in weeks.
- **Reorder point:** lead-time demand plus safety stock. When the position is at or below it, an order is due.
- **Order-up-to level:** the reorder point plus one order cycle of average demand. The order quantity is this level minus the position.

Using the order-up-to level matters. If you order only up to the reorder point, the position is still at the trigger after the order is placed, and the next check raises another order. Appendix A records this defect in an earlier version of the workbook.

## Step 1: Average demand

Three items, each with eight weeks of clean sales (no flagged weeks):

| Item | Weekly sales, oldest first |
|-----------------------------------------|----------------------------------------------------|
| LL-210 Cushion cover | 22, 25, 21, 24, 23, 26, 22, 24 |
| LL-318 Ceramic jug | 9, 14, 6, 11, 8, 13, 10, 9 |
| LL-405 Tea towel set | 41, 38, 45, 52, 40, 47, 44, 43 |
Lead times are 2, 3 and 1 weeks, and order cycles are 1, 2 and 1 weeks.

## Step 2: Choosing safety stock

Safety stock is extra stock held in case demand or delivery is higher than average. It is a decision, not a result. Two simple ways to size it are shown here, so that you can see how much the answer depends on the method.

**The peak-week buffer.** Take the highest weekly sales, subtract the average, and multiply by the lead time. This is a rule of thumb in this book. It has no stated service level behind it: it just says "cover a lead time of peak-week selling". It is easy to explain and to check by hand.

**The standard-deviation method.** A standard textbook formula for constant lead time is safety stock = z × standard deviation of weekly demand × square root of the lead time in weeks, where z comes from the service level you want to aim for. At a 95% service level, z is about 1.65. The formula assumes demand varies in a bell-shaped way from week to week, which real sales only roughly follow, and a short history gives a rough standard deviation. Treat the result as an input to your decision.

| Item | Average | Lead time | Highest | Peak buffer | Std dev | z buffer |
|-------------------------------------------------------|---------------------------------------------:|-----------------------------:|---------------------------------------------:|----------------------------------------:|------------------------:|----------------------------------------:|
| LL-210 | 23.38 | 2 | 26 | 5.3 | 1.69 | 3.9 |
| LL-318 | 10.00 | 3 | 14 | 12.0 | 2.62 | 7.5 |
| LL-405 | 43.75 | 1 | 52 | 8.3 | 4.40 | 7.3 |

Columns: Average is average weekly demand over the 8 weeks; Lead time is in weeks; Highest is the highest weekly sales; Peak buffer is (highest − average) × lead time; Std dev is the standard deviation of weekly demand; z buffer is 1.65 × std dev × √lead time.

For the cushion cover, the standard deviation is 1.69 and the z-method gives 3.9 units. For the jug, the standard deviation is 2.62 and the z-method gives 7.5. For the tea towels it is 4.40 and 7.3. The jug is a good lesson: its weekly sales swing a lot and its lead time is long, so the peak-week buffer (12.0 units) is larger than the z-method (about 7.5 units). Neither is "right". Pick one method per item class, write down why, and review it when the counts show you stock-outs or excess.

In this example the owner rounds the peak-week buffer up to whole units: 6, 12 and 9.

## Step 3: Reorder point and order-up-to level

| Item | Lead-time units | Safety stock | Reorder point | Cycle (wks) | Cycle units | Order-up-to |
|-------------------------------------------------------|--------------------------------------------------------:|----------------------------------------:|---------------------------------------------:|-----------------------------------:|-----------------------------------:|-------------------------------------------------------------------:|
| LL-210 | 46.75 | 6 | 52.75 | 1 | 23.38 | 76.13 |
| LL-318 | 30.00 | 12 | 42.00 | 2 | 20.00 | 62.00 |
| LL-405 | 43.75 | 9 | 52.75 | 1 | 43.75 | 96.50 |

Columns: Lead-time units is lead-time demand; Cycle is the order cycle in weeks; Cycle units is average weekly demand times the cycle; Order-up-to is the reorder point plus the cycle units.

Read the first row. Lead-time demand is 23.375 × 2 = 46.75. Adding safety stock 6 gives a reorder point of 52.75. One order cycle of demand (23.375 × 1) is added to reach the order-up-to level of 76.125. Quantities in a real worksheet are in whole units, so the trigger comparison is made with the decimals and the order quantity is rounded up at the end.

## Step 4: The order

Positions and supplier terms are now added. The cushion cover supplier has a minimum order of 24 and sells in packs of 12. The jug supplier has a minimum of 12 and packs of 6. The tea towel supplier has a minimum of 48 and packs of 12.

| Item | On hand + on order | Position | Reorder point | To reach level | Minimum / pack | Order |
|-------------------------------------------------------|-----------------------------------:|---------------------------------------------------:|---------------------------------------------:|-----------------------------------:|---------------------------------------------:|-----------------------------------:|
| LL-210 | 40 + 10 | 50 | 52.75 | 27 | 24 / 12 | 36 |
| LL-318 | 30 + 0 | 30 | 42.00 | 32 | 12 / 6 | 36 |
| LL-405 | 60 + 0 | 60 | 52.75 | 0 | 48 / 12 | 0 |

An order of 0 means no order is due.

For the cushion cover the position is 50 (40 on hand and 10 on order), which is below the reorder point of 52.75, so an order is due. The quantity to reach the level is 76.125 − 50 = 26.125, rounded up to 27. The pack size of 12 rounds 27 up to 36. For the jug the position is 30, below its reorder point of 42, and the quantity to reach 62 is 32, rounded up to a whole number of packs of 6: 36. The tea towels have a position of 60, above the reorder point of 52.75, so there is no order.

Pack sizes and minimums are supplier terms, not part of the reorder logic. The workbook does not apply a minimum order quantity; apply them in the draft order (Chapter 4) and record that you did.

## What a longer lead time does

Lead time moves the reorder point a lot, because it multiplies average demand. For the cushion cover with safety stock held at 6:

| Lead time (weeks) | Lead-time demand | Safety stock held | Reorder point |
|---------------------------------------------:|--------------------------------------------------------:|----------------------------------------:|---------------------------------------------:|
| 1 | 23.38 | 6 | 29.38 |
| 2 | 46.75 | 6 | 52.75 |
| 3 | 70.13 | 6 | 76.13 |
| 4 | 93.50 | 6 | 99.50 |

If the supplier moves from 2 weeks to 3, the reorder point rises from 52.75 to 76.125. Nothing about the shop changed, but the trigger moved. This is why a lead-time change must be recorded and the worksheet updated on the same day. It is also why Chapter 15 measures actual lead times.

## An alternative for quantity: the economic order quantity

The economic order quantity (EOQ) formula balances the cost of placing an order against the cost of holding stock: EOQ = √(2 × annual demand × cost per order ÷ holding cost per unit per year). It assumes steady demand. With invented inputs of 1,248 units a year, an order cost of 18.00 and a holding cost of 3.20 per unit per year, the EOQ is 118.5 units, or about 10.5 orders a year. The yearly cost of ordering plus holding is 379.17 at that size, 529.28 at an order size of 50 and 554.88 at 300. The cost curve is flat near the minimum: an order size of 96, a multiple of a pack of 12, costs 387.60, only about 2.2% more than the minimum, so a pack-size multiple close to the EOQ is fine. The formula needs ordering and holding costs that most small shops have not measured, which is why the workbook uses the order-up-to rule. If you want to use EOQ, measure those two costs first.

## Using AI here

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item below, calculate lead-time demand (average weekly demand times lead time), reorder point (lead-time demand plus safety stock), order-up-to level (reorder point plus average weekly demand times order cycle), and the order quantity (level minus position, rounded up to a whole number, then up to the pack size, and not below the minimum order). Items: [paste item, average weekly demand, lead time in weeks, safety stock, order cycle in weeks, on hand, on order, minimum order, pack size]. Do not change safety stock, lead time or any other input.
Return a table with one row per item and a column for each result, then show the arithmetic for the first row.
Verify that each input appears in my data; mark any value you had to assume as ASSUMED.
```

## Hypothetical example

*The owner of a hypothetical shop ("Lantern Lane") set the safety stock of her three busiest items with the peak-week buffer and wrote the method in the worksheet notes. A supplier then changed its lead time from 2 to 3 weeks. She changed one cell, the worksheet raised the reorder point of one item above its position, and the order draft appeared the next day. She checked that item by hand before approving it.*

## Checklist

- [ ] Each item has a recorded lead time, order cycle and safety stock, with the reason for each.
- [ ] The order is raised from position (on hand plus on order), not from on hand alone.
- [ ] Order quantity brings the position up to the order-up-to level and is rounded up to whole units.
- [ ] Pack sizes and minimum orders are applied in the draft, not hidden in the worksheet.
- [ ] A lead-time change is recorded and the reorder point recalculated the same day.

## Common mistakes

- **Ordering up to the reorder point, so the next check orders again.**
- **Using stock on hand and forgetting stock on order.**
- **Treating a formula result for safety stock as the final answer.**
- **Mixing days and weeks in one calculation.**
