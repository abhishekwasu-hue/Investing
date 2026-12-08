# Chapter 14: Running a Count Day

Chapter 5 explained cycle counts and variance in a few lines. This chapter is the working procedure: how to prepare, count, recount, value the differences, find the cause and decide what the system should say afterwards. It uses one invented count of twelve items, a six-month view of how the numbers move, and a table of causes.

## Before the count

1. **Freeze or log movements.** Stop receiving stock on the count area, or log every sale and receipt that happens during the count with its time, so the count can be matched to the system at one moment.
2. **Print the sheet without the system quantity.** A counter who sees the expected number tends to confirm it. A "blind" count sheet lists SKU, description and location, with a blank for the count.
3. **Tidy first.** Clear returns awaiting grading, damaged stock and display items into labelled areas, so each is counted once and in the right place.
4. **Assign counters.** The person who receives stock or updates the system should not be the only person who counts it.

## Counting

- Count in units, not boxes, unless the box quantity is fixed and written on the sheet.
- For items above your value threshold, a second person counts again without seeing the first number. If the two counts differ, count a third time and write all three.
- Write the count on the sheet in ink, and cross out errors with one line and initials. A sheet with erased figures is not evidence.

## The sheet, valued

After the count, add the system quantity and unit cost. Variance is counted minus system. The value is variance times cost. The threshold in this example is 15.00.

{{T:ch14_sheet}}

Check the cushion cover row: counted 73, system 76, variance −3, unit cost 6.80, value −3 × 6.80 = −20.40. The net variance for all twelve items is {{c_net}} (the total of the signed values). The gross variance is {{c_gross}}, which adds the values with signs removed. The two differ because surpluses and shortages cancel in the net figure. Use the gross variance when you want to know how accurate the records are, and the net variance to see the overall effect on stock value.

Stock at system quantity and cost is {{c_stock}}, so the gross variance is {{c_pct}}% of stock and the net variance is {{c_netpct}}%. Five of the twelve items have no variance, a count accuracy of {{c_acc}}%. {{c_flag}} items are above the threshold of 15.00 in absolute value and are investigated.

## Investigating a variance

For each flagged item, work through these checks in order, and stop when a cause is found:

1. **Counting error.** Recount.
2. **Unrecorded movement.** Sales at the till, online orders, phone orders, transfers, returns, supplier deliveries and write-offs in the period.
3. **Receiving.** Last deliveries against the delivery note.
4. **Location.** Is part of the stock in another place (back room, display, return bin)?
5. **Unknown.** If no cause is found after the checks, record "unknown". Unknown is an honest result.

Record the cause from a fixed list. In a different month, the investigations of 19 variances produced these causes. (The invented figures show the form of the record, not typical results.)

{{T:ch14_cause}}

{{ca_n}} variances had a total value of {{ca_v}}. The largest share of value came from supplier shortages, but "unrecorded sale" is the most fixable because it comes from a routine that the shop controls. Three variances had no cause. That is a reason to review the process, not to guess a cause.

## Adjusting the system

Adjust the system quantity only after the cause is recorded, and have someone other than the counter approve any adjustment above the threshold. Record the old quantity, the new quantity, the value, the cause and the approver. Writing the system down to match the count without a cause hides the problem you are trying to find.

## Reading the trend

One count says little. Six months of gross variance as a percentage of stock shows whether the routines are working. These invented figures are for the counted items only.

{{T:ch14_trend}}

The first month ({{tr_first}}%) includes the clean-up of years of unrecorded movements. The sixth month ({{tr_last}}%) reflects controlled routines. Set a target only after several months, and set it from your own data. Compare each month with your own history, not with a figure from outside.

## Using AI here

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this count sheet (SKU, system quantity, count 1, count 2, unit cost), use count 2 where it exists, calculate each variance and its value, the net total, the gross total (ignoring signs), the stock value at system quantity and cost, and the gross variance as a percentage of stock value. List SKUs whose absolute variance value is above [threshold]. Do not assign a cause. Count sheet: [paste]
Return one table and then the totals, with the arithmetic for three rows.
Verify that no SKU is missing or duplicated; mark anything you cannot match to the input as NOT IN INPUT.
```

## Hypothetical example

*A hypothetical shop ("Lantern Lane") changed from showing counters the system quantity to a blind sheet. In the next count, the number of items with a variance rose, because some earlier counts had simply confirmed the system. The owner kept the blind sheet and recorded that the first rise was caused by the method, not by new losses.*

## Checklist

- [ ] The count sheet is blind, and counters are not the only people who update stock.
- [ ] Items above the value threshold are counted twice, with a third count if they differ.
- [ ] Variances are valued, and both net and gross totals are shown.
- [ ] Causes come from a fixed list, including "unknown".
- [ ] System adjustments are approved and logged with old and new quantity.

## Common mistakes

- **Showing the system quantity to the counter.**
- **Reading a falling net variance as better control when surpluses are cancelling shortages.**
- **Writing a cause because the form needs one.**
- **Comparing your percentage with a figure from outside without the same method.**
