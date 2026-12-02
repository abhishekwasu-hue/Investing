# Chapter 9: Customer Messages and Consent

Retail customers hear from shops through receipts, order updates, newsletters and promotions. Each type of message has different rules: order messages are part of the service, while promotions usually require consent and an easy way to opt out. Automating messages without a clear map of these rules is a common source of complaints and legal risk. This chapter sets out the message types, the consent record, and the rules for automation.

## Three message types

1. **Service messages:** order confirmation, dispatch, return outcome. These relate to a transaction the customer made.
2. **Relationship messages:** loyalty points, reminders of a product bought before, a personal thank-you. Rules differ by market; check them.
3. **Promotional messages:** offers and newsletters. These normally require the customer's consent and a working opt-out.

Automate service messages first, using the order record as the source of every fact. Automate promotional messages only after the consent record is complete.

## The consent record

For each customer who receives promotional messages, the record holds: the date and method of consent, the wording they agreed to, the channels, and any withdrawal with its date. A customer with no consent record does not receive promotional messages. Withdrawal is applied within the time your rules require, and the withdrawal date is recorded.

Store consent records separately from marketing lists, with access limited to the people who need it.

## Data minimisation

Message templates should use only the fields needed for the message. A dispatch message needs the order number and delivery status, not the customer's full address history. Review each template every six months.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a message template with its merge fields (below) and the list of fields available in our order record. For each merge field, state whether it is needed for this message type, and list any field that is used but not needed. Do not add fields. Template: [paste] Fields: [paste]
```

## Automation rules

- Service messages may be sent automatically from the order record, after the template has been tested.
- Promotional messages may be sent only to customers with a current consent record.
- Every automated message has a log with the customer reference, template and date.
- Any message that mentions a price, date or outcome is checked against its source before automation is switched on.


## A consent record, filled in

For each customer who receives marketing messages, record the consent details. A hypothetical row:

| Field | Entry |
|---|---|
| Customer reference | C-1042 |
| Channel | Email |
| What they agreed to | Monthly newsletter and offers |
| How consent was given | Tick box at online checkout (wording saved, with version) |
| Date | Date of consent |
| Withdrawn? | No |

Service messages (order confirmations, delivery updates) are different from marketing; customers usually receive them because of the purchase. Keep the two types separate in your tools, and never add marketing content to a service message. The rules on consent and on what counts as marketing differ by country; check those that apply to you, with a qualified adviser where you are unsure.


## Templates for retail service messages

Write a template for each recurring service message and check each filled version against the order record before sending:

- **Order confirmation:** items, quantities, prices and total from the order; expected dispatch date from the stock record.
- **Dispatch notice:** the courier and tracking reference; no promised delivery date beyond what the courier states.
- **Delay notice:** what is delayed, the new expected date, and the customer's options.
- **Back-in-stock notice:** sent only to customers who asked to be told, with that request recorded.

None of these templates carries marketing content. A back-in-stock notice is sent only because the customer asked for it; adding other offers turns it into a marketing message that needs consent.

## Hypothetical example

*A hypothetical wine shop ("Cellar Door", a fictional name) automated order dispatch messages, tested with ten orders including one with a split delivery. A promotional email was not automated; instead, the shop built a consent record from its checkout form, which recorded consent separately, before any promotional message was scheduled.*

## Checklist

- [ ] Message types are mapped as service, relationship or promotional.
- [ ] Each promotional recipient has a consent record and a working opt-out.
- [ ] Templates use only needed fields.
- [ ] Automated messages are logged.

## Common mistakes

- **Promotional messages to customers without consent.**
- **Opt-outs that are not applied in the automation.**
- **Templates with more customer data than the message needs.**
