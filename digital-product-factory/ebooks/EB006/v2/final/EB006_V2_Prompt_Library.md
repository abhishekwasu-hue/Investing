# AI for Accounting & Business Finance: Prompt Library

Every prompt below is copied from the book, with the chapter it comes from. None was tested against a live AI service before publication, so record your own results as you use them. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (Chapter 2: AI Tools in Bookkeeping, and Their Limits)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Chart of accounts (use only these categories): [paste list with definitions]. For each transaction row below, return: Date, Description (unchanged), Suggested category, Confidence (High, Medium or Low), Reason in ten words. Mark Low when the description is unclear. Do not decide tax treatment. Rows: [paste with personal account numbers removed]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 2 (Chapter 2: AI Tools in Bookkeeping, and Their Limits)

```
Here are two totals from my records: bank statement total [amount] and ledger total [amount], for the period [dates]. Calculate the difference and show the arithmetic. List the types of item that commonly cause such a difference (for example, timing of payments, bank charges), without assuming which applies. Do not adjust any figure.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: untested; record your own results.

## Prompt 3 (Chapter 3: Document Capture and Review)

```
From the document text below, extract: Date, Supplier name, Invoice number, Net amount, Tax amount, Total, Currency. If a field is not visible, write "NOT VISIBLE". Check that net plus tax equals total; write YES or NO. Do not decide the category. Document text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 4 (Chapter 4: Bank Reconciliation)

```
Match these bank lines to ledger lines. A match needs the same amount and a date within three days; the description may differ. For each bank line, give the matching ledger line ID, or write "NO MATCH" with the reason. Show the amounts for each proposed match. Do not adjust any balance. Bank lines: [paste]. Ledger lines: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 5 (Chapter 5: Receivables and Collections)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reminder for invoice [number], amount [amount and currency], due [date], [days] days overdue. Under 80 words. Use only these facts. Do not add late fees or interest unless these terms say so: [paste terms or NONE]. Use a polite, firm tone.
```

Status: untested; record your own results.

## Prompt 6 (Chapter 6: Payables and Expenses)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three documents. Purchase order: [paste lines]. Confirmation: [paste]. Invoice: [paste]. For each line, state MATCHED or the difference, with values and arithmetic. Do not approve any payment. Do not decide whether any cost is allowable.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 7 (Chapter 7: The Month-End Close)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these reconciled figures for [month], write a one-page management summary: revenue, costs by category, opening and closing cash, receivables over 30 days, payables due in the next 14 days, and three items for the owner to decide. Show arithmetic for each total. Do not recommend a decision. Figures: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 8 (Chapter 8: Reporting and the Cash View)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the figures below (for two months, with arithmetic already checked), write three sentences of commentary: the largest change in profit, the largest change in cash, and the receivable balance over 30 days. Do not state causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 9 (Chapter 10: Controls, Audit Trail and Privacy)

```
Scan the text below for: bank account numbers, card numbers, national identification numbers, email addresses, phone numbers, and salary figures. For each, show the line number and the type of data, and replace the value with [REDACTED]. Return the redacted text. Text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 10 (Chapter 11: Budgets and Variance)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each budget line below whose variance is more than [threshold] percent, write one sentence explaining the variance using only the notes provided. If there is no note for a line, write NO EXPLANATION PROVIDED. Show the variance arithmetic. Do not suggest tax treatment. Lines: [paste] Notes: [paste]
```

Status: untested; record your own results.

## Prompt 11 (Chapter 13: Fraud Red Flags and Controls)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the payment list below, list for human review: (1) payments to suppliers not in the approved supplier list, (2) pairs of payments to the same supplier with the same amount within 14 days, (3) payments outside the normal payment-run dates. Do not judge whether any payment is fraudulent. Payment list: [paste] Approved suppliers: [paste] Payment-run dates: [paste]
```

Status: untested; record your own results.
