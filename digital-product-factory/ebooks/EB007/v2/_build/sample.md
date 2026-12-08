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


*This is a sample. The full edition contains all chapters, references and the glossary.*