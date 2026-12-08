# Chapter 8: AI Assistants and Disclosure

An AI assistant that talks to customers is a service channel with its own rules. It must know its limits, it must hand over cleanly, and in some places the rules may require it to tell customers that they are dealing with an automated system. This chapter sets the boundaries for an assistant in sales or service, and the disclosure and data rules that apply. This book was written with the help of AI and has not been reviewed by a lawyer or other licensed professional. It is not legal advice: the rules on automated contact, consent and disclosure differ by country. Chapter 21 covers launching and monitoring an assistant.

## Define the assistant's job in one sentence

For example: "The assistant answers approved questions about opening hours, delivery status and returns policy, and passes everything else to a team member within the tier time."

If you cannot write the job in one sentence, the assistant is not ready. A narrow job is safer and easier to check.

## Boundaries that always apply

- The assistant does not make promises about price, delivery dates, refunds, compensation or outcomes unless the approved answer states them.
- The assistant does not collect payment details or sensitive personal data in the conversation.
- The assistant identifies itself as automated where your market requires it, and offers a route to a person in every conversation.
- The assistant's transcripts are stored under the same data rules as the rest of the record, with a retention period you set.

## Disclosure

Decide how the assistant introduces itself, and make the wording clear. Check the rules for your market on automated contact and for any recording or transcript. Do not describe the assistant as a person.

**Prompt (untested in this environment):**

```
Write a one-sentence introduction for our customer chat that: states the chat is automated, says what it can help with, and offers a team member. Under 30 words. Do not claim to be a person. Our scope: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Hand-over quality

When the assistant hands over, the person must not ask the customer to repeat anything. The handoff note from Chapter 5 applies, with the transcript attached.

## Data minimisation

Ask the assistant only for information needed to answer the question. If a customer volunteers sensitive information, the assistant should not repeat it, should tell the customer not to share it in the chat, and should escalate under your data procedure.

## Disclosure: what to check and sample wording

**Important.** This book was written with the help of AI and has not been reviewed by a lawyer or other licensed professional. What follows is a starting point for a conversation with a qualified adviser, not legal advice.

Rules on telling people that they are dealing with an automated system, on recording and on automated contact exist in some places and not in others, and they change. As one example only, the European Union's AI Act, in its Article 50, says that providers of AI systems meant to interact directly with people must design them so that the people are informed that they are interacting with an AI system, unless that is obvious from the circumstances. (That wording is from an unofficial reproduction of the Act, read on 8 December 2026; the official text, the dates the article applies from, and the exceptions are for you and your adviser to check.) Other places have their own rules, or none. Whatever the law says where you trade, telling customers is good practice and it is cheap.

Questions to put to your adviser:

- Where are my customers, and which rules on automated chat and automated contact apply?
- Do I have to say it is automated, and how clearly, and when?
- What do I have to offer if the customer wants a person?
- What are the rules on keeping the transcript?

Sample disclosure wording, to adapt:

| Place | Wording |
|---|---|
| Start of a chat | "Hello, I am an automated assistant. I can answer questions about opening hours, delivery status and returns. For anything else I will pass you to a team member. Type 'person' at any time." |
| Hand-over | "I am passing this to [team member]. They can see our conversation, so you will not need to repeat it." |
| When it cannot help | "I do not have an approved answer to that, so I am asking a team member to reply by [time]." |

Never write that the assistant is a person, never give it a human name that suggests a real employee, and never describe it as "reviewed by experts" or similar unless that is literally true.

## Hypothetical example

*A hypothetical photography studio ("Frame & Light", a fictional name) set up an assistant for booking-policy questions. Its job statement limited it to the policy and to availability from the calendar. In the first month, a customer asked for a discount; the assistant replied that discounts are handled by a team member and escalated the case. The studio added that case to the escalation matrix's approver row.*

## Checklist

- [ ] The assistant's job is written in one sentence.
- [ ] Boundaries and escalation are written.
- [ ] Disclosure wording is checked against the rules for our market.
- [ ] Data minimisation rules are written and taught.

## Common mistakes

- **An assistant with no defined job.**
- **Hiding that the chat is automated.**
- **Collecting data the assistant does not need.**
