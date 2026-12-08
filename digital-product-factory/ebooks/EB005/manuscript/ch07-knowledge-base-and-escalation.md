# Chapter 7: Knowledge Base and Escalation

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

**Prompt (untested in this environment):**

```
Answer using only the approved answer below. If the approved answers do not cover the question, reply with exactly: "ESCALATE: [short reason]". Do not combine answers or infer a policy. Approved answers: [paste]. Customer message: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## The escalation matrix

Write the matrix as a table: trigger, destination, time limit, and what the person receiving the case must do first.

| Trigger | Destination | Time limit | First action |
|---|---|---|---|
| Refund or exception requested | Approver | Same working day | Check policy and record the request |
| Complaint with a legal or safety word | Owner | Same working day | Stop automated replies; read full thread |
| Data request or deletion request | Data lead | As your legal advice requires | Confirm identity by your process |
| Customer distress or threat | Owner | Immediately | Follow your safety procedure |
| No approved answer | Service lead | Within the tier time | Add or confirm the answer |

Keep the matrix to one page. Test it once a quarter by sending a test case to each destination. Chapter 15 adds priorities, clock rules and a time-based escalation ladder, and Chapter 17 shows how to build and test the knowledge base.

## Hypothetical example

*A hypothetical pet-food subscription business ("Bowl & Basket", a fictional name) found that its assistant answered delivery-delay questions with an estimated date that was not in its approved answers. The owner removed the estimate, added an approved answer that gave only the recorded status, and added a rule that any date question escalates. The following month, date-related complaints in the record fell.*

## Checklist

- [ ] The knowledge base has an owner, sources and review dates.
- [ ] AI use is limited to approved answers, with an escalation phrase.
- [ ] The escalation matrix is one page, and each destination has been tested.
- [ ] Answers are reviewed after every policy change.

## Common mistakes

- **Letting the assistant infer policy.**
- **Knowledge base with no dates**, so no one knows if it is current.
- **Escalation matrix nobody has tested.**
