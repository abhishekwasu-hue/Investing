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

| SKU | Item | System | Count 1 | Count 2 (used) | Variance | Unit cost | Value of variance | Above 15? |
|-------------------------------------------------------|-----------------------------|----------------------------------------:|-----------------------------------:|----------------------------------------:|---------------------------------------------------:|-----------------------------:|---------------------------------------------------:|-----------------------------------|
| LL-101 | Soy candle, large | 118 | 118 | 118 | 0 | 9.50 | 0.00 | no |
| LL-210 | Cushion cover 45 cm | 76 | 73 | 73 | -3 | 6.80 | -20.40 | YES |
| LL-318 | Ceramic jug | 44 | 44 | 44 | 0 | 11.00 | 0.00 | no |
| LL-405 | Tea towel set | 210 | 205 | 205 | -5 | 3.60 | -18.00 | YES |
| LL-502 | Picture frame A5 | 38 | 40 | 40 | 2 | 5.20 | 10.40 | no |
| LL-610 | Throw blanket | 22 | 19 | 19 | -3 | 24.00 | -72.00 | YES |
| LL-611 | Wool rug small | 6 | 6 | 6 | 0 | 58.00 | 0.00 | no |
| LL-720 | Gift tag pack | 240 | 252 | 252 | 12 | 0.45 | 5.40 | no |
| LL-805 | Plant pot 15 cm | 57 | 57 | 57 | 0 | 3.90 | 0.00 | no |
| LL-901 | Wall clock | 9 | 8 | 8 | -1 | 19.00 | -19.00 | YES |
| LL-950 | Storage basket | 31 | 31 | 31 | 0 | 9.20 | 0.00 | no |
| LL-960 | Hook rail | 26 | 24 | 24 | -2 | 6.10 | -12.20 | no |

Check the cushion cover row: counted 73, system 76, variance −3, unit cost 6.80, value −3 × 6.80 = −20.40. The net variance for all twelve items is -125.80 (the total of the signed values). The gross variance is 157.40, which adds the values with signs removed. The two differ because surpluses and shortages cancel in the net figure. Use the gross variance when you want to know how accurate the records are, and the net variance to see the overall effect on stock value.

Stock at system quantity and cost is 4,896.50, so the gross variance is 3.21% of stock and the net variance is -2.57%. Five of the twelve items have no variance, a count accuracy of 41.7%. 4 items are above the threshold of 15.00 in absolute value and are investigated.

## Investigating a variance

For each flagged item, work through these checks in order, and stop when a cause is found:

1. **Counting error.** Recount.
2. **Unrecorded movement.** Sales at the till, online orders, phone orders, transfers, returns, supplier deliveries and write-offs in the period.
3. **Receiving.** Last deliveries against the delivery note.
4. **Location.** Is part of the stock in another place (back room, display, return bin)?
5. **Unknown.** If no cause is found after the checks, record "unknown". Unknown is an honest result.

Record the cause from a fixed list. In a different month, the investigations of 19 variances produced these causes. (The invented figures show the form of the record, not typical results.)

| Cause code | Variances | Value | Share of value |
|--------------------------------------------------------------|--------------------------------------------------------:|-----------------------------------:|-----------------------------------:|
| Counting error | 5 | 31.20 | 14.6% |
| Unrecorded sale | 4 | 44.70 | 20.9% |
| Supplier shortage | 2 | 52.00 | 24.3% |
| Damage not written off | 3 | 29.40 | 13.7% |
| Return not recorded | 2 | 18.60 | 8.7% |
| Unknown | 3 | 38.00 | 17.8% |
| **Total** | **19** | **213.90** | **100.0%** |

19 variances had a total value of 213.90. The largest share of value came from supplier shortages, but "unrecorded sale" is the most fixable because it comes from a routine that the shop controls. Three variances had no cause. That is a reason to review the process, not to guess a cause.

## Adjusting the system

Adjust the system quantity only after the cause is recorded, and have someone other than the counter approve any adjustment above the threshold. Record the old quantity, the new quantity, the value, the cause and the approver. Writing the system down to match the count without a cause hides the problem you are trying to find.

## Reading the trend

One count says little. Six months of gross variance as a percentage of stock shows whether the routines are working. These invented figures are for the counted items only.

| Month | Stock at cost (counted items) | Gross variance value | Gross variance as % of stock |
|------------------------------------------------|---------------------------------------------------:|---------------------------------------------------:|---------------------------------------------------:|
| Month 1 | 1,240.00 | 38.60 | 3.11% |
| Month 2 | 1,275.00 | 31.20 | 2.45% |
| Month 3 | 1,310.00 | 24.90 | 1.90% |
| Month 4 | 1,290.00 | 26.10 | 2.02% |
| Month 5 | 1,330.00 | 17.60 | 1.32% |
| Month 6 | 1,355.00 | 14.45 | 1.07% |

The first month (3.11%) includes the clean-up of years of unrecorded movements. The sixth month (1.07%) reflects controlled routines. Set a target only after several months, and set it from your own data. Compare each month with your own history, not with a figure from outside.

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
