# Chapter 14: Email and Message Automations

Sending a message automatically is one of the most common uses of no-code tools: booking confirmations, payment reminders, follow-ups and internal notifications. It is also one of the riskiest, because a mistake reaches a customer at once and cannot be recalled. This chapter covers templates with merge fields, the difference between service and marketing messages, approval points, sending limits and testing with safe addresses.

## Templates with merge fields

A message template has fixed text and merge fields that are filled from the data, such as the customer's first name, the booking date or the invoice number. Write each template once, check it, and give it a version number. For every merge field, decide what happens if the value is empty: a sensible fallback ("Hello,") or routing to the exception list. A message that says "Dear [First name]" or "Dear ," damages trust.

## Service messages and marketing messages

Distinguish two kinds of message:

- **Service messages** are needed to deliver what the customer asked for: a booking confirmation, a receipt, a reminder of an appointment.
- **Marketing messages** promote products or offers.

Many countries have rules on marketing messages, such as needing consent and offering a simple way to unsubscribe, and some apply rules to service messages too. Keep the two separate in your automations, record consent where it is needed, and check the rules that apply to you with a qualified adviser.

## When a person must approve

Put an approval point before messages that:

- contain AI-drafted text (Chapter 5);
- mention money owed, penalties or legal matters;
- respond to a complaint;
- go to a large list at once.

The approver sees the message exactly as it will be sent, with the data it came from.

## Sending limits and timing

Email and messaging services often limit how many messages an account can send in a period, and sending too many too quickly can harm delivery. Check the limits on your services' own pages and record them on the design card. Schedule bulk sends in batches. Respect the time of day: an automated reminder at midnight may be accurate and still annoying.

## Testing with safe addresses

Never test a message automation against real customer addresses. Use a test list of addresses you control, covering each template and each fallback. Check the subject, sender name, every merge field, links, and how the message looks on a phone. Add the message cases to the matrix: empty merge field, very long name, special characters, and a forced failure of the sending step.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a message template with merge fields in [square brackets], and five test records. For each record, write the message as it would be sent, and list any merge field that is empty or would produce odd text. Do not change the template wording. Template: [paste] Records: [paste]
```

## Logging what was sent

Log each message sent with the run identifier, template version, recipient identifier (not the full address where an identifier will do) and time. If a customer asks what they were sent, or a template turns out to contain an error, the log tells you who received which version.

## Hypothetical example

*A hypothetical physiotherapy practice automated appointment reminders. Testing with its own addresses showed that patients booked by phone had no first name in the system, so reminders began "Hello ,". The practice added a fallback greeting and a matrix case for the empty name. It kept reminders as service messages only and sent its newsletter separately to people who had agreed to receive it. The details are invented for illustration.*

## Checklist

- [ ] Every template is versioned, with a fallback for each merge field.
- [ ] Service and marketing messages are separate; consent is recorded where needed.
- [ ] Sensitive messages pass an approval point.
- [ ] Sending limits are on the design card; bulk sends are batched.
- [ ] Tests use only addresses I control.

## Common mistakes

- **Testing on real customers.**
- **Merge fields with no fallback.**
- **Mixing marketing into service messages.**
