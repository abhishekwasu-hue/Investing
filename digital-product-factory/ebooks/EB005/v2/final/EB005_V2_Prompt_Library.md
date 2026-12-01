# EB005 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service in this environment. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch02-lead-routing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify the enquiry below into one of these categories only: [list your categories]. If it matches none, choose TRIAGE. Give the category, a confidence of High, Medium or Low, and the words in the enquiry that support your choice. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 2 (source: ch03-qualification-standard.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this lead on four criteria: Need, Fit, Timing, Access (each 0, 1 or 2). For each score, quote the words from the enquiry that support it. If there is no evidence, score 0 and write "no evidence". Then give the total out of 8. Criteria definitions: [paste]. Enquiry: [paste]
```

Status: UNTESTED in this environment.

## Prompt 3 (source: ch04-discovery-and-proposals.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these call notes, list each objection the lead raised, in their words, with the date. Group similar objections. For each group, suggest where a response could be sourced from (product document, policy, case record). Do not write the response itself. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 4 (source: ch04-discovery-and-proposals.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a proposal in this structure: Their situation, What we will do, Timeline, Price, Terms, Next step. Use only these inputs: discovery notes [paste], scope items [paste], approved price [paste], standard terms [paste]. Mark any missing input as TO CONFIRM. Do not add any scope item or price not listed.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 5 (source: ch05-handoffs-and-pipeline.md)

```
From the record notes below, write a handoff note with five lines: Customer wants, Promised so far (quote each promise), Outstanding items, Key dates, Preferred contact. Add nothing that is not in the notes. If a line has no information, write "NONE RECORDED". Notes: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED in this environment.

## Prompt 6 (source: ch06-service-tiers-and-standards.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an acknowledgement under 60 words. Confirm receipt, state our response time for the [tier] tier of [time], and say a team member will reply. Do not answer the question or promise any outcome. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 7 (source: ch07-knowledge-base-and-escalation.md)

```
Answer using only the approved answer below. If the approved answers do not cover the question, reply with exactly: "ESCALATE: [short reason]". Do not combine answers or infer a policy. Approved answers: [paste]. Customer message: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 8 (source: ch08-ai-assistants-and-disclosure.md)

```
Write a one-sentence introduction for our customer chat that: states the chat is automated, says what it can help with, and offers a team member. Under 30 words. Do not claim to be a person. Our scope: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 9 (source: ch09-conversation-quality-control.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this conversation on five items: Accurate, Complete, Promise-safe, Tone, Next step. Use YES, PARTLY or NO. For each item, quote the message text that supports the score. Use the approved answers and the brand voice card below. Approved answers: [paste]. Voice card: [paste]. Conversation: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 10 (source: ch09-conversation-quality-control.md)

```
Play a customer in this scenario: [describe, e.g. a late delivery with no tracking update]. Stay in character and write one message at a time. Do not reveal the approved answer. After each of my replies, do not comment unless I type "FEEDBACK". Scenario limits: do not invent order numbers or dates.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED in this environment.

## Prompt 11 (source: ch10-the-60-day-rollout.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the baseline and the day-60 figures below, produce a table with each measure, the baseline value, the day-60 value, the change (arithmetic shown), and whether it moved in the intended direction. Do not state causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED in this environment.

## Prompt 12 (source: ch12-complaints-and-recovery.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a resolution message (under 150 words) using only the facts and decision below. Include: what happened, what we will do, by when, and who to contact. Do not admit legal liability, do not add any remedy not in the decision, and do not blame the customer. Facts: [paste] Decision: [paste]
```

Status: UNTESTED in this environment.

## Prompt 13 (source: ch17-selling-more-to-existing-customers.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the account notes below, list any recorded goal, problem or change in situation that one of the listed products directly addresses. For each match, quote the note and name the product. If there is no clear match, write NO FIT. Do not draft a sales message. Account notes: [paste] Products: [paste from price list]
```

Status: UNTESTED in this environment.
