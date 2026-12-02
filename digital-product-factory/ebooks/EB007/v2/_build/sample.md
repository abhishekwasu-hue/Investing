# About this edition

This guide is for owners and managers of small shops, including physical stores, online shops and businesses selling through marketplaces. It shows which retail operations tasks can be automated with AI-assisted tools, which must keep a person's approval, and how to check each result by hand.

The focus is operations: product data, stock counts, replenishment, purchase orders, returns, pricing guardrails and omnichannel stock. Single-task recipes are in *100 AI Workflows for Small Business*, and general business operations are in *Using AI in Your Small Business*, Chapter 10. This book is about retail-specific routines and the controls that make automation safe. Later chapters cover suppliers and lead times, seasonal and promotional demand, the till and daily close, ABC analysis and slow movers, the measures that show whether the routines work, selling on marketplaces, merchandising and shelf space, shop staff routines, planning the retail year, and range reviews.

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

Copyright © 2026 Sharayu Gaigole. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

General educational guidance. Consumer-protection, pricing, product-safety, labelling, data-protection and marketplace rules differ by country and platform and change over time. Check the rules that apply to your products and market before automating any price or customer communication.

*Author: Sharayu Gaigole.*


::: {.part-royal}
::: {.chapter-open}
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

| Routine | How often | Time | Owner | Kind of task | Verdict |
|---|---|---|---|---|---|
| Update stock after deliveries | Twice a week | 45 min | Assistant | Rule-based data entry | Yes, from the delivery note |
| Check reorder levels | Weekly | 60 min | Owner | Calculation | Yes, worksheet flags |
| Draft supplier orders | Weekly | 40 min | Owner | Drafting | Draft only; owner approves |
| Count a section of stock | Weekly | 30 min | Assistant | Physical check | No; record and compare only |
| Update online stock | Daily | 20 min | Assistant | Data sync | Yes, if one stock source (Chapter 7) |
| Change prices | As needed | 15 min | Owner | Decision | No; record and check only (Chapter 6) |
| Process returns | Daily | 20 min | Assistant | Rule-based with judgement | Partly; grading stays with a person |
| Reply to stock questions | Daily | 30 min | Assistant | Drafting | Draft from the stock record |

*Hypothetical map.* The last column (the verdict on automation) applies the three kinds of task in this chapter: rule-based tasks are candidates; decisions are not; physical checks stay with people, with the tool helping only to record and compare.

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


::: {.part-royal}
::: {.chapter-open}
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


*This is a sample. The full edition contains all chapters, references and the glossary.*