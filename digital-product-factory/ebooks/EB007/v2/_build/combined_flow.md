# About this edition

This guide is for owners and managers of small shops, including physical stores, online shops and businesses selling through marketplaces. It shows which retail operations tasks can be automated with AI-assisted tools, which must keep a person's approval, and how to check each result by hand.

The focus is operations: product data, stock counts, replenishment, purchase orders, returns, pricing guardrails and omnichannel stock. Single-task recipes are in *100 Practical AI Workflows for Business*, and general business operations are in *AI for Small Business Owners*, Chapter 10. This book is about retail-specific routines and the controls that make automation safe. Later chapters cover suppliers and lead times, seasonal and promotional demand, the till and daily close, ABC analysis and slow movers, the measures that show whether the routines work, selling on marketplaces, merchandising and shelf space, shop staff routines, planning the retail year, and range reviews.

**How to use it.** Map your current routines in Chapter 1, fix your product data (Chapter 2), then add one automation at a time using the rollout in Chapter 10.

## How to read the colour system

::: {.objectives}
::: {.box-title}
Learning objectives
:::

Gold: what you will be able to do by the end of the chapter.
:::

::: {.takeaway}
::: {.box-title}
Key takeaways
:::

Green: the points to keep, and practical examples.
:::

::: {.prompt}
::: {.box-title}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked untested unless a test record is given.
:::

::: {.warning}
::: {.box-title}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## Testing status of this edition

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results as you test them: the prompt, the date, the tool, the result and any corrections are enough.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

General educational guidance. Consumer-protection, pricing, product-safety, labelling, data-protection and marketplace rules differ by country and platform and change over time. Check the rules that apply to your products and market before automating any price or customer communication.

*Author: Sharayu Gaigole.*


# Chapter 1: Mapping Your Retail Routines

::: {.part-royal}
::: {.chapter-open}

::: {.chapter-tag}
PART I · CHAPTER 1
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Map every retail routine with frequency, owner and risk.
- Score routines for automation.
- Keep approval gates on high-risk routines.
:::

:::

Retail is a set of repeating routines: receiving stock, pricing, selling, counting, ordering, handling returns and answering customers. Most small shops run these routines from memory, which works until staff change or volume grows. Automation should start with a map of these routines, because the map shows which steps are repetitive enough to automate and which carry risk that needs a person.

## The routine map

For each routine, record one line in a table:

| Routine | How often | Owner | Tools | Time | Main error | Risk |
|---|---|---|---|---|---|---|
| Receive delivery | Weekly | Stock lead | Paper note, sheet | 45 min | Quantity mismatch | Low |
| Update prices | Monthly | Owner | Price list, till | 60 min | Old price on shelf | High |
| Reorder | Weekly | Owner | Stock sheet, email | 30 min | Stock-out | High |
| Count stock | Monthly | Stock lead | Count sheet | 4 h | Counting error | Medium |
| Handle returns | Daily | Any staff | Till, return note | 5 min each | Refund error | High |

*Time* is the time per cycle; *risk* is the risk if the routine goes wrong.

Fill the table with your own figures. The time column should come from a timer over at least two cycles, not from memory.

## What to automate first

Score each routine on four criteria from 1 to 3:

1. **Repetition:** how often the same steps happen.
2. **Structure:** whether inputs and outputs are predictable.
3. **Error cost:** what a mistake costs in money or customer trust (score 3 when a mistake is cheap and caught quickly, 1 when it is costly).
4. **Data readiness:** whether the data needed exists in one place.

Automate first where the total is highest: repetition and structure are high and a mistake is cheap. Routines with high error cost (pricing, refunds) keep an approval gate even when AI assists.

## Three kinds of task

- **Draft and check tasks:** the tool drafts; a person checks and sends (order emails, replies, descriptions).
- **Calculate and flag tasks:** the tool calculates from data you supply and flags exceptions (reorder points, count variances).
- **Decide tasks:** a person decides; the tool may only summarise options (prices, clearance, supplier choice).


## A routine map, filled in

The routine map lists every recurring operations task with its frequency, time and owner. The example below is hypothetical, for a small homeware shop with one physical store and an online shop.

| Routine | How often | Time | Owner | Kind of task | Automate? |
|---|---|---|---|---|---|
| Update stock after deliveries | Twice a week | 45 min | Assistant | Rule-based data entry | Yes, from the delivery note |
| Check reorder levels | Weekly | 60 min | Owner | Calculation | Yes, worksheet flags |
| Draft supplier orders | Weekly | 40 min | Owner | Drafting | Draft only; owner approves |
| Count a section of stock | Weekly | 30 min | Assistant | Physical check | No; record and compare only |
| Update online stock | Daily | 20 min | Assistant | Data sync | Yes, if one stock source (Chapter 7) |
| Change prices | As needed | 15 min | Owner | Decision | No; record and check only (Chapter 6) |
| Process returns | Daily | 20 min | Assistant | Rule-based with judgement | Partly; grading stays with a person |
| Reply to stock questions | Daily | 30 min | Assistant | Drafting | Draft from the stock record |

*Hypothetical map.* The last column applies the three kinds of task in this chapter: rule-based tasks are candidates; decisions are not; physical checks stay with people, with the tool helping only to record and compare.

## Scoring candidates

For a quick ranking, score three questions from 1 to 3, in the same direction as above: how often the task runs, how long it takes, and how cheap an error would be (3 when a mistake is cheap and caught quickly). Start with the highest total. In the example, "update stock after deliveries" and "check reorder levels" score highest: frequent, time-consuming, and errors are caught at the next count. Price changes score 1 on error cost, because a wrong price is costly, which is why they stay manual.


## Measuring the time actually saved

Before automating a routine, record how long it takes for two weeks. After the change, record the time again, and record the new checking time separately. Net time saved = time before − (time after + checking time). If the net figure is not positive after a month, change or stop the automation. Record the figures in the automation register (Chapter 10), so that the decision rests on evidence rather than impressions.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical independent homeware shop ("Hearth & Home", a fictional name) mapped eight routines. Replenishment and count variance were scored as high-repetition and well-structured, so they were automated first. Price changes scored 1 on error cost, because a wrong price is costly, so they stayed manual with an approval step. The owner's timer showed that counting took four hours a month before the change; that figure is kept in the automation register (Chapter 10) for the later comparison.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every routine in the shop is listed with owner and frequency.
- [ ] Times are measured over at least two cycles.
- [ ] Each routine has a score on the four criteria.
- [ ] High error-cost routines have an approval gate written in.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Automating the most visible routine rather than the most repetitive.**
- **Scoring from memory without timing the routine.**
- **No approval gate for prices or refunds.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Measure routine time over two cycles, not from memory.
- Automate repetitive, well-structured, low-error-cost routines first.
- Prices and refunds keep an approval gate.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Map eight routines in your shop with time and risk, and score each on the four criteria.
:::
:::
:::


# Chapter 2: Product Data Quality

::: {.part-royal}
::: {.chapter-open}

::: {.chapter-tag}
PART I · CHAPTER 2
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write a product data standard.
- Find inconsistencies without changing them.
- Log every change with old and new values.
:::

:::

Every retail automation depends on product data: SKUs, names, sizes, colours, prices, costs, suppliers and stock locations. If the data is inconsistent, automated replenishment, listings and reports are inconsistent too. Data quality work is the first and least glamorous step, and AI tools are useful here, because they can find inconsistencies quickly, as long as a person approves every change.

## The product data standard

Write one standard for each product record. A simple version has these fields, each with a rule:

| Field | Rule |
|---|---|
| SKU | Unique; never reused after a product is discontinued |
| Name | Follows the naming pattern: type, attribute, size (for example, "Shelf, oak, 80 cm") |
| Attributes | Colour, size and material from fixed lists |
| Cost price | The supplier price excluding tax, dated |
| Selling price | The current price, dated, matching the price list |
| Supplier | One named primary supplier, with supplier code |
| Stock location | Shop floor, back room, online warehouse |
| Status | Active, seasonal, discontinued |

## Finding inconsistencies

Export the product list and check for:

- duplicate SKUs or near-duplicate names;
- missing attributes;
- prices that differ between the price list and the shelf label;
- costs that changed without a dated record;
- discontinued items still shown as active.

AI can help find these by comparing rows against the rules. The output is a list for review, not a set of changes.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are product records (CSV below) and the product data standard. For each record, list each breach of the standard by row number and field, with the rule breached. Do not correct any value. List possible duplicates as pairs of row numbers with the reason. Standard: [paste]. Records: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Changing data safely

Make changes in a copy of the product list. Record each change with the old value, the new value, the date, the person who approved it, and the reason. Import the changed file only after a sample of ten records has been checked against the source documents (supplier invoice, price list).


## A product data standard, filled in

Every item record should have the same fields, filled the same way. A hypothetical standard for a small shop:

| Field | Rule | Example |
|---|---|---|
| Item code | Unique; letters and numbers only; never reused | HM-101 |
| Name | Type, key attributes, size; no abbreviations | Cushion cover, linen, sage, 45 cm |
| Unit | The unit you sell and count in | Each |
| Supplier and supplier code | As on the supplier's invoice | Supplier code LC45-SG |
| Cost | Latest invoice cost per unit, with date | 12.50 (date) |
| Price | Current price, from the price change record (Chapter 6) | 29.00 |
| Category | From the fixed category list | Soft furnishings |
| Barcode | As printed on the item, if any | — |
| Status | Active, discontinued or seasonal | Active |

*Hypothetical standard.* Write the rule for each field, not just its name. The rule is what lets a person or a tool find inconsistencies.

## A data clean-up, worked

Take an export of all items and check each field against its rule. Typical findings: the same item entered twice with different names ("Cushion 45 sage" and "Cushion cover, linen, sage, 45 cm"); costs not updated after a supplier price rise; discontinued items still marked active. An AI tool can list possible duplicates and fields that break a rule; a person confirms each change. Fix the data in small batches, and keep the export from before the clean-up so that any mistake can be reversed.


## Drafting descriptions from the record

AI tools can draft product descriptions quickly, but a description is a set of claims about the product. Draft only from the product record and the supplier's documents, and check the draft line by line. A simple rule: every fact in the description (material, size, care, origin, safety) must match a field in the record or a line in the supplier's specification. Anything else is removed or marked for the owner to confirm. Keep the approved description in the product record, so that every channel uses the same text.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical stationery shop ("Paper Lantern", a fictional name) found 41 products with prices that differed between the till and the price list. The owner checked each one against the dated price change record, corrected 36 entries, and recorded the five others as queries for her own decision, because they had no dated record. After the import, a sample of ten products matched the price list.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The product data standard is written and used.
- [ ] Inconsistencies are listed for review, not changed automatically.
- [ ] Changes are logged with old value, new value, date and approver.
- [ ] A sample of records is checked against source documents before import.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Automated bulk edits without a copy and a sample check.**
- **Reusing SKUs.**
- **Prices with no date.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Work on a copy and sample ten records before import.
- Reused SKUs cause errors across channels.
- Prices need a date.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Check twenty synthetic product records against the standard and list each breach by row and field.
:::
:::
:::


# Chapter 3: Demand and Replenishment Basics

::: {.part-royal}
::: {.chapter-open}

::: {.chapter-tag}
PART I · CHAPTER 3
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Calculate a four-week moving average and reorder point.
- Handle promotion weeks consistently.
- Recalculate one item by hand.
:::

:::

Replenishment answers two questions: when to order, and how much. Small shops often answer by feel, which leads to stock-outs for popular items and overstock for slow ones. A basic calculation, using your own sales history, gives a defensible starting point. This chapter sets out the method, a worksheet you can check by hand, and the limits of simple forecasting.

## The method in five steps

1. **Average demand.** Take the last eight weeks of sales for each item and calculate the four-week moving average (the average of the last four weeks).
2. **Lead time demand.** Multiply average weekly demand by the supplier's lead time in weeks.
3. **Safety stock.** Add a buffer you set, in units, for variation. The owner decides the buffer; the calculation does not.
4. **Reorder point (the trigger).** The reorder point is lead time demand plus safety stock. An order is considered when stock on hand plus on order (the position) is at or below that point.
5. **Order-up-to level and quantity.** The target is the reorder point plus average weekly demand × your order cycle in weeks (how often you normally order). The order quantity is the target minus the position, rounded up to whole units. No minimum order quantity is added by the worksheet; a supplier's own minimum is checked at approval (Chapter 4).

The worksheet in this package (EB007_replenishment_worksheet.xlsx) performs these steps with formulas, and an input-check column refuses rows with missing or negative values. Recalculate one item by hand before using the worksheet. Appendix A explains the rule, the formulas and their boundaries.

## An example calculation (hypothetical)

Suppose a shop sold these units in the last four weeks: 12, 15, 9 and 14. The moving average is (12 + 15 + 9 + 14) ÷ 4 = 12.5 units a week. With a supplier lead time of 2 weeks, lead time demand is 12.5 × 2 = 25 units. With a safety stock of 6 units, the reorder point is 31 units. If 28 units are on hand and none are on order, the position (28) is below the reorder point and an order is raised. With an order cycle of one week, the target is 31 + 12.5 × 1 = 43.5 units, so the order quantity is 43.5 − 28 = 15.5, rounded up to 16 units.

## Why simple methods have limits

A moving average reacts slowly to change and cannot see promotions, weather, seasonality or a new competitor. Use it to set a baseline and to flag items for review. For seasonal lines, compare with the same period last year, and record the reason for any unusual week (a promotion, a closure) so that it is not treated as normal demand.

## Prompt: Explain a reorder flag



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
For item [name], here are the last eight weeks of sales (listed): [paste]. Lead time (weeks): [number]. Safety stock (units): [number]. Stock on hand: [number]. On order: [number]. Calculate the four-week moving average, lead time demand, reorder point and the position against it. Show each step's arithmetic. Do not change the safety stock. Flag any week marked as a promotion: [paste notes].
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


Check the arithmetic yourself, using the worksheet.


## Reading the worksheet's input check

The replenishment worksheet includes an input-check column. It reads OK only when every sales week, the lead time, the safety stock, on-hand, on-order and order-cycle values are entered and none is negative, and the order cycle is above zero. A row that is INCOMPLETE or INVALID shows CHECK INPUTS and no order quantity. This protects you from the most common worksheet error: an order calculated from a blank cell treated as zero.

Zero sales are valid and must be entered as zero. If an item genuinely sold nothing for eight weeks, the worksheet will show no order (the target equals the reorder point, which equals the safety stock), and the item should be reviewed: is it seasonal, discontinued, or simply not displayed?

## Choosing the order cycle

The order cycle is how often you normally order from that supplier, in weeks. A longer cycle means larger, less frequent orders and more stock on the shelf; a shorter cycle means smaller, more frequent orders, more ordering work and possibly higher delivery costs. There is no universal right answer. Start with the cycle you actually use, record it per item in the worksheet, and review it when a supplier changes its delivery days or minimum order.


## Checking the average against what happened

Once a month, compare the average the worksheet used with the sales that followed. *Worked example (hypothetical):* the four-week average for an item was 12.5 a week. The next four weeks sold 13, 11, 14 and 12, which also average 12.5. The weekly differences were +0.5, −1.5, +1.5 and −0.5, an average miss of 1.0 unit a week. For a steady item, that is a good fit. If the misses for an item are large or always in the same direction, check whether a season, a promotion or a stock-out is distorting the average (Chapter 12), and adjust its safety stock or planning average with a recorded reason.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical garden-supplies shop ("Green Spade", a fictional name) used the worksheet for its ten fastest-moving items. For three items, the reorder point was above the stock on hand, and the owner placed orders. For one item, a two-week promotion had inflated the sales history; the owner excluded the promotion weeks from the average and recorded the decision.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The moving average uses the last eight weeks, with the last four as the average base.
- [ ] Lead time and safety stock come from documented sources or the owner's decision.
- [ ] Promotion and closure weeks are flagged and handled consistently.
- [ ] One item is recalculated by hand before the worksheet is trusted.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Using sales history that includes a promotion without adjustment.**
- **Setting safety stock to zero for everything.**
- **Treating the reorder point as a target to overstock.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Round order quantities up to whole units.
- Safety stock is the owner's decision.
- Exclude or flag promotion weeks.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Calculate the reorder point for three synthetic items and recalculate one by hand, showing each step.
:::
:::
:::


# Chapter 4: Purchase Orders and Approvals

::: {.part-emerald}
::: {.chapter-open}

::: {.chapter-tag}
PART II · CHAPTER 4
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Draft purchase orders from reorder flags.
- Check unit cost dates and minimum orders.
- Set an approval rule with thresholds.
:::

:::

A purchase order is a commitment of money. Automating its drafting saves time; automating its approval removes the control that stops over-ordering and fraud. This chapter sets out how to draft purchase orders from reorder flags, how to check them against supplier terms and budget, and where the approval gate sits.

## From reorder flag to draft order

1. The replenishment worksheet flags items below reorder point (Chapter 3).
2. The order drafter groups flagged items by supplier.
3. The draft lists each item, quantity, agreed unit cost and delivery date.
4. The approver checks the draft against the budget and the supplier's minimum order.
5. Once approved, the order is sent and logged.

The tool may draft steps 2 and 3. Steps 4 and 5 belong to a person.

## Checks before approval

- Each unit cost matches the most recent agreed price, with its date.
- Quantities respect the supplier's minimum order and pack size.
- The total is calculated from quantity times unit cost, shown on the draft.
- The delivery date is within the lead time, and the shop can receive stock on that day.
- The order does not exceed the budget line you set for the period.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft purchase orders grouped by supplier from these flagged items: [paste item, quantity to order, agreed unit cost with date]. Supplier minimum orders: [paste]. For each supplier, show the line total (quantity times unit cost), the order total, and whether the minimum is met. Do not change quantities or prices. Mark any line missing a unit cost as MISSING.
```
:::


## The approval gate

Set a rule about who approves what. A simple version:

- Orders up to an agreed amount are approved by the stock lead.
- Orders above that amount, or any order from a new supplier, are approved by the owner.
- No order is sent by automation without an approval record.

The approval record holds the name, date, the total approved, and any change made to the draft.

## Three-way check on receipt

When goods arrive, compare the delivery note with the purchase order and the supplier invoice before the invoice is paid (see *AI for Accounting & Business Finance*, Chapter 6, on payables). Record any shortage or damage the same day.


## Checking a draft order, line by line

Before approving, the approver checks each line of the draft against four sources. A hypothetical draft for one supplier:

| Item | Quantity (from the worksheet) | Unit cost (agreed list) | Line total | Checks |
|---|---|---|---|---|
| HM-101 | 24 | 12.50 | 300.00 | Quantity matches the worksheet; cost matches the agreed list |
| HM-205 | 14 | 4.00 | 56.00 | As above |
| **Total** | | | **356.00** | Above the supplier's minimum order; within the month's budget |

*Hypothetical draft.* If the total is below the supplier's minimum order, the approver decides whether to add items that are close to their reorder point, wait for the next cycle, or accept a delivery charge. That is a judgement for a person; the worksheet does not add quantities to meet a minimum.

## When the delivery does not match

On receipt, compare the goods and the delivery note with the order; the supplier invoice is the third part of the three-way check. Record any difference in the receiving log: short delivery, wrong item, damaged goods. Do not update stock for goods not received, and hold the supplier invoice until the difference is resolved (*AI for Accounting & Business Finance*, Chapter 6, covers the payment side).


## The receiving log

Record every delivery in one log, so that differences are visible and suppliers can be scored (Chapter 11). Each delivery is one entry with these fields; a hypothetical entry:

| Field | Example entry |
|---|---|
| Date | (date of delivery) |
| Supplier | Supplier A |
| Order reference | PO-0142 |
| Delivery note reference | DN-8831 |
| Lines ordered | 6 |
| Lines received complete | 5 |
| Differences | 2 units short on one line |
| Action | Supplier queried; invoice held |
| Received by | Initials of the person who checked the goods |

Stock is updated only for goods actually received. The log, the delivery note and the order are kept together as the record of the delivery.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical bicycle-accessories shop ("Spoke & Chain", a fictional name) drafted orders from its reorder flags. The draft for one supplier used a unit cost that was six weeks out of date. The approval check, which required the cost date to appear on the draft, caught it before the order was sent. The owner confirmed the new price with the supplier.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Drafts show unit cost with date, quantity and totals.
- [ ] Minimum orders and pack sizes are checked.
- [ ] The approval rule is written, with thresholds.
- [ ] Receipts are checked against orders and invoices.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Sending orders from drafts without approval.**
- **Using old unit costs in drafts.**
- **No record of changes made to a draft before approval.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Drafts show cost date, quantity and totals.
- The approver checks the draft against the budget.
- Receipts are checked against orders and invoices.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Draft one synthetic order with cost dates and totals, then write the approval rule with its threshold.
:::
:::
:::


# Chapter 5: Stock Counts and Shrinkage

::: {.part-emerald}
::: {.chapter-open}

::: {.chapter-tag}
PART II · CHAPTER 5
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run cycle counts on rotating groups.
- Calculate variance and its value.
- Set an investigation threshold.
:::

:::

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



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this count sheet (item, system quantity, counted quantity, unit cost), calculate each variance (counted minus system), the value of each variance (variance times unit cost), and the total. List items whose variance value, ignoring its sign, is above [threshold]: a shortage of −60 and a gain of +60 both count at a threshold of 50; a value exactly equal to the threshold does not. Do not assign a cause. Count sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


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


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical gift shop ("Ribbon Row", a fictional name) moved from one annual count to weekly cycle counts of about one-fifth of its range. In the first two months, most variances were under the threshold. Three variances above the threshold were investigated: two were unrecorded sales from a phone order and one was a supplier short delivery. The shop's process for phone orders was changed to record the sale at the time.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Cycle counting is scheduled with item groups.
- [ ] Variances are calculated by formula and checked by hand for the first counts.
- [ ] A threshold triggers investigation.
- [ ] Causes are recorded from a fixed list.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Adjusting the system to match the count without a cause.**
- **Setting shrinkage targets from the first few counts.**
- **Counting only fast-moving items.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- High-value and high-variance items are counted more often.
- Adjust the system only with a recorded cause.
- Set shrinkage targets only after several months of counts.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Calculate variances for a synthetic count of ten items and list every item above your threshold.
:::
:::
:::


# Chapter 6: Pricing Guardrails and Clearance

::: {.part-emerald}
::: {.chapter-open}

::: {.chapter-tag}
PART II · CHAPTER 6
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Set guardrails for price changes.
- Run a weekly price-consistency check.
- Set clearance limits before the sale.
:::

:::

Price is the most sensitive lever in a shop. A wrong price on a shelf label or online can lose money for days, create complaints, and in some markets breach pricing rules. This chapter does not recommend any pricing strategy. It sets out guardrails: what must never change without a person's decision, how to check price consistency, and how to plan clearance with explicit limits.

## What must never be automated

- Changing the selling price of any product without an approved change record.
- Changing a price shown in an advertisement or a marketplace listing without matching the shelf and till price.
- Offering a discount that is not in the approved promotion sheet.
- Setting a price below cost without a written decision by the owner.

## The price change record

Each change records: product SKU, old price, new price, effective date and time, the reason, the approver, and the channels to update (shelf label, till, online, marketplace). A change is not complete until every listed channel shows the new price, checked by a person.

## Consistency check

Compare the price list with the till export and the online listing each week. Differences are listed for review. The tool lists differences; the owner decides which price is correct, and the correction is recorded as a price change.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three price lists by SKU: price list (approved), till export, online listing. For each SKU where any two differ, list the three prices and the difference between the approved price and each other. Do not decide which price is correct. Lists: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Clearance with limits

Clearance plans need four limits, set in writing before the sale:

1. **Stock to clear:** SKUs and quantities.
2. **Minimum price:** the lowest price allowed, which must not be below cost unless the owner decides otherwise in writing.
3. **Dates:** start and end of the clearance.
4. **Stop rule:** the condition under which the clearance ends early (for example, sales below a set count in a week).

Calculate the margin at each proposed price from the cost on the record. Check the calculation by hand before approval.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For SKU [code], unit cost [amount], proposed clearance prices [list]. For each price, calculate the gross margin per unit (price minus cost) and the margin percentage (margin divided by price), with arithmetic. Mark any price below cost. Do not recommend a price.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



## A margin floor, calculated

A pricing guardrail is easiest to apply as a minimum price per item. If the owner sets a minimum gross margin of 35% on an item that costs 12.50:

**Minimum price = cost ÷ (1 − minimum margin), rounded up to your next price step = 12.50 ÷ 0.65 = 19.2308, rounded up to 19.24.**

Round up, never to the nearest: 19.23 would give a margin of 34.997%, just below the 35% floor, while 19.24 gives 35.03%. The formula only works when the minimum margin is below 100% and the cost is above zero; a margin of 100% or more has no valid price.

Any proposed price below 19.24 breaks the guardrail and needs the owner's written approval with a reason. The margin floor is the owner's decision; 35% here is only an example.

## Clearance, worked

A clearance markdown should still be checked against cost. For the same item at a normal price of 30.00:

| Price point | Price | Margin on cost of 12.50 |
|---|---|---|
| Normal | 30.00 | 58.3% |
| 20% markdown | 24.00 | 47.9% |

*Hypothetical figures.* Margin = (price − cost) ÷ price. The 20% markdown still clears the 35% floor. Record every clearance price with its start and end date in the price change record, and check that the end date is applied on every channel listed in the record.


## A price change record, filled in

Each change is one record. Two hypothetical records, shown side by side:

| Field | Change 1 | Change 2 |
|---|---|---|
| Item | HM-101 | HM-205 |
| Old price | 29.00 | 9.00 |
| New price | 30.00 | 7.20 |
| Reason | Supplier cost increase | Clearance, 20% |
| Effective date | (date) | (date) |
| End date (if temporary) | — | (date) |
| Approved by | Owner | Owner |
| Channels updated | Shop, website, marketplace | Shop, website |

*Hypothetical rows.* Every change has a reason, an approver and the channels updated. Temporary prices carry an end date, and someone is named to restore the price on that date.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical kitchen-goods shop ("Pan & Pantry", a fictional name) found that three online listings showed prices different from the shelf labels for two weeks. The price-consistency check caught them. The owner corrected the listings through the change record and added the consistency check to the weekly routine.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Price changes require an approved record.
- [ ] Weekly consistency check across the price list, till and online.
- [ ] Clearance plans have stock, minimum price, dates and a stop rule.
- [ ] Margins are calculated and checked by hand before approval.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Letting a tool push price updates to channels.**
- **Clearance without a minimum price.**
- **Changing one channel and not the others.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- No automated price pushes without an approved change record.
- Check every channel after a change.
- Clearance has stock, minimum price, dates and a stop rule.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Compare the price list, till and online prices for ten synthetic SKUs and calculate the margin for a proposed clearance price.
:::
:::
:::


# Chapter 7: Omnichannel Stock

::: {.part-orange}
::: {.chapter-open}

::: {.chapter-tag}
PART III · CHAPTER 7
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Name one stock source of truth.
- Set channel buffers in writing.
- Handle oversells through a decision.
:::

:::

Omnichannel retail means the same product may be sold in the shop, on your website and on one or more marketplaces. Each channel that sells stock it cannot see creates a risk of overselling: a customer buys the last item online while it is being sold at the till. This chapter sets out a single stock source, sync rules, buffer rules for each channel, and a routine that catches mismatches.

## One stock source

Choose one system or one sheet as the single source of stock truth. Every sale, return, receipt and adjustment is recorded there first. Channels receive updates from it; they do not hold their own counts.

If a channel cannot update automatically, use a fixed update routine (for example, twice a day) and set a buffer for that channel.

## Buffer rules

A buffer is stock held back from a channel to avoid overselling during updates. Set buffers by channel and by product type, in writing. For example: "Online buffer: two units for items above a set value; zero for items under it." Review buffers monthly against the number of oversell incidents.

## Mismatch routine

Each week, compare the stock on each channel with the source for a sample of items, and for all items above the value threshold. Record each mismatch with its cause (sync delay, manual edit, unrecorded sale, return not recorded). Fix the cause, then correct the count.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these stock counts by SKU: source count, shop channel, online channel, marketplace channel. For each SKU where any channel differs from the source, list the difference by channel and the value difference using unit cost (show arithmetic). Do not change any count. Data: [paste]
```
:::


## Oversell handling

When a customer buys an item that is not in stock, the order is held, not cancelled automatically. The owner decides: find the item, offer a substitute the customer accepts in writing, or refund. Log the incident and its cause. A pattern of oversells in one channel points to a sync or buffer problem.


## A buffer, worked

A buffer holds back part of the stock from online sale, so that a sale in the shop just before the online figure updates does not oversell. If 20 units are in stock and the owner sets a buffer of 2, the online channel shows 18 available. When the stock record falls to the buffer, the item shows as unavailable online while it can still be sold in the shop.

The right buffer depends on how quickly the stock record updates after a shop sale and how fast the item sells. Start with a small buffer for fast movers, record oversells each month, and adjust.

## A daily mismatch check

Once a day, compare the stock figure in the stock source with the figure shown on each sales channel for a sample of items, including the fastest movers. Record any mismatch, its cause (a missed update, a failed sync, a manual change on one channel) and the fix. A recurring cause is a process problem to fix, not a daily correction to repeat.


## When an oversell happens

Even with a buffer, an oversell can happen. Handle it the same way every time: tell the customer the same day, plainly, that the item is not available after all; offer the options you can actually provide (a refund, a similar item, or a confirmed date if more stock is due); process their choice promptly; and record the oversell with its cause. On marketplaces, follow the platform's process for cancellations (Chapter 16), because a late or unexplained cancellation may count against your account.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical outdoor-gear shop ("Trailhead Supply", a fictional name) sold through its shop, website and one marketplace. Over a month, the weekly mismatch routine found three oversell incidents, all on the marketplace, all caused by the marketplace's update running once a day. The owner increased the marketplace buffer for the three fastest-moving items and changed the update time. No oversells were recorded in the following month.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] One stock source is named.
- [ ] Buffers are written by channel and product type.
- [ ] The weekly mismatch routine is in place with causes recorded.
- [ ] Oversell handling is decided by the owner.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Each channel holding its own count.**
- **Automatic order cancellation for oversells.**
- **Buffers never reviewed.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Channels do not hold their own counts.
- Review buffers against oversell incidents.
- An owner decides oversells; orders are not cancelled automatically.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Compare synthetic counts across three channels and write the buffer rule for one fast-moving item.
:::
:::
:::


# Chapter 8: Returns and Exchanges

::: {.part-orange}
::: {.chapter-open}

::: {.chapter-tag}
PART III · CHAPTER 8
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the returns routine with grading.
- Apply written eligibility conditions.
- Keep unsaleable stock out of the sellable count.
:::

:::

Returns are a routine that touches money, stock and customer trust at once. Each return must be checked against the return policy, the item must be inspected, the stock record must be updated correctly, and the customer must be told what happens. Automation can route returns and draft replies; the eligibility decision and the refund remain with a person.

## The return routine

1. **Record:** the return is logged with order number, item SKU, reason and the customer's preferred outcome (refund, exchange, credit).
2. **Check eligibility:** against the written policy, by a person or by a rule the owner has approved.
3. **Inspect:** the item is inspected and graded: resaleable, resaleable with a mark, repair, or dispose.
4. **Update stock:** only resaleable items return to stock, with the correct location.
5. **Refund or exchange:** approved by the person responsible for money, and recorded.
6. **Close:** the customer is told the outcome; the case is closed in the record.

## Eligibility rules

Write the eligibility rules as conditions, for example: "returned within the set number of days, with proof of purchase, in unused condition, or defective on arrival." Any case that does not fit a rule goes to a person. A tool may classify a request against the rules, but may not decide a case outside them.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Policy: [paste return conditions]. Return request: [paste order details, reason, days since purchase, item condition as reported]. Classify as ELIGIBLE, NOT ELIGIBLE or NEEDS REVIEW. Quote the policy condition used. If the policy does not cover the case, choose NEEDS REVIEW. Do not promise a refund.
```
:::


## Grading and stock

Grading decides whether the item can be sold again. Record the grade with a photo where your process requires it. Items graded as repair or dispose do not go back into the sellable stock count; they are held in a separate location so that they do not inflate stock figures.

## Customer messages

A reply for each outcome should state the decision, the amount or the exchange item, and the next step with a date. Draft the reply from the outcome record, not from the customer's message alone.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Write a reply under 80 words for this return outcome: [outcome, amount or exchange item, next step, date]. Use only these facts. Do not add any term not listed.
```
:::



## Grading returned items

Grade every returned item before it goes back into stock. A simple scale:

| Grade | Condition | Where it goes |
|---|---|---|
| A | Unused, original packaging, saleable as new | Back to stock |
| B | Unused, packaging damaged | Stock, possibly at a reduced price with a note |
| C | Used or slightly damaged | Clearance or repair, decided by a person |
| D | Faulty or unsaleable | Supplier return or write-off with an approved note |

*Hypothetical scale.* Grading is done by a person who has seen the item. A tool may record the grade, but it may update stock automatically for grade A only; a grade B item goes back to stock only after a person sets its price, and grades C and D stay out of the sellable count.

Customers' rights to return and refund are set by law in many countries and may differ for online and in-store purchases. In the European Union and the United Kingdom, for example, a customer who buys online generally has 14 days to cancel, while a customer who simply changes their mind about an item bought in a shop has no such general right. Your published policy and messages must be consistent with those rights; check the rules that apply to you with an official source or a qualified adviser.


## Reading the reasons for returns

Record a reason for every return from a short fixed list: wrong size, not as described, damaged on arrival, changed mind, faulty, and other. Review the reasons monthly by item. A pattern tells you where to act: "not as described" points at the product description or photographs (Chapter 2); "damaged on arrival" points at packaging or the courier; "wrong size" may point at missing size information. Treat a high return rate on one item as a data or product problem to fix, not only a cost to absorb.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical stationery and art shop ("Easel Corner", a fictional name) found that returned items were being put back on the shelf before inspection. A grading step was added, and returns graded as repair were moved to a separate bin. The next stock count showed fewer variances on the sellable range, and the owner recorded the change in the log.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each return is logged with reason and preferred outcome.
- [ ] Eligibility is checked against written conditions.
- [ ] Returned items are graded before going back to stock.
- [ ] Refunds and exchanges are approved and recorded.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Restocking before inspection.**
- **Automated refunds without eligibility checks.**
- **Replies drafted from the customer message rather than the outcome.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Grade before restocking.
- Classify requests against the policy and send unclear cases to a person.
- Draft replies from the outcome record.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Classify ten synthetic return requests against a written policy and grade one returned item.
:::
:::
:::


# Chapter 9: Customer Messages and Consent

::: {.part-orange}
::: {.chapter-open}

::: {.chapter-tag}
PART III · CHAPTER 9
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Map message types as service, relationship or promotional.
- Keep a consent record for promotional messages.
- Limit template fields to what the message needs.
:::

:::

Retail customers hear from shops through receipts, order updates, newsletters and promotions. Each type of message has different rules: order messages are part of the service, while promotions usually require consent and an easy way to opt out. Automating messages without a clear map of these rules is a common source of complaints and legal risk. This chapter sets out the message types, the consent record, and the rules for automation.

## Three message types

1. **Service messages:** order confirmation, dispatch, return outcome. These relate to a transaction the customer made.
2. **Relationship messages:** loyalty points, reminders of a product bought before, a personal thank-you. Rules differ by market; check them.
3. **Promotional messages:** offers and newsletters. These normally require the customer's consent and a working opt-out.

Automate service messages first, using the order record as the source of every fact. Automate promotional messages only after the consent record is complete.

## The consent record

For each customer who receives promotional messages, the record holds: the date and method of consent, the wording they agreed to, the channels, and any withdrawal with its date. A customer with no consent record does not receive promotional messages. Withdrawal is applied within the time your rules require, and the withdrawal date is recorded.

Store consent records separately from marketing lists, with access limited to the people who need it.

## Data minimisation

Message templates should use only the fields needed for the message. A dispatch message needs the order number and delivery status, not the customer's full address history. Review each template every six months.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a message template with its merge fields (below) and the list of fields available in our order record. For each merge field, state whether it is needed for this message type, and list any field that is used but not needed. Do not add fields. Template: [paste] Fields: [paste]
```
:::


## Automation rules

- Service messages may be sent automatically from the order record, after the template has been tested.
- Promotional messages may be sent only to customers with a current consent record.
- Every automated message has a log with the customer reference, template and date.
- Any message that mentions a price, date or outcome is checked against its source before automation is switched on.


## A consent record, filled in

For each customer who receives marketing messages, record the consent details. A hypothetical row:

| Field | Entry |
|---|---|
| Customer reference | C-1042 |
| Channel | Email |
| What they agreed to | Monthly newsletter and offers |
| How consent was given | Tick box at online checkout (wording saved, with version) |
| Date | Date of consent |
| Withdrawn? | No |

Service messages (order confirmations, delivery updates) are different from marketing; customers usually receive them because of the purchase. Keep the two types separate in your tools, and never add marketing content to a service message. The rules on consent and on what counts as marketing differ by country; check those that apply to you, with a qualified adviser where you are unsure.


## Templates for retail service messages

Write a template for each recurring service message and check each filled version against the order record before sending:

- **Order confirmation:** items, quantities, prices and total from the order; expected dispatch date from the stock record.
- **Dispatch notice:** the courier and tracking reference; no promised delivery date beyond what the courier states.
- **Delay notice:** what is delayed, the new expected date, and the customer's options.
- **Back-in-stock notice:** sent only to customers who asked to be told, with that request recorded.

None of these templates carries marketing content. A back-in-stock notice is sent only because the customer asked for it; adding other offers turns it into a marketing message that needs consent.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical wine shop ("Cellar Door", a fictional name) automated order dispatch messages, tested with ten orders including one with a split delivery. A promotional email was not automated; instead, the shop built a consent record from its checkout form, which recorded consent separately, before any promotional message was scheduled.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Message types are mapped as service, relationship or promotional.
- [ ] Each promotional recipient has a consent record and a working opt-out.
- [ ] Templates use only needed fields.
- [ ] Automated messages are logged.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Promotional messages to customers without consent.**
- **Opt-outs that are not applied in the automation.**
- **Templates with more customer data than the message needs.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Promotional messages need consent and a working opt-out.
- Service messages can be automated from the order record.
- Log every automated message.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Map ten messages to their type and check each promotional recipient against a synthetic consent record.
:::
:::
:::


# Chapter 10: Governance and the 90-Day Rollout

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 10
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Keep an automation register with owners and test records.
- Test before use and switch off safely.
- Run the 90-day rollout.
:::

:::

Automation in a shop changes what happens to stock, prices and customers. It needs the same discipline as any other change: written rules, tests, owners, logs and a way to switch it off. This chapter sets out the governance layer and a 90-day rollout. Add one automation at a time, and keep the previous manual process available until the new one has passed its checks.

## The automation register

Keep one register with an entry for each automation. Each entry records the automation's name, its purpose, its owner, the point where a person approves, the test record, where its log is kept, and the switch-off step.

Each automation is added to the register only after its tests are recorded (see the method in *AI for Small Business Owners*, Chapter 12, and *100 Practical AI Workflows for Business*, Chapter 9).

## Testing before use

Test each automation with:

- a normal case;
- a missing or wrong field;
- a duplicate;
- a case that must go to a person;
- a forced failure, to check the alert and the switch-off.

Record the expected and actual results. Do not switch on an automation with a failed test.

## Switching off

Every automation has a written switch-off step that a named person can carry out in minutes. Test it once. A switch-off that has never been tested is not a switch-off.

## The 90-day rollout

- **Days 1–30:** map routines (Chapter 1), fix product data (Chapter 2), set up the worksheet (Chapter 3), and write the approval gates (Chapter 4). No automation switched on yet.
- **Days 31–60:** switch on one low-risk automation (for example, service messages or the stock-mismatch routine). Run it alongside the manual process and compare results.
- **Days 61–90:** review the measures, switch the automation to sole use if it passed, and choose the next one from the map.

The measures to track are: time per routine cycle, count of errors reaching customers, stock variance value, oversell incidents, and the number of approvals returned for correction.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
From this log of the first 60 days (automation name, runs, failures, errors reaching customers, approvals returned), produce a summary table with each measure, its value, and the arithmetic for any rate. Do not state causes or recommend a decision. Log: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



## An automation register, filled in

Every automation in the shop appears in one register. A hypothetical example with three entries, shown side by side:

| Field | Reorder flags | Online stock sync | Return message |
|---|---|---|---|
| Owner | Owner | Assistant | Assistant |
| Inputs | Sales history, stock, lead times | Stock source | Return record |
| Output | Flags and quantities | Online availability | Customer email |
| Human approval point | Owner approves every order | Weekly mismatch review | Grades C and D handled by a person |
| Tested | (date) | (date) | (date) |
| Switch-off step | Stop using the worksheet flags | Set items to manual availability | Disable template; send manually |

The register is reviewed monthly. An automation without an owner, a test date or a switch-off step is paused until they are added.


## Reviewing an automation after thirty days

Thirty days after an automation starts, review it against its register entry: net time saved (Chapter 1); errors caught by the human approval point; any failure or mismatch and its cause; and whether the switch-off step still works. Decide keep, change or stop, and record the decision with the date. Repeat the review quarterly while the automation runs.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical toy shop ("Playhouse Market", a fictional name) ran its stock-mismatch routine alongside the manual count for four weeks. The automation found all the variances the manual count found, plus one the manual count had missed. The owner then made the automation the primary routine, kept the manual count for the high-value items, and recorded the switch-off steps in the register.*

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Test with normal, missing, duplicate, human-route and forced-failure cases.
- Test the switch-off step once.
- Add one automation at a time.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the register entry for one synthetic automation, including its tests and switch-off step.
:::
:::
:::


# Chapter 11: Suppliers and Lead Times

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 11
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Record actual lead times from order and delivery dates.
- Base safety stock changes on recorded stock-outs.
- Review suppliers quarterly with a scorecard.
:::

:::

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


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical stationery shop ran out of a popular notebook three times in a quarter. The worksheet used the supplier's stated lead time of one week. The order log showed actual lead times between nine and twenty days. The owner updated the worksheet to the typical actual lead time, increased the safety stock for the notebook, and discussed the delays with the supplier, who moved the shop to an earlier weekly delivery slot. Stock-outs for the item stopped in the following quarter by the shop's records. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Order and complete-delivery dates are recorded for every order.
- [ ] The worksheet uses typical actual lead times, reviewed quarterly.
- [ ] Safety stock changes are based on recorded stock-outs and their reasons.
- [ ] Each main supplier has a quarterly scorecard.
- [ ] Supplier conversations use the scorecard's evidence.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Using the supplier's promised lead time without checking it.**
- **Increasing safety stock everywhere after one stock-out.**
- **Dropping a supplier without considering what they uniquely supply.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Use the lead time you experience, not the one promised.
- Variable suppliers need more protection on important items.
- Evidence makes supplier conversations productive.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Record order and delivery dates for your last ten orders from one supplier and fill the scorecard.
:::
:::
:::


# Chapter 12: Seasonal and Promotional Demand

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 12
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Flag weeks affected by promotions, holidays, events or stock-outs.
- Plan seasonal items with a ratio from last year's records.
- Set a stop rule for every promotion.
:::

:::

The replenishment method in Chapter 3 uses a four-week average. That works well when demand is steady. It works badly when demand changes for a known reason: a season, a holiday, a promotion, a local event. In those weeks, the recent average lags behind reality — too low as a season starts, too high as it ends. This chapter shows how to flag those periods, adjust planning sensibly, and avoid both empty shelves at the peak and heavy stock afterwards.

## Flag the weeks that are not normal

In your sales records, add a flag to any week affected by a known cause: a promotion, a holiday, a local event, a stock-out (which suppresses sales), or bad weather. When you calculate the average for replenishment, decide whether to exclude flagged weeks. A promotion week that doubled sales should not raise the normal reorder point; a stock-out week that cut sales should not lower it.

## Planning for a season from last year

For items with a clear season, last year's records are the best guide. A simple approach:

1. From last year's records, find the item's average weekly sales during the season and during normal weeks just before it.
2. Calculate a seasonal ratio: season average ÷ normal average.
3. Before this year's season, multiply the current normal average by that ratio to get a planning average for the season weeks.
4. Use the planning average, not the four-week average, for the season's reorder point and target, from enough weeks before the season to cover the lead time.

*Worked example (hypothetical):* last year an item sold about 1.4 times its normal weekly rate during the summer season. This year's normal average is 12.5 a week, so the planning average for the season is 12.5 × 1.4 = 17.5 a week. The ratio is the owner's judgement from last year's records, not a forecast; the season may differ.

## Ending the season without excess stock

The risk at the end of a season is the opposite: ordering for demand that is about to fall. Two weeks before the expected end, switch the item back to the normal average or stop ordering it, depending on its type. Review remaining stock against the clearance rules (Chapter 6) once the season ends.

## Promotions and stock

A promotion that sells out on its first day disappoints customers and wastes the marketing. Before a promotion, estimate the extra units it might sell (from past promotions, or a cautious guess marked as such), order enough to cover them within the lead time, and set a stop rule: if stock falls to a set level, end the promotion online and in the shop. After the promotion, flag the weeks and record what actually sold.


## Estimating stock for a promotion

*Worked example (hypothetical):* an item normally sells 12.5 a week. Past promotions on similar items roughly doubled weekly sales, so the owner plans for 25 a week during a two-week promotion, or 50 units in total, plus the normal safety stock of 6, giving 56 units needed by the start. If the lead time means the order must be placed before the estimate can be checked, the owner may order part of it and set a stop rule: end the promotion when stock falls to the safety stock level. After the promotion, record actual sales and the stop date, so that the next estimate starts from evidence. The doubling is an assumption from past records, marked as such, not a forecast.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical garden centre used the four-week average all year and ran out of seed potatoes every spring. Its records showed sales in the spring weeks at around three times the winter rate. The owner flagged the spring weeks, calculated a seasonal ratio from the previous year, and ordered ahead using a planning average from six weeks before the season. Stock-outs in the next spring were fewer in the centre's records; the owner noted that weather in the season was mild, which may have smoothed demand. The figures are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Weeks affected by promotions, holidays, events or stock-outs are flagged.
- [ ] Flagged weeks are excluded from normal averages where they would mislead.
- [ ] Seasonal items have a planning average based on last year's ratio.
- [ ] Ordering for a season starts early enough to cover the lead time.
- [ ] Promotions have estimated stock needs and a stop rule.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Letting a promotion week raise the normal reorder point.**
- **Letting a stock-out week lower it.**
- **Ordering at the season's peak rate as the season ends.**
- **Treating last year's ratio as a guarantee.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Flagged weeks should not distort normal averages.
- Start seasonal ordering early enough to cover the lead time.
- Switch back before the season ends.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Flag last year's unusual weeks for three items and calculate a seasonal ratio for one seasonal item.
:::
:::
:::


# Chapter 13: The Till and the Daily Close

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 13
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run a daily close that checks cash, payments, refunds, discounts and unusual sales.
- Investigate differences above a threshold the same day.
- Correct sales-data errors before they reach stock.
:::

:::

Every automation in this book depends on accurate sales data. In a shop, that data starts at the till: each sale, refund, discount and void becomes a line in the sales record that feeds stock, replenishment and reporting. If the till data is wrong, the errors spread into every later step. This chapter sets out a daily close routine that checks the till and the sales data at the end of each trading day, so that problems are found within hours rather than weeks.

## What the daily close checks

| Check | What to compare | Why |
|---|---|---|
| Cash | Counted cash against the till's expected cash | Finds counting errors, missing cash or unrecorded refunds |
| Card and other payments | The till's card total against the payment provider's daily report | Finds failed or duplicated payments |
| Refunds and voids | Each refund and void against its reason and approval | Refunds are a common route for errors and misuse |
| Discounts | Discounts given against the approved discount rules | Prevents unapproved price changes at the till |
| Unusual sales | Items sold far above normal quantity, or at a price different from the price list | Finds keying errors before they distort stock |

Record the results of each check, signed by the person who closed the till.

## Cash differences

A small difference between counted and expected cash is common and usually innocent: wrong change given, a miscount. Set a threshold. Differences below it are recorded; differences above it are investigated the same day, while memories are fresh. A pattern of small differences on the same till or shift is investigated even if each one is below the threshold.

## Refunds, voids and approvals

Require a reason and an approval for every refund and every void above a set value, recorded at the till. Review the day's refunds at the close: each one should match a return record (Chapter 8) or a written approval. Refunds without a return record are the first thing to check if cash differences recur.

## Feeding clean data to stock and replenishment

The daily close is also the moment to catch errors that would affect stock: an item sold under the wrong code, a quantity keyed as 10 instead of 1, a sale recorded twice. Correct them in the sales record with a note, before the data reaches the stock source and the replenishment worksheet. An AI tool can list unusual lines for review (for example, quantities far above the item's normal sale); a person decides each correction.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From today's sales lines below, list for human review: (1) any line whose quantity is more than three times the item's normal single-sale quantity, (2) any line whose price differs from the price list, (3) any identical lines within two minutes of each other. Do not correct anything. Sales lines: [paste] Price list: [paste] Normal quantities: [paste]
```
:::



## A weekly till review

The daily close catches individual errors; a weekly review catches patterns. Once a week, look across the week's closes for: repeated cash differences on the same till or shift; refunds concentrated on one person or one time of day; discounts above the usual level; and items with repeated unusual-sales flags. A pattern is a reason for a conversation and a process check, not an accusation. Record what was found and what was changed.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical bakery's replenishment worksheet kept suggesting huge orders of one type of bread roll. The daily close had only counted cash. When the owner added an unusual-sales check, it showed that staff had been keying "12" for a dozen rolls on an item set up as a single roll and also on the dozen-pack item, depending on the till. The item codes were tidied, the till buttons relabelled, and the sales history corrected with notes. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The daily close checks cash, card payments, refunds, voids, discounts and unusual sales.
- [ ] Cash differences above the threshold are investigated the same day.
- [ ] Every refund and void above a set value has a reason and an approval.
- [ ] Sales data errors are corrected with notes before they reach stock and replenishment.
- [ ] The close is signed by the person who did it.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Counting cash but not checking the sales data.**
- **Refunds with no return record or approval.**
- **Correcting stock instead of the sales error that caused it.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every refund and void needs a reason and an approval.
- Fix the sales error, not the stock figure it distorted.
- The close is signed by the person who did it.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write your daily close checklist and run it for one week, recording every difference and its cause.
:::
:::
:::


# Chapter 14: ABC Analysis and Slow Movers

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 14
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Rank items by sales value and group them A, B and C.
- Match counting, replenishment and attention to the groups.
- Define and review slow movers monthly.
:::

:::

A small shop may carry hundreds of items, but a few of them usually account for most of the sales. Treating every item the same — counting them as often, ordering them with the same care, giving them the same shelf space — wastes time on items that matter little and gives too little attention to those that matter most. ABC analysis is a simple way to rank items by their contribution to sales, so that effort follows importance. This chapter shows how to do it and how to manage the slow movers at the other end of the list.

## The method

1. Take a year of sales (or the longest period you have) and calculate the sales value of each item: units sold × price.
2. Sort the items from highest to lowest sales value.
3. Calculate each item's share of the total, and the running total of shares.
4. Group the items: A for the items that together make up roughly the first 60–70% of sales value; B for the next group up to roughly 90%; C for the rest.

The boundaries are a choice, not a rule. Use the ones that give you groups of a manageable size.

## A worked example

Ten items, with a year's sales value (hypothetical, in no currency):

| Item | Sales value | Share | Running share | Group |
|---|---|---|---|---|
| A1 | 9,000 | 34.6% | 34.6% | A |
| A2 | 7,000 | 26.9% | 61.5% | A |
| B1 | 3,000 | 11.5% | 73.1% | B |
| B2 | 2,500 | 9.6% | 82.7% | B |
| B3 | 2,000 | 7.7% | 90.4% | B |
| C1 | 900 | 3.5% | 93.8% | C |
| C2 | 700 | 2.7% | 96.5% | C |
| C3 | 500 | 1.9% | 98.5% | C |
| C4 | 300 | 1.2% | 99.6% | C |
| C5 | 100 | 0.4% | 100.0% | C |
| **Total** | **26,000** | | | |

Two items produce 61.5% of sales; five C items together produce under 10%.

## What each group gets

| Group | Counting (Chapter 5) | Replenishment | Display and attention |
|---|---|---|---|
| A | Monthly | Reviewed weekly; safety stock reviewed quarterly; never allowed to run out without a recorded reason | Best positions; checked daily |
| B | Quarterly | Normal worksheet routine | Standard positions |
| C | Twice a year | Ordered only when flagged; candidates for smaller order cycles | Reviewed for continued range |

Sales value is not the only consideration. An item in group C may be essential to customers who buy group A items, or may carry a high margin. Before acting on the grouping, check margin (see *AI for Accounting & Business Finance*, Chapter 12, on margin) and whether the item supports other sales.

## Slow movers

A slow mover is an item that sells much less than expected, or not at all, over a set period. Define it for your shop: for example, any item with no sale in twelve weeks, or with stock cover of more than six months (Chapter 15). Review slow movers monthly and decide one action for each: reposition it, mark it down within the clearance rules (Chapter 6), return it to the supplier if your terms allow, bundle it with a related item, or discontinue it. Record the decision and review the result.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical toy shop ran an ABC analysis and found that a small number of items produced most of its sales, while dozens of items had not sold in months. It moved its count schedule to monthly for group A, cleared the oldest slow movers through a time-limited markdown, and stopped reordering several C items. The owner kept two low-selling C items because they were often bought alongside a best-seller. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Items are ranked by a year's sales value and grouped A, B and C.
- [ ] Counting, replenishment and attention follow the groups.
- [ ] Margin and links to other sales are checked before acting on a group.
- [ ] Slow movers are defined, reviewed monthly, and given a recorded decision.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Treating every item the same.**
- **Dropping a C item that supports A item sales.**
- **Letting slow movers sit for years because they were expensive to buy.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A few items usually produce most sales.
- Check margin and linked sales before acting on a group.
- Every slow mover gets a recorded decision.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run an ABC analysis on last year's sales and decide one action for your five slowest movers.
:::
:::
:::


# Chapter 15: Retail Measures That Matter

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 15
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Define five core retail measures precisely.
- Read them monthly on one page with a three-month average.
- Act on measures that move the wrong way for two months.
:::

:::

The previous chapters each add a routine. This chapter adds the measures that show whether those routines are working. A small shop does not need dozens of indicators; it needs a few, defined precisely and read every month, that answer three questions: are customers finding what they want, is stock working for the business, and are the routines under control?

## Five core measures

| Measure | Definition | Worked example (hypothetical) |
|---|---|---|
| Stock-out rate | Items out of stock at a check ÷ items checked | 3 of 120 checked items out of stock = 2.5% |
| Weeks of cover | Stock on hand ÷ average weekly sales | 40 units ÷ 12.5 a week = 3.2 weeks |
| Sell-through | Units sold ÷ units available (opening stock + units received) in the period; N/A when nothing was available | Opening 20, received 80, sold 60: 60 ÷ 100 = 60%. A new item with no opening stock, 24 received and 18 sold: 75% |
| Count variance | Sum of the absolute values of count differences ÷ value of the stock counted, at the same unit costs and for the same items | From the count sheet: (12.50 + 0 + 24.00) ÷ value counted |
| Oversells | Orders accepted online that could not be fulfilled from stock | Count per month (Chapter 7) |

Write each definition down, with the period and the source of each number, and use the same definition every month.

## Reading the measures

- **Stock-out rate.** Watch it especially for group A items (Chapter 14). A rising rate points to lead times, safety stock or a demand change.
- **Weeks of cover.** Compare it with the lead time and order cycle. Cover much higher than lead time plus order cycle suggests too much stock; cover lower than the lead time means an order is urgent.
- **Sell-through.** Using units available (not only units received) keeps the figure between 0% and 100% even when opening stock was sold. Useful for seasonal and new items: a low sell-through near the end of a season is a signal to plan clearance (Chapter 6) before the stock ages.
- **Count variance.** Absolute values stop gains from hiding shortages. Report the signed net total separately if you need it. A rising value points at receiving, till or shrinkage problems (Chapters 4, 5 and 13).
- **Oversells.** Any oversell is a customer let down; a rising count points at buffers or sync problems (Chapter 7).

## The monthly operations page

Put the five measures on one page with this month, last month and the three-month average, and add two lines from the registers: automations paused or failed in the month (Chapter 10), and supplier issues raised (Chapter 11). Read the page at the monthly review and write one action for any measure that has moved in the wrong direction for two months.

## Keeping measures honest

Record gaps as gaps, never estimate a missed month afterwards, and never change a definition without noting the date and keeping the old figure for comparison. A measure that changes because its definition changed tells you nothing about the shop.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical bookshop started recording the five measures. Weeks of cover for its group C items averaged far above its lead time and order cycle, while its group A stock-out rate was rising. The owner reduced orders for C items, moved the saved budget to A items, and reviewed safety stock for the most frequent stock-outs. After two months, the group A stock-out rate was lower in the shop's records. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Five core measures are defined with periods and sources.
- [ ] Measures are read monthly on one page with a three-month average.
- [ ] Any measure moving the wrong way for two months gets an action.
- [ ] Gaps are recorded as gaps; definitions are never changed quietly.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Too many measures, read too rarely.**
- **Reading weeks of cover without comparing it to lead time.**
- **Estimating missing months afterwards.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Compare weeks of cover with lead time and order cycle.
- Watch stock-outs for group A items most closely.
- Never change a definition quietly.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build your monthly operations page with the five measures for the last three months.
:::
:::
:::


# Chapter 16: Selling on Marketplaces

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 16
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Calculate margin after marketplace fees before listing.
- Build listings from the product data standard.
- Review each marketplace channel monthly.
:::

:::

Many small shops sell through online marketplaces as well as their own shop and website. A marketplace brings customers the shop could not reach alone, but it also brings fees, its own rules, its own customer expectations and another place where stock can go wrong. This chapter covers the operational side: listing data, margin after fees, stock, returns and the marketplace's rules. It names no marketplace and quotes no fees; every platform's terms and charges must be read on its own pages, with the date.

## Margin after fees

A sale on a marketplace usually costs more than a sale in your own shop, because the platform charges fees. Calculate the margin after fees for each item before listing it.

*Worked example (hypothetical fee structure):* an item that costs 12.50 sells for 30.00. Suppose the marketplace charges 15% of the price plus a fixed 0.30 per sale.

| | Own shop | Marketplace |
|---|---|---|
| Price | 30.00 | 30.00 |
| Platform fees | — | 4.50 + 0.30 = 4.80 |
| Net received | 30.00 | 25.20 |
| Cost | 12.50 | 12.50 |
| Contribution before other costs | 17.50 | 12.70 |
| Contribution as share of price | 58.3% | 42.3% |

*The fee structure is invented to show the arithmetic; real fees vary by platform, category and time, and may include payment, shipping or advertising charges.* "Contribution before other costs" is not net profit: it is what is left after the product cost and the platform's fees only. Before comparing channels, also subtract the costs that differ by channel: payment fees on your own shop, packaging, shipping you pay, and the cost of returns. Record the basis of each fee (share of price, fixed amount, or share of price plus shipping), as platforms calculate them differently.

If the owner's minimum contribution is 35% of price after fees, the lowest acceptable price under this example structure is (12.50 + 0.30) ÷ (0.85 − 0.35) = 25.60, rounded up to your next price step if needed. At 25.60 the contribution is 25.60 × 0.85 − 0.30 − 12.50 = 8.96, exactly 35%. The formula fails when the percentage fee plus the target share is 100% or more (1 − fee rate − target ≤ 0): no price can then reach the target, and the item should not be listed at that target.

Record the actual fee terms for each platform, with the date you read them, and recalculate when they change.

## Listing data from the product standard

Marketplace listings need the same product data as your own systems (Chapter 2), often with extra fields the platform requires. Build each listing from the product data standard, not from scratch, so that names, descriptions and attributes match everywhere. Check every listing against the claims rules you use elsewhere: no claim about materials, safety or performance that the supplier's documents do not support. An AI tool can draft listing text from the product record; a person checks it against the record and the platform's listing rules before publishing.

## Stock and the marketplace

A marketplace is one more channel drawing on the same stock (Chapter 7). Keep one stock source, apply a buffer for marketplace availability, and check mismatches daily. Some platforms' terms treat seller cancellations as a performance issue, so check the terms of each platform you use; an oversell can cost more than a disappointed customer. Remove or pause listings for items that are out of stock rather than relying on a quick restock.

## Returns and customer service on a platform

Marketplaces usually set their own minimum return and response standards, which may be more generous than your own policy. Read them, and make sure your team applies the platform's standards to platform orders. Returned items follow the same grading as any other return (Chapter 8). Record platform returns separately so that you can see the return rate by channel.

## Measuring the channel

Each month, record for each marketplace: sales, platform fees, returns, cancellations, and margin after fees. Compare the margin after fees with your own shop's margin, and include the time spent managing the channel. A channel with good sales but low margin after fees and high time cost may still be worthwhile for reaching new customers, but it should be a decision, not an accident.


## Comparing channels on one page

Once a month, put each channel side by side: sales, margin after fees (zero fees for your own shop), return rate, oversells, and hours spent. A hypothetical layout:

| Channel | Sales | Margin after fees | Return rate | Oversells | Hours a month |
|---|---|---|---|---|---|
| Shop | | | | | |
| Own website | | | | | |
| Marketplace A | | | | | |

Read the rows together. A channel with high sales and low margin after fees, a high return rate and many hours may still be worth keeping for reach, but that should be a written decision reviewed quarterly.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical candle maker listed its full range on a marketplace. Its monthly channel review showed that its smallest candle, after fees and packaging, made almost no profit there, while larger candles and gift sets made healthy margins. The owner kept the small candle in her own shop, removed it from the marketplace, and created a three-candle bundle for the marketplace instead, with a price checked against her margin floor after fees. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each platform's fee terms are recorded with the date read.
- [ ] Margin after fees is calculated for each item before listing.
- [ ] Listings are built from the product data standard and checked before publishing.
- [ ] Marketplace stock draws on the single stock source with a buffer.
- [ ] Each channel is reviewed monthly for margin, returns, cancellations and time.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Pricing marketplace items as if there were no fees.**
- **Writing listings from scratch, so data drifts between channels.**
- **Cancelling marketplace orders for lack of stock.**
- **Applying your own returns policy where the platform's standard applies.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Fees change the margin; record terms with the date read.
- Marketplace stock draws on the single stock source.
- Platform return standards apply to platform orders.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Calculate margin after fees for five items on one platform using its current published terms, recorded with the date.
:::
:::
:::


# Chapter 17: Merchandising and Shelf Space

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 17
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Plan shelf space from the ABC groups with judgement.
- Keep a dated layout record.
- Keep shelf labels consistent with the till.
:::

:::

In a physical shop, where an item sits affects how well it sells. Shelf space, display position and price labelling are operational decisions as much as creative ones, and they connect directly to the data in this book: the ABC groups (Chapter 14), the stock levels, and the price change record (Chapter 6). This chapter shows how to use that data to plan space, keep displays accurate, and avoid the costly errors that come from price labels that disagree with the till.

## Space follows sales, with judgement

Start from the ABC groups. Group A items generally deserve the most visible positions and enough facing (the number of units visible on the shelf) that they do not look sold out between replenishments. Group C items may need less space, or a different position. Adjust for judgement: an item that customers look for deliberately may sell from a less visible spot, while an impulse item may need a prominent one regardless of its group.

A simple check: compare each category's share of shelf space with its share of sales value. A category with much more space than sales may be over-ranged; one with much less may be losing sales because it is hard to find or often looks empty.

## A layout record

Keep a simple record of where each item is displayed: area, fixture and position. A photograph of each fixture, dated, is a practical way to keep it. The record lets anyone restock correctly, makes it possible to compare sales before and after a layout change, and supports the count schedule (Chapter 5), because counters know where each item should be.

When you change a layout, record the date, what changed and why, and compare the affected items' sales over the following weeks with the weeks before. Note other changes in the same period (season, promotions) before drawing conclusions.

## Price labels that match the till

A shelf label that shows a different price from the till causes customer complaints and may break the pricing rules in your market. Prevent it with a routine:

1. Every price change is made first in the price change record (Chapter 6), with an effective date.
2. Shelf labels for changed items are printed from the same record, not typed separately.
3. On the effective date, the labels are changed before opening, and the person who changed them signs the list.
4. Once a week, check a sample of labels against the till, including all items changed that week.

Record every mismatch found and its cause. A recurring cause, such as labels changed a day late, is a process fix.

## Rotation and presentation

For items with dates (food, cosmetics, anything perishable), rotate stock so that older items are sold first, and check dates during restocking. For all items, keep displays full, faced and clean at opening; a half-empty display reads to customers as a shop running down. These are human tasks; a tool can help by listing items close to their date or below their display minimum from the stock record.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical delicatessen compared each category's share of shelf space with its share of sales and found that its cheese counter, a group A category, had far less space than its share of sales, while a range of jarred sauces took a whole fixture for very small sales. It moved some cheeses to the sauce fixture, reduced the sauce range to its best sellers, and introduced weekly label checks after a customer pointed out a shelf price that did not match the till. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Shelf space is planned from the ABC groups, adjusted for judgement.
- [ ] A dated layout record exists, with photographs of each fixture.
- [ ] Layout changes are recorded and their effect reviewed.
- [ ] Shelf labels are printed from the price change record and checked weekly against the till.
- [ ] Dated stock is rotated, and displays are full and faced at opening.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Space allocated by habit rather than sales.**
- **Labels typed separately from the price record.**
- **Judging a layout change without noting the season or promotions.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Compare share of space with share of sales.
- Print labels from the price change record.
- Check labels against the till weekly.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Compare share of shelf space with share of sales for your main categories and check twenty labels against the till.
:::
:::
:::


# Chapter 18: Shop Staff Routines

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 18
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write short opening and closing checklists.
- Use a written shift handover note.
- Train new staff on the systems with practical checks.
:::

:::

The routines in this book are carried out by people: the owner, assistants, part-time staff and sometimes family members covering a shift. In a small shop, those people change shifts during the day, work different days, and learn mostly on the job. Without written routines, each person does things slightly differently, and the automations that depend on consistent data start to fail. This chapter sets out the opening and closing routines, shift handovers and training that keep a small team working to the same standard.

## Opening and closing checklists

A short checklist for opening and one for closing make sure the routine tasks happen every day, whoever is on shift. A hypothetical example:

**Opening**
1. Check alarms and premises; note anything unusual.
2. Count the till float and record it.
3. Check the handover note from the last shift.
4. Change any shelf labels with today's effective date (Chapter 17).
5. Check displays for group A items are full.
6. Check the online channel's order queue and any marketplace messages.

**Closing**
1. Run the daily close (Chapter 13) and sign it.
2. Record any stock movement not yet entered: damages, samples, returns.
3. Write the handover note.
4. Secure cash and premises as your procedures require.

Keep the checklists short; a long list is skipped. Review them quarterly.

## The shift handover note

When one person hands over to another, a short written note prevents tasks being lost. Write it in the same place every time:

- **Open customer matters:** orders waiting, customers promised a call back, items put aside.
- **Stock matters:** deliveries received and not yet entered, items running low, counts in progress.
- **Problems:** anything broken, unusual, or needing the owner.
- **Done today:** anything the next person might otherwise repeat.

The person taking over reads the note before starting, and initials it.

## Training new staff on the systems

New staff need to learn the shop's systems as well as its customers. Use a short training sequence, with synthetic examples where possible, before they work alone:

| Session | Content | Check |
|---|---|---|
| 1 | Till use: sales, refunds and voids with approvals; the daily close | Completes a practice close correctly |
| 2 | Receiving deliveries: the three-way check; entering stock | Receives a practice delivery with one planted error and finds it |
| 3 | Returns: grading and recording (Chapter 8) | Grades five sample returns consistently with the scale |
| 4 | Online orders and stock: the stock source, buffers, mismatches | Explains what to do when stock and a channel disagree |
| 5 | Prices and labels: the price change record and label checks | Finds a planted label mismatch |

Record the date each session is completed and the check passed. Refresh training when a system or routine changes.

## Who may do what

Write down which tasks each role may do alone and which need approval: refunds above a set value, price changes, stock adjustments, supplier orders. Keep the list near the till and in the training notes. Clear authority protects staff as well as the business: a person who follows the list cannot be blamed for a decision that was not theirs to make.


## A monthly team meeting

Once a month, spend thirty minutes with everyone who works in the shop. Keep the agenda fixed:

1. **Measures:** the monthly operations page (Chapter 15), in plain words.
2. **What went wrong:** oversells, label mismatches, till differences, delivery errors; causes, not blame.
3. **Changes:** any new routine, price rule, supplier or automation, and what it means for each role.
4. **Ideas:** one improvement suggested by the team, with an owner and a date.
5. **Training:** any refresher needed, scheduled.

Record the decisions in the handover book or shared notes, so that people who missed the meeting see them on their next shift.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical florist with three part-time staff found that deliveries were often entered into stock a day late, so the online shop sometimes showed flowers that were already sold out. The owner added "deliveries received and not yet entered" to the handover note and made entering deliveries a closing task. The online stock mismatches recorded in the daily check fell in the following month. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Opening and closing checklists exist, are short and are used every day.
- [ ] Every shift ends with a written handover note, read and initialled.
- [ ] New staff complete a systems training sequence with practical checks.
- [ ] A written list states which tasks need approval.
- [ ] Checklists and training are reviewed when routines change.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Relying on memory for handovers.**
- **Checklists so long that they are skipped.**
- **Training on customer service only, not on the systems that keep data accurate.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Short checklists are used; long ones are skipped.
- The handover note is read and initialled.
- A written approval list protects staff and the business.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write your opening and closing checklists and a handover note template, and use them for one week.
:::
:::
:::


# Chapter 19: Planning the Retail Year

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 19
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Set a monthly budget for stock purchases.
- Compare planned and actual figures each month.
- Place the year's larger operations tasks on a calendar.
:::

:::

The replenishment worksheet decides what to order this week. It does not decide how much the shop should spend on stock across a season, or when the big operational tasks of the year should happen. This chapter adds the longer view: a simple budget for stock purchases, and an annual calendar that places counts, supplier reviews, range reviews and seasonal preparation in advance, so that they happen on time rather than in a rush.

## A budget for stock purchases

Buying too much stock ties up cash and leads to markdowns; buying too little loses sales. A simple planning method, often called open-to-buy, sets how much stock can be bought in a period while keeping stock at a planned level.

**Budget to buy = planned sales (at cost) + planned closing stock (at cost) − opening stock (at cost) − stock already on order (at cost).**

*Worked example (hypothetical, one month, all at cost):*

| Line | Amount |
|---|---|
| Planned sales | 6,000 |
| Planned closing stock | 9,000 |
| Opening stock | 8,500 |
| Already on order | 1,500 |
| **Budget to buy** | **6,000 + 9,000 − 8,500 − 1,500 = 5,000** |

Each line needs a basis: planned sales from last year's same period adjusted for known changes (Chapter 12); planned closing stock from the cover you want going into the next month (Chapter 15); opening stock from the stock record; on-order from open purchase orders. Mark estimates as estimates.

During the month, record purchases against the budget. If the replenishment worksheet suggests orders beyond it, the owner decides: approve, defer, or adjust the plan with a written reason. The budget is a planning tool, not a rule that overrides a stock-out of a group A item.

## Checking the plan against reality

At month end, compare planned and actual sales, purchases and closing stock. Large differences are lessons for the next plan: sales overestimated, a delivery arriving earlier than expected, or a season starting late. Keep the comparisons, because next year's plan is better when it starts from them.

## The annual operations calendar

Place the year's larger tasks on a calendar, with owners, using your own seasons. A hypothetical calendar for a shop with a strong year-end season:

| Month | Operations focus |
|---|---|
| January | Clearance of season stock; full count of group A items |
| February | Supplier scorecards (Chapter 11); range review (Chapter 20) |
| March | Spring planning; data clean-up of the product record (Chapter 2) |
| April | Count of group B items; automation register review (Chapter 10) |
| May | Summer season ordering begins, covering lead times |
| June | Mid-year review of measures and budget |
| July | Count of group A items; label and layout review (Chapter 17) |
| August | Year-end season planning; supplier lead-time checks |
| September | Year-end season ordering begins; staff refresher training (Chapter 18) |
| October | Count of group C items; marketplace fee terms re-checked (Chapter 16) |
| November | Peak season routines; daily mismatch checks reinforced |
| December | Peak trading; planning notes for next year |

*Hypothetical calendar.* Shift it to your seasons, and add reminders two weeks before each task. The counts named here are full counts of a whole group; the rotating cycle counts from Chapter 5 continue alongside them every month.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical gift shop used to buy for the year-end season by instinct and spent much of January clearing excess stock. The owner built a monthly budget to buy for the season from the previous year's sales at cost, planned closing stock for January based on the cover she wanted, and tracked purchases against it. At the end of the season, January clearance was smaller in her records than in the previous year; she noted that the season was also slightly weaker, so the comparison is not conclusive. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] A monthly budget to buy is set from planned sales, closing stock, opening stock and on-order.
- [ ] Each line of the budget has a recorded basis.
- [ ] Purchases are tracked against the budget; exceptions are decided by the owner.
- [ ] Planned and actual figures are compared at month end.
- [ ] An annual operations calendar places counts, reviews and seasonal preparation in advance.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Buying for a season without a budget.**
- **Treating the budget as more important than a group A stock-out.**
- **Planning next year without last year's comparisons.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every budget line needs a recorded basis.
- The budget guides purchases; the owner decides exceptions.
- Next year's plan starts from this year's comparisons.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Calculate next month's budget to buy from your own figures at cost and draft your annual operations calendar.
:::
:::
:::


# Chapter 20: Range Reviews and New Products

::: {.part-navy}
::: {.chapter-open}

::: {.chapter-tag}
PART IV · CHAPTER 20
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run a range review with four pieces of evidence.
- Give every item a recorded outcome.
- Trial new products with a decision rule set in advance.
:::

:::

A shop's range — the set of items it sells — changes over time. New products arrive, old ones fade, suppliers change. Without a deliberate process, the range grows by addition: new items are added, but few are ever removed, and the shop fills with slow movers. This chapter sets out a regular range review and a simple way to trial new products, so that the range stays focused on what customers buy.

## The range review

Hold a range review once or twice a year, by category. For each category, bring four pieces of evidence:

1. **The ABC groups** for the category's items (Chapter 14).
2. **Margin** for each item, including margin after fees for marketplace items (Chapter 16).
3. **Slow movers** and their recorded decisions (Chapter 14).
4. **Customer requests** for items you do not stock, from the shop and online.

For each item, decide one of four outcomes: keep, change (price, position, pack size, supplier), reduce (smaller orders, fewer variants), or remove. Record the decision and the reason. Removing an item means running down its stock through clearance rules (Chapter 6) and updating the product record's status to discontinued (Chapter 2).

## Trialling new products

New products are the main way the range improves, and the main way slow movers arrive. Trial them deliberately.

1. **Write the reason.** Which customers is the product for, and what evidence suggests they will buy it (requests, a gap in the range, a supplier's evidence you can check)?
2. **Set the trial order** small enough that unsold stock would be a small loss: for example, a few weeks of the sales you hope for.
3. **Set the review date and the decision rule before the product arrives.** For example: after eight weeks, keep it if sell-through is at least 75% (Chapter 15) and its margin is above the floor; otherwise clear it.
4. **Give it a fair chance:** a visible position, accurate labelling and, online, a complete listing.
5. **Review on the date,** using the rule, and record the decision.

*Worked example (hypothetical):* a shop orders 24 units of a new item as a trial. After eight weeks, 18 have sold. With no opening stock, 24 units were available, so sell-through is 18 ÷ 24 = 75% (Chapter 15), and its margin is above the floor, so it meets the rule and moves into the normal replenishment routine. Had it sold 10, it would have been cleared and recorded as a trial that did not succeed.

## Saying no to products

Suppliers and representatives often propose new products. A written trial process makes it easier to decline politely or to agree to a small trial instead of a large opening order. A product that does not fit any customer reason in your range plan does not need a trial.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical stationery shop added products whenever a supplier offered something new, and its range doubled in three years while sales grew much less. Its first range review, using ABC groups and margins, removed a large number of slow movers through a time-limited clearance. New products were then trialled with a written reason, a small order and an eight-week rule. Over the following year, fewer trials became permanent, but those that did sold well, by the shop's records. The details are invented for illustration.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each category has a range review once or twice a year, using the four pieces of evidence.
- [ ] Every item gets a recorded outcome: keep, change, reduce or remove.
- [ ] New products are trialled with a reason, a small order, a review date and a decision rule.
- [ ] Removed items are run down through clearance and marked discontinued.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **A range that only grows.**
- **Setting the trial rule after seeing the results.**
- **Large opening orders for untested products.**

:::

## Closing note

Retail automation works when the shop knows its routines, its data is clean, every money or customer decision has an owner, and every automation can be checked and stopped. The tools change quickly; this discipline does not.

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A range that only grows fills with slow movers.
- Set the trial rule before the product arrives.
- Small trial orders limit the cost of a failed product.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run a range review for one category and write a trial plan for the next new product you consider.
:::
:::
:::


::: {.chapter-open}
# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![Replenishment logic](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-replenishment.svg)
:::

![Purchase order approval gates](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-approval-gates.svg)

![One stock source, many channels](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-omnichannel.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, with the worksheet supplied in this package (EB007_replenishment_worksheet.xlsx, in the worksheets folder), sheets Replenishment and Count variance.

**Functions used:** AVERAGE, IF, AND, ABS and ROUNDUP in the calculation; COUNT, MIN and OR in the input check; SUM for the count total. Each appears on Google's published Google Sheets function list and on Microsoft's alphabetical list of Excel functions.

**1. Business objective.** Set a reorder trigger for one item from its last eight weeks of sales, then calculate how much to order to bring stock up to a target. Flag count variances above a value threshold.

**2. Required tools.** The spreadsheet above. No AI step.

**3. Synthetic input preparation.** Invented item HM-101 (row 2): weekly sales B2:I2 = 10, 12, 9, 11, 12, 15, 9, 14; lead time K2 = 2 weeks; safety stock M2 = 6; order cycle U2 = 1 week (input); on hand O2 = 20; on order P2 = 0. Invented item HM-205 (row 3): sales B3:I3 = 4, 5, 3, 4, 6, 5, 4, 4; K3 = 3; M3 = 3; U3 = 1; O3 = 8; P3 = 0. Invented item HM-310 (row 4): sales B4:I4 = 20, 22, 25, 18, 21, 19, 23, 22; K4 = 1; M4 = 10; U4 = 1; O4 = 25; P4 = 15. Count variance (sheet 2): system 20, counted 19, unit cost 12.50; threshold F2 = 50. All values are examples.

**4. Step-by-step instructions.**

1. Enter the synthetic values above. Use weeks for every time value (sales, lead time, order cycle).
2. Four-week average demand J: `=AVERAGE(F2:I2)` (weeks 5 to 8).
3. Lead-time demand L: `=J2*K2`. Reorder point N (the trigger): `=L2+M2`.
4. Position Q (stock on hand plus on order): `=O2+P2`.
5. Order-up-to level T (the target): `=N2+J2*U2`. This adds one order cycle of average demand to the trigger.
6. Trigger flag R: `=IF(V2<>"OK","CHECK INPUTS",IF(AND(Q2<=N2,T2>Q2),"YES","NO"))`. An order is raised only when the inputs pass the check, the position is at or below the trigger and the target is above the position. The input check in column V shows INCOMPLETE if any of the 13 inputs is blank and INVALID if any is negative or the order cycle is not above zero (Chapter 3).
7. Order quantity S: `=IF(R2="YES",ROUNDUP(T2-Q2,0),0)`. The quantity brings the position up to the target. No minimum order quantity is applied.
8. Count variance: in sheet Count variance, D3 = counted minus system; F3 = D3 times unit cost; G3 `=IF(ABS(F3)>$F$2,"YES","NO")`.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output (calculated by hand from the synthetic values).**

- HM-101: J2 = 12.5; L2 = 25; N2 = 31; T2 = 43.5; Q2 = 20; R2 = YES; S2 = 24 (ROUNDUP of 43.5 - 20).
- HM-205: J3 = 4.75; N3 = 17.25; T3 = 22.0; Q3 = 8; R3 = YES; S3 = 14.
- HM-310: J4 = 21.25; N4 = 31.25; T4 = 52.5; Q4 = 40; R4 = NO; S4 = 0 (position above the trigger).
- Boundary, position at the trigger (O2 = 31): R2 = YES; S2 = 13 (ROUNDUP of 43.5 - 31).
- Position at target (O2 = 43.5): R2 = NO; S2 = 0. The order is not raised again.
- Zero demand (B2:I2 = 0, O2 = 6): J2 = 0; T2 = N2 = 6; R2 = NO; S2 = 0. Equal values give no order.
- Count variance: F3 = -12.50; G3 = NO against threshold 50.

**7. Actual tested output.** Before publication the packaged worksheet was recalculated in LibreOffice Calc with these inputs. Normal case: J2, N2, R2, S2 = 24 and S3 = 14 matched the expected values (pass). Boundary at the trigger: S2 = 13 (pass). Position at target: R2 = NO (pass). Zero demand: S2 = 0 (pass). HM-310: T4 = 52.5, R4 = NO (pass). Count threshold set to 5: G3 = YES, G4 = NO, G5 = YES (pass). The worksheet has not been recalculated in Excel or Google Sheets themselves, so repeat the normal case in your own spreadsheet before relying on it.

**8. Common errors and edge cases.** A common error is to order ROUNDUP(N - Q) with a minimum of one unit. That brings the position only to the trigger, so the next check raises another order. The order-up-to rule avoids this. Mixing units (lead time in days with weekly sales) gives a wrong trigger: keep every time value in weeks. A count variance can be negative; the threshold uses the absolute value.

**9. Business implementation guidance.** Recalculate the trigger after each lead-time change. Review the safety stock and the order cycle with the supplier's actual delivery pattern. Keep the count sheet with a date and the name of the counter.

**10. Limitations and unverified points.** The policy is a standard order-up-to rule: a reorder point (lead-time demand plus safety stock) with an order that tops the position up to a target level. The choice of order cycle, safety stock and service level is the owner's decision; the workbook shows them as inputs. Demand is treated as stable over the four-week window; seasonal or promotional demand is not modelled. The worksheet does not forecast; it applies the rule to the figures you enter.


# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the methods in this book and do not describe real results. Each case shows the problem, what the owner did, what the owner's own records showed, and the limits of what those records can prove.

## B1. A homeware shop sets reorder points

**Original problem and existing process.** A hypothetical homeware shop ordered by looking at the shelves, and ran out of its best sellers several times a quarter.

**What the owner did.** The owner recorded eight weeks of sales for the top items, entered actual lead times from the order log (Chapter 11), and used the replenishment worksheet with an order-up-to rule (Chapter 3). Every draft order was approved by the owner (Chapter 4).

**Result (hypothetical, in the shop's own record).** Stock-outs for the top items fell over the next two quarters.

**Risks and limitations.** A promotion in the second quarter raised the average; the owner learned to flag promotion weeks (Chapter 12).

**Human verification.** The owner recalculated one item by hand each month and approved every order.

## B2. A shop uses one stock source for two channels

**Original problem and existing process.** A hypothetical gift shop kept separate stock figures for its shop and its website, and oversold online several times a month.

**What the owner did.** The owner moved to one stock source, set a small buffer for online availability (Chapter 7), and added a daily mismatch check.

**Result (hypothetical, in the shop's own record).** Oversells fell to a small number in the following quarter.

**Risks and limitations.** Deliveries entered late still caused mismatches; the owner added delivery entry to the closing checklist (Chapter 18).

**Human verification.** An assistant checked a sample of items across channels each day.

## B3. A bakery cleans its till data

**Original problem and existing process.** A hypothetical bakery's replenishment worksheet suggested orders that made no sense for one item.

**What the owner did.** An unusual-sales check in the daily close (Chapter 13) showed staff keying dozens on a single-roll item. The owner tidied item codes, relabelled till buttons and corrected the sales history with notes.

**Result (hypothetical, in the bakery's own record).** The suggested orders returned to sensible levels after the history was corrected.

**Risks and limitations.** Earlier weeks could only be corrected approximately; the owner flagged them.

**Human verification.** The owner approved every correction to the sales record.

## B4. A toy shop acts on its ABC analysis

**Original problem and existing process.** A hypothetical toy shop counted and ordered every item in the same way and had a back room full of slow movers.

**What the owner did.** An ABC analysis (Chapter 14) showed a few items producing most sales. The owner counted group A monthly, cleared the oldest slow movers through a time-limited markdown checked against the margin floor (Chapter 6), and stopped reordering several group C items, keeping two that were often bought with best sellers.

**Result (hypothetical, in the shop's own record).** Stock held in the back room fell, and group A stock-outs were lower over the following quarter.

**Risks and limitations.** The analysis used one year of sales; a new product line would need its own history.

**Human verification.** The owner approved every markdown and every discontinued item.

## B5. A candle maker reviews its marketplace channel

**Original problem and existing process.** A hypothetical candle maker listed its full range on a marketplace without calculating margin after fees.

**What the owner did.** A monthly channel review (Chapter 16) showed that the smallest candle made almost no profit there after fees and packaging. The owner removed it from the marketplace and created a bundle priced above the margin floor after fees.

**Result (hypothetical, in the maker's own record).** Margin after fees on the marketplace rose over the following months.

**Risks and limitations.** Platform fees can change; the owner recorded the fee terms with the date read and set a quarterly reminder to check them.

**Human verification.** The owner checked every listing against the product record before publishing.


# References

This book contains no market statistics. Its worked examples are hypothetical and are labelled as such. Sources checked on 2 December 2026:

- Google Docs Editors Help, Google Sheets function list: https://support.google.com/docs/table/25273 (AVERAGE, IF, AND, OR, ABS, ROUNDUP, COUNT, MIN and SUM are listed).
- Microsoft Support, Excel functions (alphabetical): https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188 (the same functions are listed).
- Your Europe (European Union), returns and the 14-day right to cancel online and distance purchases: https://europa.eu/youreurope/citizens/consumers/shopping/returns/index_en.htm
- GOV.UK, accepting returns and giving refunds: https://www.gov.uk/accepting-returns-and-giving-refunds

Pricing, product-safety, labelling, consumer-protection, marketing-consent and data-protection rules differ by country and platform. Check them for your market before automating any price or customer communication.

# Glossary

**Buffer (channel).** Stock held back from an online or marketplace channel to avoid overselling while updates run.

**Cycle count.** A count of a small group of items on a rotating schedule, instead of one full stocktake.

**Mismatch.** A difference between the stock count on one channel and the single stock source.

**Reorder point.** The stock level at which an order should be placed: lead-time demand plus safety stock.

**Safety stock.** Extra units held to cover variation in demand or delivery, set by the owner.

**Shrinkage.** Stock lost through damage, theft, error or unrecorded movement, measured as the value of variances.

**Single stock source.** The one record in which all stock movements are first recorded.
