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
From this count sheet (item, system quantity, counted quantity, unit cost), calculate each variance (counted minus system), the value of each variance (variance times unit cost), and the total. List items whose variance value, ignoring its sign, is above [threshold]: a shortage of −60 and a gain of +60 both count at a threshold of 50; a value exactly equal to the threshold does not. Do not assign a cause. Count sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Keeping shrinkage in proportion

Compare the total variance value with your stock value at cost each month. Do not set a fixed percentage target until you have several months of reliable counts; early figures reflect the cleaning-up of the records, not the true rate.


## The variance worksheet, worked through

The count-variance sheet in the workbook compares counted with system quantities and values the difference at unit cost. In this example the investigation threshold is 50, and the last column shows whether the value of the variance is above it:

| Item | System | Counted | Variance | Unit cost | Value | Above 50? |
|---|---|---|---|---|---|---|
| HM-101 | 20 | 19 | −1 | 12.50 | −12.50 | No |
| HM-205 | 8 | 8 | 0 | 4.00 | 0.00 | No |
| HM-310 | 40 | 36 | −4 | 6.00 | −24.00 | No |
| **Total** | | | | | **−36.50** | |

The worksheet compares the absolute value of each variance with the threshold, so shortages and gains are treated alike and do not cancel each other out. *Examples checked in the worksheet:* a count of 15 against a system quantity of 20 at 12.50 gives −62.50, which is flagged at a threshold of 50; a count of 25 gives +62.50, also flagged; at a threshold of exactly 62.50, neither is flagged, because the rule is 'above' the threshold.

*Synthetic data from the workbook.* No single line exceeds the threshold, so no line needs a formal investigation, but the total is still recorded. If the same item shows a shortfall in several counts, investigate it even if each shortfall is below the threshold.

## A cycle-count schedule

Count high-value and fast-moving items more often. A simple schedule: items in the top sales group (Chapter 14) every month; the middle group every quarter; the rest twice a year. Spread the counts across weeks so that each count takes no more than about thirty minutes.


## Where shrinkage comes from

Count differences have several possible causes, each with a different fix:

| Cause | Typical sign | Where to look |
|---|---|---|
| Receiving errors | Shortfalls soon after deliveries | Receiving log (Chapter 4) |
| Till errors | Items sold under the wrong code | Daily close unusual-sales check (Chapter 13) |
| Unrecorded movements | Samples, damages, staff use | Movement records; closing checklist |
| Returns not restocked or restocked twice | Gains or losses on returned items | Return records and grading (Chapter 8) |
| Theft | Repeated shortfalls on small, valuable items | Display position, access, counting frequency |

Investigate the process causes first: they can be checked from your own records, and fixing them improves every later count.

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
