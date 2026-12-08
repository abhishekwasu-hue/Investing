# EB007 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch02-product-data-quality.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are product records (CSV below) and the product data standard. For each record, list each breach of the standard by row number and field, with the rule breached. Do not correct any value. List possible duplicates as pairs of row numbers with the reason. Standard: [paste]. Records: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 2 (source: ch03-demand-and-replenishment-basics.md)

```
For item [name], here are the last eight weeks of sales (listed): [paste]. Lead time (weeks): [number]. Safety stock (units): [number]. Stock on hand: [number]. On order: [number]. Calculate the four-week moving average, lead time demand, reorder point and the position against it. Show each step's arithmetic. Do not change the safety stock. Flag any week marked as a promotion: [paste notes].
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 3 (source: ch04-purchase-orders-and-approvals.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft purchase orders grouped by supplier from these flagged items: [paste item, quantity to order, agreed unit cost with date]. Supplier minimum orders: [paste]. For each supplier, show the line total (quantity times unit cost), the order total, and whether the minimum is met. Do not change quantities or prices. Mark any line missing a unit cost as MISSING.
```

Status: UNTESTED.

## Prompt 4 (source: ch05-stock-counts-and-shrinkage.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this count sheet (item, system quantity, counted quantity, unit cost), calculate each variance (counted minus system), the value of each variance (variance times unit cost), and the total. List items with a value above [threshold]. Do not assign a cause. Count sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 5 (source: ch06-pricing-guardrails-and-clearance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three price lists by SKU: price list (approved), till export, online listing. For each SKU where any two differ, list the three prices and the difference between the approved price and each other. Do not decide which price is correct. Lists: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 6 (source: ch06-pricing-guardrails-and-clearance.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For SKU [code], unit cost [amount], proposed clearance prices [list]. For each price, calculate the gross margin per unit (price minus cost) and the margin percentage (margin divided by price), with arithmetic. Mark any price below cost. Do not recommend a price.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 7 (source: ch07-omnichannel-stock.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these stock counts by SKU: source count, shop channel, online channel, marketplace channel. For each SKU where any channel differs from the source, list the difference by channel and the value difference using unit cost (show arithmetic). Do not change any count. Data: [paste]
```

Status: UNTESTED.

## Prompt 8 (source: ch08-returns-and-exchanges.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Policy: [paste return conditions]. Return request: [paste order details, reason, days since purchase, item condition as reported]. Classify as ELIGIBLE, NOT ELIGIBLE or NEEDS REVIEW. Quote the policy condition used. If the policy does not cover the case, choose NEEDS REVIEW. Do not promise a refund.
```

Status: UNTESTED.

## Prompt 9 (source: ch08-returns-and-exchanges.md)

```
Write a reply under 80 words for this return outcome: [outcome, amount or exchange item, next step, date]. Use only these facts. Do not add any term not listed.
```

Status: UNTESTED.

## Prompt 10 (source: ch09-customer-messages-and-consent.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a message template with its merge fields (below) and the list of fields available in our order record. For each merge field, state whether it is needed for this message type, and list any field that is used but not needed. Do not add fields. Template: [paste] Fields: [paste]
```

Status: UNTESTED.

## Prompt 11 (source: ch10-governance-and-the-90-day-rollout.md)

```
From this log of the first 60 days (automation name, runs, failures, errors reaching customers, approvals returned), produce a summary table with each measure, its value, and the arithmetic for any rate. Do not state causes or recommend a decision. Log: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 12 (source: ch11-reading-your-sales-data.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are twelve weeks of unit sales for one item and a list of flagged weeks with the reason for each flag: [paste weeks, sales, flags]. Calculate (1) the average of the last four weeks that are not flagged and (2) the plain average of the last four weeks. Show each addition and division. Do not decide which figure to use and do not add any week that is not listed.
Return the answer as a short table, then one line per figure showing the arithmetic.
Check that every number you quote is in the input; mark anything else as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 13 (source: ch12-reorder-arithmetic-worked-through.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item below, calculate lead-time demand (average weekly demand times lead time), reorder point (lead-time demand plus safety stock), order-up-to level (reorder point plus average weekly demand times order cycle), and the order quantity (level minus position, rounded up to a whole number, then up to the pack size, and not below the minimum order). Items: [paste item, average weekly demand, lead time in weeks, safety stock, order cycle in weeks, on hand, on order, minimum order, pack size]. Do not change safety stock, lead time or any other input.
Return a table with one row per item and a column for each result, then show the arithmetic for the first row.
Verify that each input appears in my data; mark any value you had to assume as ASSUMED.
```

Status: UNTESTED.

## Prompt 14 (source: ch13-abc-classes-count-frequency-slow-stock.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this list (SKU, units sold in the last 52 weeks, unit cost) calculate annual cost value for each item (units times unit cost), rank from highest to lowest, show the cumulative percentage of the total, and assign class A, B or C using this rule: A if the cumulative share before the item is under [A cut-off] percent, B if under [B cut-off] percent, otherwise C. List: [paste]
Return a table with one row per SKU and the columns SKU, annual value, share, cumulative share, class. Show the arithmetic for the first three rows.
Check that the total equals the sum of the rows and mark anything you cannot compute as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 15 (source: ch14-running-a-count-day.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this count sheet (SKU, system quantity, count 1, count 2, unit cost), use count 2 where it exists, calculate each variance and its value, the net total, the gross total (ignoring signs), the stock value at system quantity and cost, and the gross variance as a percentage of stock value. List SKUs whose absolute variance value is above [threshold]. Do not assign a cause. Count sheet: [paste]
Return one table and then the totals, with the arithmetic for three rows.
Verify that no SKU is missing or duplicated; mark anything you cannot match to the input as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 16 (source: ch15-supplier-scorecards-and-receiving.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short, polite email to a supplier about delivery performance. Use only these facts: [paste supplier name placeholder, number of deliveries, number late, longest delay in days, number short or damaged]. State the facts, ask what caused them, ask what lead time the supplier can quote reliably, and propose a review date: [date]. Do not mention penalties, price changes or legal terms. Keep it under 120 words.
Check that every number in the email appears in my facts; mark anything else as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 17 (source: ch16-pricing-arithmetic-and-markdown-plans.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For SKU [code] with unit cost [amount] and original price [amount], and these planned markdown steps (price cut percentage, units expected to sell): [paste], calculate for each step the price, revenue, margin per unit, margin on units sold, then the total revenue, total margin, units left and the cost of the units left. Mark any step where the price is below cost. Do not recommend a plan and do not change any number.
Return a table with one row per step plus a totals row, then show the arithmetic for step 1.
Check that the units sold plus units left equal the starting units; mark anything missing as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 18 (source: ch17-product-data-lab-and-barcode-check-digits.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are product records (CSV below) and the product data standard with its fixed lists. For each record, list each breach of the standard by row number and field, quote the rule breached, and give a suggested next step. Do not correct any value, do not merge rows and do not decide which of two similar rows is right. List possible duplicates as pairs of row numbers with the reason. Standard: [paste]. Records: [paste]
Return a table with the columns row, field, problem, rule and suggested step, then a count of problems by field.
Verify that every row number you quote exists in my records; mark anything you cannot match as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 19 (source: ch18-returns-analysis-and-channel-buffers.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this return log (date, SKU, reason from the fixed list, grade), count the returns by reason and by grade, calculate each reason as a share of all returns and as returns per 100 orders (orders this month: [number]), and list the SKUs with more than [number] returns. Do not state causes or recommend changes. Log: [paste]
Return two tables (by reason, by grade) and a list of SKUs, with the arithmetic for the first reason.
Verify that the counts add up to the total number of rows; mark anything you cannot match as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 20 (source: ch20-ai-prompt-recipes-for-store-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite each product title in this list to follow the naming pattern "type, attribute, size" exactly as in these examples: [paste three correct examples]. Titles: [paste]. Keep every fact in the original title. Do not add a colour, size or material that is not in the original. If a title is missing a part, write MISSING in that part.
Return a table with the original and the rewritten title side by side.
Verify that the rewritten title contains no fact that is not in the original; mark anything uncertain as CHECK.
```

Status: UNTESTED.

## Prompt 21 (source: ch20-ai-prompt-recipes-for-store-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this delivery log (order number, supplier code, date promised, date received, quantity ordered, quantity delivered, quantity damaged), calculate for each supplier code the number of deliveries, the number on time (received on or before the date promised), the number in full and undamaged, the number on time and in full, and units usable as a percentage of units ordered. Log: [paste]
Return one table with one row per supplier code and show the arithmetic for one supplier.
Check that the deliveries counted equal the rows in the log; mark anything you cannot compute as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 22 (source: ch20-ai-prompt-recipes-for-store-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each investigation note below, choose one cause from this fixed list: counting error, unrecorded sale, supplier shortage, damage not written off, return not recorded, unknown. Quote the words in the note that support your choice. If the note does not support any cause, answer NEEDS REVIEW. Do not invent a cause and do not combine causes. Notes: [paste]
Return a table with the columns note number, cause, quoted words.
Verify that every quote appears in the note; mark any that do not as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 23 (source: ch20-ai-prompt-recipes-for-store-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a product description of up to 60 words using only these facts: [paste facts: type, size, material, colour, care, what is in the box]. Do not add any claim about quality, safety, origin, performance or comparison that is not in the facts. Do not mention a price.
Return the description as plain text, then a list of the facts used.
Check that every fact in the description appears in the list I gave; mark any addition as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 24 (source: ch20-ai-prompt-recipes-for-store-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify each message below into exactly one of these categories: ORDER STATUS, RETURN, PRODUCT QUESTION, COMPLAINT, OTHER. If a message mentions a refund, damage, a safety concern or a legal threat, add the flag ESCALATE. Do not write a reply and do not promise anything. Messages: [paste messages with personal details removed]
Return a table with the columns message number, category, flag.
Verify that every message has exactly one category; mark any message you cannot classify as NEEDS REVIEW.
```

Status: UNTESTED.

## Prompt 25 (source: ch20-ai-prompt-recipes-for-store-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Arrange these shift notes into the sections Stock, Orders, Prices, Returns, Supplier, Customer, Problems, Next person must. Use only the notes. Where a note says what is not yet known, keep that wording. If a section has no notes write NONE. Do not add actions or deadlines that are not in the notes. Notes: [paste]
Return the note as short bullet points under each section heading.
Check that every bullet traces to a line in my notes; mark any addition as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 26 (source: ch20-ai-prompt-recipes-for-store-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are the weekly measures for four weeks: [paste measure, weekly values, how each was counted]. For each measure, state the first and last value and the change, with the arithmetic. Do not state causes, do not predict and do not judge whether a change helps or hurts. List any measure where the way of counting changed.
Return a table with one row per measure, then up to three plain sentences describing the changes only.
Verify that every number appears in my input; mark anything else as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 27 (source: ch20-ai-prompt-recipes-for-store-work.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this store procedure write [number] short quiz questions with the correct answer for each, taken only from the text. Include at least two questions about what a person must decide and the tool must not. Do not add rules that are not in the text. Procedure: [paste]
Return a numbered list of question and answer pairs, and next to each answer quote the sentence of the procedure that supports it.
Check that every quoted sentence appears in the procedure; mark any answer without a quote as NOT IN INPUT.
```

Status: UNTESTED.
