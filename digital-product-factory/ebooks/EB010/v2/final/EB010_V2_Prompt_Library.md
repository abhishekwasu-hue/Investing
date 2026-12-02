# AI Implementation Guide for Indian MSMEs: Prompt Library

Every prompt below is copied from the book, with the chapter it comes from. None was tested against a live AI service before publication, so record your own results as you use them. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (Appendix A: Practical Tutorial)

```
Using only the rate card below, draft a reply to the enquiry.
Rules: quote only prices that appear on the card. If a price is not on the card, write ESCALATE: and name the item. Do not add tax unless the card states it.
Synthetic rate card (invented): Blouse stitching, INR 250 per piece, minimum order 20 pieces; Embroidery, INR 400 per piece, minimum order 10 pieces.
Synthetic enquiry (invented): 'Can you quote 30 blouse stitchings and 12 embroideries?'
Paste both into the prompt.
Output: the reply, then one line per price quoted, with the card line it comes from.
```

Status: untested; record your own results.

## Prompt 2 (Chapter 2: Language and Channels)

```
Translate the approved text below into [target language] for a customer. Keep every number, date, price, unit and name exactly as written. Do not add or remove any term. Mark any term you are unsure how to translate as UNSURE with the English word. Approved text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 3 (Chapter 3: GST-Ready Document Routines)

```
From the document text below, extract these fields exactly as printed: seller name, seller identifier, buyer name, buyer identifier, invoice number, invoice date, description lines, HSN or service code, place of supply, reverse charge (yes/no as printed), quantity, unit price, taxable value, tax lines (name, rate, amount), total. If a field is not printed, write "NOT PRINTED". Check that taxable value plus tax equals total and write YES or NO. Do not decide any tax rate or treatment. Document: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: untested; record your own results.

## Prompt 4 (Chapter 4: UPI and Bank Reconciliation)

```
Match these received payments to open invoices. A match needs the same amount and a payment date within the window [number] days after the invoice date. Payer name may differ; flag it. For each payment, return the invoice number or "NO MATCH", the amounts (show difference), and any reason for a query. Do not change any record. Payments: [paste] Open invoices: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 5 (Chapter 5: Sales by Phone and WhatsApp)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the rate card below, draft a WhatsApp reply in [language] for this enquiry: [paste enquiry]. The reply must include: product, quantity, the rate from the card, the minimum order, delivery terms, validity date and the reference line [REF]. If the enquiry asks for a product or rate not on the card, reply with "NOT ON CARD: [item]" instead. Keep it under 120 words. Rate card: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 6 (Chapter 6: Choosing Tools in Rupees)

```
Here are the vendor's plan details I have read on [date]: plan price in rupees, tax shown (yes/no) and rate, included usage, charge per extra unit. My expected monthly usage: [number of units]. Calculate the monthly cost before and after tax, and the cost with extra units. Show arithmetic. Do not assume any figure I have not entered.
Return the answer as short labelled sections, in plain text.
```

Status: untested; record your own results.

## Prompt 7 (Chapter 7: Data Protection under the DPDP Act)

```
Scan the text below for personal data: names, phone numbers, email addresses, postal addresses, identity numbers, bank details, dates of birth. Return each item with its line number and a placeholder such as [NAME_1]. Do not return any full value. Text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 8 (Chapter 8: People and Shift Teams)

```
Write a one-page training card for this task, in [language] with short sentences: task name, steps (numbered), the check before sending, what to do if the tool output looks wrong, and who to call. Use only these steps: [paste]. Do not add steps not listed.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: untested; record your own results.

## Prompt 9 (Chapter 9: Schemes, Finance and Advice)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a scheme or credit offer as written (below). List: eligibility conditions, documents required, all costs and fees, deadlines, and any statement that needs a lawyer's or accountant's check. Mark any term not stated as NOT STATED. Do not recommend whether to apply. Offer: [paste]
```

Status: untested; record your own results.

## Prompt 10 (Chapter 10: The 90-Day Rollout)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the baseline and pilot figures below (time per cycle, corrections per 100 outputs, disputes, monthly cost in rupees), produce a table with each measure, baseline, pilot, change (arithmetic shown) and direction. Do not state causes or recommend a decision. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: untested; record your own results.

## Prompt 11 (Chapter 11: Customer Records in One Place)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below is a list of customer rows with names replaced by codes. Identify rows that may be the same customer, using the same number code, similar business names or the same address code. For each pair, give the row numbers and the reason. Do not merge or delete anything. List: [paste]
```

Status: untested; record your own results.

## Prompt 12 (Chapter 12: Suppliers and Purchases)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Put the three quotes below into one comparison table with: price per unit, delivery charge, total cost for [quantity] units before tax (show arithmetic), delivery time and payment terms. Write NOT STATED for anything missing. Do not recommend a supplier. Quotes: [paste]
```

Status: untested; record your own results.

## Prompt 13 (Chapter 13: Stock, Orders and Dispatch)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using the template and the order fields below, write a dispatch message in [language] under 60 words. Copy the order ID, item names, quantities, dispatch date and tracking reference exactly. Do not add promises or dates not given. Template: [paste] Fields: [paste]
```

Status: untested; record your own results.

## Prompt 14 (Chapter 14: Collections and Credit Control)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a polite payment reminder in [language], under 80 words, using only these fields: invoice number, invoice date, amount, due date, days overdue, payment methods. Do not add interest, penalties, legal language or any figure not given. Fields: [paste]
```

Status: untested; record your own results.

## Prompt 15 (Chapter 15: Complaints and Customer Service)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a polite reply in [language], under 100 words, to the complaint below. Acknowledge the problem, state the action decided: [action], and the date by which it will happen: [date]. Do not admit fault beyond the facts given, do not offer anything else, and do not argue. Complaint: [paste]
```

Status: untested; record your own results.

## Prompt 16 (Chapter 16: Marketing on WhatsApp and Social Media, Responsibly)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write three short social media captions in [language] for the product below. Use only these facts: [facts], and this price from the rate card: [price], valid until [date]. Do not add claims such as "best", "guaranteed" or health benefits. Mark any fact you would need but do not have as MISSING.
```

Status: untested; record your own results.

## Prompt 17 (Chapter 17: Payment Safety and Fraud)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
List any warning signs of a payment scam in the message below, such as urgency, a request for a PIN or password, a changed account, or a request to approve a payment in order to receive money. Do not say whether the message is genuine. Message: [paste]
```

Status: untested; record your own results.

## Prompt 18 (Chapter 19: Working with Your Accountant)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite my notes below as a numbered list of clear questions for my accountant. Each question names the document number, the amount and what I need to know. Do not answer the questions or state any tax rule. Notes: [paste]
```

Status: untested; record your own results.

## Prompt 19 (Chapter 22: A One-Page AI Use Policy)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the points below, draft a one-page AI use policy for a small business in nine sections: purpose, approved tools, allowed uses, not allowed, data rules, checks, records, questions and incidents, review. Write short instructions a new staff member can follow. Do not add rules that are not in my points; list any section without points as TO BE DECIDED. Points: [paste]
```

Status: untested; record your own results.
