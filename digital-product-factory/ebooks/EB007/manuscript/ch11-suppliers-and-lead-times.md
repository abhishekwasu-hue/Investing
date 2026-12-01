# Chapter 11: Suppliers and Lead Times

Every replenishment calculation in this book depends on one number the shop does not control: the supplier's lead time. If the lead time in the worksheet is wrong, the reorder point is wrong, and the shop either runs out or carries too much stock. This chapter shows how to record lead times from evidence, judge suppliers consistently, and use that information when setting safety stock and order cycles.

## Lead time from records, not from promises

A supplier's stated lead time is a promise. The lead time that matters is the one you actually experience. For each order, record two dates: the date the order was sent and the date the goods arrived complete. The difference, in days, is the actual lead time for that order.

After several orders, you can see each supplier's typical lead time and how much it varies. Use the typical figure, converted to weeks, in the worksheet. If the figure varies widely, the safety stock needs more thought (below).

## How variation affects safety stock

Safety stock protects against two kinds of uncertainty: demand that is higher than average, and deliveries that arrive later than usual. A supplier whose deliveries are always on time needs less protection than one whose deliveries sometimes arrive a week late. This book does not prescribe a formula for safety stock; more advanced methods exist and need enough history and an agreed service level. A practical approach for a small shop:

1. Start with a safety stock the owner judges sensible, based on the item's importance.
2. Record stock-outs and the reason for each (demand spike, late delivery, counting error).
3. Increase the safety stock for items whose stock-outs are caused by late deliveries from a variable supplier; consider reducing it for items that never run out and rarely sell.

Record every change with its reason, so that the next review starts from evidence.

## A supplier scorecard

Review each main supplier once a quarter on the same criteria. A hypothetical scorecard:

| Criterion | How to measure | Supplier A | Supplier B |
|---|---|---|---|
| On-time delivery | Orders arriving by the expected date ÷ orders | 9 of 10 | 6 of 10 |
| Complete delivery | Orders arriving complete ÷ orders | 10 of 10 | 8 of 10 |
| Invoice accuracy | Invoices matching the order ÷ invoices | 10 of 10 | 9 of 10 |
| Typical lead time | Median days, order to complete delivery | 9 days | 16 days |
| Lead-time range | Shortest to longest | 7–11 days | 10–28 days |

*Hypothetical figures.* Supplier B is slower and less predictable. That does not mean dropping B, who may offer products nobody else does, but it does mean a longer lead time in the worksheet, more safety stock for B's important items, and a conversation with B about reliability.

## Talking to suppliers with evidence

Share the scorecard with a supplier when you discuss problems. Evidence ("six of the last ten orders arrived after the expected date") leads to better conversations than impressions. Ask about delivery days, cut-off times for orders, minimum order quantities and any planned changes, and record the answers in the supplier file.


## Converting lead times for the worksheet

The worksheet works in weeks; order logs usually record days. Convert using the days the supplier actually takes, not working days, unless your orders and deliveries only happen on working days. *Worked example (hypothetical):* a typical actual lead time of 16 days is 16 ÷ 7 = 2.29 weeks; enter 2.3, or round up to the next half week if you prefer a cautious figure. Record the rounding rule you use, so that every item is treated the same way.

## Hypothetical example

*A hypothetical stationery shop ran out of a popular notebook three times in a quarter. The worksheet used the supplier's stated lead time of one week. The order log showed actual lead times between nine and twenty days. The owner updated the worksheet to the typical actual lead time, increased the safety stock for the notebook, and discussed the delays with the supplier, who moved the shop to an earlier weekly delivery slot. Stock-outs for the item stopped in the following quarter by the shop's records. The details are invented for illustration.*

## Checklist

- [ ] Order and complete-delivery dates are recorded for every order.
- [ ] The worksheet uses typical actual lead times, reviewed quarterly.
- [ ] Safety stock changes are based on recorded stock-outs and their reasons.
- [ ] Each main supplier has a quarterly scorecard.
- [ ] Supplier conversations use the scorecard's evidence.

## Common mistakes

- **Using the supplier's promised lead time without checking it.**
- **Increasing safety stock everywhere after one stock-out.**
- **Dropping a supplier without considering what they uniquely supply.**
