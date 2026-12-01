# Chapter 2: Lead Routing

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

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Classify the enquiry below into one of these categories only: [list your categories]. If it matches none, choose TRIAGE. Give the category, a confidence of High, Medium or Low, and the words in the enquiry that support your choice. Enquiry: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Fair distribution

When several people can take the same type of lead, use a simple rule: round-robin for equal-value leads, or a fixed owner for an account that already has a relationship. Record which rule applied. Changing the rule without writing it down causes disputes.


## A routing table, filled in

Routing rules work best as a table that anyone can apply without judgement. The example below is hypothetical, for a small installation business.

| # | If the enquiry… | Route to | Time limit | Notes |
|---|---|---|---|---|
| 1 | Asks for a quote for a new installation | Sales lead | Within four working hours | Use the qualification questions |
| 2 | Is from an existing customer about an order in progress | Service lead | Within the Priority tier time | Check the order record first |
| 3 | Reports a fault with a completed installation | Service lead | Within the Priority tier time | Ask for photos if safe to do so |
| 4 | Mentions a safety concern | Owner | Immediately | Follow the safety procedure |
| 5 | Asks about invoices or payments | Assistant, then owner if disputed | Within one working day | No payment details in replies |
| 6 | Is a supplier or partner message | Owner | Within two working days | Not a customer enquiry |
| 7 | Is a job application | Owner | Within five working days | Do not store beyond need |
| 8 | Fits none of the above | Triage queue | Within one working day | Write a new rule if it recurs |

*Hypothetical rules.* Rule 8 matters: every enquiry that lands in the triage queue is a sign that a rule may be missing.

## Testing the rules before relying on them

Take twenty recent enquiries, remove names and contact details, and apply the routing table to each without looking at what actually happened. Then compare your routing with the real outcome. Every disagreement shows either a rule that needs rewording or a case the table does not cover. Repeat the test whenever you change a rule, and once a quarter even if you do not.

## Measuring routing

Record two numbers each week: the share of enquiries routed correctly the first time (judged at the weekly review), and the time from arrival to first routing decision. A rising number of reroutes usually means the rules are unclear, not that people are careless.

## Hypothetical example

*A hypothetical training company ("Skillhouse", a fictional name) had four enquiry channels and one person checking them, irregularly. The owner wrote six routing rules and a two-hour triage limit. The first month, the number of enquiries waiting longer than the limit fell in her own log from most days to a few per week. The rules were reviewed after the first month and one rule was split into two.*

## Checklist

- [ ] Routing rules exist, each with condition, destination and time limit.
- [ ] One queue and one named triage owner.
- [ ] AI classification is checked on the first twenty results.
- [ ] The fair-distribution rule is written.

## Common mistakes

- **Routing by who is free, not by rule.**
- **Too many rules to remember.**
- **No escalation when the limit passes.**
