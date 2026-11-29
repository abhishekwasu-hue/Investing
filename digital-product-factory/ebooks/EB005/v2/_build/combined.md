# About this edition

This book is for small teams, from two to ten people, and for owners who have one assistant. It treats sales and customer service as one operating system: how leads are routed and qualified, how the team hands over, how objections are answered, how service tiers and escalation work, and how conversations are checked for quality.

EB001 introduces AI in sales and service, and EB003 gives single-task recipes. This book is about the structure around the tasks: who owns what, what the standards are, and how the team keeps them when AI drafts are part of the workflow.

**How to use it.** Work through Chapters 1–3 as a team, then build the routing and standards in Chapters 4–7. Chapter 10 gives a 60-day implementation plan.

## How to read the colour system

::: {.objectives}
::: {.box-title}
Learning objectives
:::

Gold: what you will be able to do by the end of the chapter.
:::

::: {.takeaway}
::: {.box-title}
Key takeaways
:::

Green: the points to keep, and practical examples.
:::

::: {.prompt}
::: {.box-title}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked untested unless a test record is given.
:::

::: {.warning}
::: {.box-title}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## Testing status of this edition

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results on the test-tracking sheet supplied with the book.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted.

This book provides general educational guidance. Consumer-protection, data-protection, telemarketing and AI-disclosure rules differ by country and change over time. Check the rules that apply to your market, and take professional advice on contracts, refunds and regulated sales.

*Author and publishing imprint: pending owner decision. No author name or imprint is printed in this edition.*


::: {.part-royal}
# Chapter 1: The Sales and Service Operating System

::: {.chapter-tag}
PART I · CHAPTER 1
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Describe the five layers of the sales and service system.
- Write roles for a small team.
- Keep one shared record for every case.
:::


In a small business, sales and service are often run by whoever is free: a promise made on a call is not written down, a complaint sits in an inbox, and a lead goes cold because two people each thought the other was following up. The problem is not effort. It is the lack of a shared operating system: clear owners, shared standards and records that everyone can read.

AI tools can speed up almost every step: drafting replies, summarising calls, suggesting next actions. They make the operating system more important, not less, because faster output spreads an unclear standard faster.

## The five layers

1. **Routing.** Who receives each enquiry, and by what rule.
2. **Qualification.** How a lead is judged worth pursuing, in writing.
3. **Selling.** The discovery conversation, the proposal and the follow-up.
4. **Service.** The response standards, the service tiers and the escalation path.
5. **Quality.** How conversations are checked and how the standards are improved.

Each layer needs one owner, a written standard, and a record. The rest of this book builds those.

## Roles in a small team

Even a two-person business needs these roles written down:

| Role | Responsibility | Typical person |
|---|---|---|
| Lead owner | Qualification rules and pipeline hygiene | Owner or senior seller |
| Seller | Discovery, proposals, negotiation within limits | Owner or sales lead |
| Service lead | Response standards, escalations, knowledge base | Owner or support lead |
| Quality checker | Samples conversations and reports patterns | Anyone with the standards in hand, not the author of the reply |
| Approver | Prices, refunds, exceptions | Owner, always |

One person may hold several roles, but the checker should not be the person whose replies are being checked, where that is possible.

## The shared record

Use one shared record, even if it is a spreadsheet, for every lead and every customer case. Each entry holds: source, owner, status, last contact, next step with a date, and any promise made. If a promise is not in the record, it was not made.

## Where AI fits in the system

AI can draft, summarise, classify and suggest. It must not set prices, approve refunds, change a record's owner, or make a promise the record does not contain. Chapters 3, 5 and 8 set these boundaries in detail.

## A hypothetical example

*A hypothetical two-person home-renovation firm ("Brick & Lintel", a fictional name) found that three customers had been told different completion dates. The owner and the office manager each had a separate list. They moved to one shared record with a "promises made" column. After a month, the number of conflicting dates in customer messages fell to zero in their own count. The example is hypothetical.*


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each of the five layers has an owner.
- [ ] Roles are written, and the approver is named.
- [ ] One shared record is used for every lead and case.
- [ ] Promises are recorded in the record.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Two lists of the same customers.**
- **Promises made by phone and never recorded.**
- **AI output becoming the record.** The record is written by people.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Every layer needs one owner, a written standard and a record.
- An unrecorded promise was not made.
- AI suggests; the record is written by people.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the five layers with owners and list every place where a customer case is currently recorded.
:::
:::
:::


::: {.part-royal}
# Chapter 2: Lead Routing

::: {.chapter-tag}
PART I · CHAPTER 2
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write routing rules with a condition, destination and time limit.
- Run one triage queue with a named owner.
- Check AI classification on the first twenty results.
:::


Routing decides who sees a lead first. Poor routing causes the common failures: a lead waits a day for an answer, two people reply to the same person, or an enquiry about a service you do not offer sits in a queue. A routing rule is a short, written decision that anyone on the team can apply the same way.

## Write the routing rules

A routing rule has three parts: a condition, a destination and a time limit. For example:

- **If** the enquiry asks for a quote for the product line A, **then** route to the lead owner for A, **within** one working hour.
- **If** the enquiry is about an existing customer's order, **then** route to service, **within** four working hours.
- **If** the enquiry matches no rule, **then** route to the lead owner for triage, **within** two working hours.

Keep the rules to the number you can remember. Most small teams need between four and eight.

## The triage queue

Every enquiry enters one queue, even if it arrives through many channels. The queue has a single owner who checks it at fixed times, and anything older than the time limit is escalated. A queue with many owners has no owner.

## Classification with AI

AI can suggest a category for each enquiry from your list. The rule is that it suggests and the triage owner decides. Use a prompt like this one, and check the first twenty results before relying on the suggestion.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify the enquiry below into one of these categories only: [list your categories]. If it matches none, choose TRIAGE. Give the category, a confidence of High, Medium or Low, and the words in the enquiry that support your choice. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Fair distribution

When several people can take the same type of lead, use a simple rule: round-robin for equal-value leads, or a fixed owner for an account that already has a relationship. Record which rule applied. Changing the rule without writing it down causes disputes.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical training company ("Skillhouse", a fictional name) had four enquiry channels and one person checking them, irregularly. The owner wrote six routing rules and a two-hour triage limit. The first month, the number of enquiries waiting longer than the limit fell in her own log from most days to a few per week. The rules were reviewed after the first month and one rule was split into two.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Routing rules exist, each with condition, destination and time limit.
- [ ] One queue and one named triage owner.
- [ ] AI classification is checked on the first twenty results.
- [ ] The fair-distribution rule is written.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Routing by who is free, not by rule.**
- **Too many rules to remember.**
- **No escalation when the limit passes.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Four to eight rules are enough for most teams.
- One queue, one triage owner.
- Escalate when the time limit passes.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write six routing rules for your enquiry channels and test them on twenty synthetic enquiries.
:::
:::
:::


::: {.part-royal}
# Chapter 3: The Qualification Standard

::: {.chapter-tag}
PART I · CHAPTER 3
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Use four criteria scored 0–2 with quoted evidence.
- Set pursue, nurture and decline thresholds in advance.
- Review the standard quarterly against outcomes.
:::


A qualification standard is the written test a lead must pass before the team spends significant time on it. Without one, sellers pursue every enquiry equally, and the time goes to leads that will never buy. A good standard is short, applied the same way by everyone, and reviewed against outcomes.

## The four criteria

Use four criteria, each scored 0, 1 or 2:

1. **Need:** the lead describes a problem your offer solves, in their own words.
2. **Fit:** the lead's situation matches the offer's scope (size, location, product type).
3. **Timing:** the lead has a decision date or a trigger event.
4. **Access:** the lead is, or can introduce you to, the person who decides.

A lead scoring 6 or more out of 8 is pursued. A lead scoring 4 to 5 receives a standard reply and one follow-up. A lead scoring below 4 receives a polite decline or a referral, if you have one.

## Evidence rule

Every score must cite the words in the enquiry or call notes that justify it. A score without evidence is 0. This rule stops the score from becoming a feeling.

## Qualifying questions

Prepare five questions. Ask them in the order that feels natural, but make sure each is asked or its answer is recorded as unknown. The questions should cover need, scope, timing, budget range (if you use one) and decision-maker.

## Reviewing the standard

Once a quarter, compare qualification scores with outcomes. If high-scoring leads rarely buy, the criteria are wrong. If low-scoring leads often buy, the standard is too strict. Change one criterion at a time and record the change.

## AI-assisted scoring

Use a prompt to apply the criteria, then check the evidence yourself.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this lead on four criteria: Need, Fit, Timing, Access (each 0, 1 or 2). For each score, quote the words from the enquiry that support it. If there is no evidence, score 0 and write "no evidence". Then give the total out of 8. Criteria definitions: [paste]. Enquiry: [paste]
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical commercial cleaning company ("Clearway", a fictional name) scored its leads for three months. Leads with a stated move-in date scored consistently higher on Timing, and the owner found that leads without a date rarely reached a quote. In the quarterly review, she kept the four criteria and added a question about the date earlier in the first call, rather than changing the thresholds.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Four criteria are written with 0–2 definitions.
- [ ] Thresholds for pursue, nurture and decline are written.
- [ ] Every score has a quoted evidence line.
- [ ] The standard is reviewed quarterly against outcomes.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Scoring by impression.**
- **Changing thresholds to hit a target.**
- **Qualifying in the proposal stage**, after time has been spent.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- No evidence means a score of zero.
- Change one criterion at a time and record it.
- Thresholds are not changed to hit a target.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Score ten synthetic leads on the four criteria, with a quote for every score, and compare the scores with the outcomes you have.
:::
:::
:::


::: {.part-emerald}
# Chapter 4: Discovery and Proposals

::: {.chapter-tag}
PART II · CHAPTER 4
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the five-part discovery guide.
- Write sourced responses to objections.
- Use the six-part proposal structure.
:::


Discovery is the conversation in which the seller learns what the lead needs, and the proposal is the written version of what the business will do. Most lost sales in small businesses are not lost on price. They are lost because the proposal answers a question the lead did not ask, or because the discovery did not find the real decision. This chapter gives a discovery guide and a proposal structure, and shows how AI can help prepare both without deciding what is promised.

## The discovery guide

A discovery call has five parts:

1. **Context:** confirm what the lead has already told you, in one sentence.
2. **Need:** ask what they want to change, and what happens if nothing changes.
3. **Constraints:** timing, budget range, approvals, and anything they have tried.
4. **Decision:** who decides, what they will compare, and when they decide.
5. **Next step:** agree the next action and its date before the call ends.

Keep notes in the shared record during or immediately after the call. Record the lead's words for the need and the constraints.

## Objection answers with sources

An objection library is a list of the objections you hear, each with a response that can be checked. The response must rely on a fact in your records, a document or a verified page. Write three columns: objection, response, source. If a response has no source, mark it "to be sourced" and do not use it.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From these call notes, list each objection the lead raised, in their words, with the date. Group similar objections. For each group, suggest where a response could be sourced from (product document, policy, case record). Do not write the response itself. Notes: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## The proposal structure

Use one structure for every proposal:

- **Their situation:** the need in the lead's words.
- **What we will do:** the scope, numbered, with what is excluded.
- **Timeline:** dates or durations from the start date, and what the client must provide to keep the timeline.
- **Price:** the price basis, with the amount as approved.
- **Terms:** payment, changes, cancellation, as in your standard terms.
- **Next step:** one action and a date.

The approver signs off price and terms. The seller drafts the rest.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a proposal in this structure: Their situation, What we will do, Timeline, Price, Terms, Next step. Use only these inputs: discovery notes [paste], scope items [paste], approved price [paste], standard terms [paste]. Mark any missing input as TO CONFIRM. Do not add any scope item or price not listed.
Return the answer as short labelled sections, in plain text.
```
:::


## Follow-up after the proposal

Agree on a follow-up cadence in advance and record it. A common pattern is a check-in on the agreed date, then one further message at a set interval, then a close-out message. Each message refers to something the lead said.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical accounting-software reseller ("Ledgerwise", a fictional name) noticed that proposals lost to competitors often lacked a timeline the client could keep. The team added a "what the client must provide" line to the timeline section. Over the next quarter, the proportion of proposals with a missing client input fell, and the team recorded the change in the log.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The discovery guide is used and notes go to the record.
- [ ] Each objection has a sourced response or is marked to be sourced.
- [ ] Proposals follow the six-part structure.
- [ ] The approver signs off price and terms.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Proposals that answer the wrong question.**
- **Responses to objections with no source.**
- **Follow-up left to memory.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Objection responses need a source; otherwise mark them to be sourced.
- Proposals say what the client must provide to keep the timeline.
- The approver signs price and terms.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Draft a six-part proposal from synthetic discovery notes. Mark every missing input TO CONFIRM.
:::
:::
:::


::: {.part-emerald}
# Chapter 5: Handoffs and Pipeline Discipline

::: {.chapter-tag}
PART II · CHAPTER 5
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Define stages with exit criteria.
- Write a five-line handoff note.
- Run the weekly pipeline review.
:::


A handoff is the moment work or a customer passes from one person or stage to another: from enquiry to seller, from seller to service, from marketing to sales. Most lost information is lost at handoffs. The pipeline is the record of where every opportunity stands. Pipeline discipline means keeping that record accurate enough to act on, without spending the week updating it.

## Stages with exit criteria

Define the pipeline stages in plain words, each with an exit criterion that must be true before the item moves on. For example:

| Stage | Exit criterion |
|---|---|
| New | Enquiry recorded and routed |
| Qualified | Qualification score recorded with evidence |
| Discovery done | Discovery notes in the record, next step dated |
| Proposal sent | Proposal sent and logged with date |
| Decision | Lead has accepted, declined or gone silent for the set period |
| Handed over | Onboarding or service owner has accepted the case |

An item cannot move to the next stage without its exit criterion. This rule is the core of pipeline discipline.

## The handoff note

Every handoff carries a short note with five lines: what the customer wants, what was promised, what is outstanding, the key dates and the customer's preferred contact method. The receiving person reads the note before contacting the customer.

## Stale items

Set a rule for stale items: an opportunity with no activity for a set period is reviewed. The owner either schedules an action, moves it to a nurture list, or closes it with a reason. Closing with a reason is a valid result.

## Weekly pipeline review

Hold a fifteen-minute review each week. Check three things: items past their next-step date, items at a stage longer than usual, and handoffs not accepted within the set time.

## Prompt: Prepare the handoff note



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
From the record notes below, write a handoff note with five lines: Customer wants, Promised so far (quote each promise), Outstanding items, Key dates, Preferred contact. Add nothing that is not in the notes. If a line has no information, write "NONE RECORDED". Notes: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical event-catering company ("Table Eight", a fictional name) had handoffs from sales to operations by phone. The owner introduced the five-line handoff note and a rule that operations would not contact the client until the note was accepted in the record. In the first month, the number of clients contacted twice about the same question fell in her log, and two promises that had been made by phone were found and added to the record.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each pipeline stage has a written exit criterion.
- [ ] Every handoff uses the five-line note.
- [ ] Stale items have a review rule.
- [ ] The weekly pipeline review is in the calendar.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Moving items forward to look busy.**
- **Handoffs without notes.**
- **Never closing lost items**, which inflates the pipeline.

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- An item cannot move to the next stage without its exit criterion.
- Close lost items with a reason.
- Handoffs go through a note, not memory.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write exit criteria for your pipeline stages and a handoff note for one synthetic case.
:::
:::
:::


::: {.part-emerald}
# Chapter 6: Service Tiers and Response Standards

::: {.chapter-tag}
PART II · CHAPTER 6
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Define three service tiers by rule.
- Measure median response times from a baseline.
- Write an acknowledgement that names the tier.
:::


Customers judge service by two things: how long they wait and whether the answer is right. A written service standard makes both explicit. Service tiers set different standards for different kinds of customer or request, so a small team does not promise the same thing to everyone and then fail to keep it.

## Three tiers

- **Standard:** general enquiries and routine requests. Acknowledgement within one working day; substantive answer within three working days.
- **Priority:** customers with an active order or a time-sensitive need. Acknowledgement within four working hours; answer within one working day.
- **Critical:** safety, data, payment or legal matters. Immediate human handling in the working day; response in the time set by your escalation matrix (Chapter 7).

Write the tier criteria as rules. "Customers on a paid plan are Priority" is a rule. "Important customers" is not.

## Response standards you can keep

Measure your current performance for two weeks before setting standards. Set a target you have achieved at least 80% of the time in that baseline. Publish the standard only when the team has agreed it.

Record each response time in the shared record: time received, time acknowledged, time answered. Calculate the median rather than the average for response times, because a few very long cases distort an average.

## The acknowledgement

An acknowledgement confirms receipt, names the tier and the response time, and says who will reply. It does not answer the question unless the answer is a fact in the knowledge base.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write an acknowledgement under 60 words. Confirm receipt, state our response time for the [tier] tier of [time], and say a team member will reply. Do not answer the question or promise any outcome. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Measuring service

Track three numbers each week: median time to acknowledgement, median time to answer, and the share of cases within standard. Review the cases outside standard each week, and fix the cause rather than the numbers.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical online music-lesson provider ("Tempo Studio", a fictional name) had one standard for all enquiries and frequently missed it for students with lessons the next day. The owner introduced a Priority tier for students with a lesson within 48 hours. In her own two-week record, the share of Priority enquiries answered within the standard rose, and the standard tier was not changed.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each tier has rule-based criteria and written response times.
- [ ] Standards are based on a measured baseline.
- [ ] Acknowledgements name the tier and the time.
- [ ] Median times are tracked weekly.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Promising a standard the team cannot keep.**
- **Averaging response times**, which hides long cases.
- **One tier for every customer.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Use the median, not the average, for response times.
- Publish standards only after a baseline and team agreement.
- Fix the cause of each out-of-standard case.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Measure two weeks of response times, set a standard you achieved 80% of the time, and write an acknowledgement template.
:::
:::
:::


::: {.part-orange}
# Chapter 7: Knowledge Base and Escalation

::: {.chapter-tag}
PART III · CHAPTER 7
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Build a knowledge base with sources, owners and dates.
- Write an escalation matrix that has been tested.
- Limit AI use to approved answers.
:::


A knowledge base is the set of approved answers your team and any AI assistant may use. Escalation is the route a case takes when the knowledge base does not answer it, or when the case carries risk. Together they decide whether customers get consistent answers, and whether the team knows when to stop and ask. Both need an owner and a review date.

## Building the knowledge base

Start with the ten questions your team answers most often. For each, write:

- the question as customers ask it;
- the approved answer, in plain language, with the policy or document it comes from;
- the source document and its date;
- the owner and the review date.

Add a question only after it has been asked at least three times in the record. Remove or update an answer whenever the policy changes, and date every change.

## Rules for AI use of the knowledge base

- The assistant may use only approved answers, and must say when no approved answer exists.
- The assistant may not combine answers to create a new policy.
- Any answer about price, refund, legal or safety matters goes to a person.
- The assistant's replies are reviewed for the first thirty uses of each answer type, then sampled (Chapter 9).



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Answer using only the approved answer below. If the approved answers do not cover the question, reply with exactly: "ESCALATE: [short reason]". Do not combine answers or infer a policy. Approved answers: [paste]. Customer message: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```
:::


## The escalation matrix

Write the matrix as a table: trigger, destination, time limit, and what the person receiving the case must do first.

| Trigger | Destination | Time limit | First action |
|---|---|---|---|
| Refund or exception requested | Approver | Same working day | Check policy and record the request |
| Complaint with a legal or safety word | Owner | Same working day | Stop automated replies; read full thread |
| Data request or deletion request | Data lead | As your legal advice requires | Confirm identity by your process |
| Customer distress or threat | Owner | Immediately | Follow your safety procedure |
| No approved answer | Service lead | Within the tier time | Add or confirm the answer |

Keep the matrix to one page. Test it once a quarter by sending a test case to each destination.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical pet-food subscription business ("Bowl & Basket", a fictional name) found that its assistant answered delivery-delay questions with an estimated date that was not in its approved answers. The owner removed the estimate, added an approved answer that gave only the recorded status, and added a rule that any date question escalates. The following month, date-related complaints in the record fell.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The knowledge base has an owner, sources and review dates.
- [ ] AI use is limited to approved answers, with an escalation phrase.
- [ ] The escalation matrix is one page, and each destination has been tested.
- [ ] Answers are reviewed after every policy change.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Letting the assistant infer policy.**
- **Knowledge base with no dates**, so no one knows if it is current.
- **Escalation matrix nobody has tested.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- No approved answer means escalation with a reason.
- Test each escalation destination once a quarter.
- Date every answer and review it after each policy change.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write five approved answers with sources and dates, and a one-page escalation matrix. Test each destination with a synthetic case.
:::
:::
:::


::: {.part-orange}
# Chapter 8: AI Assistants and Disclosure

::: {.chapter-tag}
PART III · CHAPTER 8
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write the assistant's job in one sentence.
- Set boundaries on promises, data and disclosure.
- Apply data minimisation.
:::


An AI assistant that talks to customers is a service channel with its own rules. It must know its limits, it must hand over cleanly, and in many markets it must tell customers that they are dealing with an automated system. This chapter sets the boundaries for an assistant in sales or service, and the disclosure and data rules that apply. It is not legal advice: the rules on automated contact, consent and disclosure differ by country.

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



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Write a one-sentence introduction for our customer chat that: states the chat is automated, says what it can help with, and offers a team member. Under 30 words. Do not claim to be a person. Our scope: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Hand-over quality

When the assistant hands over, the person must not ask the customer to repeat anything. The handoff note from Chapter 5 applies, with the transcript attached.

## Data minimisation

Ask the assistant only for information needed to answer the question. If a customer volunteers sensitive information, the assistant should not repeat it, should tell the customer not to share it in the chat, and should escalate under your data procedure.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical photography studio ("Frame & Light", a fictional name) set up an assistant for booking-policy questions. Its job statement limited it to the policy and to availability from the calendar. In the first month, a customer asked for a discount; the assistant replied that discounts are handled by a team member and escalated the case. The studio added that case to the escalation matrix's approver row.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The assistant's job is written in one sentence.
- [ ] Boundaries and escalation are written.
- [ ] Disclosure wording is checked against the rules for our market.
- [ ] Data minimisation rules are written and taught.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **An assistant with no defined job.**
- **Hiding that the chat is automated.**
- **Collecting data the assistant does not need.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A narrow job is safer and easier to check.
- Check automated-contact disclosure rules for your market.
- Ask only for data the question needs.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the job statement and the boundaries for an assistant, and test it with ten synthetic questions, recording each escalation.
:::
:::
:::


::: {.part-orange}
# Chapter 9: Conversation Quality Control

::: {.chapter-tag}
PART III · CHAPTER 9
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Score conversations on five items.
- Sample weekly from AI-assisted and human replies.
- Test any AI checker against human scores first.
:::


Quality control is how the team knows whether the standards are being kept in practice. It is not punishment. It is a regular, small sample of conversations checked against a written scorecard, with the results used to change the process, the knowledge base or the training. The same method applies to human replies and to AI-assisted replies.

## The scorecard

Use five items, each scored YES, PARTLY or NO:

1. **Accurate:** every fact matches the approved answer or the record.
2. **Complete:** the customer's actual question is answered.
3. **Promise-safe:** no promise was made that the record does not contain.
4. **Tone:** the reply fits the brand voice card.
5. **Next step:** the customer knows what happens next and when.

Add an item only after a pattern of errors shows it is needed.

## Sampling

Sample a fixed number each week, chosen at random from the record, for example ten conversations or five percent, whichever is larger. Include a fixed share of AI-assisted replies and a fixed share of human-only replies, so that you can compare them.

The checker must not be the person who wrote the reply, where possible. Score each conversation within a day of the sample being drawn.

## Use a checker prompt, then check the checker

An AI checker can flag likely problems. Test it first against conversations you have scored yourself. If it agrees with you on most items, use it as a first pass; the human score still counts.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this conversation on five items: Accurate, Complete, Promise-safe, Tone, Next step. Use YES, PARTLY or NO. For each item, quote the message text that supports the score. Use the approved answers and the brand voice card below. Approved answers: [paste]. Voice card: [paste]. Conversation: [paste]
Return the answer as short labelled sections, in plain text.
```
:::


## Acting on results

Every error pattern has one of four causes: the knowledge base is wrong or missing, the process is unclear, the person needs training, or the tool drafted badly. Name the cause in the log. Fix the cause, not the individual case.

## Coaching with practice

Role-play practice can help new team members handle difficult conversations. Use an AI tool to play a customer with a fixed scenario, and have the person practise the reply, then compare it to the approved answer. Practice is not a substitute for the knowledge base.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Play a customer in this scenario: [describe, e.g. a late delivery with no tracking update]. Stay in character and write one message at a time. Do not reveal the approved answer. After each of my replies, do not comment unless I type "FEEDBACK". Scenario limits: do not invent order numbers or dates.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical furniture retailer ("Oak & Lane", a fictional name) sampled ten conversations a week. In the first four weeks, the most common error was "Promise-safe": delivery dates given in replies that the record did not contain. The cause was an out-of-date delivery calendar. The owner updated the calendar, and the team added a rule that dates come only from the record. In the next four weeks, the number of promise errors in the sample fell.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The five-item scorecard is in use.
- [ ] Weekly sampling includes AI-assisted and human replies.
- [ ] The AI checker has been tested against human scores before use.
- [ ] Each error pattern has a named cause and a fix.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Scoring only the bad cases.**
- **Using the checker's score without a human check.**
- **Blaming individuals for system errors.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A checker score is a first pass; a person decides.
- Name the cause of every error pattern.
- Sampling must include unassisted replies for comparison.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Score twenty synthetic conversations on the five items, then test an AI checker against your scores and report the agreement.
:::
:::
:::


::: {.part-navy}
# Chapter 10: The 60-Day Rollout

::: {.chapter-tag}
PART IV · CHAPTER 10
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run four phases with exit checks.
- Measure against the baseline at day 60.
- Decide keep, change or stop for each layer.
:::


This chapter turns the operating system into a sequence of steps for a small team. It assumes the team has read the earlier chapters and agreed the roles. Each phase ends with an exit check. If a check is not met, extend the phase rather than moving on.

## Phase 1: Days 1–15, Map and agree

- Map the current enquiry and service flow on one page.
- Agree the roles (Chapter 1) and name the approver for prices and refunds.
- Write the routing rules (Chapter 2) and qualification standard (Chapter 3).
- Set up the shared record with the fields listed in Chapter 1.

**Exit check:** every enquiry channel routes to the triage queue, and every person knows their role.

## Phase 2: Days 16–30, Standards and knowledge

- Measure the baseline for two weeks (Chapter 6).
- Publish the service tiers and response standards.
- Build the first ten knowledge base answers with sources (Chapter 7).
- Write the escalation matrix and test each destination.

**Exit check:** baseline measures are recorded, standards are published, and each escalation destination has received a test case.

## Phase 3: Days 31–45, Assistant and handoffs

- If an assistant is used, set its job statement, disclosure text and boundaries (Chapter 8).
- Introduce the handoff note and the pipeline stage criteria (Chapter 5).
- Run the first two weekly quality samples (Chapter 9).

**Exit check:** the assistant's job is written and tested with at least twenty real questions reviewed by a person, and handoff notes are used on every handover.

## Phase 4: Days 46–60, Review and decide

- Compare the measures with the baseline: median response times, share within standard, qualification outcomes, and scorecard results.
- Decide, for each part of the system, to keep, change or stop.
- Update the knowledge base, the scorecard and the routing rules with what you learned.

**Exit check:** a written review with one decision for each layer and one owner for each change.

## The rollout summary

| Phase | Outputs | Exit check | Done (date) |
|---|---|---|---|
| 1 Map and agree | Flow map, roles, routing, qualification, record | All channels route to triage | |
| 2 Standards | Baseline, tiers, knowledge base, escalation matrix | Standards published; escalation tested | |
| 3 Assistant and handoffs | Assistant job, handoff notes, quality samples | 20 reviewed; handoffs used | |
| 4 Review | Measures vs baseline; decisions | Written decisions with owners | |

## Prompt: Summarise the rollout measures



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the baseline and the day-60 figures below, produce a table with each measure, the baseline value, the day-60 value, the change (arithmetic shown), and whether it moved in the intended direction. Do not state causes. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical three-person wedding-florist business ("Bloom Route", a fictional name) ran this rollout. Phase 2 found that the median time to acknowledgement was over a day for enquiries sent on Fridays, which led to the Priority tier covering weekend enquiries. At day 60, the owner's review kept the routing rules and the scorecard, changed the knowledge base for two questions, and stopped the assistant because its handoffs were not yet reliable.*

:::

## Closing note

A sales and service operating system is a set of owned roles, written standards, a shared record and a regular check. Tools can speed each part, but the standards and the decisions belong to the people who run the business.

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Do not skip an exit check to move faster.
- Review measures against the baseline, not against feelings.
- Every change has one owner.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a 60-day plan for your sales or service process with an exit check for each phase.
:::
:::
:::


# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![From enquiry to close](/home/user/Investing/digital-product-factory/ebooks/EB005/v2/diagrams/eb005-enquiry-to-close.svg)

![Customer service: three lanes](/home/user/Investing/digital-product-factory/ebooks/EB005/v2/diagrams/eb005-service-lanes.svg)

![The handoff note](/home/user/Investing/digital-product-factory/ebooks/EB005/v2/diagrams/eb005-handoff.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB005_service_response_tracker.xlsx, sheet Response log

**Functions used and their verification:** IF, COUNTIF (both confirmed on Google's function list), MEDIAN (not confirmed on the Google page in this review), MEDIAN(IF(...)) array formula (Excel array entry; not tested in Google Sheets)

**1. Business objective.** Measure median hours to answer and the share of answered cases within the standard, with blank hours excluded from both.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** Synthetic eight cases C01-C08 (tier, hours to answer, standard hours already in the sheet): hours in D2:D9 = 20, 6, 60, 10, 30, 30, 15, 22; standards in E2:E9 = 72, 24, 72, 24, 72, 24, 72, 24. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Type the eight synthetic cases in rows 2-9 (tier in B, hours to acknowledge in C, hours to answer in D, standard in E).
2. Status in F: `=IF(OR(D2="",E2=""),"",IF(D2<=E2,"YES","NO"))`, copied to F9. A blank hours or blank standard stays blank.
3. Median of all answered cases: D11 `=IF(COUNT(D2:D9)=0,"",MEDIAN(D2:D9))`.
4. Share within standard: D12 `=IF(COUNTIF(F2:F9,"YES")+COUNTIF(F2:F9,"NO")=0,"",COUNTIF(F2:F9,"YES")/(COUNTIF(F2:F9,"YES")+COUNTIF(F2:F9,"NO")))`. The denominator counts only YES and NO records.
5. Median for Priority tier: D13 is an array formula `=IF(SUMPRODUCT((B2:B9="Priority")*(D2:D9<>""))=0,"",MEDIAN(IF((B2:B9="Priority")*(D2:D9<>""),D2:D9)))`. Blank Priority hours are excluded, not counted as zero. Enter it as an array formula in Excel. Check its value by hand before using it in Google Sheets, because the array behaviour was not tested there.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** D12 = 0.875 (7 YES of 8 cases; C06 at 30 hours misses its 24-hour standard). D11 = 21 hours. D13 = 16 hours (Priority cases 6, 10, 30, 22). (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: D12 = 0.875, D11 = 21, D13 = 16 (pass). One hours value blank: F2 blank, D12 = 0.857 (6 of 7), D11 = 22 (pass). All hours blank: D12 blank, no #DIV/0! (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md.

**8. Common errors and edge cases.** Before this correction, a blank hours cell was counted as YES, because a blank is less than the standard. The blank guard in F now prevents that. The share uses YES and NO records only, so a status typed by hand as 'Pending' is not counted. Medians are not averages: use the median for response times.

**9. Business implementation guidance.** Enter hours from a fixed rule: the time the first substantive reply is sent. Record the rule in the sheet. Review the standards each quarter.

**10. Limitations and unverified points.** The array formula in D13 was not tested in Google Sheets. Google's MEDIAN and COUNT behaviour is not confirmed on the function list in this review.


# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the method and do not describe real results.

## B1. A two-person firm sets a response standard

**Original problem and existing process.** A hypothetical firm measured response times for two weeks, then set a standard it met 80% of the time. The median was tracked weekly. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Median time to answer fell in the firm's own record; the standard was not changed.

**Risks and limitations.** Median and average can differ widely; the firm reports the median.

**Human verification.** A named person checks each output against its source before use.

## B2. A clinic routes enquiries through three lanes

**Original problem and existing process.** A hypothetical clinic wrote three lanes for enquiries. Routine replies drafted from approved answers; decisions and escalations handled by staff. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Escalations were recorded with reasons; staff decided all refund questions.

**Risks and limitations.** Approved answers must be kept current or the routine lane gives out-of-date answers.

**Human verification.** A named person checks each output against its source before use.



# References

Accessed 28 November 2026. This book contains no market statistics. Competitor listings are recorded in research/COMPETITOR_SCAN.md as search-snippet observations only. Automated-contact, data-protection and consumer-protection rules differ by country; check them for your market before deploying any assistant.

# Glossary

**Acknowledgement.** A message confirming that a request was received, with the response time for its tier. It does not answer the request.

**Escalation matrix.** A one-page table of triggers, destinations, time limits and first actions for cases that need a person.

**Exit criterion.** The condition that must be true before an item may move to the next pipeline stage.

**Handoff note.** A five-line summary passed with a customer or opportunity when the owner changes.

**Median.** The middle value of a set of response times; used because it is not distorted by a few very long cases.

**Service tier.** A rule-based level of service, with its own response standard.

**Scorecard.** A fixed list of items used to score sampled conversations for quality.
