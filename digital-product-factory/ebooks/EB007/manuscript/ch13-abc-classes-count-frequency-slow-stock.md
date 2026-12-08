# Chapter 13: ABC Classes, Count Frequency and Slow Stock

A small shop cannot give every product the same attention. A shelf of 20 products already has more routines than one person can do each week. ABC classification is a way to decide where the attention goes: the items that carry most of the value get the closest control, and the long tail of cheap items gets the simplest. This chapter builds the classes from twenty invented products, turns them into a count schedule, and then looks at the opposite end: stock that is not moving.

## What ABC classification is

ABC analysis sorts items by their share of annual value and groups them. A items get very tight control and accurate records, B items less control, C items the simplest controls. There are no fixed thresholds. The percentages used in textbooks are examples, and the right split depends on your range and your aims. This book uses one explicit example rule so that every step can be checked:

- Rank items by annual cost value (units sold in a year times unit cost).
- Add up the share of the total as you go down the list.
- An item is **A** if the cumulative share before it is under 70%, **B** if under 90%, and **C** otherwise.

You may choose other cut-offs. Write them down and use them every time, so that class changes mean the item changed, not the rule.

## Twenty products ranked

Annual units and unit costs are invented. The annual cost value of all twenty items is 56,603.50.

| SKU | Item | Units a year | Unit cost | Annual value | Cumulative % | Class |
|-------------------------------------------------------|------------------------------|-----------------------------------:|-----------------------------:|----------------------------------------:|-------------------------------------------------------------:|-----------------------------------|
| LL-210 | Cushion cover 45 cm | 1215 | 6.80 | 8,262.00 | 14.6 | A |
| LL-405 | Tea towel set | 2275 | 3.60 | 8,190.00 | 29.1 | A |
| LL-101 | Soy candle, large | 620 | 9.50 | 5,890.00 | 39.5 | A |
| LL-318 | Ceramic jug | 520 | 11.00 | 5,720.00 | 49.6 | A |
| LL-319 | Ceramic mug | 1480 | 2.90 | 4,292.00 | 57.2 | A |
| LL-610 | Throw blanket | 160 | 24.00 | 3,840.00 | 63.9 | A |
| LL-211 | Cushion cover 60 cm | 340 | 9.40 | 3,196.00 | 69.6 | A |
| LL-102 | Soy candle, small | 900 | 3.20 | 2,880.00 | 74.7 | A |
| LL-950 | Storage basket | 230 | 9.20 | 2,116.00 | 78.4 | B |
| LL-611 | Wool rug small | 34 | 58.00 | 1,972.00 | 81.9 | B |
| LL-410 | Oven glove | 410 | 4.10 | 1,681.00 | 84.9 | B |
| LL-503 | Picture frame A4 | 190 | 7.80 | 1,482.00 | 87.5 | B |
| LL-502 | Picture frame A5 | 260 | 5.20 | 1,352.00 | 89.9 | B |
| LL-901 | Wall clock | 64 | 19.00 | 1,216.00 | 92.0 | B |
| LL-805 | Plant pot 15 cm | 300 | 3.90 | 1,170.00 | 94.1 | C |
| LL-806 | Plant pot 25 cm | 120 | 8.50 | 1,020.00 | 95.9 | C |
| LL-960 | Hook rail | 140 | 6.10 | 854.00 | 97.4 | C |
| LL-721 | Wrapping paper roll | 560 | 1.30 | 728.00 | 98.7 | C |
| LL-720 | Gift tag pack | 1100 | 0.45 | 495.00 | 99.6 | C |
| LL-902 | Door stop | 75 | 3.30 | 247.50 | 100.0 | C |

Check the first rows by hand. The cushion cover sells 1,215 units at a cost of 6.80, so its annual cost value is 1,215 × 6.80 = 8,262.00. The tea towel set is 2,275 × 3.60 = 8,190.00. Together they are the first two rows. The class column follows the rule: the first item starts at 0% and is A; an item whose cumulative share before it is still under 70% is A even if it ends above 70%.

| Class | Items | Share of items | Share of annual cost value |
|------------------------------------------------|-----------------------------------:|-----------------------------------:|----------------------------------------:|
| A | 8 | 40% | 74.7% |
| B | 6 | 30% | 17.3% |
| C | 6 | 30% | 8.0% |

In this list 8 of 20 items are class A and hold 74.7% of annual cost value. The 6 B items hold 17.3% and the 6 C items hold 8.0%. In this invented list a minority of items carries most of the value. Your own range may look quite different, so do not expect your data to match this table.

One limit: ranking by cost value ignores how much a stock-out of a cheap item annoys customers, how fast an item spoils or dates, and how easily it is stolen. The owner may move an item up a class for any of those reasons. Record the reason.

## Turning classes into a count schedule

Chapter 5 introduced cycle counts. ABC classes decide how often each item is counted. One example schedule:

| Class | Counted how often (example) | Counts a year per item | Items | Item-counts a year |
|------------------------------------------------|--------------------------------------------------------|----------------------------------------:|-----------------------------------:|-------------------------------------------------------------------:|
| A | Every 4 weeks | 13 | 8 | 104 |
| B | Every 13 weeks | 4 | 6 | 24 |
| C | Every 26 weeks | 2 | 6 | 12 |
| **Total** |  |  | 20 | **140** |

The schedule needs 140 item-counts a year, about 2.7 a week. If every item were counted four times a year with no classes, it would need 80 item-counts. The classed schedule needs more counts in total, so check that you have the time; if not, lengthen the intervals for the B and C items. It spends the counts where the value is. Each shop picks its own frequencies; start with a schedule you can actually keep, and change it when the variance records show which items move.

Add a trigger to the schedule. Recount an item out of turn when it has had a stock-out or oversell that the system did not predict, when a delivery was short, or when a variance above the threshold was found.

## Slow and dead stock

Stock that does not sell ties up money and shelf space. A simple measure is **weeks of cover**: stock on hand divided by average weekly sales. Average weekly sales is the units sold in the last 52 weeks divided by 52.

| SKU | Item | On hand | Avg weekly sales (annual ÷ 52) | Weeks of cover | Stock at cost |
|-------------------------------------------------------|-----------------------------|-----------------------------:|---------------------------------------------:|-----------------------------------:|-----------------------------------:|
| LL-611 | Wool rug small | 22 | 0.65 | 33.6 | 1,276.00 |
| LL-901 | Wall clock | 31 | 1.23 | 25.2 | 589.00 |
| LL-806 | Plant pot 25 cm | 58 | 2.31 | 25.1 | 493.00 |
| LL-319 | Ceramic mug | 310 | 28.46 | 10.9 | 899.00 |
| LL-960 | Hook rail | 95 | 2.69 | 35.3 | 579.50 |

The wool rug has 33.6 weeks of cover. The ceramic mug has 10.9. The five items shown carry 3,836.50 of stock at cost. Weeks of cover is a screening tool. A rug that sells 34 a year may be a healthy item for a small shop; a wall clock with 31 on hand and 64 sold a year may be one that is overstocked. Weeks of cover tells you which items to look at, and you decide what to do.

A written rule for slow stock can use two checks: weeks of cover above a number you set, and no sale in a number of weeks you set. Items that fail both go on a review list. For each item on the list the owner chooses one action and records it: hold, reduce the next order to zero, move to a better position, bundle, or plan a markdown (Chapter 16).

## Using AI here

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this list (SKU, units sold in the last 52 weeks, unit cost) calculate annual cost value for each item (units times unit cost), rank from highest to lowest, show the cumulative percentage of the total, and assign class A, B or C using this rule: A if the cumulative share before the item is under [A cut-off] percent, B if under [B cut-off] percent, otherwise C. List: [paste]
Return a table with one row per SKU and the columns SKU, annual value, share, cumulative share, class. Show the arithmetic for the first three rows.
Check that the total equals the sum of the rows and mark anything you cannot compute as NOT IN INPUT.
```

## Hypothetical example

*A hypothetical shop ("Lantern Lane") had counted every product once a year. After it ranked its range, it counted the top-class items every four weeks and the long tail twice a year. The first review showed two class A items with repeated variances, both from the same cause (unrecorded phone orders), which a once-a-year count had never revealed.*

## Checklist

- [ ] Items are ranked by annual cost value with a written cut-off rule.
- [ ] A count schedule matches each class, with triggers for out-of-turn counts.
- [ ] Weeks of cover is calculated for slow items, with a written review rule.
- [ ] Any manual change of class has a recorded reason.

## Common mistakes

- **Treating the textbook percentages as rules.**
- **Counting only class A and never touching the rest.**
- **Marking down slow stock without checking its cost first.**
- **Re-ranking with changed cut-offs and reading the change as news.**
