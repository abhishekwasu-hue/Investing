# Chapter 16: Tone, Difficult Conversations and De-escalation

Chapter 9 checks tone with a single line on the scorecard. This chapter shows what good tone looks like when a customer is unhappy, how to write replies that calm a situation instead of inflaming it, and how far AI should go in changing the tone of a message. It is guidance on practice, not legal advice, and it does not describe what the law requires of you when you handle a complaint or a refund. Check that for your market.

## What an upset customer needs

An upset customer usually wants four things, in this order:

1. To be **heard**: a sign that someone has read the actual message.
2. To know **what happens next**, and by when.
3. To see that the business takes **ownership** of what it controls.
4. A **fair outcome** within what you can offer.

Most reply failures skip the first two: they go to a policy statement. Reversing the order improves almost any reply.

## The four-part reply

| Part | Purpose | Example |
|---|---|---|
| Acknowledge | Show you read it, and name the problem in their terms | "Your banner arrived with a torn corner and you need it for Friday." |
| Own | Take responsibility for what is yours; do not blame the customer or another team | "That should not have happened." |
| Act | Say what you will do, and what you need from them | "I am arranging a reprint. Please send a photo of the damage." |
| Date | Give a specific time for the next message | "I will write again by 11 am tomorrow." |

An apology is appropriate when something went wrong on your side. State it once, plainly. Check what your business is permitted to admit in writing, for example with an adviser, before an apology about a serious matter.

## Before and after

Four fictional replies, before and after. The rewrites use shorter sentences and put the action first.

**1. Late delivery**

- Before: "Unfortunately we are unable to confirm the delivery date at this point in time as the matter is currently being looked into by our logistics department and we will revert to you in due course."
- After: "I am sorry the delivery is late. I do not have a confirmed date yet. I have asked the delivery team for one and will write to you by 4 pm tomorrow."

**2. Refusing a refund**

- Before: "As per our policy, refunds are not possible on custom items, so your request cannot be accepted."
- After: "I cannot refund a custom item under our policy. I can offer a free reprint if the fault is ours. Please send a photo of the problem and I will check it today."

**3. Wrong item**

- Before: "We apologise for any inconvenience that may have been caused by the error in your order which occurred due to a mistake on our side."
- After: "We sent the wrong item. That was our mistake. I will send the right one and arrange collection of the wrong one. Which day suits you?"

**4. Needs information**

- Before: "In order to proceed with your enquiry it will be necessary for you to provide us with the relevant documentation at your earliest convenience."
- After: "To go ahead I need two things: your order number and a photo of the fault. Please send them when you can."

Counted with a script:

| Pair | Words before | Words per sentence before | Words after | Words per sentence after |
|------------------------|------------:|-------------------:|------------:|-------------------:|
| Late delivery | 35 | 35.0 | 32 | 10.7 |
| Refusing a refund | 17 | 17.0 | 33 | 11.0 |
| Wrong item | 25 | 25.0 | 26 | 6.5 |
| Needs information | 24 | 24.0 | 22 | 11.0 |

The four "before" replies total 101 words and the "after" replies 113. The point is not length: every "after" reply has shorter sentences, and the refund reply is longer because it adds an offer and a next step. Words per sentence is a rough readability indicator only: short sentences are easier to read quickly, and it says nothing about whether the reply is kind or correct. The "after" replies also make no promise the record does not support, which the scorecard checks separately.

## Phrases to retire

| Instead of | Say |
|---|---|
| "As per my last email" | Restate the point in one line |
| "Unfortunately we are unable to" | State what you can do, then what you cannot |
| "Please be advised" | Delete it |
| "You should have" | "The instructions were unclear. I will fix them." where true |
| "We apologise for any inconvenience" | "I am sorry that [specific problem] happened" |
| "In due course" | A date and time |

Do not use sarcasm, capital letters or exclamation marks in a reply to a complaint, and do not copy in senior people to put pressure on the customer.

## Handling a complaint, step by step

1. **Log it** as a ticket, with the customer's own words (Chapter 15).
2. **Acknowledge** within the acknowledgement standard (Chapter 6).
3. **Gather the facts** from the record, not from memory: order, dates, promises made.
4. **Decide** within your authority, or pass it to the approver (Chapter 7).
5. **Reply** using the four-part structure, with a date.
6. **Do what you said**, on the date you said.
7. **Close** by asking whether the matter is resolved, and log the cause.

If the customer is abusive, threatens harm or threatens legal action, do not argue. Record the exact words, stop automated replies, and send it to the owner, who decides how to respond.

## When to move to a call

Move from text to a call when a message exchange has gone three rounds without progress, when the customer asks for one, or when the issue is complicated enough that writing misleads. After the call, write a short summary and send it so that both sides hold the same record, and log any promise (Chapter 1).

## A goodwill budget

Small gestures, such as a free reprint or a discount on the next order, can turn a bad experience around. Without a limit they become a habit. The owner can set a monthly goodwill budget and a maximum per case; the numbers are the owner's own choice. A fictional month with a budget of 150.00:

| Gesture | Amount | Running total | Left in the month | Decision |
|----------------|-------------:|----------------:|---------------------|-----------------------|
| Case 1 | 25.00 | 25.00 | 125.00 | within budget |
| Case 2 | 40.00 | 65.00 | 85.00 | within budget |
| Case 3 | 15.00 | 80.00 | 70.00 | within budget |
| Case 4 | 30.00 | 110.00 | 40.00 | within budget |
| Case 5 | 20.00 | 130.00 | 20.00 | within budget |
| Case 6 | 35.00 | 165.00 | over by 15.00 | needs owner approval |

By the sixth case the total reaches 165.00, which is 15.00 over the budget, so that gesture needs the owner's approval. The budget does not mean that a fair outcome is refused; it means that a larger spend is a decision, recorded with its reason. If the monthly total keeps hitting the limit, the cause is usually a process fault upstream, and Chapter 9's error-cause method applies.

## Where AI helps and where it does not

**Helps:** shortening a message you wrote, checking whether the reply names a next step and a time, role-playing a difficult customer for practice, and suggesting a calmer rewording of a draft.

**Does not:** deciding the outcome, offering a remedy, apologising on the business's behalf for a serious matter, or sending anything to a customer without a person reading it.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite the draft reply below in a calm, plain tone using four parts: acknowledge, own, act, date. Keep every fact, date and offer exactly as written. Do not add any apology for a serious matter, refund, compensation or date that is not in the draft. If a part is missing in the draft, write "TO CONFIRM: [part]". Under 90 words. Draft: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as plain text.
```

A person compares the rewrite with the original and removes anything that was not in the draft.

## Hypothetical example

*A fictional bridal-accessories seller received a long, angry message about a late veil. The owner wrote the four-part reply with a specific time for the next message, and moved to a phone call when the customer replied a second time. The matter was settled with a replacement. In her own log she noted that the call took 10 minutes where the previous three rounds of email had taken two days. The example is hypothetical.*

## Checklist

- [ ] Replies to complaints use acknowledge, own, act and date.
- [ ] Stock phrases that sound like a shield have been retired.
- [ ] A goodwill budget and a per-case limit are set by the owner.
- [ ] AI rewrites are compared with the original before sending.

## Common mistakes

- **Leading with policy.**
- **Promising a date nobody owns.**
- **Letting AI apologise or compensate.**
