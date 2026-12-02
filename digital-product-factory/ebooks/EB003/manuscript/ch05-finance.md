# Chapter 5: Finance Workflows

These workflows support money work: matching documents, drafting reminders, explaining movements and checking arithmetic. They do not decide tax treatment, payroll, credit or investment. Every output that affects a payment or a filing goes to a person, and anything that needs professional judgement is marked for review by a qualified accountant or adviser. *Small Business Bookkeeping with AI* covers bookkeeping in depth; *Using AI in Your Small Business*, Chapter 9 covers general finance.

## 41. Invoice-to-purchase-order match

**When:** supplier invoices must be checked against purchase orders before payment.
**Steps:** 1) Paste the invoice lines and the matching purchase order lines (supplier name and bank details removed). 2) Ask for a table of matched, quantity-differs and price-differs lines. 3) Resolve every difference with the supplier before payment.
**Check:** each difference is recalculated from the two sets of figures; no line is marked matched unless item, quantity and price agree.
**Measure:** number of invoices paid with an unresolved difference per quarter (target: zero).
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these invoice lines with the purchase order lines. For each item: MATCHED, QUANTITY DIFFERS or PRICE DIFFERS, with both values and the difference (show arithmetic). Invoice: [paste] Purchase order: [paste]
```

## 42. Payment reminder schedule

**When:** invoices go overdue and you need a consistent reminder pattern.
**Steps:** 1) Set your reminder days (for example, 1, 7 and 14 days after due). 2) Ask for a reminder text for each stage, with the amount, invoice number and due date filled from the record. 3) Send manually in the first cycle to check results.
**Check:** amounts and dates come from your invoice record; no late fee is included unless your terms state one.
**Measure:** days from due date to payment, before and after the schedule.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write three payment reminders for invoice [number], amount [amount and currency], due [date]. Stage 1 friendly (after 1 day), Stage 2 firm (after 7 days), Stage 3 final notice (after 14 days). Under 80 words each. Do not add late fees or interest unless these terms say so: [paste or NONE].
```

## 43. Expense category suggestions for a bookkeeper

**When:** a bookkeeper needs a first pass on new supplier names.
**Steps:** 1) Paste the supplier names and short descriptions. 2) Ask for a suggested category from your chart of accounts, with confidence. 3) The bookkeeper decides every category.
**Check:** only chart-of-accounts names are used; Low confidence items are reviewed.
**Measure:** number of category corrections made by the bookkeeper per month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Chart of accounts: [paste list]. For each supplier below, suggest one account from the list with High, Medium or Low confidence and a 10-word reason. Do not decide tax treatment. Suppliers: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 44. Monthly variance explanation

**When:** actual spending differs from budget and you need a plain-language explanation.
**Steps:** 1) Paste budget and actual figures by line. 2) Ask for the three largest variances with arithmetic. 3) Add the cause from your own knowledge; the tool does not know why.
**Check:** variances are recalculated; causes are marked "OWNER TO CONFIRM" unless supplied.
**Measure:** number of lines over budget by more than your set threshold, month by month.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Budget and actual by line (table below). List the three largest variances (actual minus budget) with the arithmetic. For each, write "CAUSE: OWNER TO CONFIRM". Do not speculate about causes. Table: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 45. Cash-flow scenario table

**When:** you want to see the effect of a delayed payment or a larger cost.
**Steps:** 1) Enter current cash and expected flows. 2) Define two scenarios by changing one assumption each. 3) Check the closing cash in each scenario yourself.
**Check:** closing cash equals opening plus in minus out in every row.
**Measure:** lowest month-end cash in each scenario.
**Prompt (untested in this environment):**
```
Here is my monthly cash table (below). Create two scenarios: (A) one customer pays 30 days late, (B) a cost rises by 10%. For each scenario, give closing cash for each month with arithmetic. Table: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 46. Quote margin check

**When:** you prepare a quote and need to confirm the margin.
**Steps:** 1) Enter the quoted price and the direct costs. 2) Ask for the margin in amount and percentage. 3) Compare with your floor margin.
**Check:** the calculation is repeated by you; if the margin is below your floor, the quote goes to you for decision.
**Measure:** share of quotes below the floor margin.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Quoted price: [amount]. Direct costs: [list with amounts]. Calculate total direct cost, gross margin amount, and gross margin percentage (show arithmetic). State BELOW FLOOR if the margin is under [your floor]%. Do not suggest a price.
```

## 47. Payment run checklist

**When:** you pay several suppliers in one batch.
**Steps:** 1) Paste the payment list (supplier, invoice, amount). 2) Ask for a checklist of verification steps. 3) Two people verify the list against approved invoices before release.
**Check:** the checklist is completed by a person; the tool does not release payments or change bank details.
**Measure:** payment errors per batch.
**Prompt (untested in this environment):**
```
From this payment list, produce a verification checklist: each invoice matched to an approved record, each amount confirmed, each bank detail confirmed by a separate channel, and a total with arithmetic. Do not approve any payment. List: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 48. Receipt data to table

**When:** you have receipts as text and need a table for records.
**Steps:** 1) Paste the receipt text (personal and card details removed). 2) Ask for date, supplier, net amount, tax amount and total in columns. 3) Check that net plus tax equals total for every row.
**Check:** net plus tax equals total; any row that does not match is flagged.
**Measure:** rows needing correction per 100 receipts.
**Prompt (untested in this environment):**
```
Extract from each receipt: date, supplier name, net amount, tax amount, total. If a field is missing, write "?". Add a column "Check" showing YES if net + tax = total, otherwise NO. Receipts: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

## 49. Budget template variance

**When:** you maintain a monthly budget sheet.
**Steps:** 1) Enter budget and actuals in the template (see the worksheet in this book's package). 2) Use the formulas to calculate variance. 3) Ask for a summary only after checking the sheet totals.
**Check:** totals on the sheet match your bank statement for the period.
**Measure:** days taken to close the month's budget sheet.
**Prompt (untested in this environment):**
```
From this budget sheet data, state the total budget, total actual and total variance, with arithmetic shown. Name any line where actual exceeds budget by more than 10%. Data: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## 50. Subscription audit list

**When:** you suspect unused subscriptions are being charged.
**Steps:** 1) Paste the list of recurring charges from your statement. 2) Ask for each subscription's annual cost and a column for "still used? yes/no". 3) Answer the column yourself and cancel in the vendor's own account settings.
**Check:** annual cost equals monthly cost times twelve, shown with arithmetic; cancellations are confirmed in the vendor account.
**Measure:** total annual recurring cost before and after the audit.
**Prompt (untested in this environment):**
```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these recurring charges, list each with monthly amount, annual amount (monthly times 12), and a blank column "Still used?". Add a total of annual amounts with arithmetic. Charges: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
