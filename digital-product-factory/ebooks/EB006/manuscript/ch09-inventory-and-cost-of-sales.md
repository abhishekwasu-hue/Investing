# Chapter 9: Inventory and Cost of Sales

If your business sells goods, the stock on your shelves is an asset until it is sold, and only then does its cost become an expense. Getting this right is the difference between a profit figure you can rely on and one that rises and falls with the timing of purchases. This chapter explains cost of sales in plain terms, two common ways of costing stock, how to run and value a stock count, and a few measures of stock health. All examples are fictional and computed. Which costing methods are permitted for your accounts and your tax filings depends on your jurisdiction; your accountant decides, and AI tools do not.

## Why purchases are not the same as cost of sales

Suppose you buy 7,800 of materials in a month, but the goods you sold used up 8,450 of stock, the difference being drawn from what you held at the start. The cost that belongs to this month's sales is not what you bought, but what you used. The standard working is:

> Opening stock + purchases - closing stock = cost of sales

Applied to the fictional Meadowbrook Candles month used throughout this book:

| Cost of sales working | Amount |
|-----------------------------------------------|------------------------------:|
| Opening stock at cost | 9,000 |
| Add: purchases in the month | 7,800 |
| Stock available for sale | 16,800 |
| Less: closing stock from the count | (8,350) |
| **Cost of sales** | **8,450** |

Check: 9,000 + 7,800 = 16,800; 16,800 - 8,350 = 8,450. The closing stock figure comes from a count at cost, not from the purchase ledger. If the closing count is wrong by 500, cost of sales and profit are both wrong by 500 in opposite directions. That is why the count matters.

The entry is Debit Cost of sales 8,450, Credit Inventory 8,450. Together with the purchases already debited to Inventory, the inventory balance becomes 9,000 + 7,800 - 8,450 = 8,350, the counted amount.

## Two ways of costing stock

When stock is bought at different prices, a method decides which prices are attached to the units sold. Two methods are common in small businesses:

- **First in, first out (FIFO).** The oldest units are assumed to be sold first, so cost of sales uses the earliest prices and the stock left is valued at the latest prices.
- **Weighted average.** Each unit is given the average cost of all units available: total cost divided by total units.

A fictional example: 100 units of wax were bought at 8.00, then 150 at 8.40, and 180 units were used.

| Item | First in, first out | Weighted average |
|------------------------------------|------------------------------|-------------------------------------|
| Units bought | 250 (100 at 8.00, 150 at 8.40) | 250 (100 at 8.00, 150 at 8.40) |
| Total cost of units bought | 2,060.00 | 2,060.00 |
| Units sold | 180 | 180 |
| Cost per unit used | 100 at 8.00, then 80 at 8.40 | 8.24 (2,060.00 / 250) |
| **Cost of sales** | **1,472.00** | **1,483.20** |
| **Closing stock (70 units)** | **588.00** | **576.80** |
| Check: cost of sales plus closing stock | 2,060.00 | 2,060.00 |

Work through the FIFO column: the 100 units at 8.00 are used first (800.00), then 80 of the 150 at 8.40 (672.00), totalling 1,472.00. The 70 units left are all from the 8.40 batch: 70 x 8.40 = 588.00. For the average: (800.00 + 1,260.00) / 250 = 8.24. 180 x 8.24 = 1,483.20 and 70 x 8.24 = 576.80.

Two lessons follow. First, in both methods cost of sales plus closing stock equals the total cost of units bought (2,060.00), a check you can run on any stock schedule. Second, the methods differ by 11.20 in this example only because prices changed during the period; with stable prices they would agree. Pick the method with your accountant, apply it consistently, and write it into your procedures. Changing method is a decision for your accountant, not a setting to flip.

## What goes into the cost of stock

The cost of stock can be more than the price on the supplier's invoice. Depending on the rules you follow, it may include costs such as delivery to you. Whether a given cost is included, and which costs must be excluded, depends on the rules you follow; ask your accountant for a written list. Whatever the list, apply it the same way every month. A simple illustration: an item priced 100 on the invoice with 12 delivery charged by the carrier has a landed cost of 100 + 12 = 112, if delivery is to be included.

## The stock count

A count compares what the records say you have with what is physically there.

1. **Plan.** Pick a count date; stop or log movements during the count; assign two people for each area (one counts, one records).
2. **Count blind.** The counter does not see the book quantity first, to avoid anchoring on it.
3. **Record.** Write quantity, location and any damaged, expired or unsold items found.
4. **Compare.** Put the count beside the book quantity and compute differences.
5. **Investigate.** Recount differences above your limit; check recent deliveries, returns and unrecorded breakages.
6. **Adjust.** Enter the net variance with a reason, after the owner has reviewed.

A fictional comparison, with cost per unit shown:

| Item | Book qty | Counted | Difference | Cost each | Value of difference |
|-------------------------------|-----------------------:|---------------------------------:|--------------------------------------------:|-----------------------:|--------------------------------------------:|
| Soy wax 5 kg bag | 40 | 38 | -2 | 22.50 | (45.00) |
| Glass jar 200 ml | 600 | 612 | 12 | 0.85 | 10.20 |
| Cotton wick (pack of 50) | 30 | 30 | 0 | 4.20 | 0.00 |
| Gift box | 220 | 205 | -15 | 1.10 | (16.50) |
| **Net stock count variance** |  |  |  |  | **(51.30)** |

Check each line: -2 x 22.50 = -45.00; 12 x 0.85 = 10.20; -15 x 1.10 = -16.50; the total is -45.00 + 10.20 + 0.00 - 16.50 = -51.30. The net loss of 51.30 is entered as a stock variance; ask your accountant which account it belongs in. Note the pattern: the jars are over by 12 and the gift boxes are under by 15, which suggests that some boxes may have been counted as jars or that a delivery of jars was mis-booked. Look at the paperwork before accepting the net figure; two offsetting errors can hide a real problem.

## Damaged, expired and slow-moving stock

Stock can be worth less than it cost: damaged, out of date, or unlikely to sell at its normal price. Whether to reduce its recorded value, and by how much, is an accounting judgement for your accountant. Your job is to give them the facts: a list of the items, their quantity, their cost, their condition, the date of the last sale if known, and any price at which you have actually sold similar items. Do not remove items from the books because they look old; keep a record of what you decided and why.

## Measures of stock health

Three simple measures, each defined and computed the same way every month:

| Measure | Working | Result |
|------------------------------------------------|------------------------------------------|------------------------------:|
| Days of stock held | 8,350 / 8,450 x 30 | 29.6 days |
| Stock count variance as a share of closing stock | 51.30 / 8,350 | 0.6% |
| Reorder point for jars | 6 per day x 5 days lead time + 12 safety stock | 42 units |

The first number says how many days of sales the stock covers at this month's rate of use. The second is a quality measure of the count. The third is a decision aid: with a usage of 6 jars a day, a supplier lead time of 5 days and a safety stock of 12 jars, reorder when the stock falls to 42. Usage, lead time and safety stock come from your own records; the formula only combines them.

## Using AI with stock records

AI can lay out a count sheet, compute value differences and list the items with the largest differences. It must not decide to write stock off.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted data only.
For each row below (item, book quantity, counted quantity, cost each), calculate the difference in quantity and the difference in value (counted minus book, times cost each). Show each calculation. Give the net total. List the three items with the largest absolute value difference. Do not suggest write-offs or adjustments. Rows: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table, then the net total, in plain text.
```

Verify two rows by hand and the total with a calculator. If any line was altered, discard the output.

## Worked example

*A hypothetical soap maker ("Clear Water", a fictional name) valued its stock by taking the purchase total each month and counting no stock. Its monthly profit swung widely: months with large deliveries looked poor, months without them looked good. After counting stock at the month end and using opening stock plus purchases less closing stock, the cost of sales line followed sales, and the owner could compare months.*

## Checklist

- [ ] Cost of sales is opening stock plus purchases less closing stock, not purchases alone.
- [ ] A costing method is agreed with the accountant, written down and applied consistently.
- [ ] A count is done at least at each year end and, for important stock, more often.
- [ ] Count differences are investigated before they are adjusted.
- [ ] Damaged or slow-moving stock is listed for the accountant, not deleted.

## Common mistakes

- **Treating purchases as the cost of sales.**
- **Counting with the book figure in view.**
- **Writing off stock without a record of why.**
- **Changing the costing method without the accountant.**
