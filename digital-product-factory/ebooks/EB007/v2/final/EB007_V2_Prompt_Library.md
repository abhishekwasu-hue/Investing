# AI Automation for Retail Businesses: Prompt Library

Every prompt below is copied from the book, with the chapter it comes from. None was tested against a live AI service before publication, so record your own results as you use them. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (Chapter 2: Product Data Quality)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are product records (CSV below) and the product data standard. For each record, list each breach of the standard by row number and field, with the rule breached. Do not correct any value. List possible duplicates as pairs of row numbers with the reason. Standard: [paste]. Records: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 2 (Chapter 3: Demand and Replenishment Basics)

```
For item [name], here are the last eight weeks of sales (listed): [paste]. Lead time (weeks): [number]. Safety stock (units): [number]. Stock on hand: [number]. On order: [number]. Calculate the four-week moving average, lead time demand, reorder point and the position against it. Show each step's arithmetic. Do not change the safety stock. Flag any week marked as a promotion: [paste notes].
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 3 (Chapter 4: Purchase Orders and Approvals)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft purchase orders grouped by supplier from these flagged items: [paste item, quantity to order, agreed unit cost with date]. Supplier minimum orders: [paste]. For each supplier, show the line total (quantity times unit cost), the order total, and whether the minimum is met. Do not change quantities or prices. Mark any line missing a unit cost as MISSING.
```

Status: untested; record your own results.

## Prompt 4 (Chapter 5: Stock Counts and Shrinkage)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this count sheet (item, system quantity, counted quantity, unit cost), calculate each variance (counted minus system), the value of each variance (variance times unit cost), and the total. List items whose variance value, ignoring its sign, is above [threshold]: a shortage of −60 and a gain of +60 both count at a threshold of 50; a value exactly equal to the threshold does not. Do not assign a cause. Count sheet: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 5 (Chapter 6: Pricing Guardrails and Clearance)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three price lists by SKU: price list (approved), till export, online listing. For each SKU where any two differ, list the three prices and the difference between the approved price and each other. Do not decide which price is correct. Lists: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 6 (Chapter 6: Pricing Guardrails and Clearance)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For SKU [code], unit cost [amount], proposed clearance prices [list]. For each price, calculate the gross margin per unit (price minus cost) and the margin percentage (margin divided by price), with arithmetic. Mark any price below cost. Do not recommend a price.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 7 (Chapter 7: Omnichannel Stock)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these stock counts by SKU: source count, shop channel, online channel, marketplace channel. For each SKU where any channel differs from the source, list the difference by channel and the value difference using unit cost (show arithmetic). Do not change any count. Data: [paste]
```

Status: untested; record your own results.

## Prompt 8 (Chapter 8: Returns and Exchanges)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Policy: [paste return conditions]. Return request: [paste order details, reason, days since purchase, item condition as reported]. Classify as ELIGIBLE, NOT ELIGIBLE or NEEDS REVIEW. Quote the policy condition used. If the policy does not cover the case, choose NEEDS REVIEW. Do not promise a refund.
```

Status: untested; record your own results.

## Prompt 9 (Chapter 8: Returns and Exchanges)

```
Write a reply under 80 words for this return outcome: [outcome, amount or exchange item, next step, date]. Use only these facts. Do not add any term not listed.
```

Status: untested; record your own results.

## Prompt 10 (Chapter 9: Customer Messages and Consent)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a message template with its merge fields (below) and the list of fields available in our order record. For each merge field, state whether it is needed for this message type, and list any field that is used but not needed. Do not add fields. Template: [paste] Fields: [paste]
```

Status: untested; record your own results.

## Prompt 11 (Chapter 10: Governance and the 90-Day Rollout)

```
From this log of the first 60 days (automation name, runs, failures, errors reaching customers, approvals returned), produce a summary table with each measure, its value, and the arithmetic for any rate. Do not state causes or recommend a decision. Log: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 12 (Chapter 13: The Till and the Daily Close)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From today's sales lines below, list for human review: (1) any line whose quantity is more than three times the item's normal single-sale quantity, (2) any line whose price differs from the price list, (3) any identical lines within two minutes of each other. Do not correct anything. Sales lines: [paste] Price list: [paste] Normal quantities: [paste]
```

Status: untested; record your own results.
