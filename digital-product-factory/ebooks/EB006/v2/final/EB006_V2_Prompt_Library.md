# EB006 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch02-ai-tools-and-limits.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Chart of accounts (use only these categories): [paste list with definitions]. For each transaction row below, return: Date, Description (unchanged), Suggested category, Confidence (High, Medium or Low), Reason in ten words. Mark Low when the description is unclear. Do not decide tax treatment. Rows: [paste with personal account numbers removed]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 2 (source: ch02-ai-tools-and-limits.md)

```
Here are two totals from my records: bank statement total [amount] and ledger total [amount], for the period [dates]. Calculate the difference and show the arithmetic. List the types of item that commonly cause such a difference (for example, timing of payments, bank charges), without assuming which applies. Do not adjust any figure.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 3 (source: ch03-how-the-books-fit-together.md)

```
Input safety: use synthetic or redacted figures only. Remove names, contact details and account numbers before pasting.
A cost of [amount] was paid on [date] and covers [number] months starting [month]. Create a table with one row per month: month, expense recognised, prepayment remaining. Show the division you used. Check that the final remaining balance is zero. Do not decide the number of months; use the number I gave.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 4 (source: ch04-document-capture-and-review.md)

```
From the document text below, extract: Date, Supplier name, Invoice number, Net amount, Tax amount, Total, Currency. If a field is not visible, write "NOT VISIBLE". Check that net plus tax equals total; write YES or NO. Do not decide the category. Document text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 5 (source: ch05-bank-reconciliation.md)

```
Match these bank lines to ledger lines. A match needs the same amount and a date within three days; the description may differ. For each bank line, give the matching ledger line ID, or write "NO MATCH" with the reason. Show the amounts for each proposed match. Do not adjust any balance. Bank lines: [paste]. Ledger lines: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 6 (source: ch06-receivables-and-collections.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a reminder for invoice [number], amount [amount and currency], due [date], [days] days overdue. Under 80 words. Use only these facts. Do not add late fees or interest unless these terms say so: [paste terms or NONE]. Use a polite, firm tone.
```

Status: UNTESTED.

## Prompt 7 (source: ch07-payables-and-expenses.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these three documents. Purchase order: [paste lines]. Confirmation: [paste]. Invoice: [paste]. For each line, state MATCHED or the difference, with values and arithmetic. Do not approve any payment. Do not decide whether any cost is allowable.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 8 (source: ch08-cash-handling-and-petty-cash.md)

```
Input safety: use synthetic or redacted text only. Do not include names or account numbers.
Below is a petty cash float and a list of vouchers (number, description, amount). Calculate the total of the vouchers and show the addition. Calculate the cash that should remain (float minus vouchers). Compare with the cash counted and state the difference, short or over. List any voucher with no receipt reference or with an amount above [limit]. Do not decide whether any item is allowable. Float: [amount]. Vouchers: [paste]. Cash counted: [amount]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 9 (source: ch09-inventory-and-cost-of-sales.md)

```
Input safety: use synthetic or redacted data only.
For each row below (item, book quantity, counted quantity, cost each), calculate the difference in quantity and the difference in value (counted minus book, times cost each). Show each calculation. Give the net total. List the three items with the largest absolute value difference. Do not suggest write-offs or adjustments. Rows: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table, then the net total, in plain text.
```

Status: UNTESTED.

## Prompt 10 (source: ch10-payroll-related-bookkeeping.md)

```
Input safety: use synthetic or redacted totals only. No names, no staff numbers, no payment details, no identifiers.
From these payroll totals for [month], calculate: net pay (gross minus deductions withheld); total cost to the business (gross plus employer costs); and the amount to be paid over (deductions withheld plus employer costs). Show each calculation. Then compare with these ledger figures and state any difference. Do not comment on whether any amount is correct under any law. Totals: gross [amount], deductions withheld [amount], employer costs [amount]. Ledger: wages [amount], employer costs [amount], payroll liabilities [amount]. Net pay paid per bank: [amount]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 11 (source: ch11-month-end-close.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these reconciled figures for [month], write a one-page management summary: revenue, costs by category, opening and closing cash, receivables over 30 days, payables due in the next 14 days, and three items for the owner to decide. Show arithmetic for each total. Do not recommend a decision. Figures: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 12 (source: ch12-reporting-and-cash-view.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the figures below (for two months, with arithmetic already checked), write three sentences of commentary: the largest change in profit, the largest change in cash, and the receivable balance over 30 days. Do not state causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 13 (source: ch13-budgets-and-forecasts.md)

```
Input safety: use synthetic or redacted figures only. No names or account numbers.
Below is a budget and actual table (line, budget, actual, type: income or cost). For each line, compute the variance as actual minus budget for income and budget minus actual for cost, so that a positive result helps profit. Show the arithmetic. Mark lines where both the absolute variance is above [amount] and the percentage is above [percent]. Then compute total profit for budget and actual and the difference. Do not suggest causes. Table: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 14 (source: ch14-working-with-your-accountant.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details, tax identifiers and account numbers.
Rewrite the note below as a short email to my accountant. Keep it under 150 words. Structure it as: facts, what I did in the books, what I am unsure about, the decision that depends on the answer and the date needed. Use only the facts in my note. Do not add legal or tax conclusions. Note: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 15 (source: ch16-audit-lender-and-year-end-ready-records.md)

```
Input safety: use synthetic or redacted lists only. No names, account numbers or personal data.
Below is a numbered list of [number] payments (position, date, amount). Select a sample of [size] using a fixed interval: interval equals the list length divided by the sample size, rounded down; start at position [start]. List the selected positions and show the arithmetic for the interval. Then create a blank table with one row per selected item and columns: Position, Document found, Amount agrees, Period right, Approved, Notes. Do not mark any cell as passed. List: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 16 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use synthetic or redacted text only. Remove account numbers and personal names.
Below is a list of payee descriptions from bank lines. Group descriptions that appear to be the same business. For each group, propose one standard name and list the original descriptions under it. If two descriptions might be different businesses, list them separately and write UNSURE. Do not merge anything you cannot support from the text. Descriptions: [paste]
Return the answer as short labelled groups, in plain text.
```

Status: UNTESTED.

## Prompt 17 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use synthetic or redacted rows only. Remove names and account numbers.
From the rows below (date, supplier, invoice number, amount), list pairs that share the same supplier and either the same invoice number or the same amount within [number] days. For each pair, show the two row numbers and the reason. Do not delete, merge or correct any row. Rows: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 18 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use synthetic or redacted text only. No account numbers.
Write a polite email, under 90 words, asking a supplier for a copy of the invoice for a payment I made. Use only these facts: payment date [date], amount [amount and currency], payment reference [reference]. Ask them to reply with the invoice number and a copy. Do not state what the payment was for. Do not add any fact I did not give you.
Return the answer as an email with a subject line, in plain text.
```

Status: UNTESTED.

## Prompt 19 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use redacted text only. Remove names.
Convert the policy text below into a numbered checklist of at most ten steps. Keep each step to one action. Use only the actions the policy states; do not add steps. If the policy is unclear on a point, write a step labelled UNCLEAR with the sentence it comes from. Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a numbered list.
```

Status: UNTESTED.

## Prompt 20 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use synthetic or redacted figures only.
Below are two columns of totals by account, for the previous month and the current month. For each account, calculate the change and the percentage change; show the arithmetic. List the accounts where the change exceeds [amount] and the percentage exceeds [percent]. Do not suggest causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 21 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use synthetic or redacted account names only; no figures and no names of people.
For each account name below, write a one-sentence definition of what goes in and a one-sentence note of what does not go in. Use ordinary bookkeeping meaning. Do not mention any tax treatment. Do not add accounts I did not list. Accounts: [paste list]
Return the answer as a table with the columns Account, Goes in, Does not go in.
```

Status: UNTESTED.

## Prompt 22 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use task names only, no figures or names.
Below is my list of month-end tasks with the person responsible (by role). Arrange them into three working days so that each task comes after the tasks it depends on. Show the dependency you assumed for each task. Do not add tasks. Tasks: [paste]
Return the answer as a table with the columns Day, Task, Role, Depends on.
```

Status: UNTESTED.

## Prompt 23 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Generate 50 fictional bank transaction lines for a small candle business. Columns: Date, Description, Amount, Correct category. Use only these categories: [paste your chart]. Make about ten descriptions deliberately vague. Use fictional supplier names only. Do not invent real brands, people or account numbers.
Return the answer as a table in plain text.
```

Status: UNTESTED.

## Prompt 24 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use redacted notes only. Remove names, tax identifiers and amounts you do not need.
From the notes below, list: decisions made, actions with an owner and a date if stated, and questions still open. Use only what is written; write NOT STATED for any missing owner or date. Notes: [paste]
Return the answer as three short labelled lists, in plain text.
```

Status: UNTESTED.

## Prompt 25 (source: ch17-ai-prompt-recipes-and-test-records.md)

```
Input safety: use synthetic or redacted lists only. No bank details or personal names.
List A is a supplier statement (invoice number, date, amount): [paste]. List B is my ledger for the same supplier (invoice number, date, amount): [paste]. Match by invoice number. Output three lists: matched with equal amounts; matched with different amounts, showing both; in one list only, naming which. Show the total of each list. Do not decide which side is right.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.
