# About this edition

This guide is for owners and managers of small shops, including physical stores, online shops and businesses selling through marketplaces. It shows which retail operations tasks can be automated with AI-assisted tools, which must keep a person's approval, and how to check each result by hand.

The focus is operations: product data, stock counts, replenishment, purchase orders, returns, pricing guardrails and omnichannel stock. Parts I to IV set out the method. Part V (Chapters 11 to 19) adds worked playbooks with computed examples for sales data, reorder arithmetic, ABC classes, count day, supplier scorecards, pricing and markdowns, product data and barcodes, returns and channel buffers, and daily routines. Part VI (Chapters 20 to 22) adds AI prompt recipes, three fictional stores, and exercises with answer keys. Single-task recipes are in EB003, and general business operations are in EB001 Chapter 10.

**How to use it.** Map your current routines in Chapter 1, fix your product data (Chapters 2 and 17), then add one automation at a time using the rollout in Chapter 10. All shops, names and figures in the worked examples are invented, and amounts carry no currency symbol.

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

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results in a simple table: prompt, tool, date, result, corrections made.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted. Author: Sharayu Gaigole.

General educational guidance. Consumer-protection, pricing, product-safety, labelling, data-protection and marketplace rules differ by country and platform and change over time. Check the rules that apply to your products and market before automating any price or customer communication. This book was prepared with AI assistance and has not been reviewed by a lawyer, accountant or other licensed professional. It is not legal, tax, accounting or financial advice.


::: {.part-royal}
# Chapter 1: Mapping Your Retail Routines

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


Retail is a set of repeating routines: receiving stock, pricing, selling, counting, ordering, handling returns and answering customers. Most small shops run these routines from memory, which works until staff change or volume grows. Automation should start with a map of these routines, because the map shows which steps are repetitive enough to automate and which carry risk that needs a person.

## The routine map

For each routine, record one line in a table:

| Routine | Frequency | Owner | Systems used | Time per cycle | Main error | Risk if wrong |
|--------------------------------------------------------------|--------------------------------------------------------|-----------------------------------|---------------------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|
| Receive delivery | Weekly | Stock lead | Paper note, spreadsheet | 45 min | Quantity mismatch | Low |
| Update prices | Monthly | Owner | Price list, till | 60 min | Old price on shelf | High |
| Reorder | Weekly | Owner | Stock sheet, supplier email | 30 min | Stock-out | High |
| Count stock | Monthly | Stock lead | Count sheet | 4 h | Counting error | Medium |
| Handle returns | Daily | Any staff | Till, return note | 5 min each | Refund error | High |

Fill the table with your own figures. The time column should come from a timer over at least two cycles, not from memory.

## What to automate first

Score each routine on four criteria from 1 to 3:

1. **Repetition:** how often the same steps happen.
2. **Structure:** whether inputs and outputs are predictable.
3. **Error cost:** what a mistake costs in money or customer trust (low scores are better to automate).
4. **Data readiness:** whether the data needed exists in one place.

Automate first where repetition and structure are high and error cost is low. Routines with high error cost (pricing, refunds) keep an approval gate even when AI assists.

## Three kinds of task

- **Draft and check tasks:** the tool drafts; a person checks and sends (order emails, replies, descriptions).
- **Calculate and flag tasks:** the tool calculates from data you supply and flags exceptions (reorder points, count variances).
- **Decide tasks:** a person decides; the tool may only summarise options (prices, clearance, supplier choice).


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical independent homeware shop ("Hearth & Home", a fictional name) mapped eight routines. Replenishment and count variance were scored as high-repetition and well-structured, so they were automated first. Price changes were scored high on error cost, so they stayed manual with an approval step. The owner's timer showed that counting took four hours a month before the change; the measure is kept in Chapter 10.*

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


::: {.part-royal}
# Chapter 2: Product Data Quality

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


Every retail automation depends on product data: SKUs, names, sizes, colours, prices, costs, suppliers and stock locations. If the data is inconsistent, automated replenishment, listings and reports are inconsistent too. Data quality work is the first and least glamorous step, and AI tools are useful here, because they can find inconsistencies quickly, as long as a person approves every change.

## The product data standard

Write one standard for each product record. A simple version has these fields, each with a rule:

| Field | Rule |
|------------------------------------------------------------------------------------|----------------------------------------------------|
| SKU | Unique; never reused after a product is discontinued |
| Name | Follows the naming pattern: type, attribute, size (for example, "Oak Shelf 80 cm") |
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


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical stationery shop ("Paper Lantern", a fictional name) found 41 products with prices that differed between the till and the price list. The owner checked the price list against the most recent supplier invoices, corrected 36 entries, and recorded the four others as queries for the supplier. After the import, a sample of ten products matched the invoices.*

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


::: {.part-royal}
# Chapter 3: Demand and Replenishment Basics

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


::: {.part-emerald}
# Chapter 4: Purchase Orders and Approvals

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

When goods arrive, compare the delivery note with the purchase order and the supplier invoice before the invoice is paid (see the companion book EB006, which covers matching orders, receipts and invoices). Record any shortage or damage the same day.

Chapter 15 adds a supplier scorecard and a receiving routine for this check.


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


::: {.part-emerald}
# Chapter 5: Stock Counts and Shrinkage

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
From this count sheet (item, system quantity, counted quantity, unit cost), calculate each variance (counted minus system), the value of each variance (variance times unit cost), and the total. List items with a value above [threshold]. Do not assign a cause. Count sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Keeping shrinkage in proportion

Compare the total variance value with your stock value at cost each month. Do not set a fixed percentage target until you have several months of reliable counts; early figures reflect the cleaning-up of the records, not the true rate.

Chapter 13 shows how to rank items into classes and set count frequencies, and Chapter 14 is the working procedure for a count day, with a valued example.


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


::: {.part-emerald}
# Chapter 6: Pricing Guardrails and Clearance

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


Chapter 16 supplies the arithmetic: margin and markup, tax-inclusive prices, markdown ladders and the extra volume a promotion needs.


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


::: {.part-orange}
# Chapter 7: Omnichannel Stock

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

Chapter 18 shows how to size a channel buffer from the update gap and the other channels' peak sales.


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


::: {.part-orange}
# Chapter 8: Returns and Exchanges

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


Chapter 18 adds return-rate and grading arithmetic and a note on statutory return rights, which differ by market.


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


::: {.part-orange}
# Chapter 9: Customer Messages and Consent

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


Retail customers hear from shops through receipts, order updates, newsletters and promotions. Each type of message has different rules: order messages are part of the service, while promotions often carry rules about consent and opt-out that differ by market. Automating messages without a clear map of these rules is a common source of complaints and legal risk. This chapter sets out the message types, the consent record, and the rules for automation.

## Three message types

1. **Service messages:** order confirmation, dispatch, return outcome. These relate to a transaction the customer made.
2. **Relationship messages:** loyalty points, reminders of a product bought before, a personal thank-you. Rules differ by market; check them.
3. **Promotional messages:** offers and newsletters. Depending on the market and the channel, these may need the customer's prior consent, a working opt-out, or both.

Rules differ by market and by channel. As one example, the United States Federal Trade Commission's business guide to its CAN-SPAM rules (checked on 8 December 2026) describes an opt-out system for commercial email rather than a prior-consent system: each message must give a clear way to opt out, and an opt-out request must be honoured within 10 business days. That is one country's rule for one channel. Text messages, other countries and other channels have different rules, which this book does not state. This book is general guidance prepared with AI assistance and not reviewed by a lawyer, so check the rules for your market with the official source or a professional adviser.

The consent record below is a stricter practice than some markets require. It is recommended because it is simple to apply and easy to audit, and you may choose it even where the law allows less.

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


::: {.part-navy}
# Chapter 10: Governance and the 90-Day Rollout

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


Automation in a shop changes what happens to stock, prices and customers. It needs the same discipline as any other change: written rules, tests, owners, logs and a way to switch it off. This chapter closes the core method (Parts I to IV): it sets out the governance layer and a 90-day rollout. Parts V and VI that follow add worked playbooks, prompt recipes, case studies and exercises. Add one automation at a time, and keep the previous manual process available until the new one has passed its checks.

## The automation register

Keep one register with a line for each automation:

| Automation | Purpose | Owner | Approval point | Test record | Log location | Switch-off step |
|------------------------------------------------------------------------------------|---------------------------------------------|-----------------------------------|---------------------------------------------------|----------------------------------------|---------------------------------------------------|-------------------------------------------------------------|

Each automation is added to the register only after its tests are recorded (see the testing method in the companion books EB001 and EB003).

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



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical toy shop ("Playhouse Market", a fictional name) ran its stock-mismatch routine alongside the manual count for four weeks. The automation found all the variances the manual count found, plus one the manual count had missed. The owner then made the automation the primary routine, kept the manual count for the high-value items, and recorded the switch-off steps in the register.*

:::

## Closing note for the core method

Retail automation works when the shop knows its routines, its data is clean, every money or customer decision has an owner, and every automation can be checked and stopped. The tools change quickly; this discipline does not. The chapters that follow (11 to 22) put numbers on each routine so that you can practise them before you apply them.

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


::: {.part-emerald}
# Chapter 11: Reading Your Sales Data

::: {.chapter-tag}
PART V · CHAPTER 11
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Flag promotion, stock-out and closure weeks before averaging.
- Compare a plain and an adjusted average and explain the difference.
- Test a forecasting window with error and bias.
- Read a seasonal index.
:::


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



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are twelve weeks of unit sales for one item and a list of flagged weeks with the reason for each flag: [paste weeks, sales, flags]. Calculate (1) the average of the last four weeks that are not flagged and (2) the plain average of the last four weeks. Show each addition and division. Do not decide which figure to use and do not add any week that is not listed.
Return the answer as a short table, then one line per figure showing the arithmetic.
Check that every number you quote is in the input; mark anything else as NOT IN INPUT.
```
:::


Check the result against your own calculation for at least one item.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical home-and-gift shop ("Lantern Lane", a fictional name used through Part V) kept a promotion column in its sales sheet for the first time. When it rebuilt its reorder points with promotion weeks left out, three items showed lower averages than before and two showed no change. The owner recorded the three adjustments with their reasons and checked one by hand before changing the worksheet.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every week has a flag column: promotion, stock-out, closure or none.
- [ ] Averages are built from unflagged weeks, and every exclusion has a reason on record.
- [ ] A method is tested on past weeks before it is trusted, using error and bias.
- [ ] Seasonal items are planned from an index or last year's same period, not from the last four weeks.
- [ ] One item is recalculated by hand each time the method changes.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Flagging weeks after seeing the number.**
- **Reading a stock-out week as low demand.**
- **Planning a seasonal peak from the average of the weeks just before it.**
- **Testing a forecasting method on four weeks and calling it proven.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Sales are not demand: flag the weeks that distort them.
- Flag before you look at the number.
- A test on four weeks shows how a method behaved, not that it is better.
- Plan a seasonal peak from an index or last year, not the weeks before it.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Add a flag column to twelve weeks of one item's sales, calculate the plain and adjusted four-week averages, and record every exclusion with its reason.
:::
:::
:::


::: {.part-emerald}
# Chapter 12: Reorder Arithmetic, Worked Through

::: {.chapter-tag}
PART V · CHAPTER 12
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Choose safety stock by two methods and compare them.
- Calculate the reorder point, order-up-to level and order quantity.
- Apply pack sizes and minimum orders in the draft order.
- Show the effect of a longer lead time.
:::


Chapter 3 defined the reorder point, and Appendix A showed the workbook formulas. This chapter works through the whole chain for three items: how to choose safety stock, how the reorder point and the order-up-to level follow, how supplier pack sizes change the order, and what happens when the lead time moves. The numbers are invented. The method is the same one the replenishment workbook uses: the reorder point is the trigger, the order-up-to level is the target, and the quantity brings the position up to the target. Every value for safety stock and order cycle is a per-item input that the owner sets; the book does not recommend universal values.

## Four terms

- **Position:** stock on hand plus stock on order.
- **Lead-time demand:** average weekly demand times the lead time in weeks.
- **Reorder point:** lead-time demand plus safety stock. When the position is at or below it, an order is due.
- **Order-up-to level:** the reorder point plus one order cycle of average demand. The order quantity is this level minus the position.

Using the order-up-to level matters. If you order only up to the reorder point, the position is still at the trigger after the order is placed, and the next check raises another order. Appendix A records this defect in an earlier version of the workbook.

## Step 1: Average demand

Three items, each with eight weeks of clean sales (no flagged weeks):

| Item | Weekly sales, oldest first |
|-----------------------------------------|----------------------------------------------------|
| LL-210 Cushion cover | 22, 25, 21, 24, 23, 26, 22, 24 |
| LL-318 Ceramic jug | 9, 14, 6, 11, 8, 13, 10, 9 |
| LL-405 Tea towel set | 41, 38, 45, 52, 40, 47, 44, 43 |
Lead times are 2, 3 and 1 weeks, and order cycles are 1, 2 and 1 weeks.

## Step 2: Choosing safety stock

Safety stock is extra stock held in case demand or delivery is higher than average. It is a decision, not a result. Two simple ways to size it are shown here, so that you can see how much the answer depends on the method.

**The peak-week buffer.** Take the highest weekly sales, subtract the average, and multiply by the lead time. This is a rule of thumb in this book. It has no stated service level behind it: it just says "cover a lead time of peak-week selling". It is easy to explain and to check by hand.

**The standard-deviation method.** A standard textbook formula for constant lead time is safety stock = z × standard deviation of weekly demand × square root of the lead time in weeks, where z comes from the service level you want to aim for. At a 95% service level, z is about 1.65. The formula assumes demand varies in a bell-shaped way from week to week, which real sales only roughly follow, and a short history gives a rough standard deviation. Treat the result as an input to your decision.

| Item | Average | Lead time | Highest | Peak buffer | Std dev | z buffer |
|-------------------------------------------------------|---------------------------------------------:|-----------------------------:|---------------------------------------------:|----------------------------------------:|------------------------:|----------------------------------------:|
| LL-210 | 23.38 | 2 | 26 | 5.3 | 1.69 | 3.9 |
| LL-318 | 10.00 | 3 | 14 | 12.0 | 2.62 | 7.5 |
| LL-405 | 43.75 | 1 | 52 | 8.3 | 4.40 | 7.3 |

Columns: Average is average weekly demand over the 8 weeks; Lead time is in weeks; Highest is the highest weekly sales; Peak buffer is (highest − average) × lead time; Std dev is the standard deviation of weekly demand; z buffer is 1.65 × std dev × √lead time.

For the cushion cover, the standard deviation is 1.69 and the z-method gives 3.9 units. For the jug, the standard deviation is 2.62 and the z-method gives 7.5. For the tea towels it is 4.40 and 7.3. The jug is a good lesson: its weekly sales swing a lot and its lead time is long, so the peak-week buffer (12.0 units) is larger than the z-method (about 7.5 units). Neither is "right". Pick one method per item class, write down why, and review it when the counts show you stock-outs or excess.

In this example the owner rounds the peak-week buffer up to whole units: 6, 12 and 9.

## Step 3: Reorder point and order-up-to level

| Item | Lead-time units | Safety stock | Reorder point | Cycle (wks) | Cycle units | Order-up-to |
|-------------------------------------------------------|--------------------------------------------------------:|----------------------------------------:|---------------------------------------------:|-----------------------------------:|-----------------------------------:|-------------------------------------------------------------------:|
| LL-210 | 46.75 | 6 | 52.75 | 1 | 23.38 | 76.13 |
| LL-318 | 30.00 | 12 | 42.00 | 2 | 20.00 | 62.00 |
| LL-405 | 43.75 | 9 | 52.75 | 1 | 43.75 | 96.50 |

Columns: Lead-time units is lead-time demand; Cycle is the order cycle in weeks; Cycle units is average weekly demand times the cycle; Order-up-to is the reorder point plus the cycle units.

Read the first row. Lead-time demand is 23.375 × 2 = 46.75. Adding safety stock 6 gives a reorder point of 52.75. One order cycle of demand (23.375 × 1) is added to reach the order-up-to level of 76.125. Quantities in a real worksheet are in whole units, so the trigger comparison is made with the decimals and the order quantity is rounded up at the end.

## Step 4: The order

Positions and supplier terms are now added. The cushion cover supplier has a minimum order of 24 and sells in packs of 12. The jug supplier has a minimum of 12 and packs of 6. The tea towel supplier has a minimum of 48 and packs of 12.

| Item | On hand + on order | Position | Reorder point | To reach level | Minimum / pack | Order |
|-------------------------------------------------------|-----------------------------------:|---------------------------------------------------:|---------------------------------------------:|-----------------------------------:|---------------------------------------------:|-----------------------------------:|
| LL-210 | 40 + 10 | 50 | 52.75 | 27 | 24 / 12 | 36 |
| LL-318 | 30 + 0 | 30 | 42.00 | 32 | 12 / 6 | 36 |
| LL-405 | 60 + 0 | 60 | 52.75 | 0 | 48 / 12 | 0 |

An order of 0 means no order is due.

For the cushion cover the position is 50 (40 on hand and 10 on order), which is below the reorder point of 52.75, so an order is due. The quantity to reach the level is 76.125 − 50 = 26.125, rounded up to 27. The pack size of 12 rounds 27 up to 36. For the jug the position is 30, below its reorder point of 42, and the quantity to reach 62 is 32, rounded up to a whole number of packs of 6: 36. The tea towels have a position of 60, above the reorder point of 52.75, so there is no order.

Pack sizes and minimums are supplier terms, not part of the reorder logic. The workbook does not apply a minimum order quantity; apply them in the draft order (Chapter 4) and record that you did.

## What a longer lead time does

Lead time moves the reorder point a lot, because it multiplies average demand. For the cushion cover with safety stock held at 6:

| Lead time (weeks) | Lead-time demand | Safety stock held | Reorder point |
|---------------------------------------------:|--------------------------------------------------------:|----------------------------------------:|---------------------------------------------:|
| 1 | 23.38 | 6 | 29.38 |
| 2 | 46.75 | 6 | 52.75 |
| 3 | 70.13 | 6 | 76.13 |
| 4 | 93.50 | 6 | 99.50 |

If the supplier moves from 2 weeks to 3, the reorder point rises from 52.75 to 76.125. Nothing about the shop changed, but the trigger moved. This is why a lead-time change must be recorded and the worksheet updated on the same day. It is also why Chapter 15 measures actual lead times.

## An alternative for quantity: the economic order quantity

The economic order quantity (EOQ) formula balances the cost of placing an order against the cost of holding stock: EOQ = √(2 × annual demand × cost per order ÷ holding cost per unit per year). It assumes steady demand. With invented inputs of 1,248 units a year, an order cost of 18.00 and a holding cost of 3.20 per unit per year, the EOQ is 118.5 units, or about 10.5 orders a year. The yearly cost of ordering plus holding is 379.17 at that size, 529.28 at an order size of 50 and 554.88 at 300. The cost curve is flat near the minimum: an order size of 96, a multiple of a pack of 12, costs 387.60, only about 2.2% more than the minimum, so a pack-size multiple close to the EOQ is fine. The formula needs ordering and holding costs that most small shops have not measured, which is why the workbook uses the order-up-to rule. If you want to use EOQ, measure those two costs first.

## Using AI here



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item below, calculate lead-time demand (average weekly demand times lead time), reorder point (lead-time demand plus safety stock), order-up-to level (reorder point plus average weekly demand times order cycle), and the order quantity (level minus position, rounded up to a whole number, then up to the pack size, and not below the minimum order). Items: [paste item, average weekly demand, lead time in weeks, safety stock, order cycle in weeks, on hand, on order, minimum order, pack size]. Do not change safety stock, lead time or any other input.
Return a table with one row per item and a column for each result, then show the arithmetic for the first row.
Verify that each input appears in my data; mark any value you had to assume as ASSUMED.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*The owner of a hypothetical shop ("Lantern Lane") set the safety stock of her three busiest items with the peak-week buffer and wrote the method in the worksheet notes. A supplier then changed its lead time from 2 to 3 weeks. She changed one cell, the worksheet raised the reorder point of one item above its position, and the order draft appeared the next day. She checked that item by hand before approving it.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each item has a recorded lead time, order cycle and safety stock, with the reason for each.
- [ ] The order is raised from position (on hand plus on order), not from on hand alone.
- [ ] Order quantity brings the position up to the order-up-to level and is rounded up to whole units.
- [ ] Pack sizes and minimum orders are applied in the draft, not hidden in the worksheet.
- [ ] A lead-time change is recorded and the reorder point recalculated the same day.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Ordering up to the reorder point, so the next check orders again.**
- **Using stock on hand and forgetting stock on order.**
- **Treating a formula result for safety stock as the final answer.**
- **Mixing days and weeks in one calculation.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Order from the position, not from stock on hand.
- Order up to the level, not just to the reorder point.
- Safety stock is a decision, and two methods can give two answers.
- Record every lead-time change and recalculate the same day.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Work one of your own items through every step of this chapter, compare two safety-stock methods, and record the one you choose and why.
:::
:::
:::


::: {.part-emerald}
# Chapter 13: ABC Classes, Count Frequency and Slow Stock

::: {.chapter-tag}
PART V · CHAPTER 13
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Rank items by annual cost value with a written cut-off rule.
- Turn classes into a count schedule.
- Calculate weeks of cover.
- Set a review rule for slow stock.
:::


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



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this list (SKU, units sold in the last 52 weeks, unit cost) calculate annual cost value for each item (units times unit cost), rank from highest to lowest, show the cumulative percentage of the total, and assign class A, B or C using this rule: A if the cumulative share before the item is under [A cut-off] percent, B if under [B cut-off] percent, otherwise C. List: [paste]
Return a table with one row per SKU and the columns SKU, annual value, share, cumulative share, class. Show the arithmetic for the first three rows.
Check that the total equals the sum of the rows and mark anything you cannot compute as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical shop ("Lantern Lane") had counted every product once a year. After it ranked its range, it counted the top-class items every four weeks and the long tail twice a year. The first review showed two class A items with repeated variances, both from the same cause (unrecorded phone orders), which a once-a-year count had never revealed.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Items are ranked by annual cost value with a written cut-off rule.
- [ ] A count schedule matches each class, with triggers for out-of-turn counts.
- [ ] Weeks of cover is calculated for slow items, with a written review rule.
- [ ] Any manual change of class has a recorded reason.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Treating the textbook percentages as rules.**
- **Counting only class A and never touching the rest.**
- **Marking down slow stock without checking its cost first.**
- **Re-ranking with changed cut-offs and reading the change as news.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- There are no fixed ABC thresholds; write down yours.
- Count valuable items more often and the tail less often.
- Weeks of cover screens; the owner decides.
- Record the reason for any manual change of class.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Rank your twenty highest-selling items by annual cost value, assign classes with your cut-offs, and write a count schedule.
:::
:::
:::


::: {.part-emerald}
# Chapter 14: Running a Count Day

::: {.chapter-tag}
PART V · CHAPTER 14
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Prepare and run a blind count.
- Value variances and report net and gross totals.
- Record causes from a fixed list.
- Read a six-month trend.
:::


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



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this count sheet (SKU, system quantity, count 1, count 2, unit cost), use count 2 where it exists, calculate each variance and its value, the net total, the gross total (ignoring signs), the stock value at system quantity and cost, and the gross variance as a percentage of stock value. List SKUs whose absolute variance value is above [threshold]. Do not assign a cause. Count sheet: [paste]
Return one table and then the totals, with the arithmetic for three rows.
Verify that no SKU is missing or duplicated; mark anything you cannot match to the input as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical shop ("Lantern Lane") changed from showing counters the system quantity to a blind sheet. In the next count, the number of items with a variance rose, because some earlier counts had simply confirmed the system. The owner kept the blind sheet and recorded that the first rise was caused by the method, not by new losses.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The count sheet is blind, and counters are not the only people who update stock.
- [ ] Items above the value threshold are counted twice, with a third count if they differ.
- [ ] Variances are valued, and both net and gross totals are shown.
- [ ] Causes come from a fixed list, including "unknown".
- [ ] System adjustments are approved and logged with old and new quantity.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Showing the system quantity to the counter.**
- **Reading a falling net variance as better control when surpluses are cancelling shortages.**
- **Writing a cause because the form needs one.**
- **Comparing your percentage with a figure from outside without the same method.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Show counters a blank sheet, not the system quantity.
- Gross variance shows accuracy; net variance shows value effect.
- Unknown is an honest cause.
- Adjust the system only with a recorded cause and approval.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Run a blind count of twelve items, value the variances, and record the cause of every variance above your threshold.
:::
:::
:::


::: {.part-emerald}
# Chapter 15: Supplier Scorecards and Receiving

::: {.chapter-tag}
PART V · CHAPTER 15
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Keep a delivery log.
- Calculate on time, in full and on time and in full.
- Use measured lead time in the reorder point.
- Raise a shortage and damage claim.
:::


Every reorder point rests on a promise from a supplier: this much, by this day. When the promise fails, safety stock covers the gap, and covering the gap costs money. A supplier scorecard turns your delivery records into a few numbers so that you can see which suppliers are keeping their promises, which need a conversation, and how much buffer their lateness is costing you. This chapter also sets out a receiving routine and a claim for shortages and damage. All figures are invented.

## What to record on every delivery

For each delivery, one line in a delivery log:

| Field | Why it matters |
|------------------------------------------------|-----------------------------------------------|
| Order number, supplier, SKU | Links the delivery to the order |
| Promised date, date received | Gives days late |
| Quantity ordered, quantity delivered | Gives shortage or excess |
| Quantity damaged or wrong | Gives usable quantity |
| Received by, date entered | Shows who checked it |
| Note | Anything the delivery note did not show |

The log is the source for everything below. A scorecard built from memory is an opinion.

## Four measures

- **On time:** the share of deliveries that arrived on or before the promised date. Decide before you start whether a delivery one day late counts as on time (a grace period). This example uses no grace period: any lateness counts.
- **In full and undamaged:** the share of deliveries where the quantity delivered equals the quantity ordered and nothing was damaged or wrong.
- **On time and in full:** the share of deliveries that meet both conditions.
- **Actual lead time:** the quoted lead time plus days late, averaged, with the spread (standard deviation) as a measure of how unpredictable it is.

A fifth figure, usable units divided by units ordered, shows the size of the loss rather than how often it happens.

## Three suppliers, ten deliveries each

| Supplier | On time | In full and undamaged | On time and in full | Usable units ÷ ordered | Mean actual lead time (days) | Std dev of lead time | Latest (days) |
|----------------------------------------------------------------------|-----------------------------:|--------------------------------------------------------:|-----------------------------:|---------------------------------------------:|----------------------------------------:|-----------------------------:|----------------------------------------:|
| Northfield Ceramics (quoted 14 days) | 7 of 10 | 7 of 10 | 5 of 10 | 98.9% | 14.4 | 0.70 | 2 |
| Brightwave Textiles (quoted 10 days) | 6 of 10 | 7 of 10 | 3 of 10 | 98.0% | 11.4 | 1.96 | 5 |
| Cornerstone Candles (quoted 7 days) | 0 of 10 | 7 of 10 | 0 of 10 | 96.5% | 11.1 | 1.66 | 7 |

Northfield delivered 7 of 10 on time, with 3 deliveries late by 1 to 2 days. Of its 10 deliveries, 7 were in full and undamaged. The two measures fail on different deliveries, which is why on time and in full is only 5 of 10, not 7. Its usable units were 98.9% of what was ordered. Brightwave delivered 6 of 10 on time and 7 in full and undamaged, with 3 of 10 meeting both. Cornerstone delivered none of its ten deliveries on time; its average lead time is 11.1 days against a quote of 7. In this invented comparison, Cornerstone is the one whose reorder points need rethinking before the shop changes anything else.

Read the table for patterns, not just totals. If most late deliveries come in a certain month, the cause may be seasonal, and a conversation with the supplier may fix it. If one supplier's shortages are always on the same product, the problem may be that product.

## What lateness costs in stock

A late delivery is covered by stock on the shelf. For an item that sells 3.4 units a day, the extra units needed to cover the latest delivery seen are:

| Supplier | Latest delivery (days late) | Extra units to cover it at 3.4 units a day |
|----------------------------------------------------------------------|---------------------------------------------------:|-----------------------------------:|
| Northfield Ceramics | 2 | 6.8 |
| Brightwave Textiles | 5 | 17.0 |
| Cornerstone Candles | 7 | 23.8 |

The numbers are small for one item and large across a range. Use the actual lead time in the worksheet (Chapter 12), not the quoted one. If a supplier's actual average lead time is 11.1 days against 7 quoted, a reorder point built on 7 will be too low. Conversely, a supplier who becomes more reliable lets you lower safety stock, but wait for several months of records before you do.

## A conversation with the supplier

A scorecard is not a threat. Use it to ask questions: what causes the lateness, what lead time can you reliably quote, can the minimum order or pack size change, is there a better delivery day. Write the agreed lead time and the date agreed in the product record (Chapter 2), and set a date to review it.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short, polite email to a supplier about delivery performance. Use only these facts: [paste supplier name placeholder, number of deliveries, number late, longest delay in days, number short or damaged]. State the facts, ask what caused them, ask what lead time the supplier can quote reliably, and propose a review date: [date]. Do not mention penalties, price changes or legal terms. Keep it under 120 words.
Check that every number in the email appears in my facts; mark anything else as NOT IN INPUT.
```
:::


A person reads, edits and sends it. The email goes out under your name.

## Receiving routine

1. **Check the delivery note against the purchase order** before signing. Count cartons and look for outer damage.
2. **Open and count.** Count units, not only cartons. Check a sample of unit codes against the order.
3. **Record shortages and damage the same day**, with a photo of damage where practical.
4. **Quarantine** damaged or wrong items in a labelled place; they are not stock.
5. **Enter only what you accept** into the stock record, so the system matches the shelf.
6. **Raise a claim** with the supplier within the period in your terms of trade.
7. **Hold the invoice** until the quantities are agreed, then pay what was accepted (see EB006 on matching orders, receipts and invoices).

## A shortage and damage claim

A delivery of 96 cushion covers at a cost of 6.80 each arrived with 90 units, of which 2 were damaged.

| Line | Ordered | Delivered | Damaged | Short | Unit cost | Credit to request |
|-----------------------------------------|---------------------------------------------:|--------------------------------------------------------:|---------------------------------------------:|-----------------------------------:|-----------------------------:|---------------------------------------------:|
| LL-210 Cushion cover 45 cm | 96 | 90 | 2 | 6 | 6.80 | 40.80 |
| Damaged units (separate line) |  |  | 2 |  | 6.80 | 13.60 |
| **Total credit to request** |  |  |  |  |  | **54.40** |

The shortage is 96 − 90 = 6 units, 6 × 6.80 = 40.80. The damaged units are separate: 2 × 6.80 = 13.60. The credit to request is 54.40. Whether the supplier owes it depends on your terms of trade; the claim states the facts and asks.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical shop ("Lantern Lane") built a delivery log for its three main suppliers. After three months, one supplier's lateness was clear in the log, not just in memory. The owner changed the lead time in the worksheet to the measured average, asked the supplier for a reliable day of the week, and agreed to review again in three months.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every delivery is logged with promised date, received date, ordered, delivered and damaged quantities.
- [ ] The grace period for "on time" is decided before scoring.
- [ ] Actual lead times, not quoted ones, feed the reorder point.
- [ ] Shortage and damage claims are raised the same week with the facts.
- [ ] The stock record shows only what was accepted.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Scoring a supplier from memory.**
- **Using the quoted lead time after the log shows another one.**
- **Entering the ordered quantity as received.**
- **Paying an invoice before the delivery is checked.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A scorecard built from memory is an opinion.
- Decide the grace period before scoring.
- Use actual lead time, not quoted.
- Record only accepted quantities in stock.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Log ten deliveries from one supplier, calculate the four measures, and compare the average lead time with the quoted one.
:::
:::
:::


::: {.part-emerald}
# Chapter 16: Pricing Arithmetic and Markdown Plans

::: {.chapter-tag}
PART V · CHAPTER 16
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Separate margin from markup.
- Work back from a tax-inclusive price.
- Calculate the volume a promotion needs.
- Compare a markdown ladder with a single cut.
:::


Chapter 6 sets out the guardrails around prices: what must not change without approval, how to check consistency and what a clearance plan must contain. This chapter supplies the arithmetic behind those guardrails. It does not recommend a pricing strategy or a price. It shows how to calculate margin, how to work back from a tax-inclusive shelf price, how to compare a markdown ladder with a single cut, and how many extra units a promotion has to sell to earn what the full price would have. All figures are invented.

## Margin and markup

Two words are often mixed up. **Markup** is the extra added to cost, as a share of cost. **Margin** is the difference between price and cost, as a share of price. For the same price they give different percentages.

| Markup on cost | Price (cost 10.00) | Margin per unit | Margin as % of price |
|-----------------------------------------:|----------------------------------------:|----------------------------------------:|----------------------------------------:|
| 20% | 12.00 | 2.00 | 16.7% |
| 30% | 13.00 | 3.00 | 23.1% |
| 40% | 14.00 | 4.00 | 28.6% |
| 50% | 15.00 | 5.00 | 33.3% |
| 75% | 17.50 | 7.50 | 42.9% |
| 100% | 20.00 | 10.00 | 50.0% |

A markup of 50% gives a margin of 33.3%, and a markup of 100% gives a margin of 50.0%. If a supplier says "we work on 50%" and you hear 50% margin, the price will be wrong. State which one you mean every time.

To work from a target margin to a price, divide cost by (1 − margin):

| Target margin on price | Price needed (cost 10.00) | Equivalent markup on cost |
|----------------------------------------:|----------------------------------------:|-------------------------------------------------------------:|
| 30% | 14.29 | 42.9% |
| 40% | 16.67 | 66.7% |
| 50% | 20.00 | 100.0% |
| 60% | 25.00 | 150.0% |

A 40% margin on a cost of 10.00 needs a price of 16.67 (10.00 ÷ 0.60), which is a markup of 66.7%. A 60% margin needs 25.00 (10.00 ÷ 0.40), a markup of 150.0%.

## Working back from a tax-inclusive price

Many shelf prices include a sales tax. Margin must be calculated on the price before tax, because the tax is not yours to keep. This example uses a tax rate of 10%, which is an invented number for the exercise and not a rate of any country. Check the rule for your own market with your accountant.

| Step | Working | Result |
|---------------------------------------------|---------------------------------------------|----------------------------------------:|
| Shelf price (includes the invented 10% tax) | given | 24.20 |
| Price before tax | 24.20 ÷ 1.10 | 22.00 |
| Tax inside the price | 24.20 − 22.00 | 2.20 |
| Cost | given | 13.00 |
| Margin on the price before tax | (22.00 − 13.00) ÷ 22.00 | 40.9% |
| Wrong: margin on the tax-inclusive price | (24.20 − 13.00) ÷ 24.20 | 46.3% |

The margin on the price before tax is 40.9%. Calculated on the tax-inclusive price, the same item appears to have a margin of 46.3%, which overstates what the shop earns. Make sure that every report states whether prices are with or without tax.

## Price points

A shelf price is often chosen from a short list of endings. The arithmetic of each ending is easy to check. With a cost of 6.10:

| Candidate shelf price (cost 6.10) | Margin per unit | Margin as % of price |
|--------------------------------------------------------:|----------------------------------------:|----------------------------------------:|
| 11.99 | 5.89 | 49.1% |
| 12.20 | 6.10 | 50.0% |
| 12.50 | 6.40 | 51.2% |
| 12.99 | 6.89 | 53.0% |

The difference between 11.99 and 12.99 is 1.00 per unit, and in this example it moves the margin from 49.1% to 53.0%. Whether customers respond to that difference is a question for your own sales records. This book does not claim that any price ending sells better.

## How many more units does a promotion need?

A price cut reduces the margin on every unit. To earn the same total margin, you must sell more units. The extra volume needed is the old margin divided by the new margin, minus 1. With a cost of 12.00 and a price of 29.00:

| Price cut | New price | New margin per unit | Extra units needed to keep the same margin money |
|-----------------------------------:|-----------------------------------:|----------------------------------------:|----------------------------------------:|
| 10% | 26.10 | 14.10 | 20.6% |
| 15% | 24.65 | 12.65 | 34.4% |
| 20% | 23.20 | 11.20 | 51.8% |
| 25% | 21.75 | 9.75 | 74.4% |
| 30% | 20.30 | 8.30 | 104.8% |

At a 20% cut the new price is 23.20, and the margin falls from 17.00 to 11.20. The shop must sell 51.8% more units to earn the same margin money. At a 30% cut it must sell 104.8% more, which is more than double. Compare these numbers with your own record of what past promotions added. If a promotion has never lifted units by that much, it has lowered your margin. A promotion can still be right (to clear stock, to bring in customers), but that is a decision with a known cost.

## Markdown ladder or single cut

A shop has 60 units of an item with a cost of 12.00 and a price of 29.00. Plan 1 is a ladder: 20% off in week 1, 35% in week 2, 50% in week 3. Plan 2 is one cut of 40% for the same three weeks. The units sold below are invented. They are the owner's assumptions, because nothing in this book can predict sales.

| Week | Price step | Price | Units sold | Revenue | Margin |
|-----------------------------------------|-----------------------------------|-----------------------------------:|-----------------------------------:|---------------------------------------------:|----------------------------------------:|
| Week 1 | 20% off | 23.20 | 14 | 324.80 | 156.80 |
| Week 2 | 35% off | 18.85 | 18 | 339.30 | 123.30 |
| Week 3 | 50% off | 14.50 | 16 | 232.00 | 40.00 |
| **Ladder total** |  |  | **48** | **896.10** | **320.10** |

| Plan | Units sold | Revenue | Margin on sold units | Units left | Cost of units left |
|--------------------------------------------|-----------------------------------:|---------------------------------------------:|----------------------------------------:|-----------------------------------:|-----------------------------------:|
| Ladder: 20%, 35%, 50% off | 48 | 896.10 | 320.10 | 12 | 144.00 |
| One cut: 40% off for the same 3 weeks | 38 | 661.20 | 205.20 | 22 | 264.00 |

The ladder sold 896.10 of revenue and made a margin of 320.10 on the 48 units sold, leaving 12 units (cost 144). The single cut sold 38 units for 661.20 with a margin of 205.20, leaving 22 units (cost 264). With these assumptions, the ladder earns more and leaves less. With other assumptions it might not. Compare plans on the same measures, and use the plan's stop rule (Chapter 6) to end early if weekly sales are lower than the plan assumed.

Four checks before approving any markdown:

1. The lowest price is not below cost, unless the owner has decided so in writing.
2. The price is changed in every channel (shelf label, till, online, marketplace) on the same day.
3. The reason for the markdown is recorded: overstock, damage, end of season or other.
4. The date of review is set.

## Some markets regulate how you show discounts

Some markets have rules about how a shop may show a reduced price, such as what the earlier price may be, how long it must have been charged, or what a "was" price means. Rules differ by country and change. This book does not state any such rule. Before you show "was" and "now" prices, check the rules for your market with the official consumer-protection body or a professional adviser.

## Using AI here



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For SKU [code] with unit cost [amount] and original price [amount], and these planned markdown steps (price cut percentage, units expected to sell): [paste], calculate for each step the price, revenue, margin per unit, margin on units sold, then the total revenue, total margin, units left and the cost of the units left. Mark any step where the price is below cost. Do not recommend a plan and do not change any number.
Return a table with one row per step plus a totals row, then show the arithmetic for step 1.
Check that the units sold plus units left equal the starting units; mark anything missing as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical shop ("Lantern Lane") planned a 30% discount on a slow ceramic range. The owner used the volume formula and saw that the shop would need to sell more than double the usual units to earn the same margin. She chose a smaller cut on two items, and a bundle for the rest, and recorded the decision and the stop rule.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every report says whether prices include tax, and margin is calculated before tax.
- [ ] Margin and markup are labelled, and the right one is used for the price.
- [ ] Each promotion has its break-even volume calculated and compared with past results.
- [ ] A markdown plan shows price, units, revenue, margin and units left at each step.
- [ ] Rules about showing reduced prices are checked for your market before use.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Using markup and margin as if they were the same.**
- **Calculating margin on the tax-inclusive price.**
- **Assuming a promotion pays for itself.**
- **Comparing plans on different measures.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Say whether a percentage is margin or markup.
- Calculate margin before tax.
- A price cut needs extra volume just to stand still.
- Check rules on reduced-price claims for your market.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Choose one slow item, calculate the price and margin at three markdown steps with your own assumptions, and write the stop rule.
:::
:::
:::


::: {.part-emerald}
# Chapter 17: Product Data Lab and Barcode Check Digits

::: {.chapter-tag}
PART V · CHAPTER 17
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Check a product export against a written standard.
- Calculate a barcode check digit.
- Explain what a check digit does not catch.
- Set location codes and a label check.
:::


Chapter 2 set out a product data standard. This chapter is a lab: a messy export of fourteen products, a list of the problems in it, and a way to check barcodes by arithmetic. It also covers shelf labels and location codes, because product data that is right in the system and wrong on the shelf still causes errors at the till. The products and codes are invented.

## A messy export

An export from a till or spreadsheet often looks like this. Read it before reading the list of problems below, and see how many you can find.

| # | SKU | Name | Colour | Size | Cost | Price |
|--------------------------|----------------------------|-----------------------------|----------------------------------------|-----------------------------|-----------------------------|-----------------------------------|
| 1 | "ll-210 " | Cushion cover 45 cm | Sage | 45 cm | 6.80 | 14.50 |
| 2 | LL-210 | Cushion Cover 45cm | Sage | 45 cm | 6.80 | 14.50 |
| 3 | LL-211 | Cushion cover 60 cm | Sage Green | 60 cm | 9.40 | 19.00 |
| 4 | LL-318 | Ceramic jug | Cream | 1 L | 11.00 | 10.50 |
| 5 | LL-319 | Ceramic mug | Cream | (blank) | 2.90 | 6.50 |
| 6 | LL-405 | Tea towel set | Navy | 3 pack | 3.60 | "£9.00" |
| 7 | LL-410 | Oven glove | Navy | one size | 4.10 | 9.50 |
| 8 | LL-502 | Picture frame A5 | Black | A5 | 5.20 | 11.00 |
| 9 | LL-503 | Picture frame A4 | Blk | A4 | 7.80 | 15.00 |
| 10 | LL-610 | Throw blanket | Grey | 130x170 cm | 24.00 | (blank) |
| 11 | LL-611 | "Wool rug  small" | Natural | small | 58.00 | 119.00 |
| 12 | LL-720 | Gift tag pack | Kraft | 12 pack | 0.45 | 1.20 |
| 13 | LL-805 | Plant pot 15 cm | Terracotta | 15 cm | 3.90 | 8.90 |
| 14 | LL-901 | Wall clock | Oak | 30 cm | 19.00 | 44.00 |

The fixed colour list in this shop's standard is Sage, Cream, Navy, Black, Grey, Natural, Kraft, Terracotta and Oak. A check against the standard finds 11 problems in 9 rows (Colour 2, Name 3, Price 3, SKU 2, Size 1):

| Row | Field | Problem found | Suggested next step (a person decides) |
|----------------------------------:|-----------------------------------|----------------------------------------------------|--------------------------------------------------------|
| 1 | SKU | Spaces or lower case around the code | Trim and use capitals |
| 2 | SKU | Same code as row 1 after trimming and capitals | Decide which row is the real product; never merge on a guess |
| 2 | Name | Size written without a space (45cm) | Follow the pattern: 45 cm |
| 2 | Name | Capital C in Cover differs from the naming pattern | Follow the pattern |
| 3 | Colour | "Sage Green" is not on the fixed colour list | Map to the list value |
| 4 | Price | Price 10.50 is below cost 11.00 | Check both numbers; a price below cost needs the owner's written decision |
| 5 | Size | Missing | Ask the supplier or check the item |
| 6 | Price | "£9.00" contains a symbol | Store the number only; the currency is a setting |
| 9 | Colour | "Blk" is not on the fixed colour list | Map to the list value |
| 10 | Price | Missing | Look up the approved price |
| 11 | Name | Double space | Remove the extra space |

Three points about this list. First, row 1 and row 2 look like duplicates after the SKU is trimmed and capitalised, but a person decides whether they are one product or two. A tool that merges them could delete a real product. Second, row 4 shows a price below cost. It could be a typing error, a clearance price or a wrong cost. The tool flags it; the owner decides, and a price below cost needs a written decision. Third, none of the fixes is applied by the list. The next step is the change log from Chapter 2: old value, new value, date, approver and reason.

## Barcode check digits

Retail barcodes carry a number, and the last digit is a check digit calculated from the others. The scanner or your spreadsheet can recompute it and reject numbers that do not fit. The method published by GS1, the organisation that manages these numbers, is:

1. Starting from the rightmost digit of the number without its check digit, add every alternate digit.
2. Multiply that sum by 3.
3. Add the remaining digits.
4. Add the two results. The check digit is the smallest number that brings this total up to a multiple of 10.

GS1 UK's own worked example uses 501234567000: the alternate digits are 0 + 0 + 6 + 4 + 2 + 0 = 12, times 3 is 36, the others add to 21, the total is 57, and the check digit is 3, giving 5012345670003. The table below repeats that example and adds five invented 12-digit starts.

| 12-digit start | Sum of alternate digits from the right | × 3 | Sum of the others | Total | Check digit | Full 13-digit code |
|--------------------------------------------------------------------------------------------------|--------------------------------------------------------:|--------------:|----------------------------------------:|-----------------------------------:|-----------------------------------:|---------------------------------------------------|
| 501234567000 | 12 | 36 | 21 | 57 | 3 | 5012345670003 |
| 840123400101 | 10 | 30 | 14 | 44 | 6 | 8401234001016 |
| 840123400118 | 17 | 51 | 15 | 66 | 4 | 8401234001184 |
| 840123400125 | 14 | 42 | 16 | 58 | 2 | 8401234001252 |
| 840123400132 | 11 | 33 | 17 | 50 | 0 | 8401234001320 |
| 840123400149 | 18 | 54 | 18 | 72 | 8 | 8401234001498 |

Now test some scans. Three of the codes below were altered after they were generated. See which ones the check catches.

| Code as typed | What happened to it | Result of the check |
|----------------------------------------------------------------------------------------------------------|---------------------------------------------------|----------------------------------------|
| 5012345670003 | Original code (the GS1 UK worked example) | valid |
| 8401234001016 | Original | valid |
| 8401243001184 | Two adjacent digits (3 and 4) swapped | INVALID |
| 8401234001252 | Original | valid |
| 8401234001330 | One digit changed (last data digit up by 1) | INVALID |
| 8401234001504 | Original | valid |
| 8401234001054 | Adjacent digits 5 and 0 swapped | valid |

A check digit catches many typing errors, but not all. In a test of 18,014 random codes in which two adjacent digits were swapped, the check passed 1,999 of them. All of those passes involved swapped digits that differ by exactly 5 (such as 5 and 0). The reason is arithmetic: the weights alternate between 3 and 1, so swapping two adjacent digits changes the weighted sum by twice their difference, and the sum is only unchanged mod 10 when the difference is 0 or 5. In the same test, a single changed digit was never missed (20,000 trials), which follows from the weights 3 and 1 both being unable to hide a change mod 10. A valid check digit means the number is internally consistent. It does not prove that the number belongs to the product on your shelf; you still check a sample against the supplier's data.

A spreadsheet can calculate the check digit with its text and arithmetic functions. Test any formula on the GS1 example (check digit 3) before you rely on it, and check function names and behaviour in your own spreadsheet program.

## Shelf labels and locations

- **One label format.** Name, size, price, and a barcode or SKU. Add the date of the price (Chapter 6).
- **Location codes.** A short code for each place stock lives: shop floor bay, back room shelf, return bin, online stock. A code is "area-aisle-shelf", for example "SF-02-3" for shop floor, aisle 2, shelf 3. Every item has a primary location in the product record.
- **Split locations.** If an item has stock in two places, the system shows quantity per location. The count (Chapter 14) is by location.
- **Label check.** Once a week, check ten labels against the till, and ten more after any price change.

## Using AI here



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are product records (CSV below) and the product data standard with its fixed lists. For each record, list each breach of the standard by row number and field, quote the rule breached, and give a suggested next step. Do not correct any value, do not merge rows and do not decide which of two similar rows is right. List possible duplicates as pairs of row numbers with the reason. Standard: [paste]. Records: [paste]
Return a table with the columns row, field, problem, rule and suggested step, then a count of problems by field.
Verify that every row number you quote exists in my records; mark anything you cannot match as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical shop ("Lantern Lane") ran its export through the standard before a spreadsheet import. The check found a colour written three ways and a price written with a currency symbol, which would have imported as text. The owner fixed both on a copy, logged the changes, and spot-checked ten rows against supplier invoices before importing.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The export is checked against the written standard and the problems are listed, not auto-fixed.
- [ ] Possible duplicates are decided by a person.
- [ ] Barcode check digits are tested on a known example before a formula is trusted.
- [ ] Shelf labels carry price and date, and a weekly sample is checked.
- [ ] Every item has a primary location code.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Merging "duplicates" without looking at the products.**
- **Importing a price with a currency symbol or comma as text.**
- **Believing a valid check digit proves the barcode is the right product.**
- **Leaving return and quarantine stock out of the location list.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- List problems; do not auto-fix them.
- A person decides duplicates.
- A valid check digit means the number is consistent, not that it is the right product.
- Check ten labels a week.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Export twenty products, list every breach of your standard by row and field, and calculate the check digit of three barcodes by hand.
:::
:::
:::


::: {.part-emerald}
# Chapter 18: Returns Analysis and Channel Buffers

::: {.chapter-tag}
PART V · CHAPTER 18
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Calculate return rate and reasons per 100 orders.
- Value graded returns.
- Size a channel buffer.
- Walk through an oversell.
:::


Chapters 7 and 8 gave routines for channels and returns. This chapter adds the numbers. Returns data tells you which products and pages cause problems; grading turns a return from a loss into recovered value; and buffer arithmetic shows how many units to hold back from a channel that updates slowly. The figures are invented.

## Return rate and reasons

A return is a record, not just a refund. Log the reason from a fixed list at the time of the return. For a month with 600 orders and 45 returns:

| Reason recorded | Returns | Share of returns | Per 100 orders |
|-------------------------------------------------------|---------------------------------------------:|---------------------------------------------:|----------------------------------------:|
| Wrong size or fit | 14 | 31.1% | 2.33 |
| Changed mind | 11 | 24.4% | 1.83 |
| Faulty | 7 | 15.6% | 1.17 |
| Damaged on arrival | 6 | 13.3% | 1.00 |
| Not as described | 5 | 11.1% | 0.83 |
| Arrived too late | 2 | 4.4% | 0.33 |
| **Total** | **45** | **100.0%** | **7.50** |

The return rate is 45 ÷ 600 = 7.5%. Wrong size and not as described together make 19 of 45 returns, or 42.2%. These two reasons can sometimes be reduced by better size information and photos on the product page, which is a data problem, not a customer problem. Damaged on arrival points to packing or to the supplier's packaging, and "arrived too late" points to the delivery method. Do not compare your return rate with a figure from outside unless you know how that figure was counted (per order, per item or per value).

## Grading and recovered value

Chapter 8 introduced grading. Here the grades are given values. The selling price of each returned unit is 18.00 in this example. Items graded "resaleable with a mark" are sold at 70% of the price, and items graded for repair or disposal are not counted as stock and recover nothing in this example.

| Grade | Units | Selling price | Resale value kept | Value of units that can be sold |
|--------------------------------------------------------------|-----------------------------------:|---------------------------------------------:|----------------------------------------:|-----------------------------------:|
| Resaleable as new | 28 | 18.00 | 100% | 504.00 |
| Resaleable with a mark (sold at 70% of price) | 9 | 18.00 | 70% | 113.40 |
| Repair first (not counted as stock) | 4 | 18.00 | 0% | 0.00 |
| Dispose | 4 | 18.00 | 0% | 0.00 |
| **Total** | **45** |  |  | **617.40** |

Forty-five returned units at 18.00 would be 810.00 if all could be resold at full price. The units that can be sold recover 617.40, so 192.60 of selling value is lost to marks, repairs and disposal. A shop can check which grade is the largest and whether the cause (packaging, handling, no inspection) can be changed. A repair is worth doing only if its cost, with time, is less than the value of the unit after repair. Work that out before you set a repair routine.

## What the law may say about returns

Statutory rights differ widely, so check them for your market. As examples only: the European Union's consumer information portal says that for most distance purchases a buyer can cancel within 14 days without giving a reason, counted from delivery for goods, with listed exceptions such as made-to-order or personalised goods and audio, video or software media once unsealed. The UK government's guidance for businesses selling online says that customers can cancel up to 14 days after delivery, and that if a seller does not tell the customer about this right, the customer may cancel within 12 months. Those pages were checked on 8 December 2026; rules change, and they apply to particular kinds of sale. This book is general guidance, prepared with AI assistance and not reviewed by a lawyer, so confirm what applies to your shop with the official source for your country or a professional adviser, and write the result into your return policy.

## Channel buffers by arithmetic

Chapter 7 defined a buffer. Here is a way to size it. A channel updates every so many days. During that gap, other channels can sell units that the slow channel still shows. A buffer of "peak daily sales through other channels times days between updates" holds back enough.

| Item | On hand in the single source | Peak daily sales through other channels | Days between updates to the marketplace | Buffer (peak sales × days) | Quantity shown on the marketplace |
|-----------------------------------------|----------------------------------------:|---------------------------------------------------:|-------------------------------------------------------------------:|----------------------------------------:|-------------------------------------------------------------------:|
| LL-210 Cushion cover | 11 | 3 | 1 | 3 | 8 |
| LL-318 Ceramic jug | 5 | 2 | 1 | 2 | 3 |
| LL-720 Gift tag pack | 30 | 8 | 2 | 16 | 14 |
| LL-611 Wool rug | 1 | 0 | 1 | 0 | 1 |

The cushion cover has 11 units in the single source. The shop and website sell at most 3 a day between them, and the marketplace updates once a day, so the buffer is 3 × 1 = 3 and the marketplace shows 8. The gift tags have a buffer of 8 × 2 = 16, because the marketplace updates every 2 days, and show 14 of 30. The wool rug has 1 unit and no buffer, so the marketplace shows 1; if the shop sells it first, an oversell follows. For a single-unit item the right rule may be to not list it on the slow channel. That is the owner's decision.

### How an oversell happens

| Time | Event | Source stock | Marketplace shows |
|-------------------------------------------------------|----------------------------------------------------|----------------------------------------:|-------------------------------------------------------------------|
| 09:00 | Update sent | 3 | 3 |
| 11:30 | Two sold at the till (recorded in the source at once) | 1 | 3 (update not yet sent) |
| 12:10 | Two sold on the marketplace | 1 − 2 = −1 | 1 after the next update |
| Result | One order cannot be filled: held, and the owner decides | −1 |  |

The update at 09:00 shows 3 units. Two sell at the till and the marketplace is not told until its next update. Two more sell on the marketplace. The source stock is 3 − 2 − 2 = −1. One order cannot be filled. Chapter 7's rule applies: the order is held, not cancelled automatically, and the owner decides whether to find the unit, offer a substitute the customer accepts, or refund. The incident goes in the log with its cause, "update gap".

The buffer will not remove every oversell. It reduces them at the price of showing fewer units for sale. Review the buffers every month against the oversell log, and relax a buffer only when the log shows no incidents for that item.

## Using AI here



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this return log (date, SKU, reason from the fixed list, grade), count the returns by reason and by grade, calculate each reason as a share of all returns and as returns per 100 orders (orders this month: [number]), and list the SKUs with more than [number] returns. Do not state causes or recommend changes. Log: [paste]
Return two tables (by reason, by grade) and a list of SKUs, with the arithmetic for the first reason.
Verify that the counts add up to the total number of rows; mark anything you cannot match as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical shop ("Lantern Lane") logged return reasons for three months. Wrong size was the largest reason and was concentrated in two garments. The owner added a measurement chart to those two product pages and recorded the date. The next months' log was then compared with the earlier months, with the number of orders written alongside.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each return has a reason from a fixed list and a grade.
- [ ] Return rate is stated per order and the base is written down.
- [ ] Statutory rights are checked for your market and written into the policy.
- [ ] Each channel has a buffer worked out from its update gap and the other channels' peak sales.
- [ ] Every oversell is logged with a cause and decided by the owner.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Reading a return rate without knowing the base.**
- **Restocking graded repair items into sellable stock.**
- **Assuming the same return rights apply everywhere.**
- **Setting buffers once and never reviewing them.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- State the base of every rate.
- Grade before restocking.
- Return rights differ by market; check yours.
- Buffers reduce oversells at the price of showing fewer units.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Log a month of returns with reasons and grades, and calculate buffers for your five fastest items on your slowest channel.
:::
:::
:::


::: {.part-emerald}
# Chapter 19: Store Routines, Shift Handover and Weekly Measures

::: {.chapter-tag}
PART V · CHAPTER 19
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write a one-page routine calendar.
- Use opening, closing and handover checklists.
- Count five weekly measures by one method.
- Write what a tool may and may not do for each routine.
:::


Automation sits on top of routines. If the daily and weekly routines are not stable, nothing built on them will be. This chapter puts the earlier chapters into a calendar, gives a shift handover note that carries open items from one person to the next, and shows a one-page set of weekly measures with a four-week example. The tasks below are a starting point to adapt, not a fixed rule: a shop with two staff and a shop with ten will not use the same calendar.

## The routine calendar

| When | Task | Owner | Chapter |
|-----------------------------------------------------------------------------|----------------------------------------------------|---------------------------------------|---------------------------------------------|
| Every opening | Check overnight online orders, held orders and messages; check the till float | Opener | 7, 9 |
| Every delivery | Check against the order; record shortage and damage the same day | Receiver | 15 |
| Every return | Log reason, grade, decide outcome | Any staff, approved by the person responsible for money | 8, 18 |
| Every closing | Reconcile the till; record unrecorded sales (phone, orders by message); hand over open items | Closer | 14, 19 |
| Daily | Review reorder flags; draft orders for approval | Stock lead | 3, 4, 12 |
| Weekly | Price consistency check across list, till and online | Stock lead | 6 |
| Weekly | Channel mismatch check on a sample and on high-value items | Stock lead | 7 |
| Weekly | Cycle count of the week's group | Stock lead plus second counter | 13, 14 |
| Weekly | Review the one-page measures | Owner | 19 |
| Monthly | Supplier scorecard update | Owner | 15 |
| Monthly | Review buffers against the oversell log | Owner | 7, 18 |
| Monthly | Review slow stock and markdown plans | Owner | 13, 16 |
| Quarterly | Review message templates, consent records and access | Owner | 9 |

Keep the calendar on one page and keep a record of who did each task and when. A task that is never signed off is a task that is not being done.

## Opening and closing checklists

**Opening:**

- [ ] Till float counted and matches the closing record.
- [ ] Overnight orders and messages read; urgent items assigned.
- [ ] Held orders and open oversells reviewed.
- [ ] Today's promotions and price changes checked on the shelf and the till.
- [ ] Deliveries expected today noted.

**Closing:**

- [ ] Till reconciled; difference recorded and explained or escalated.
- [ ] All sales not rung through the till (phone, message, special orders) entered.
- [ ] Returns graded and placed in the right location.
- [ ] Damaged items quarantined and logged.
- [ ] Handover note completed.

## The shift handover note

A handover note is a short written record of what the next person needs to know. It prevents the most common loss in a small shop: information that lives in one person's head. One note per shift, one page:

| Section | Example entry (invented) |
|----------------------------------------------------------------------|-------------------------------------------------------------|
| Stock | LL-318 jug: 2 on the shelf, 30 expected Thursday; do not promise stock before it arrives |
| Orders | Online order held: LL-611 rug oversold by 1; owner to decide today; customer not yet contacted |
| Prices | Weekend promotion starts Friday; tills updated, shelf labels for the gift range still to change |
| Returns | 3 returns logged; 1 awaiting grading (cushion cover, mark on seam) |
| Supplier | Cornerstone delivery 2 days late; supplier says Wednesday |
| Customer | Customer asked about the ceramic range restock; told "end of next week, not confirmed" |
| Problems | Marketplace update at 14:00 did not run; owner informed at 14:20 |
| Next person must | Change the gift range labels; call the customer about the rug after the owner decides |

Every entry says what is known, what is not, and who acts. "Check later" is not an entry.

## One page of weekly measures

Five measures are enough to start. Count them the same way every week; the consistency of the method matters more than the choice of the measures.

| Measure | Week 1 | Week 2 | Week 3 | Week 4 | Change, week 1 to 4 |
|--------------------------------------------------------------|-----------------------------:|-----------------------------:|-----------------------------:|-----------------------------:|---------------------------------------------:|
| Stock-outs on A-class items | 5 | 4 | 3 | 2 | -3 |
| Oversell incidents | 3 | 2 | 2 | 0 | -3 |
| Price mismatches found by the weekly check | 6 | 4 | 3 | 1 | -5 |
| Count accuracy (items with zero variance ÷ items counted) | 42% | 50% | 58% | 67% | 25 pts |
| Supplier deliveries on time | 60% | 80% | 60% | 80% | 20 pts |

Count accuracy is the number of items with no variance divided by the number counted that week (5 of 12 is 42%). Supplier deliveries on time is deliveries on time divided by deliveries expected. In this invented example, count accuracy rose by 25 points over four weeks, and stock-outs on A-class items, oversells and price mismatches all fell by 3 or more. Four weeks and a handful of events can show a direction but cannot prove a cause. Keep the weekly page, add a note beside any week that had a special event (a promotion, a supplier failure, a new starter), and look at the trend over months before concluding anything.

## Writing a rule for what automation may do

Once the routines are stable, decide for each one whether a tool may draft, calculate, flag or send. A line for each:

| Routine | The tool may | A person must | Switch-off |
|--------------------------------------------------------------|----------------------------------------------------|----------------------------------------------------|-------------------------------------------------------------|
| Reorder flags | Calculate and list items at or below the trigger | Approve the order draft | Revert to the manual stock sheet |
| Count sheet | Print the blind sheet; value the variances | Count, recount, approve adjustments | Value variances in the worksheet by hand |
| Price check | List differences between price list, till and online | Decide the correct price; record the change | Compare printed lists by hand |
| Order status messages | Send from the order record using the tested template | Handle every reply and exception | Pause the template; send by hand |

This table is the automation register of Chapter 10, filled in for four routines.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical shop ("Lantern Lane") started a handover note with a single page, and in the first month the owner found that three problems had been repeating because each shift had assumed another shift had dealt with them. The note listed each with the person who would act. After four weeks the owner added the five weekly measures and wrote the method of counting each one beside it.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The routine calendar is on one page with a named owner for each task.
- [ ] Opening and closing checklists are used and signed.
- [ ] A handover note is completed at every change of person.
- [ ] Five weekly measures are counted by the same method each week.
- [ ] Each automated routine has a line that says what the tool may do and what a person must do.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **A calendar nobody signs.**
- **A handover note that says "all fine".**
- **Changing how a measure is counted and then comparing weeks.**
- **Reading four weeks as proof.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Stable routines come before automation.
- A handover note says what is known, not known and who acts.
- Keep the counting method constant.
- Four weeks show a direction, not a cause.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write your routine calendar on one page and complete a handover note for one shift.
:::
:::
:::


::: {.part-orange}
# Chapter 20: AI Prompt Recipes for Store Work

::: {.chapter-tag}
PART VI · CHAPTER 20
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Classify data as green, amber or red before pasting.
- Write a prompt with input, task, limits, format and check.
- Test a prompt on twenty invented cases.
- Keep a test record.
:::


A prompt is an instruction to an AI tool. A good prompt for store work does three things: it supplies only the facts the tool should use, it asks for a result in a form you can check, and it tells the tool what to do when it does not know. This chapter gives the rules for what you may paste, the five parts of a safe prompt, eight recipes for store tasks, and a way to test a prompt before you rely on it. Every prompt in this book is untested against a live tool. They have been checked only for wording. Test each one yourself on invented data and keep the record.

## Three classes of data

Before pasting anything, classify it.

| Class | What it is | May you paste it? |
|------------------------------------------------|----------------------------------------------------|----------------------------------------------------|
| Green | Invented examples, your own product facts that you would publish, public information | Yes |
| Amber | Your own business data with no personal data: sales by item, costs, stock counts, supplier names as codes | Only after you have read the terms of the tool you use. This book does not state any tool's terms; read them yourself. Replace supplier names with codes if in doubt |
| Red | Anything that identifies a customer or staff member (names, addresses, phone numbers, email, order histories linked to a person), payment or bank details, passwords, supplier contracts and prices you have agreed in confidence | No. Replace with codes first, or do not use the tool for this task |

A prompt that asks the reader to paste unredacted personal data is a faulty prompt. Every prompt in this book starts with a line telling you to use synthetic or redacted text only. Keep that line when you adapt a prompt.

## Five parts of a safe prompt

1. **Input line.** Say what the facts are and put them in square brackets, such as [paste weekly sales].
2. **Task.** One task, with a verb: calculate, list, classify, draft.
3. **Limits.** What the tool must not do: do not change a value, do not recommend, do not add a fact, do not decide.
4. **Format.** The shape of the answer: a table, a list, a number of words.
5. **Check.** Tell the tool to mark anything it cannot match to the input, for example NOT IN INPUT. Then you check the output yourself against the source.

A prompt without a limit tends to produce an answer that sounds complete. A prompt with a "mark as NOT IN INPUT" rule makes gaps visible.

## Eight recipes

Each recipe has the prompt, a line saying what you must verify and a line saying what the recipe cannot do.

### Recipe 1: Tidy a product title to the naming pattern



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite each product title in this list to follow the naming pattern "type, attribute, size" exactly as in these examples: [paste three correct examples]. Titles: [paste]. Keep every fact in the original title. Do not add a colour, size or material that is not in the original. If a title is missing a part, write MISSING in that part.
Return a table with the original and the rewritten title side by side.
Verify that the rewritten title contains no fact that is not in the original; mark anything uncertain as CHECK.
```
:::


**You verify:** each rewritten title against the product, on a sample of ten. **It cannot:** know whether two titles are the same product.

### Recipe 2: Summarise a delivery log



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this delivery log (order number, supplier code, date promised, date received, quantity ordered, quantity delivered, quantity damaged), calculate for each supplier code the number of deliveries, the number on time (received on or before the date promised), the number in full and undamaged, the number on time and in full, and units usable as a percentage of units ordered. Log: [paste]
Return one table with one row per supplier code and show the arithmetic for one supplier.
Check that the deliveries counted equal the rows in the log; mark anything you cannot compute as NOT IN INPUT.
```
:::


**You verify:** one supplier by hand. **It cannot:** tell you why a delivery was late.

### Recipe 3: Sort variance notes into the fixed cause list



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each investigation note below, choose one cause from this fixed list: counting error, unrecorded sale, supplier shortage, damage not written off, return not recorded, unknown. Quote the words in the note that support your choice. If the note does not support any cause, answer NEEDS REVIEW. Do not invent a cause and do not combine causes. Notes: [paste]
Return a table with the columns note number, cause, quoted words.
Verify that every quote appears in the note; mark any that do not as NOT IN INPUT.
```
:::


**You verify:** every NEEDS REVIEW and a sample of the rest. **It cannot:** investigate. It only sorts what you have written.

### Recipe 4: Draft a product description from supplied facts



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a product description of up to 60 words using only these facts: [paste facts: type, size, material, colour, care, what is in the box]. Do not add any claim about quality, safety, origin, performance or comparison that is not in the facts. Do not mention a price.
Return the description as plain text, then a list of the facts used.
Check that every fact in the description appears in the list I gave; mark any addition as NOT IN INPUT.
```
:::


**You verify:** every claim against the product and the supplier's information. **It cannot:** know what is true of your product, or check labelling rules for your market.

### Recipe 5: Route a customer message



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify each message below into exactly one of these categories: ORDER STATUS, RETURN, PRODUCT QUESTION, COMPLAINT, OTHER. If a message mentions a refund, damage, a safety concern or a legal threat, add the flag ESCALATE. Do not write a reply and do not promise anything. Messages: [paste messages with personal details removed]
Return a table with the columns message number, category, flag.
Verify that every message has exactly one category; mark any message you cannot classify as NEEDS REVIEW.
```
:::


**You verify:** all ESCALATE items, and a sample of the others. **It cannot:** reply for you or decide a refund.

### Recipe 6: Draft a shift handover note



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Arrange these shift notes into the sections Stock, Orders, Prices, Returns, Supplier, Customer, Problems, Next person must. Use only the notes. Where a note says what is not yet known, keep that wording. If a section has no notes write NONE. Do not add actions or deadlines that are not in the notes. Notes: [paste]
Return the note as short bullet points under each section heading.
Check that every bullet traces to a line in my notes; mark any addition as NOT IN INPUT.
```
:::


**You verify:** against your own memory of the shift. **It cannot:** know what you forgot to write.

### Recipe 7: Summarise the weekly measures



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are the weekly measures for four weeks: [paste measure, weekly values, how each was counted]. For each measure, state the first and last value and the change, with the arithmetic. Do not state causes, do not predict and do not judge whether a change helps or hurts. List any measure where the way of counting changed.
Return a table with one row per measure, then up to three plain sentences describing the changes only.
Verify that every number appears in my input; mark anything else as NOT IN INPUT.
```
:::


**You verify:** the arithmetic of two measures. **It cannot:** tell you what caused a change.

### Recipe 8: Make a training quiz from a procedure



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this store procedure write [number] short quiz questions with the correct answer for each, taken only from the text. Include at least two questions about what a person must decide and the tool must not. Do not add rules that are not in the text. Procedure: [paste]
Return a numbered list of question and answer pairs, and next to each answer quote the sentence of the procedure that supports it.
Check that every quoted sentence appears in the procedure; mark any answer without a quote as NOT IN INPUT.
```
:::


**You verify:** each answer against the procedure. **It cannot:** make the procedure right.

## Testing a prompt before use

1. **Write 20 test cases** from invented data: about half ordinary cases; a few with a missing field; one or two duplicates; and several that a person must handle (for example a refund request or a safety concern).
2. **Write the expected result for each case before you run the prompt.**
3. **Run the prompt and record** each result as pass, minor error (a person would fix it in seconds) or fail.
4. **Add a rule for the must-go-to-person cases:** every one of them must be sent to a person. One miss is a fail of the prompt.
5. **Record** the prompt text, the tool and date, the results and what you changed.

A worked record: 20 test cases, 16 pass, 3 minor errors and 1 fail; 4 must-go-to-person cases and all 4 sent to a person. That is 16 of 20 = 80% fully correct, and 19 of 20 = 95% usable after a person's check. The result shows how the prompt behaved on those 20 cases. It does not show how it will behave on real data. Keep a person's check in place, test again whenever you change the prompt or the tool, and review a sample of real outputs each month.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical shop ("Lantern Lane") tried the message-routing recipe on 20 invented messages, 4 of which mentioned a refund or damage. The prompt put one damage message in the wrong category and missed no escalation. The owner added a line about damaged goods, ran the 20 again, and wrote the two results in the test record. She kept a person to read every escalated message.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Data is classified before it is pasted, and red data is never pasted.
- [ ] Each prompt has an input line, one task, limits, a format and a check.
- [ ] Every prompt is tested on 20 invented cases with the expected result written first.
- [ ] Must-go-to-person cases always reach a person.
- [ ] Test records are kept with date, tool and result.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Pasting real customer details "just this once".**
- **A prompt with no limit and no check.**
- **Treating a good result on 20 cases as a guarantee.**
- **Letting the tool decide a refund, a price or an order.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Never paste red data.
- Every prompt needs a limit and a check.
- A pass on twenty cases is not a guarantee.
- Must-go-to-person cases always reach a person.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Choose one recipe, write twenty invented test cases with expected results first, run it, and fill in the test record.
:::
:::
:::


::: {.part-orange}
# Chapter 21: Three Fictional Stores

::: {.chapter-tag}
PART VI · CHAPTER 21
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- See how the chapters combine in three different shops.
- Separate what a tool does from what a person decides.
- Choose a measure with a starting value.
:::


These three short cases show how the chapters of this book fit together in different kinds of shop. All three shops are invented, and the figures are invented or calculated from the worked examples; they are not results from real businesses and must not be read as typical outcomes. In each case the decisions that involve money or a customer stay with a person.

## Case 1: A gift shop and a promotion that fooled the average

**The shop.** Fern & Fable sells gifts and home items from one shop and a website. The owner runs her reorder worksheet weekly.

**The problem.** A tea-light holder sold 31 and 30 units in two promotion weeks, against about 15 in an ordinary week. The plain four-week average used by the worksheet was 23.0. The average of the weeks that were not promotions was 15.25.

**What she did.** She added a promotion flag column (Chapter 11), recalculated the four-week average without the flagged weeks, and checked the new reorder point by hand. With a lead time of 2 weeks and safety stock 6, the plain reorder point was 52 and the adjusted one was 36.5. The difference is 15.5 units. At a cost of 8.00 each, that is 124.00 of stock that the plain average would have asked her to hold.

**What stayed with a person.** Which weeks to flag, the safety stock, and every order approval.

**What she measured.** Stock-outs on the item and weeks of cover for three months, written beside the old figures.

## Case 2: A cycle shop and a supplier who was always "a few days" late

**The shop.** Corner Cycle sells accessories and spares, and its main supplier quotes 7 days.

**The problem.** The owner felt the supplier was often late but had no record. He started a delivery log (Chapter 15). After ten deliveries, none was on time and the average lead time was 11.1 days.

**What he did.** For a part that sells 14 a week, the quoted lead time (1 week) gives lead-time demand of 14. The measured one (11.1 ÷ 7 = 1.586 weeks) gives 22.2, which is 8.2 units more. He put the measured lead time in the worksheet (Chapter 12), raising the reorder point, and asked the supplier for a fixed delivery day. He agreed to review the log in three months.

**What stayed with a person.** The conversation with the supplier, the decision to keep or change supplier, and the approval of every order.

**What he measured.** On-time and in-full, and the standard deviation of lead time, every month.

## Case 3: A toy shop and prices that did not match

**The shop.** Pennywhistle sells toys in a shop and on a marketplace. Prices are changed by hand in three places.

**The problem.** The weekly price check (Chapter 6) found six marketplace listings priced 2.50 below the approved price. Four units had sold on each at the lower price before the check, a loss of 6 × 4 × 2.50 = 60.00.

**What she did.** She corrected the listings through the price change record and moved the price check from weekly to twice weekly during a promotion. She added a checklist line to the closing routine: "Marketplace prices match the till for items changed today" (Chapter 19). In the following four weeks, the check found fewer mismatches each week, from 6 to 1 in the weekly measures table.

**What stayed with a person.** Which price is correct, and the decision whether to honour or cancel orders placed at the wrong price. That decision may be affected by the rules of the market and the marketplace, so she checks the current rules.

**What she measured.** Mismatches found per check, and the time between a price change and its appearance in all three places.

## What the three cases share

- Each started with a record: a flag column, a delivery log, a price check.
- Each used a short calculation that could be done by hand, then checked.
- Each kept the decision about money or customers with a person.
- Each chose a measure, wrote down the starting value and reviewed it later.
- None of them needed a new tool. They needed a routine, and a tool can then help with that routine.


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each routine you automate starts from a written record.
- [ ] Every worked calculation is checked by hand once.
- [ ] Decisions on money and customers have a named owner.
- [ ] Each change has a measure with a starting value.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Reading a fictional case as a forecast of your results.**
- **Starting with the tool instead of the record.**
- **Not writing down the starting value.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Start from a record, not a tool.
- Check each calculation by hand once.
- Keep money and customer decisions with a person.
- Write down the starting value.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a half-page case for your own shop in the same format: shop, problem, what you did, what stayed with a person, what you measured.
:::
:::
:::


::: {.part-orange}
# Chapter 22: Exercises with Answer Keys

::: {.chapter-tag}
PART VI · CHAPTER 22
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Practise the arithmetic of Chapters 3 and 11 to 19.
- Trace a wrong answer to the step.
- Apply one exercise to your own numbers.
:::


These 18 exercises practise the arithmetic of Chapters 3 and 11 to 19. All numbers are invented. Work each one on paper or in a spreadsheet before you read the answer. Every answer was recalculated and checked against the working shown. If you use a spreadsheet, test any formula on an exercise whose answer you already know before you trust it on your own data.

The exercises are arithmetic and reasoning only. They do not use AI. Where a result is a judgement (what to order, what to count), the answer says what the numbers show and leaves the decision to you.

## Questions

1. Weekly sales for the last four weeks were 18, 21, 17, 20. Lead time is 3 weeks and safety stock is 8 units. Find the four-week average and the reorder point.
2. Eight weeks of sales: 12, 14, 13, 40, 38, 13, 15, 14. Weeks 4 and 5 were a promotion. Find the plain average of the last four weeks and the adjusted average that uses the last four weeks that were not promotions.
3. Average demand is 15 units a week, lead time 2 weeks, safety stock 10, order cycle 1 week. On hand 20, on order 8. The supplier sells in packs of 12 with a minimum order of 24. Should you order, and how many?
4. Eight weeks of sales: 30, 34, 28, 41, 33, 36, 31, 35. Lead time is 2 weeks. Using the peak-week buffer method (highest week minus average, times lead time), what is the buffer?
5. Using the same eight weeks, find the standard deviation of weekly demand (sample standard deviation, as the spreadsheet function STDEV gives) and the z-method buffer for a lead time of 4 weeks with z = 1.65.
6. A product costs 8.00 and you add a 60% markup. What is the price, and what is the margin as a percentage of the price?
7. A shelf price of 33.00 includes a sales tax of 10% (an invented rate for this exercise). The cost is 21.00. What is the price before tax, and the margin on it?
8. Cost 5.00, original price 15.00, 40 units. Week 1: 20% off, 10 sold. Week 2: 40% off, 14 sold. Week 3: 60% off, 10 sold. Find revenue, margin on the units sold, and the stock left at cost.
9. Cost 20.00, price 50.00. You are considering 20% off. How many more units must you sell, as a percentage, to earn the same total margin?
10. Six items have annual cost values of P 5,200; Q 3,100; R 900; S 450; T 250; U 100. Classify them with this book's example rule: an item is A if the cumulative share before it is under 70%, B if under 90%, otherwise C.
11. Count sheet (system, counted, unit cost): a 40, 38, 2.50; b 12, 12, 9.00; c 25, 28, 4.00; d 8, 5, 12.00; e 60, 59, 1.50. Threshold 10.00. Find each variance value, the net and gross totals, and the items to investigate.
12. A month's counts show gross variance of 62.40 on counted stock of 3,120.00 at cost. What is the gross variance as a percentage of stock, and why must you not set a target from one month?
13. Find the check digit for the 12-digit start 840123400200, using the method in Chapter 17. Then say whether 8401234002009 is a valid code.
14. Five deliveries of 50 units each. Days late: 0, 0, 2, 0, 1. Units received: 50, 46, 50, 50, 50. Units damaged: 0, 0, 0, 2, 0. Find on time, in full and undamaged, on time and in full, and usable units as a percentage of ordered.
15. In a month there were 480 orders and 36 returns; 9 returns were for wrong size. Find the return rate and the share of returns that were wrong size.
16. An item has 15 units in the single source. Peak daily sales through other channels are 4 units, and the marketplace is updated every 2 days. What buffer, and what quantity is shown on the marketplace?
17. 90 units are on hand and 260 were sold in the last 52 weeks. How many weeks of cover is that?
18. You tested a prompt on 20 synthetic cases: 16 correct, 3 with a minor error a person would fix, 1 wrong. Four of the 20 were cases that must go to a person, and all four were sent there. Report the result, and say what it does and does not show.

## Answer key

1. Average = (76) ÷ 4 = 19.00. Lead-time demand = 19.00 × 3 = 57.00. Reorder point = 57.00 + 8 = 65.00.
2. Plain: (38+13+15+14) ÷ 4 = 20.00. Adjusted: weeks 3, 6, 7, 8 = (13+13+15+14) ÷ 4 = 13.75. The plain figure is 45.5% higher because it still holds a promotion week.
3. Reorder point = 15 × 2 + 10 = 40. Position = 20 + 8 = 28, which is at or below 40, so order. Order-up-to level = 40 + 15 × 1 = 55. Quantity to reach it = 55 − 28 = 27. Round up to whole packs of 12: 36. The minimum of 24 is met. Order 36.
4. Average = 268 ÷ 8 = 33.50. Highest week = 41. Buffer = (41 − 33.50) × 2 = 15 units.
5. Standard deviation = 4.04. Buffer = 1.65 × 4.04 × √4 = 1.65 × 4.04 × 2 = 13.3 units. Compare it with the peak-week buffer: two methods give two different answers, and the owner chooses.
6. Price = 8.00 × 1.60 = 12.80. Margin per unit = 4.80. Margin on price = 4.80 ÷ 12.80 = 37.5%. A 60% markup is a 37.5% margin.
7. Price before tax = 33.00 ÷ 1.10 = 30.00. Margin = (30.00 − 21.00) ÷ 30.00 = 30.0%. (Using 33.00 instead would wrongly give 36.4%.)
8. 20% off = 12.00 × 10 = 120.00; 40% off = 9.00 × 14 = 126.00; 60% off = 6.00 × 10 = 60.00. Revenue = 306.00. Units sold = 34, cost of those = 170.00, margin = 136.00. Left: 6 units, cost 30.00.
9. New price = 40.00. Margin per unit falls from 30.00 to 20.00. Units needed = 30 ÷ 20 = 1.5 times the old volume, so 50% more units.
10. P: value 5,200, cumulative 52.0%, class A; Q: value 3,100, cumulative 83.0%, class A; R: value 900, cumulative 92.0%, class B; S: value 450, cumulative 96.5%, class C; T: value 250, cumulative 99.0%, class C; U: value 100, cumulative 100.0%, class C. Total value 10,000. Note that Q starts at 52.0% (under 70%) so it is A even though it ends at 83.0%.
11. a: −2 × 2.50 = −5.00; b: 0; c: +3 × 4.00 = +12.00; d: −3 × 12.00 = −36.00; e: −1 × 1.50 = −1.50. Net = -30.50. Gross (ignoring signs) = 54.50. Above 10.00 in absolute value: c (+12.00) and d (−36.00). Stock at system quantities and cost = 494.00; gross variance = 11.0% of it.
12. 62.40 ÷ 3,120.00 = 2.00%. One month of a records clean-up reflects the cleaning, not the true rate; wait for several months of reliable counts before setting a target.
13. Digits from the right, alternate ones: 0 + 2 + 0 + 3 + 1 + 4 = 10; × 3 = 30. The others: 0 + 0 + 4 + 2 + 0 + 8 = 14. Total = 44. The next multiple of 10 is 50, so the check digit is 6 and the full code is 8401234002006. The code 8401234002009 ends in 9, not 6, so it is invalid.
14. On time: 3 of 5 (deliveries 1, 2, 4). In full and undamaged: 3 of 5 (deliveries 1, 3, 5). On time and in full: only delivery 1 (delivery 2 is on time but short; delivery 4 is on time but has damaged units), so 1 of 5. Usable units = 246 − 2 = 244 of 250 = 97.6%.
15. Return rate = 36 ÷ 480 = 7.5%. Wrong size share = 9 ÷ 36 = 25% of returns, or 1.88 per 100 orders.
16. Buffer = 4 × 2 = 8. Shown = 15 − 8 = 7.
17. Weekly sales = 260 ÷ 52 = 5. Weeks of cover = 90 ÷ 5 = 18.0 weeks.
18. 16 of 20 fully correct = 80%; 19 of 20 usable after a person's check = 95%. All four must-escalate cases were escalated. It shows how this prompt behaved on these 20 cases. It does not show how it will behave on real data or on other cases; keep checking a sample of real outputs.

## What to do with a wrong answer

1. Find the first step where your working differs from the key.
2. Check units: weeks and days must not be mixed, and margin must not be mixed with markup.
3. Check what was left out: promotion weeks, stock on order, tax, packs and minimums.
4. If your working is right and the key seems wrong, write both down and ask someone to check. An answer key written by a script can still contain a misunderstanding of the question.


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every exercise was worked before the key was read.
- [ ] Differences from the key were traced to a step, not just corrected.
- [ ] One exercise was redone with your own shop's numbers.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Reading the answer before trying the question.**
- **Mixing weeks with days or margin with markup.**
- **Treating an exercise result as a recommendation for your shop.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Work before reading the key.
- Keep units and definitions straight.
- An exercise result is not a recommendation.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Work all eighteen exercises, trace every difference from the key, and redo one with your own shop's numbers.
:::
:::
:::


# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![Replenishment logic](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-replenishment.svg)

![Purchase order approval gates](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-approval-gates.svg)

![One stock source, many channels](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-omnichannel.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, the file EB007_replenishment_worksheet.xlsx in your package (folder worksheets), sheets Replenishment and Count variance

**Functions used and their verification:** AVERAGE, IF, AND, ABS, ROUNDUP. Google's published function list (checked on 8 December 2026) includes AVERAGE, AND, IF, ABS and ROUNDUP.

**1. Business objective.** Set a reorder trigger for one item from its last eight weeks of sales, then calculate how much to order to bring stock up to a target. Flag count variances above a value threshold.

**2. Required tools.** The spreadsheet above. No AI step.

**3. Synthetic input preparation.** Invented item HM-101 (row 2): weekly sales B2:I2 = 10, 12, 9, 11, 12, 15, 9, 14; lead time K2 = 2 weeks; safety stock M2 = 6; order cycle U2 = 1 week (input); on hand O2 = 20; on order P2 = 0. Invented item HM-205 (row 3): sales B3:I3 = 4, 5, 3, 4, 6, 5, 4, 4; K3 = 3; M3 = 3; U3 = 1; O3 = 8; P3 = 0. Invented item HM-310 (row 4): sales B4:I4 = 20, 22, 25, 18, 21, 19, 23, 22; K4 = 1; M4 = 10; U4 = 1; O4 = 25; P4 = 15. Count variance (sheet 2): system 20, counted 19, unit cost 12.50; threshold F2 = 50. All values are examples.

**4. Step-by-step instructions.**

1. Enter the synthetic values above. Use weeks for every time value (sales, lead time, order cycle).
2. Four-week average demand J: `=AVERAGE(F2:I2)` (weeks 5 to 8).
3. Lead-time demand L: `=J2*K2`. Reorder point N (the trigger): `=L2+M2`.
4. Position Q (stock on hand plus on order): `=O2+P2`.
5. Order-up-to level T (the target): `=N2+J2*U2`. This adds one order cycle of average demand to the trigger.
6. Trigger flag R: `=IF(AND(Q2<=N2,T2>Q2),"YES","NO")`. An order is raised only when the position is at or below the trigger and the target is above the position.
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

**7. Actual tested output.** LibreOffice headless recalculation of the packaged template, 29 Nov 2026. Normal case: J2, N2, R2, S2 = 24 and S3 = 14 match the expected values (pass). Boundary at the trigger: S2 = 13 (pass). Position at target: R2 = NO (pass). Zero demand: S2 = 0 (pass). HM-310: T4 = 52.5, R4 = NO (pass). Count threshold 5: G3 = YES, G4 = NO, G5 = YES (pass). Excel and Google Sheets were not tested directly; check the results in your own program.

**8. Common errors and edge cases.** Before this correction the quantity was ROUNDUP(N - Q) with a minimum of one unit. That brought the position only to the trigger, so the next check raised another order. The order-up-to rule fixes this. Mixing units (lead time in days with weekly sales) gives a wrong trigger: keep every time value in weeks. A count variance can be negative; the threshold uses the absolute value.

**9. Business implementation guidance.** Recalculate the trigger after each lead-time change. Review the safety stock and the order cycle with the supplier's actual delivery pattern. Keep the count sheet with a date and the name of the counter.

**10. Limitations and unverified points.** The policy is a standard order-up-to rule; the reorder-point definition is checked against the references listed at the end of this book. The choice of order cycle, safety stock and service level is the owner's decision; the workbook shows them as inputs. Demand is treated as stable over the four-week window; seasonal or promotional demand is not modelled. Function behaviour should still be checked in your own program.


# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the method and do not describe real results.

## B1. A homeware shop sets reorder points

**Original problem and existing process.** A hypothetical homeware shop used the replenishment method for its top ten items, excluding promotion weeks. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Stock-outs for the ten items fell in the shop's own count over two months.

**Risks and limitations.** Lead times must be documented; a supplier delay breaks the calculation.

**Human verification.** A named person checks each output against its source before use.

## B2. A shop uses one stock source for two channels

**Original problem and existing process.** A hypothetical shop recorded every sale in one sheet and set a buffer for its online channel. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Oversell incidents fell from several a month to none in its record for two months.

**Risks and limitations.** The buffer lowers sellable stock; the shop reviewed it monthly.

**Human verification.** A named person checks each output against its source before use.



# Appendix C: Plain Templates

Copy these tables into a spreadsheet or a printed sheet. They are blank forms with no formulas, so you can use them anywhere. Fill them with your own figures; do not enter personal customer data.

## C1. Promotion and exception flags

| Week | SKU | Flag | Reason | Decided by |
|-------------------------------------------------------|-------------------------|-----------------------------|----------------------------------------|---------------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

Flag is one of: promotion, stock-out, closure, other.

## C2. Reorder inputs per item

| SKU | Weekly demand | Lead time (weeks) | Safety stock | Cycle (weeks) | Pack / minimum |
|-------------------------------------------------------|----------------------------------------|---------------------------------------------|----------------------------------------|---------------------------------------------|---------------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

| SKU | Safety-stock method and reason | Date checked | Checked by |
|-------------------------------------------------------|------------------------------------------------------------------------|---------------------------------------------|---------------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

## C3. Delivery log

| Order no. | Supplier code | Promised | Received | Ordered / delivered | Damaged, note |
|-------------------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|--------------------------------------------------------|---------------------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

## C4. Count sheet (blind) and variance record

| Location | SKU | Count 1 | Count 2 | Count 3 | Counter |
|----------------------------------------------------------------------|-------------------------|-----------------------------------|-----------------------------------|-----------------------------------|---------------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

| SKU | System | Counted | Variance | Value | Cause code |
|-------------------------------------------------------|----------------------------------------|---------------------------------------------|---------------------------------------------------|-----------------------------------|-----------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

| SKU | Old quantity | New quantity | Cause | Approved by | Date |
|-------------------------------------------------------|---------------------------------------------------|---------------------------------------------------|-----------------------------------|---------------------------------------------------|-----------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

## C5. Supplier scorecard

| Supplier code | Period | On time | In full | On time and in full | Mean lead time |
|-------------------------------------------------------|----------------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

## C6. Return log

| Date | Order ref | SKU | Reason | Grade | Outcome |
|-------------------------------------------------------|-----------------------------------|-------------------------|----------------------------------------|-----------------------------------|---------------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

## C7. Markdown plan

| SKU | Cost and price | Step and price | Planned units | Review and stop rule | Approved by |
|-------------------------------------------------------|-----------------------------------|-----------------------------------|---------------------------------------------|----------------------------------------|---------------------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

## C8. Channel mismatch and oversell log

| Date | SKU | Source and channel | Difference | Cause | Decided by |
|-------------------------------------------------------|-------------------------|---------------------------------------------|-------------------------------------------------------------|-----------------------------------|---------------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|

## C9. Shift handover note

| Section | Known | Not yet known | Who acts |
|----------------------------------------------------------------------|-----------------------------------|-----------------------------------|-----------------------------|
| Stock | | | |
| Orders | | | |
| Prices | | | |
| Returns | | | |
| Supplier | | | |
| Customer | | | |
| Problems | | | |

## C10. Prompt test record

| Prompt | Tool and date | Cases | Pass, minor, fail | Must-go cases sent | Change made |
|-------------------------------------------------------|-----------------------------|-----------------------------------|----------------------------------------|---------------------------------------------|----------------------------------------|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|
| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;| &nbsp;|


# References

All sources below were opened on 8 December 2026 unless another date is shown. This book contains no market statistics. Pricing, product-safety, labelling, consumer-protection, marketing-consent and data-protection rules differ by country and platform, and they change. Check them for your market before automating any price or customer communication. This book is general educational guidance prepared with AI assistance. It has not been reviewed by a lawyer, accountant or other licensed professional and is not legal, tax or financial advice.

1. GS1 UK, "What is a check digit?", gs1uk.org/knowledge-hub/standards/what-is-a-check-digit. Source of the check-digit steps and the worked example 501234567000 in Chapter 17.
2. Google Docs Editors Help, "Google Sheets function list", support.google.com/docs/table/25273. Checked that AVERAGE, AND, ROUNDUP, ROUND, SUMPRODUCT, MEDIAN, SQRT, STDEV, SUMIF, COUNTIF, MAX, MIN, IF, ABS and SUM are listed.
3. Wikipedia, "Reorder point", en.wikipedia.org/wiki/Reorder_point. Reorder point defined as forecast usage during the replenishment lead time plus safety stock.
4. Wikipedia, "Safety stock", en.wikipedia.org/wiki/Safety_stock. Safety-stock term z × standard deviation of demand × square root of lead time for a constant lead time; z about 1.65 at a 95% service level. This is a general reference, not a standard.
5. Wikipedia, "ABC analysis", en.wikipedia.org/wiki/ABC_analysis. A, B and C classes of control; no fixed thresholds.
6. Wikipedia, "Economic order quantity", en.wikipedia.org/wiki/Economic_order_quantity. Formula Q = square root of (2DK/h); applies when demand is constant.
7. United States Federal Trade Commission, "CAN-SPAM Act: A Compliance Guide for Business", ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business. Opt-out requirements for commercial email in the United States.
8. Your Europe (European Union), "Returns" under shopping and consumer rights, europa.eu/youreurope/citizens/consumers/shopping/returns. 14-day cancellation for most distance purchases, with listed exceptions.
9. GOV.UK, "Online and distance selling for businesses", gov.uk/online-and-distance-selling-for-businesses. Cancellation up to 14 days after delivery, and the 12-month rule if the customer is not told.

# Glossary

**ABC classification.** Grouping items by their share of annual value so that the most valuable get the closest control. The cut-offs are a choice, not a rule.

**Bias (forecast).** The average of forecast errors with their signs; it shows whether forecasts run high or low on average.

**Buffer (channel).** Stock held back from an online or marketplace channel to avoid overselling while updates run.

**Check digit.** The last digit of a barcode number, calculated from the others so that many typing errors can be detected.

**Cycle count.** A count of a small group of items on a rotating schedule, instead of one full stocktake.

**Economic order quantity (EOQ).** An order size that balances ordering cost against holding cost, assuming steady demand.

**Gross variance.** The total of count variances with the signs removed; it shows how inaccurate the records are.

**Lead-time demand.** Average weekly demand multiplied by the lead time in weeks.

**Margin.** Price minus cost, as a share of the price.

**Markup.** Price minus cost, as a share of the cost.

**Mean absolute error.** The average size of forecast errors, ignoring their sign.

**Mismatch.** A difference between the stock count on one channel and the single stock source.

**Net variance.** The total of count variances with their signs, so that shortages and surpluses cancel.

**On time and in full.** The share of deliveries that arrived on or before the promised date and with the full, undamaged quantity.

**Order cycle.** The time between one order and the next for an item, in weeks.

**Order-up-to level.** The reorder point plus one order cycle of average demand; the order quantity brings the position up to it.

**Position (stock).** Stock on hand plus stock on order.

**Reorder point.** The stock level at which an order should be placed: lead-time demand plus safety stock.

**Safety stock.** Extra units held to cover variation in demand or delivery, set by the owner.

**Seasonal index.** A month's sales divided by the average month; an index of 2.00 means twice the average.

**Shrinkage.** Stock lost through damage, theft, error or unrecorded movement, measured as the value of variances.

**Single stock source.** The one record in which all stock movements are first recorded.

**Weeks of cover.** Stock on hand divided by average weekly sales.
