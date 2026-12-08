# Chapter 9: Customer Messages and Consent

Retail customers hear from shops through receipts, order updates, newsletters and promotions. Each type of message has different rules: order messages are part of the service, while promotions often carry rules about consent and opt-out that differ by market. Automating messages without a clear map of these rules is a common source of complaints and legal risk. This chapter sets out the message types, the consent record, and the rules for automation.

## Three message types

1. **Service messages:** order confirmation, dispatch, return outcome. These relate to a transaction the customer made.
2. **Relationship messages:** loyalty points, reminders of a product bought before, a personal thank-you. Rules differ by market; check them.
3. **Promotional messages:** offers and newsletters. Depending on the market and the channel, these may need the customer's prior consent, a working opt-out, or both.

Rules differ by market and by channel. As one example, the United States Federal Trade Commission's business guide to its CAN-SPAM rules (checked on 8 December 2026) describes an opt-out system for commercial email rather than a prior-consent system: each message must give a clear way to opt out, and an opt-out request must be honoured within 10 business days. That is one country's rule for one channel. Text messages, other countries and other channels have different rules, which this book does not state. This book is general guidance prepared with AI assistance and not reviewed by a lawyer, so check the rules for your market with the official source or a professional adviser.

The consent record below is a stricter practice than some markets require. It is recommended because it is simple to apply and easy to audit, and you may choose it even where the law allows less.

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
