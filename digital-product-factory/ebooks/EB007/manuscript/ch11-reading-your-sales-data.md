# Chapter 11: Reading Your Sales Data

Chapter 3 gave a four-step method for reorder points. The method is only as good as the sales numbers that go into it. Sales history is not the same thing as demand: a promotion inflates it, a stock-out hides it, and the calendar bends it. This chapter shows how to read a sales series before you use it, with three invented items and the arithmetic written out so that you can repeat it with your own numbers. All amounts and unit counts in this book's worked examples are invented; amounts have no currency symbol, so read them in your own currency.

## Sales are not demand

Demand is what customers would have bought. Sales are what they could buy. The two differ in three common ways:

- **Promotion weeks** sell more than a normal week because of the offer, not because the item became more popular.
- **Stock-out weeks** sell less than demand because the shelf was empty for part or all of the week.
- **Seasonal weeks** sell more or less because of the time of year, and the pattern repeats.

A reorder point built on the plain average of the last four weeks treats all three as normal. The fix is not a clever formula. It is a flag column next to the sales: every week that was a promotion, a stock-out or a closure is marked, and the average is built from the weeks that are not flagged.

## Three items, twelve weeks

Item A is steady. Item B had a promotion in weeks 9 and 10. Item C ran out of stock in weeks 6 and 7.

| Week | Item A | Item B | Item B note | Item C | Item C note |
|-----------------------------------------|-----------------------------:|-----------------------------:|-----------------------------|-----------------------------:|-----------------------------|
| 1 | 22 | 14 |  | 18 |  |
| 2 | 25 | 16 |  | 20 |  |
| 3 | 21 | 13 |  | 19 |  |
| 4 | 24 | 15 |  | 17 |  |
| 5 | 23 | 17 |  | 21 |  |
| 6 | 26 | 15 |  | 6 | out of stock |
| 7 | 22 | 14 |  | 0 | out of stock |
| 8 | 24 | 16 |  | 19 |  |
| 9 | 25 | 31 | promo | 20 |  |
| 10 | 23 | 30 | promo | 18 |  |
| 11 | 27 | 15 |  | 21 |  |
| 12 | 24 | 16 |  | 19 |  |

## Adjusting the average

| Item | Plain 4-week average (weeks 9-12) | Adjusted average | What was adjusted |
|-----------------------------------------|---------------------------------------------:|---------------------------------------------------:|----------------------------------------------------|
| A | 24.75 | 24.75 | Nothing: no flagged weeks |
| B | 23.00 | 15.25 | Weeks 9 and 10 left out (promotion); weeks 7, 8, 11, 12 used |
| C | 19.50 | 19.50 | Weeks 9-12 are clean; the stock-out was in weeks 6-7, so use of weeks 5-8 would understate |

Item B shows the cost of ignoring a flag. The plain four-week average is 23.00 units a week. The average that leaves out the two promotion weeks is 15.25. The plain figure is 7.75 units, or about 51%, higher. With a lead time of 2 weeks, the plain figure gives lead-time demand of 46.0 units and the adjusted figure gives 30.5. A shop that orders to the first number will carry the difference as extra stock until the next promotion.

Item C shows the opposite risk. Its stock-out weeks (6 and 7) sold 6 and 0 units. If those weeks are left in, the twelve-week average is 16.50; with them removed it is 19.20, a difference of 2.7 units a week. A four-week window of weeks 5 to 8 would give 11.50, which is well below the 19.20 of the clean weeks. The sales record cannot tell you what the item would have sold. It can only show that those weeks are unreliable, so they are left out and the reason is written down.

**Rules that keep the adjustment honest:**

1. Flag a week before you look at its number, using your own record of promotions, closures and stock-outs. Do not flag a week because the number looks odd.
2. If fewer than four clean weeks remain in the window, extend the window backwards rather than filling the gap with a guess.
3. Record every exclusion: item, week, reason, who decided.

## Median or mean?

The mean is the ordinary average. The median is the middle value when the weeks are sorted. For Item B over all twelve weeks, the mean is 17.67 and the median is 15.5. The two promotion weeks pull the mean up and barely move the median. A median is a quick check that a mean has been distorted by a few extreme weeks. It is not a replacement for flagging, because it also ignores real changes in demand.

## Testing a method on your own history

Before you trust a method, test how well it would have forecast weeks you already know. For each week, forecast it from the weeks before it, then compare with what happened. Two measures are enough:

- **Mean absolute error:** the average size of the errors, ignoring sign. It tells you how far off the forecasts typically are.
- **Bias:** the average of the errors with their signs. A positive bias means the forecasts ran low (actual above forecast) on average; a negative bias means they ran high.

Here Item A is forecast for weeks 9 to 12 with a four-week average and an eight-week average.

| Week | Actual | 4-week forecast | Error (actual minus forecast) | 8-week forecast | Error |
|-----------------------------------------|----------------------------------------:|---------------------------------------------------:|--------------------------------------------------------:|---------------------------------------------------:|-----------------------------------:|
| 9 | 25 | 23.75 | 1.25 | 23.38 | 1.63 |
| 10 | 23 | 24.25 | -1.25 | 23.75 | -0.75 |
| 11 | 27 | 23.50 | 3.50 | 23.50 | 3.50 |
| 12 | 24 | 24.75 | -0.75 | 24.25 | -0.25 |
| **Mean absolute error** |  |  |  **1.688** |  | **1.531** |
| **Bias (mean error)** |  |  | **0.688** |  | **1.031** |

The four-week average has a mean absolute error of 1.688 and a bias of 0.688. The eight-week average has an error of 1.531 and a bias of 1.031. Item A is steady, so the differences are small and four weeks is as good as eight. With only four test weeks, this comparison shows how the two windows behaved on this one item. It does not show that one window is better in general. Run the same test on your own fastest and slowest items before you choose.

## Seasonality

Some items sell on a yearly pattern. A seasonal index divides each month's sales by the average month. An index of 1.00 means an average month; 2.00 means twice the average.

| Month | Units | Index (month ÷ monthly average) |
|------------------------------------------------|-----------------------------------:|---------------------------------------------------:|
| Jan | 40 | 0.69 |
| Feb | 38 | 0.66 |
| Mar | 42 | 0.73 |
| Apr | 45 | 0.78 |
| May | 50 | 0.87 |
| Jun | 48 | 0.83 |
| Jul | 44 | 0.76 |
| Aug | 46 | 0.80 |
| Sep | 55 | 0.95 |
| Oct | 70 | 1.21 |
| Nov | 95 | 1.65 |
| Dec | 120 | 2.08 |

The monthly average is 57.75 units (693 units in the year). December has an index of 2.08 and February 0.66. A shop in November that planned December from the average of August to November (66.50 units) would plan 53.5 units too few for a month that, in this invented year, sold 80% above that average. The index is calculated from one year here, so it is a rough guide. Two or more years of history give a steadier index. For a new item, no index exists, and the honest approach is to order small, watch, and write down what happened.

## Using AI here

An AI tool can do the arithmetic in this chapter quickly, but the flags come from your records, not from the tool. Give it the flags, ask it to show each step, and recompute one item by hand.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are twelve weeks of unit sales for one item and a list of flagged weeks with the reason for each flag: [paste weeks, sales, flags]. Calculate (1) the average of the last four weeks that are not flagged and (2) the plain average of the last four weeks. Show each addition and division. Do not decide which figure to use and do not add any week that is not listed.
Return the answer as a short table, then one line per figure showing the arithmetic.
Check that every number you quote is in the input; mark anything else as NOT IN INPUT.
```

Check the result against your own calculation for at least one item.

## Hypothetical example

*A hypothetical home-and-gift shop ("Lantern Lane", a fictional name used through Part V) kept a promotion column in its sales sheet for the first time. When it rebuilt its reorder points with promotion weeks left out, three items showed lower averages than before and two showed no change. The owner recorded the three adjustments with their reasons and checked one by hand before changing the worksheet.*

## Checklist

- [ ] Every week has a flag column: promotion, stock-out, closure or none.
- [ ] Averages are built from unflagged weeks, and every exclusion has a reason on record.
- [ ] A method is tested on past weeks before it is trusted, using error and bias.
- [ ] Seasonal items are planned from an index or last year's same period, not from the last four weeks.
- [ ] One item is recalculated by hand each time the method changes.

## Common mistakes

- **Flagging weeks after seeing the number.**
- **Reading a stock-out week as low demand.**
- **Planning a seasonal peak from the average of the weeks just before it.**
- **Testing a forecasting method on four weeks and calling it proven.**
