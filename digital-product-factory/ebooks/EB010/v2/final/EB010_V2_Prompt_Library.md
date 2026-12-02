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
From the document text below, extract these fields exactly as printed: seller name, seller identifier, buyer name, buyer identifier, invoice number, invoice date, description lines, HSN or service code, place of supply, reverse charge (yes/no as printed), quantity, unit price, taxable value, tax lines (name, rate, amount), total. If a field is not printed, write "NOT PRINTED". Check that taxable value plus tax equals total and write YES or NO. Do not decide any tax rate or treatment. Document: [paste]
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

## Prompt 11 (source: ch11-customer-records.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below is a list of customer rows with names replaced by codes. Identify rows that may be the same customer, using the same number code, similar business names or the same address code. For each pair, give the row numbers and the reason. Do not merge or delete anything. List: [paste]
```

Status: UNTESTED in this environment.

## Prompt 12 (source: ch12-suppliers-and-purchases.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Put the three quotes below into one comparison table with: price per unit, delivery charge, total cost for [quantity] units before tax (show arithmetic), delivery time and payment terms. Write NOT STATED for anything missing. Do not recommend a supplier. Quotes: [paste]
```

Status: UNTESTED in this environment.

## Prompt 13 (source: ch13-stock-orders-and-dispatch.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using the template and the order fields below, write a dispatch message in [language] under 60 words. Copy the order ID, item names, quantities, dispatch date and tracking reference exactly. Do not add promises or dates not given. Template: [paste] Fields: [paste]
```

Status: UNTESTED in this environment.

## Prompt 14 (source: ch14-collections-and-credit-control.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a polite payment reminder in [language], under 80 words, using only these fields: invoice number, invoice date, amount, due date, days overdue, payment methods. Do not add interest, penalties, legal language or any figure not given. Fields: [paste]
```

Status: UNTESTED in this environment.

## Prompt 15 (source: ch15-complaints-and-customer-service.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a polite reply in [language], under 100 words, to the complaint below. Acknowledge the problem, state the action decided: [action], and the date by which it will happen: [date]. Do not admit fault beyond the facts given, do not offer anything else, and do not argue. Complaint: [paste]
```

Status: UNTESTED in this environment.

## Prompt 16 (source: ch16-responsible-marketing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write three short social media captions in [language] for the product below. Use only these facts: [facts], and this price from the rate card: [price], valid until [date]. Do not add claims such as "best", "guaranteed" or health benefits. Mark any fact you would need but do not have as MISSING.
```

Status: UNTESTED in this environment.

## Prompt 17 (source: ch17-payment-safety-and-fraud.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
List any warning signs of a payment scam in the message below, such as urgency, a request for a PIN or password, a changed account, or a request to approve a payment in order to receive money. Do not say whether the message is genuine. Message: [paste]
```

Status: UNTESTED in this environment.

## Prompt 18 (source: ch19-working-with-your-accountant.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite my notes below as a numbered list of clear questions for my accountant. Each question names the document number, the amount and what I need to know. Do not answer the questions or state any tax rule. Notes: [paste]
```

Status: UNTESTED in this environment.

## Prompt 19 (source: ch22-a-one-page-ai-use-policy.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the points below, draft a one-page AI use policy for a small business in nine sections: purpose, approved tools, allowed uses, not allowed, data rules, checks, records, questions and incidents, review. Write short instructions a new staff member can follow. Do not add rules that are not in my points; list any section without points as TO BE DECIDED. Points: [paste]
```

Status: UNTESTED in this environment.
