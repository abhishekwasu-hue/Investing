# About this edition

This guide is for owners and managers of small shops, including physical stores, online shops and businesses selling through marketplaces. It shows which retail operations tasks can be automated with AI-assisted tools, which must keep a person's approval, and how to check each result by hand.

The focus is operations: product data, stock counts, replenishment, purchase orders, returns, pricing guardrails and omnichannel stock. Single-task recipes are in EB003, and general business operations are in EB001 Chapter 10. This book is about retail-specific routines and the controls that make automation safe.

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

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results on the test-tracking sheet supplied with the book.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

General educational guidance. Consumer-protection, pricing, product-safety, labelling, data-protection and marketplace rules differ by country and platform and change over time. Check the rules that apply to your products and market before automating any price or customer communication.

*Author and publishing imprint: pending owner decision. No author name or imprint is printed in this edition.*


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
|---|---|---|---|---|---|---|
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
|---|---|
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

When goods arrive, compare the delivery note with the purchase order and the supplier invoice before the invoice is paid (see EB006, Chapter 6). Record any shortage or damage the same day.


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


Automation in a shop changes what happens to stock, prices and customers. It needs the same discipline as any other change: written rules, tests, owners, logs and a way to switch it off. This final chapter sets out the governance layer and a 90-day rollout. Add one automation at a time, and keep the previous manual process available until the new one has passed its checks.

## The automation register

Keep one register with a line for each automation:

| Automation | Purpose | Owner | Approval point | Test record | Log location | Switch-off step |
|---|---|---|---|---|---|---|

Each automation is added to the register only after its tests are recorded (see the method in EB001, Chapter 12, and EB003, Chapter 9).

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

## Closing note

Retail automation works when the shop knows its routines, its data is clean, every money or customer decision has an owner, and every automation can be checked and stopped. The tools change quickly; this discipline does not.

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


# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![Replenishment logic](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-replenishment.svg)

![Purchase order approval gates](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-approval-gates.svg)

![One stock source, many channels](/home/user/Investing/digital-product-factory/ebooks/EB007/v2/diagrams/eb007-omnichannel.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB007_replenishment_worksheet.xlsx, sheets Replenishment and Count variance

**Functions used and their verification:** AVERAGE, IF, AND, ABS, ROUNDUP. Google's function list (verified verbatim in this review): IF, ABS. AVERAGE, AND and ROUNDUP are NOT confirmed on that list in this review; check them there before use in Google Sheets.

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

**7. Actual tested output.** LibreOffice headless recalculation of the packaged template, 29 Nov 2026. Normal case: J2, N2, R2, S2 = 24 and S3 = 14 match the expected values (pass). Boundary at the trigger: S2 = 13 (pass). Position at target: R2 = NO (pass). Zero demand: S2 = 0 (pass). HM-310: T4 = 52.5, R4 = NO (pass). Count threshold 5: G3 = YES, G4 = NO, G5 = YES (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md. Excel and Google Sheets were not tested directly.

**8. Common errors and edge cases.** Before this correction the quantity was ROUNDUP(N - Q) with a minimum of one unit. That brought the position only to the trigger, so the next check raised another order. The order-up-to rule fixes this. Mixing units (lead time in days with weekly sales) gives a wrong trigger: keep every time value in weeks. A count variance can be negative; the threshold uses the absolute value.

**9. Business implementation guidance.** Recalculate the trigger after each lead-time change. Review the safety stock and the order cycle with the supplier's actual delivery pattern. Keep the count sheet with a date and the name of the counter.

**10. Limitations and unverified points.** The policy is a standard order-up-to rule (see ebooks/EB007/qa/REORDER_POLICY_RESEARCH_2026-11-29.md for the sources). The choice of order cycle, safety stock and service level is the owner's decision; the workbook shows them as inputs. Demand is treated as stable over the four-week window; seasonal or promotional demand is not modelled. ROUNDUP, AND and AVERAGE are not confirmed on Google's function list in this review.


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



# References

Accessed 28 November 2026. This book contains no market statistics. Competitor listings are recorded in research/COMPETITOR_SCAN.md as search-snippet observations only. Pricing, product-safety, labelling, consumer-protection, marketing-consent and data-protection rules differ by country and platform. Check them for your market before automating any price or customer communication.

# Glossary

**Buffer (channel).** Stock held back from an online or marketplace channel to avoid overselling while updates run.

**Cycle count.** A count of a small group of items on a rotating schedule, instead of one full stocktake.

**Mismatch.** A difference between the stock count on one channel and the single stock source.

**Reorder point.** The stock level at which an order should be placed: lead-time demand plus safety stock.

**Safety stock.** Extra units held to cover variation in demand or delivery, set by the owner.

**Shrinkage.** Stock lost through damage, theft, error or unrecorded movement, measured as the value of variances.

**Single stock source.** The one record in which all stock movements are first recorded.
