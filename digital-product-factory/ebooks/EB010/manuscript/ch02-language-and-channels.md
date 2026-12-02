# Chapter 2: Language and Channels

Indian customers and staff move between languages: a customer may ask in Hindi and type in English, a supplier may send a quote in a regional language, and a staff member may read best in a language other than the one on the price list. AI tools can translate and draft in many languages, but translation accuracy varies, and a mistranslated price or delivery term causes disputes. This chapter sets a language plan and a channel plan that keep the owner in control.

## A language plan

For each customer-facing text (price list, delivery terms, returns, standard replies), decide:

- the **source language**, in which the approved text is written;
- the **customer languages**, the ones in which you will send the text;
- the **reviewer**, a person who reads each translated version and confirms that prices, dates and terms match the source;
- the **review record**, the date and the reviewer's name.

Translation without a reviewer is not a finished text. Where a regional language is needed and no reviewer is available in your team, use a qualified translator for the approved text, and let the AI tool draft only the routine replies in that language, with checks.

**Prompt (untested in this environment):**

```
Translate the approved text below into [target language] for a customer. Keep every number, date, price, unit and name exactly as written. Do not add or remove any term. Mark any term you are unsure how to translate as UNSURE with the English word. Approved text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

## A channel plan

List every channel through which customers reach you, and for each write its purpose, its owner, its response standard and its record:

| Channel | Purpose | Owner | Response standard | Where it is recorded |
|---|---|---|---|---|
| Phone | Enquiries, orders | Named person | Same working day | Order sheet |
| WhatsApp Business | Enquiries, order updates, catalogue | Named person | Same working day | Order sheet with message reference |
| Shop visit | Walk-in sales | Shop staff | At the counter | Till and order sheet |
| Marketplace or website | Orders | Named person | Per platform rule | Order sheet |

Use the channel's own business features only after reading the platform's current documentation, and check any message template with the platform's rules before sending.

## WhatsApp and records

WhatsApp may be a working channel for your business, but conversations are not a record. Any order, price or promise made in a chat must be copied to the order sheet, with the date, the message reference and the name of the person who agreed. Do not use a personal phone as the only record of a business commitment.

## Data in chats

Customers share personal information in chats: addresses, phone numbers and sometimes identity details. Do not paste whole chat histories into a general AI tool. Remove personal details first, as in Chapter 7.

## A language plan, filled in

| Text | Source language | Customer languages | Reviewer | Reviewed on |
|---|---|---|---|---|
| Rate card | English | Hindi, Marathi | Sales assistant (reads both) | Date recorded |
| Delivery and returns terms | English | Hindi, Marathi | Qualified translator | Date recorded |
| Standard order confirmation | English | Hindi, Marathi | Sales assistant | Date recorded |
| Payment reminder | English | Hindi | Owner | Date recorded |

*Hypothetical example.* The table above is a spice trader's plan for its main customer texts.

## A fixed term list

Some words must never vary between languages: product names, units (kg, dozen, box), delivery terms and payment terms. Keep a short term list with the approved word in each language, and give it to the reviewer and to the AI tool with every translation request. A term that is translated differently in two messages invites a dispute.

## Checking a translated reply

The reviewer checks four things in every translated reply, against the source:

1. Every number: price, quantity, minimum order, totals.
2. Every date and time.
3. Every unit and product name, against the term list.
4. Any promise: delivery, returns, discounts.

*Hypothetical example:* in one week the reviewer checked 46 drafted replies and corrected 5, of which 3 had a unit translated loosely ("packet" instead of "box") and 2 had a delivery day changed. The term list was updated with the unit, and the delivery day was added to the fields the prompt must copy exactly.

## A hypothetical example

*A hypothetical handloom seller ("Loom Lane", a fictional name) sold to customers in three languages. The owner wrote the delivery and returns terms in English, then had a qualified translator produce approved versions in the two regional languages. The AI tool drafted routine replies in each language, and a staff member who reads the language checked every reply for prices and dates before sending. The first month's replies were logged with the reviewer's initials.*

## Checklist

- [ ] The source language and customer languages are decided.
- [ ] Each translated text has a named reviewer and a record.
- [ ] Each channel has an owner, a response standard and a record.
- [ ] Commitments made in chats are copied to the order record.

## Common mistakes

- **Sending machine translations of prices and terms unchecked.**
- **Keeping orders only in a personal chat.**
- **Pasting full customer chats into an AI tool.**
