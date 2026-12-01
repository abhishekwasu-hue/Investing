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
