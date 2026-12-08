# Chapter 5: Stock Counts and Shrinkage

Stock counts show whether the stock you think you have is the stock you have. The difference, called shrinkage or variance, comes from damage, theft, counting error, unrecorded sales and supplier short deliveries. Counts are costly to do well, so automation should focus on finding the variances worth investigating and on keeping the count record reliable.

## Cycle counting instead of one big count

A cycle count counts a small group of items each week, rotating through the range, so every item is counted several times a year and the shop never closes for a full stocktake. Choose the groups by value and by variance history: high-value items and items with frequent variances are counted more often.

## Calculating the variance

For each counted item:

- **Expected** = system quantity.
- **Counted** = physical count (counted twice for items above your value threshold).
- **Variance** = counted minus expected.
- **Value of variance** = variance times unit cost.

The arithmetic is simple and should be checked by hand for the first few counts. The worksheet in this package includes a variance sheet with these formulas.

## Investigating variances

Set a threshold, in value, above which every variance is investigated. Investigation means checking the sales records, deliveries and returns for the period, and recounting if needed. Record the cause in one of a fixed list: counting error, unrecorded sale, supplier shortage, damage, return not recorded, other, unknown.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this count sheet (item, system quantity, counted quantity, unit cost), calculate each variance (counted minus system), the value of each variance (variance times unit cost), and the total. List items with a value above [threshold]. Do not assign a cause. Count sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Keeping shrinkage in proportion

Compare the total variance value with your stock value at cost each month. Do not set a fixed percentage target until you have several months of reliable counts; early figures reflect the cleaning-up of the records, not the true rate.

Chapter 13 shows how to rank items into classes and set count frequencies, and Chapter 14 is the working procedure for a count day, with a valued example.

## Hypothetical example

*A hypothetical gift shop ("Ribbon Row", a fictional name) moved from one annual count to weekly cycle counts of about one-fifth of its range. In the first two months, most variances were under the threshold. Three variances above the threshold were investigated: two were unrecorded sales from a phone order and one was a supplier short delivery. The shop's process for phone orders was changed to record the sale at the time.*

## Checklist

- [ ] Cycle counting is scheduled with item groups.
- [ ] Variances are calculated by formula and checked by hand for the first counts.
- [ ] A threshold triggers investigation.
- [ ] Causes are recorded from a fixed list.

## Common mistakes

- **Adjusting the system to match the count without a cause.**
- **Setting shrinkage targets from the first few counts.**
- **Counting only fast-moving items.**
