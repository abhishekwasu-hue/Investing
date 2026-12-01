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

Keep the matrix to one page. Test it once a quarter by sending a test case to each destination.


## A knowledge-base article, written out

Each approved answer should follow the same structure, so that people and AI tools can find and use it safely. The example below is hypothetical.

**Title:** Can I change my delivery date after ordering?

**Answer (customer-facing):** "Yes, you can change your delivery date up to two working days before the scheduled date at no charge. Reply to your order confirmation or call us with your order reference and the new date you would like."

**Conditions:** applies to standard deliveries only; not to made-to-order items in production.

**Source:** delivery policy, section 3, version dated in the policy register.

**Owner:** service lead.

**Last reviewed:** date. **Next review:** date, or earlier if the policy changes.

**Escalate if:** the customer asks for a change inside two working days, or for a made-to-order item.

An answer without a source, an owner and a review date is not approved, and should not be used by people or by an AI assistant.

## Keeping the knowledge base healthy

Three routines keep the knowledge base reliable.

1. **Gap capture.** Every time someone answers a question that has no approved answer, they record it on a gap list. The service lead reviews the list weekly and writes or rejects an answer for each item.
2. **Expiry review.** Each month, list answers whose review date has passed, and confirm or update them.
3. **Policy link.** When a policy changes, search the knowledge base for every answer that cites it, and update them before the change takes effect.

Measure the gap list size and the number of expired answers each month. A growing gap list means the team is answering from memory, which is when inconsistent and incorrect replies appear.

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
