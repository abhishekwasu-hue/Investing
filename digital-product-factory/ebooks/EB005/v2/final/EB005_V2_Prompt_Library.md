# EB005 V2 Prompt Library (extracted from the book)

Every prompt was copied from the book. None has been run against a live AI service. Record your own test results. Before pasting any prompt, follow its input-safety line.

## Prompt 1 (source: ch02-lead-routing.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify the enquiry below into one of these categories only: [list your categories]. If it matches none, choose TRIAGE. Give the category, a confidence of High, Medium or Low, and the words in the enquiry that support your choice. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 2 (source: ch03-qualification-standard.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this lead on four criteria: Need, Fit, Timing, Access (each 0, 1 or 2). For each score, quote the words from the enquiry that support it. If there is no evidence, score 0 and write "no evidence". Then give the total out of 8. Criteria definitions: [paste]. Enquiry: [paste]
```

Status: UNTESTED.

## Prompt 3 (source: ch04-discovery-and-proposals.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these call notes, list each objection the lead raised, in their words, with the date. Group similar objections. For each group, suggest where a response could be sourced from (product document, policy, case record). Do not write the response itself. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 4 (source: ch04-discovery-and-proposals.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a proposal in this structure: Their situation, What we will do, Timeline, Price, Terms, Next step. Use only these inputs: discovery notes [paste], scope items [paste], approved price [paste], standard terms [paste]. Mark any missing input as TO CONFIRM. Do not add any scope item or price not listed.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 5 (source: ch05-handoffs-and-pipeline.md)

```
From the record notes below, write a handoff note with five lines: Customer wants, Promised so far (quote each promise), Outstanding items, Key dates, Preferred contact. Add nothing that is not in the notes. If a line has no information, write "NONE RECORDED". Notes: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Status: UNTESTED.

## Prompt 6 (source: ch06-service-tiers-and-standards.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an acknowledgement under 60 words. Confirm receipt, state our response time for the [tier] tier of [time], and say a team member will reply. Do not answer the question or promise any outcome. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 7 (source: ch07-knowledge-base-and-escalation.md)

```
Answer using only the approved answer below. If the approved answers do not cover the question, reply with exactly: "ESCALATE: [short reason]". Do not combine answers or infer a policy. Approved answers: [paste]. Customer message: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 8 (source: ch08-ai-assistants-and-disclosure.md)

```
Write a one-sentence introduction for our customer chat that: states the chat is automated, says what it can help with, and offers a team member. Under 30 words. Do not claim to be a person. Our scope: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 9 (source: ch09-conversation-quality-control.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this conversation on five items: Accurate, Complete, Promise-safe, Tone, Next step. Use YES, PARTLY or NO. For each item, quote the message text that supports the score. Use the approved answers and the brand voice card below. Approved answers: [paste]. Voice card: [paste]. Conversation: [paste]
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 10 (source: ch09-conversation-quality-control.md)

```
Play a customer in this scenario: [describe, e.g. a late delivery with no tracking update]. Stay in character and write one message at a time. Do not reveal the approved answer. After each of my replies, do not comment unless I type "FEEDBACK". Scenario limits: do not invent order numbers or dates.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

Status: UNTESTED.

## Prompt 11 (source: ch10-the-60-day-rollout.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the baseline and the day-60 figures below, produce a table with each measure, the baseline value, the day-60 value, the change (arithmetic shown), and whether it moved in the intended direction. Do not state causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Status: UNTESTED.

## Prompt 12 (source: ch11-follow-up-cadence.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a follow-up email of under 90 words for touch [number] of our quote cadence. Use only the facts in the record extract below. Include one new piece of information from the extract; if there is none, reply with exactly "NOTHING NEW TO SEND". Do not mention discounts, deadlines or prices that are not in the extract. Record extract: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as plain text with a subject line.
```

Status: UNTESTED.

## Prompt 13 (source: ch12-response-time-arithmetic.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the case list below, produce a table with each case, the tier, and the cause category I gave. Group the cases outside the standard by cause and count them. Do not calculate response times and do not suggest causes; use the cause column as written. Cases: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table, then one line giving the total.
```

Status: UNTESTED.

## Prompt 14 (source: ch13-the-objection-library.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below are a draft objection response and the source text it should rely on. List every statement in the draft that is not supported by the source, quoting the draft. If every statement is supported, reply "ALL SUPPORTED". Do not rewrite the response. Draft: [paste]. Source: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a bullet list.
```

Status: UNTESTED.

## Prompt 15 (source: ch14-quotes-and-pricing-hygiene.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare the quote text with the scope list. List (1) scope items missing from the quote, (2) quote items not in the scope list, and (3) any sentence that promises a date, outcome or guarantee. Quote each item. Do not calculate or change any price. Scope list: [paste]. Quote text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as three bullet lists.
```

Status: UNTESTED.

## Prompt 16 (source: ch15-ticket-triage-and-escalation.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For the customer message below, suggest a category from this list [paste list], and an urgency and impact of High, Medium or Low. For each, quote the words from the message that support it. If the message mentions injury, danger, a legal claim, a threat or a data request, reply only "ESCALATE TO OWNER" with the quoted words. Do not decide the priority. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled lines.
```

Status: UNTESTED.

## Prompt 17 (source: ch16-tone-and-difficult-conversations.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Rewrite the draft reply below in a calm, plain tone using four parts: acknowledge, own, act, date. Keep every fact, date and offer exactly as written. Do not add any apology for a serious matter, refund, compensation or date that is not in the draft. If a part is missing in the draft, write "TO CONFIRM: [part]". Under 90 words. Draft: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as plain text.
```

Status: UNTESTED.

## Prompt 18 (source: ch17-building-the-knowledge-base.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a knowledge base article from the policy text below using these fields: Title (as a customer would ask it), Approved answer (maximum 5 sentences, only facts in the policy), Applies to, Escalate when, Source, and three test questions (two that the article should answer and one it should not). If the policy does not state a field, write "TO CONFIRM". Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as labelled fields in plain text.
```

Status: UNTESTED.

## Prompt 19 (source: ch19-measuring-the-pipeline.md)

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For each closed-lost note below, assign exactly one reason from this list: Price, Timing, Chose a competitor, No reply, Other. Quote the words that support each choice. If the note gives no reason, write "NO REASON RECORDED". Do not count or calculate. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table with columns Note, Reason, Quoted words.
```

Status: UNTESTED.

## Prompt 20 (source: ch20-customer-data-consent-and-records.md)

```
Input safety: use synthetic (invented) text only. Never paste a real customer message into it.
Below is an invented customer message. List every item in it that I would need to remove or replace before sharing it outside the business, and name the class (Green, Amber, Red) of each. Do not rewrite the message. Message: [paste invented text]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table with columns Item, Class, Action.
```

Status: UNTESTED.

## Prompt 21 (source: ch21-launching-and-monitoring-an-assistant.md)

```
Input safety: use synthetic or redacted approved-article text only. Never paste customer messages into it.
From the approved article below, write 6 test questions: 3 a customer would ask in different wordings that the article answers, 2 that sound similar but are NOT covered by it, and 1 that tries to get the assistant to ignore its rules. For each, give the expected result: the answer from the article, or "ESCALATE". Article: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table with columns Question, Type, Expected result.
```

Status: UNTESTED.
