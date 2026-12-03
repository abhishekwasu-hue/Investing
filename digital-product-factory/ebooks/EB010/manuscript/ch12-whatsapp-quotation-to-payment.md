# Chapter 12: The WhatsApp Quotation-to-Payment Workflow

Chapter 5 gave a routine for enquiries. This chapter extends it into a complete, written workflow from the first message to the money in the bank. It is a procedure for people, with AI tools used only for the drafting steps. It describes ordinary chat use and assumes nothing about any paid feature of WhatsApp or any other messaging product; check what your own account offers on the day you decide, and read the data terms before using any such feature.

## The nine stages

Give every order a status code. A status code is a short label in the order sheet that says where the order stands, so that anyone on the team can pick up a conversation without scrolling through chat.

| Code | Stage | Who | Record kept | Move on when |
|---------|-------------------|-----------------|------------------------|-------------------|
| E1 | Enquiry received | Front desk | Order sheet row, channel, time | Row exists |
| E2 | Qualified | Front desk | Need, quantity, timing, delivery place | Three answers recorded |
| Q1 | Quote sent | Quote writer | Quote message and rate-card version | Checker has compared with the card |
| Q2 | Quote accepted | Front desk | Customer's written yes, in chat | Words copied into the row |
| P1 | Payment requested | Accounts | Amount, due date, payment method | Request sent |
| P2 | Payment received | Accounts | Reference, amount, account (Chapter 4) | Matched to the order |
| D1 | Dispatched | Dispatcher | Date, mode, tracking if any | Handover recorded |
| D2 | Delivered | Dispatcher | Delivery confirmation from customer | Confirmation copied into the row |
| X | Closed or lost | Owner | Reason for closing | Reason recorded |

Two rules keep the workflow honest. First, a stage changes only when its "move on when" condition is met and the person has written the new code in the order sheet. Second, a chat is never the only record: what was agreed is copied into the order sheet in the same hour (Chapter 5, Chapter 2).

## Step by step: from enquiry to quote

**When:** a new enquiry arrives on any channel.

**Steps:**

1. Create the order-sheet row and set the status to E1. Note the channel and the time received.
2. Ask the three qualifying questions from your standard. Record the answers. Set the status to E2.
3. Prepare the quote only from the current rate card. An AI tool may draft the wording; the numbers come from the card.
4. A second person, or the owner when the team is small, compares every number in the draft with the card, and recomputes the arithmetic by hand or on a calculator.
5. Send the quote, set the status to Q1 and record the version of the rate card used.

**Check:** the quote shows product, quantity, rate, total, validity date and reference line, and every figure matches the card.

## A quote, computed

The example below uses an invented rate card for a fictional carton maker. The card says: printed carton Rs 14.50 each, minimum order 500; plain carton Rs 9.75 each, minimum order 1,000; a 3% volume discount applies when goods exceed Rs 20,000; delivery within the city is a flat Rs 600; the advance is 40% of the quote total. All of these are the card's invented terms, not market norms; your own card decides. Tax is left out on purpose: show it only as your accountant instructs (Chapter 3).

| Line | Qty | Rate (Rs) | Amount (Rs) |
|-----------------------------------|--------:|------------:|--------------:|
| Printed carton | 800 | 14.50 | 11,600.00 |
| Plain carton | 1500 | 9.75 | 14,625.00 |
| **Goods total** |  |  | **26,225.00** |
| Volume discount 3% (goods above Rs 20,000 on this card) |  |  | -786.75 |
| Goods after discount |  |  | 25,438.25 |
| Delivery within the city (flat, per card) |  |  | 600.00 |
| **Quote total before tax** |  |  | **26,038.25** |
| Advance requested, 40% of the total |  |  | 10,415.30 |
| Balance on delivery |  |  | 15,622.95 |

The advance is computed as 40% of 26,038.25, which is 10,415.30; the balance of 15,622.95 is the remainder, so the two add back to the total. Check yourself with this simple test: advance plus balance must equal the total to the paisa. If a tool gives a different advance, the tool, not the card, is wrong.

## Message templates

Keep short templates for each stage in the languages your customers use (Chapter 2 and the next chapter). Keep each template under 80 words, with one clear next step.

| Stage | English template | Roman-script Hindi |
|----------------|-----------------------------|-----------------------------|
| Q1 quote | Thank you for your enquiry. Quote [REF]: [item], [qty], total [amount] before tax, valid till [date]. Reply YES to confirm. | Aapki enquiry ke liye dhanyavaad. Quote [REF]: [item], [qty], kul [amount] (tax se pehle), [date] tak valid. Confirm karne ke liye YES likhiye. |
| P1 payment | Order [REF] is confirmed. Advance of [amount] is due by [date]. Please send the payment reference after paying. | Order [REF] confirm hai. Advance [amount] [date] tak dena hai. Bhugtaan ke baad kripya reference bhejiye. |
| D1 dispatch | Your order [REF] was dispatched on [date] by [mode]. Please confirm when it arrives. | Aapka order [REF] [date] ko [mode] se bheja gaya hai. Pahunchne par kripya bataiye. |

The Roman-script Hindi in this book is a first draft by an AI-assisted process, not checked by a native reader. Have your own Hindi or Marathi reader approve every template before use, and keep the approved text, with the reviewer's name and date, in the template file.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a WhatsApp message for stage [stage code] in [language] from the template below. Fill the fields only from the data given. If a field is missing, write MISSING: and the field name instead of inventing a value. Keep it under 80 words, with one next step. Do not add discounts, delivery promises or tax statements that are not in the data. Template: [paste] Data: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Payment request and confirmation

At P1, ask for the payment by the method your business has agreed, and give the customer a reference to quote. When the customer says they have paid, do not move to P2 on their word. Move to P2 only when the amount appears in your bank or gateway record (Chapter 4 and Chapter 14) and you have matched it to the order. A screenshot is a prompt to look at the bank record, not proof of receipt; screenshots can be edited. Never ask a customer for card details, PINs or one-time codes in a chat, and never give yours.

## The daily summary

At the end of each working day, the person who handled the chats writes or checks a summary: new enquiries, quotes sent, quotes accepted, payments requested, payments received, orders dispatched, anything promised outside the card. A summary drafted by an AI tool is checked against the order sheet, not against memory.

## Follow-up ladder

Agree the ladder in writing: for example one reminder after the quote's validity is half gone, one on the last day, and then close the enquiry with a reason. The numbers are your choice. The ladder protects customers from pressure and your team from endless chasing. If a customer asks you to stop messaging, stop, record it, and do not message them again about that matter.

## Worked example: a week in a fictional print shop

*A fictional print shop ("Sample Print Works", an invented name) mapped its own chats to the nine stages. In the first week the owner found two orders stuck at Q2 because the customer's "ok" was in a personal phone chat and had not been copied into the sheet; one order shipped without a P2 match because a payment screenshot had been accepted. The fix was two written rules: copy the customer's words into the row, and move to P2 only on a bank-record match. In the next month's review the owner counted the orders per stage and found where orders waited longest, which became the target for the next improvement.*

The example is fictional; it describes a method, not a result.

## Checklist

- [ ] Every order has a status code and an owner for the next step.
- [ ] Quotes are computed from the current rate card and recomputed by a second person.
- [ ] Advance plus balance equals the quote total for every quote.
- [ ] Payment is marked received only when matched to a bank or gateway record.
- [ ] Templates are approved by a reader of each language, with name and date.

## Common mistakes

- **Moving to P2 on a payment screenshot.**
- **Letting a tool compute discounts or advances without a recomputation.**
- **Keeping the customer's acceptance only in a personal chat.**
