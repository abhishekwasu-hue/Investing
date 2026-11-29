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


*This is a sample. The full edition contains all chapters, references and the glossary.*