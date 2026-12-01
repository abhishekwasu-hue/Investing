# Chapter 3: Demand and Replenishment Basics

Replenishment answers two questions: when to order, and how much. Small shops often answer by feel, which leads to stock-outs for popular items and overstock for slow ones. A basic calculation, using your own sales history, gives a defensible starting point. This chapter sets out the method, a worksheet you can check by hand, and the limits of simple forecasting.

## The method in five steps

1. **Average demand.** Take the last eight weeks of sales for each item and calculate the four-week moving average (the average of the last four weeks).
2. **Lead time demand.** Multiply average weekly demand by the supplier's lead time in weeks.
3. **Safety stock.** Add a buffer you set, in units, for variation. The owner decides the buffer; the calculation does not.
4. **Reorder point (the trigger).** The reorder point is lead time demand plus safety stock. An order is considered when stock on hand plus on order (the position) is at or below that point.
5. **Order-up-to level and quantity.** The target is the reorder point plus average weekly demand × your order cycle in weeks (how often you normally order). The order quantity is the target minus the position, rounded up to whole units. No minimum order quantity is added by the worksheet; a supplier's own minimum is checked at approval (Chapter 4).

The worksheet in this package (EB007_replenishment_worksheet.xlsx) performs these steps with formulas, and an input-check column refuses rows with missing or negative values. Recalculate one item by hand before using the worksheet. Appendix A and the policy note in the QA folder explain the rule and its boundaries.

## An example calculation (hypothetical)

Suppose a shop sold these units in the last four weeks: 12, 15, 9 and 14. The moving average is (12 + 15 + 9 + 14) ÷ 4 = 12.5 units a week. With a supplier lead time of 2 weeks, lead time demand is 12.5 × 2 = 25 units. With a safety stock of 6 units, the reorder point is 31 units. If 28 units are on hand and none are on order, the position (28) is below the reorder point and an order is raised. With an order cycle of one week, the target is 31 + 12.5 × 1 = 43.5 units, so the order quantity is 43.5 − 28 = 15.5, rounded up to 16 units.

## Why simple methods have limits

A moving average reacts slowly to change and cannot see promotions, weather, seasonality or a new competitor. Use it to set a baseline and to flag items for review. For seasonal lines, compare with the same period last year, and record the reason for any unusual week (a promotion, a closure) so that it is not treated as normal demand.

## Prompt: Explain a reorder flag (untested in this environment)

**Prompt (untested in this environment):**

```
For item [name], here are the last eight weeks of sales (listed): [paste]. Lead time (weeks): [number]. Safety stock (units): [number]. Stock on hand: [number]. On order: [number]. Calculate the four-week moving average, lead time demand, reorder point and the position against it. Show each step's arithmetic. Do not change the safety stock. Flag any week marked as a promotion: [paste notes].
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Check the arithmetic yourself, using the worksheet.


## Reading the worksheet's input check

The replenishment worksheet includes an input-check column. It reads OK only when every sales week, the lead time, the safety stock, on-hand, on-order and order-cycle values are entered and none is negative, and the order cycle is above zero. A row that is INCOMPLETE or INVALID shows CHECK INPUTS and no order quantity. This protects you from the most common worksheet error: an order calculated from a blank cell treated as zero.

Zero sales are valid and must be entered as zero. If an item genuinely sold nothing for eight weeks, the worksheet will show no order (the target equals the reorder point, which equals the safety stock), and the item should be reviewed: is it seasonal, discontinued, or simply not displayed?

## Choosing the order cycle

The order cycle is how often you normally order from that supplier, in weeks. A longer cycle means larger, less frequent orders and more stock on the shelf; a shorter cycle means smaller, more frequent orders, more ordering work and possibly higher delivery costs. There is no universal right answer. Start with the cycle you actually use, record it per item in the worksheet, and review it when a supplier changes its delivery days or minimum order.


## Checking the average against what happened

Once a month, compare the average the worksheet used with the sales that followed. *Worked example (hypothetical):* the four-week average for an item was 12.5 a week. The next four weeks sold 13, 11, 14 and 12, which also average 12.5. The weekly differences were +0.5, −1.5, +1.5 and −0.5, an average miss of 1.0 unit a week. For a steady item, that is a good fit. If the misses for an item are large or always in the same direction, check whether a season, a promotion or a stock-out is distorting the average (Chapter 12), and adjust its safety stock or planning average with a recorded reason.

## Hypothetical example

*A hypothetical garden-supplies shop ("Green Spade", a fictional name) used the worksheet for its ten fastest-moving items. For three items, the reorder point was above the stock on hand, and the owner placed orders. For one item, a two-week promotion had inflated the sales history; the owner excluded the promotion weeks from the average and recorded the decision.*

## Checklist

- [ ] The moving average uses the last eight weeks, with the last four as the average base.
- [ ] Lead time and safety stock come from documented sources or the owner's decision.
- [ ] Promotion and closure weeks are flagged and handled consistently.
- [ ] One item is recalculated by hand before the worksheet is trusted.

## Common mistakes

- **Using sales history that includes a promotion without adjustment.**
- **Setting safety stock to zero for everything.**
- **Treating the reorder point as a target to overstock.**
