# EB010 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service in this environment. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ap-A-tutorial.md)

```
Using only the rate card below, draft a reply to the enquiry.
Rules: quote only prices that appear on the card. If a price is not on the card, write ESCALATE: and name the item. Do not add tax unless the card states it.
Synthetic rate card (invented): Blouse stitching, INR 250 per piece, minimum order 20 pieces; Embroidery, INR 400 per piece, minimum order 10 pieces.
Synthetic enquiry (invented): 'Can you quote 30 blouse stitchings and 12 embroideries?'
Paste both into the prompt.
Output: the reply, then one line per price quoted, with the card line it comes from.
```

Status: UNTESTED in this environment.

## Prompt 2 (source: ch02-language-and-channels.md)

```
Translate the approved text below into [target language] for a customer. Keep every number, date, price, unit and name exactly as written. Do not add or remove any term. Mark any term you are unsure how to translate as UNSURE with the English word. Approved text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 3 (source: ch03-gst-ready-document-routines.md)

```
From the document text below, extract these fields exactly as printed: seller name, seller identifier, buyer name, buyer identifier, invoice number, invoice date, description lines, quantity, unit price, taxable value, tax lines (name, rate, amount), total. If a field is not printed, write "NOT PRINTED". Check that taxable value plus tax equals total and write YES or NO. Do not decide any tax rate or treatment. Document: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED in this environment.

## Prompt 4 (source: ch04-upi-and-bank-reconciliation.md)

```
Match these received payments to open invoices. A match needs the same amount and a payment date within the window [number] days after the invoice date. Payer name may differ; flag it. For each payment, return the invoice number or "NO MATCH", the amounts (show difference), and any reason for a query. Do not change any record. Payments: [paste] Open invoices: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 5 (source: ch05-sales-by-phone-and-whatsapp.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the rate card below, draft a WhatsApp reply in [language] for this enquiry: [paste enquiry]. The reply must include: product, quantity, the rate from the card, the minimum order, delivery terms, validity date and the reference line [REF]. If the enquiry asks for a product or rate not on the card, reply with "NOT ON CARD: [item]" instead. Keep it under 120 words. Rate card: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 6 (source: ch06-choosing-tools-in-rupees.md)

```
Here are the vendor's plan details I have read on [date]: plan price in rupees, tax shown (yes/no) and rate, included usage, charge per extra unit. My expected monthly usage: [number of units]. Calculate the monthly cost before and after tax, and the cost with extra units. Show arithmetic. Do not assume any figure I have not entered.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 7 (source: ch07-data-protection-under-dpdp.md)

```
Scan the text below for personal data: names, phone numbers, email addresses, postal addresses, identity numbers, bank details, dates of birth. Return each item with its line number and a placeholder such as [NAME_1]. Do not return any full value. Text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 8 (source: ch08-people-and-shift-teams.md)

```
Write a one-page training card for this task, in [language] with short sentences: task name, steps (numbered), the check before sending, what to do if the tool output looks wrong, and who to call. Use only these steps: [paste]. Do not add steps not listed.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED in this environment.

## Prompt 9 (source: ch09-schemes-finance-and-advice.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a scheme or credit offer as written (below). List: eligibility conditions, documents required, all costs and fees, deadlines, and any statement that needs a lawyer's or accountant's check. Mark any term not stated as NOT STATED. Do not recommend whether to apply. Offer: [paste]
```

Status: UNTESTED in this environment.

## Prompt 10 (source: ch10-the-90-day-rollout.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the baseline and pilot figures below (time per cycle, corrections per 100 outputs, disputes, monthly cost in rupees), produce a table with each measure, baseline, pilot, change (arithmetic shown) and direction. Do not state causes or recommend a decision. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 11 (source: ch11-where-ai-helps-and-where-it-should-not.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I will give you a list of tasks with four scores each (volume, repetition, error cost, sensitivity, each 1 to 5). Apply exactly this rule and nothing else: if error cost is 4 or 5, or sensitivity is 4 or 5, the verdict is "Keep with a person"; otherwise if volume and repetition are both 3 or more and error cost and sensitivity are both 3 or less, the verdict is "Pilot with a check"; otherwise "Occasional help only". Return a table with the task, the four scores and the verdict. Do not change my scores or add tasks. Tasks: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 12 (source: ch12-whatsapp-quotation-to-payment.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a WhatsApp message for stage [stage code] in [language] from the template below. Fill the fields only from the data given. If a field is missing, write MISSING: and the field name instead of inventing a value. Keep it under 80 words, with one next step. Do not add discounts, delivery promises or tax statements that are not in the data. Template: [paste] Data: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 13 (source: ch13-customer-replies-in-three-languages.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a customer reply in [language, script]. Use only the phrases in the phrase bank below, joined with the facts given. Do not paraphrase the phrases that contain money, dates or promises. If a needed phrase is not in the bank, write NEW PHRASE NEEDED: and the purpose, in English. Write numbers exactly as given. Phrase bank: [paste] Facts: [paste] Return the reply as plain text of no more than 80 words, followed by a list of any NEW PHRASE NEEDED items (or the words NONE).
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 14 (source: ch14-upi-collection-and-reconciliation-worked.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short message in [language] asking a customer to confirm a payment we received. Facts: amount [amount], date [day], payer name as shown [name], invoice [number]. Say what we found, ask one question, and do not accuse the customer of anything. Do not mention any refund unless the facts include one. Keep it under 60 words.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 15 (source: ch15-credit-control-and-vendor-follow-up.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a payment reminder in [language] for ladder stage [1, 2 or 3]. Facts: invoice number [n], amount [a], due date [d], how to pay [method]. Stage 1 is a friendly reminder, stage 2 asks for a payment date, stage 3 is a short firm call script for a person to read. State only the facts given. Do not mention interest, fees, legal action or deadlines unless they appear in the facts. Under 70 words. 
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 16 (source: ch16-document-intake-and-invoice-data.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the synthetic document text below, return a table with these fields: document type, document number, date, party name as printed, line items with quantity and amount, amount before tax, tax amount, total, payment reference. If a field is not clearly present, write NOT FOUND. Do not guess or calculate any field. Then, on a new line, write "Recomputed total:" followed by the sum of before-tax plus tax, and "Matches shown total: yes or no". Text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 17 (source: ch17-tool-scorecard-and-vendor-due-diligence.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below are my criteria with weights (summing to 100) and my scores for each tool (1 to 5). Compute each tool's weighted total out of 500 and its percentage, showing the arithmetic. Then apply this gate: any tool with a data-terms score below 3 is marked EXCLUDED. Do not change any score or weight, and do not recommend a tool. Criteria, weights and scores: [paste] Return a table with the columns tool, weighted total, percentage and status (INCLUDED or EXCLUDED), then the arithmetic for each tool as a list.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 18 (source: ch18-designing-a-pilot.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the two lists of minutes below (baseline, pilot) compute for each: count, total, mean (to one decimal), median, minimum and maximum. Then compute the difference in the means and as a percentage of the baseline mean. Show the arithmetic. Do not draw conclusions or recommend a decision. Baseline: [paste] Pilot: [paste] Return a table with one row per list and the columns count, total, mean, median, minimum and maximum, then one line with the difference in the means and the percentage, then the arithmetic.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 19 (source: ch19-rupee-cost-and-benefit-worksheet.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the figures below, compute: one-off total, one-off cost per month over 12 months, monthly cost, monthly benefit (hours saved times value per hour), net per month, and payback months (one-off total divided by monthly benefit minus monthly tool cost). Show every step of the arithmetic and round money to two decimals. Do not add any figure I have not given. Figures: [paste] Return a table with one row per computed value (label and value in INR), then the arithmetic as a numbered list.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 20 (source: ch20-safe-use-rules-and-incident-plan.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short reply to this message in [language]. Keep every placeholder in square brackets exactly as written; do not invent names, numbers or dates to replace them. Message: [redacted text] Facts available: [redacted facts] Return the reply as plain text of no more than 80 words with every placeholder unchanged.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 21 (source: ch21-staff-training-and-shift-handover.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn the shift notes below into a handover form with exactly these headings: tool-assisted work done; pending with owner; outputs needing a check; exceptions raised to owner; incidents or near misses. Use only the notes. If a heading has nothing under it, write NONE. Do not add items. Keep each line under 20 words, in [language].
Mark any statement you cannot match to the input above as NOT IN INPUT.
Notes: [paste]
```

Status: UNTESTED in this environment.
