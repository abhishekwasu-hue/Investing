# Chapter 2: Lead Routing

Routing decides who sees a lead first. Poor routing can cause familiar failures: a lead waits a day for an answer, two people reply to the same person, or an enquiry about a service you do not offer sits in a queue. A routing rule is a short, written decision that anyone on the team can apply the same way.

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

## Test the rules on twenty enquiries before you rely on them

Before switching a routing rule on, test it. Take twenty past enquiries, and write down in advance, for each, which rule it should match. Then apply the rules as written and compare. A fictional test of six rules:

| Rule | Enquiries that should match | Routed correctly | Routed wrongly |
|--------------------------------------|------------------:|----------------:|----------------:|
| A. Quote for product line A | 6 | 6 | 0 |
| B. Quote for product line B | 4 | 3 | 1 |
| C. Existing order | 4 | 4 | 0 |
| D. Complaint | 2 | 1 | 1 |
| E. Supplier or sales approach | 2 | 2 | 0 |
| F. Matches no rule: triage | 2 | 1 | 1 |
| **All** | **20** | **17** | **3** |

85.0% (17 of 20) were routed as intended. The three that were not (one each under rules B, D and F) are the useful part. In this fictional test, an enquiry that named both product lines was sent to line A; a complaint that never used the word "complaint" fell through to triage; and an enquiry that should have gone to triage matched a quote rule on a single keyword. Each wrong route points to a change: say what happens when two lines are named, add the other words people use for a complaint, and require more than one keyword. Run the twenty again after the change.

Twenty is small, so a result of 100% is not a guarantee. Use it to find faults, and keep adding real misroutes to the test list.

## Fair distribution, worked through

Chapter 2 suggests round-robin for equal-value leads and a fixed owner for an existing relationship. A fictional week of 12 leads and three sellers: leads 3 and 8 belong to existing accounts of Ben. The other ten are shared round-robin in order starting with Asha. The result: lead 1: Asha; lead 2: Ben; lead 3: Ben; lead 4: Chen; lead 5: Asha; lead 6: Ben; lead 7: Chen; lead 8: Ben; lead 9: Asha; lead 10: Ben; lead 11: Chen; lead 12: Asha. Asha ends with 4 leads, Ben with 5 (three from the rotation and the two fixed accounts) and Chen with 3. The totals are not equal, and they should not be: the fixed accounts are Ben's by relationship, and the rotation among the other ten is as even as ten leads allow among three people. If the rule were not written, Ben's extra leads would look like favouritism. Record the rule and the allocation in the shared record, as Chapter 2 says.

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
