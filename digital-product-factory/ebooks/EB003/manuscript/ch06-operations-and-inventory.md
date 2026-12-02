# Chapter 6: Operations and Inventory Workflows

Operations workflows keep physical or scheduled work moving: stock counts, orders, deliveries, production plans and supplier performance. Errors here become shortages, delays and refunds. Each workflow uses records you supply, and every stock or order figure is recalculated before action. The general operations method is in *Using AI in Your Small Business*, Chapter 10.

## 51. Reorder point check

**When:** you review stock levels weekly.
**Steps:** 1) Paste item, on-hand quantity, average weekly use and supplier lead time in weeks. 2) Ask for reorder points calculated as average weekly use times lead time, plus a safety stock you set. 3) Place orders yourself.
**Check:** every reorder point is recalculated from the given values; items with missing values are listed, not estimated.
**Measure:** number of stock-outs per month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item, calculate reorder point = (average weekly use × lead time in weeks) + safety stock (given). Show arithmetic. Flag items where on-hand is at or below the reorder point. Items: [paste]. Mark missing values as MISSING.
Return the answer as short labelled sections, in plain text.
```

## 52. Supplier comparison table

**When:** you compare two or three quotes for the same goods.
**Steps:** 1) Enter each supplier's unit price, minimum order, delivery time and terms. 2) Ask for a table with total cost for your typical order. 3) Decide on quality, reliability and relationship yourself.
**Check:** totals are calculated from unit price times quantity; differences are shown with arithmetic.
**Measure:** total purchase cost per quarter by supplier.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these supplier quotes for an order of [quantity] units. For each: unit price, order total (unit price × quantity), delivery days, minimum order met (yes/no). Show arithmetic. Do not rank on quality. Quotes: [paste]
Return the answer as short labelled sections, in plain text.
```

## 53. Stocktake discrepancy report

**When:** a physical count differs from the system count.
**Steps:** 1) Paste system and counted quantities. 2) Ask for the difference per item and total value at unit cost. 3) Recount any item with a difference above your threshold before adjusting.
**Check:** differences are recalculated; no adjustment is made by the tool.
**Measure:** total stock value discrepancy per count.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each item: system quantity, counted quantity, difference (counted minus system), unit cost, value of difference (difference × unit cost). Show arithmetic and total. Flag differences above [threshold]. Data: [paste]
Return the answer as short labelled sections, in plain text.
```

## 54. Production schedule from orders

**When:** orders arrive and must be sequenced for a production line.
**Steps:** 1) Paste orders with quantity, product and due date. 2) Ask for a schedule that meets due dates, with the line capacity you give. 3) Confirm capacity with the production lead before committing.
**Check:** the schedule totals per day do not exceed the stated capacity.
**Measure:** share of orders delivered on time.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Schedule these orders on a line with capacity [units per day]. Keep each day within capacity. Meet each due date where possible; list any order that cannot be met with the reason. Orders: [paste]
```

## 55. Delivery exceptions log

**When:** deliveries fail or arrive damaged, and the records are scattered.
**Steps:** 1) Paste the exception notes. 2) Ask for a log with date, order, exception type, and action taken. 3) Assign one owner to each open exception.
**Check:** every entry matches a source note; no cause is assigned that the note does not state.
**Measure:** exceptions per 100 deliveries, by month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Convert these delivery exception notes into a log with columns: Date, Order, Exception type (damaged, missing, late, wrong item, other), Action taken, Open or closed. Do not infer causes. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 56. Work instruction with photo list

**When:** a process needs a visual work instruction.
**Steps:** 1) Write the steps yourself from observation. 2) Ask for the instruction in numbered form with a "photo needed" note at each step. 3) Take the photos and check each step against the real process.
**Check:** steps match the observed process; photos are taken for every step flagged.
**Measure:** number of process errors traced to unclear instructions.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn these observed steps into a numbered work instruction. After each step, add "PHOTO: [what the photo should show]". Do not add steps. Observed steps: [paste]
Return the answer as short labelled sections, in plain text.
```

## 57. Quality check sheet

**When:** a finished product needs inspection before dispatch.
**Steps:** 1) List the inspection points from your standard. 2) Ask for a sheet with pass/fail columns and a notes column. 3) Inspectors complete the sheet by hand.
**Check:** every inspection point in the standard appears on the sheet.
**Measure:** share of batches passing first inspection.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Create a quality check sheet from these inspection points: [paste]. Columns: Point, Standard, Pass (tick), Fail (tick), Notes. Do not add points that are not in the list.
```

## 58. Shipping address validation

**When:** addresses are entered by hand and some are incomplete.
**Steps:** 1) Paste the addresses. 2) Ask for a list of missing fields and formatting issues. 3) Confirm each flagged address with the customer before shipping.
**Check:** the tool does not correct addresses; it lists issues only.
**Measure:** returns due to address errors per month.
**Prompt (untested in this environment):**
```
Check these shipping addresses for missing fields (street, city, postal code, country) and format issues. List each problem by row number. Do not correct or complete any address. Addresses: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## 59. Returned items routing

**When:** returned items must be sorted into resale, repair or disposal.
**Steps:** 1) Paste item condition notes. 2) Ask for a routing suggestion from your three categories with the reason. 3) Staff confirm each routing after inspection.
**Check:** routing is based only on the condition note; "unclear" is allowed.
**Measure:** share of returned items resold at full price.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Route each returned item to RESALE, REPAIR or DISPOSE using only the condition note. Give the reason in under 12 words. If the note is unclear, write UNCLEAR. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 60. Supplier scorecard

**When:** you review supplier performance each quarter.
**Steps:** 1) Enter on-time deliveries and defects from your records. 2) Ask for the rates with arithmetic. 3) Discuss results with each supplier using the figures.
**Check:** rates are recalculated from the counts; suppliers with fewer than 10 deliveries are marked "small sample".
**Measure:** on-time rate and defect rate by supplier, quarter by quarter.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each supplier: on-time rate (on-time deliveries divided by total deliveries) and defect rate (defective units divided by total units), with arithmetic. Mark "small sample" when total deliveries are under 10. Data: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
