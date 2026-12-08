# Chapter 3: Demand and Replenishment Basics

Replenishment answers two questions: when to order, and how much. Small shops often answer by feel, which leads to stock-outs for popular items and overstock for slow ones. A basic calculation, using your own sales history, gives a defensible starting point. This chapter sets out the method, a worksheet you can check by hand, and the limits of simple forecasting.

## The method in four steps

1. **Average demand.** Take the last eight weeks of sales for each item and calculate the four-week moving average (the average of the last four weeks).
2. **Lead time demand.** Multiply average weekly demand by the supplier's lead time in weeks.
3. **Safety stock.** Add a buffer you set, in units, for variation. The owner decides the buffer; the calculation does not.
4. **Reorder point and quantity.** The reorder point is lead time demand plus safety stock. Order when stock on hand plus on order falls to that point, in the quantity you agree.

The worksheet in this package (EB007_replenishment_worksheet.xlsx) performs steps 1 to 4 with formulas. Order quantities are rounded up to whole units, because a fractional unit cannot be ordered. Recalculate one item by hand before using the worksheet.

The worksheet also calculates the quantity: an order-up-to level (the reorder point plus one order cycle of average demand) minus the position. Chapter 12 works this through for three items, including pack sizes and minimum orders, and Chapter 11 shows how to read the sales history before it goes into the average.

## An example calculation (hypothetical)

Suppose a shop sold these units in the last four weeks: 12, 15, 9 and 14. The moving average is (12 + 15 + 9 + 14) ÷ 4 = 12.5 units a week. With a supplier lead time of 2 weeks, lead time demand is 12.5 × 2 = 25 units. With a safety stock of 6 units, the reorder point is 31 units. If 28 units are on hand and none are on order, the item is below the reorder point and should be ordered.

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
