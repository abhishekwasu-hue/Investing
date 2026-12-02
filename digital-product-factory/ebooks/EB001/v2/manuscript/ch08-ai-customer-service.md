# Chapter 8: AI Customer Service

Customer service is the second most common AI use in the Bookipi survey (36.1%), after marketing. It is also where a mistake reaches a customer directly. This chapter explains how to answer routine questions faster, how to decide what AI must never answer alone, and how to keep a human in control of complaints. Customer service for a team is covered in depth in the companion title *Sales and Customer Service with AI for Small Teams*.

## Sort enquiries into three lanes

| Lane | Examples | Who answers |
|---|---|---|
| **Routine** | Opening hours, standard delivery time, how to reset a password | AI draft, human sends (or auto-reply with clear disclosure) |
| **Judgement** | Refund requests within policy, changed orders, product fit | AI drafts, human decides |
| **Escalate** | Injury, legal threat, fraud, data request, anger | Human only, same day |

Write your lane rules in one page. The AI tool should never decide the lane; it may suggest one, but a person owns the rule list.

## Build a knowledge base

Your AI replies are only as good as your facts. Create a document with:

- Opening hours and holiday closures (with dates)
- Delivery areas and times
- Returns and refund conditions, in full
- Warranty terms
- Contact details for escalation
- Ten most frequent questions, with approved answers

Update the document when a policy changes, and date every change.

## Prompt: Draft a routine reply

**Prompt (untested in this environment):**

```
Knowledge base (use only this): [paste relevant section].
Customer message: [paste].
Write a reply under 100 words. Use a friendly, professional tone with no slang.
If the answer is not in the knowledge base, reply with exactly: "ESCALATE: [reason]".
Do not promise refunds, compensation or dates that are not in the knowledge base.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Prompt: Summarise a long complaint for a human

**Prompt (untested in this environment):**

```
Summarise this complaint thread for the manager in five lines:
1. What happened (dates and facts only)
2. What the customer asked for
3. What we have already offered
4. Risk level: low, medium, high, with one reason
5. Suggested next step for a human
Quote the customer's exact words for any claim about what they said.
Thread: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

This prompt helps a manager read faster. The manager still writes the reply.

## Tone guidance for complaints

- Acknowledge the problem in one sentence without arguing.
- State the next step and when the customer will hear back.
- Do not use words such as "unfortunately" as a shield, or blame the customer.
- Never send an AI-generated apology that admits legal liability; escalate instead.

## Measuring customer service

Track, weekly: median first response time, number of escalations, number of AI drafts sent without changes, number of complaints received, and repeat-contact rate for the same issue. The number of drafts sent without changes is a warning sign: if it is high, your review step is probably too quick.

## Hypothetical example

*A hypothetical online sports-shoe shop added a knowledge base and a routine-reply prompt. Staff reviewed every draft for the first two weeks, and found that about one in six drafts quoted an old returns period. After the knowledge base was corrected and dated, the error rate in the next two weeks dropped to zero in the sample of 50 reviewed drafts. This is a hypothetical account of the review process; it is not a measured result for any real shop.*

## A five-step routine for a complaint reply

1. **Read the full thread yourself.** Do not work from a summary alone; summaries drop the detail that matters.
2. **Decide the lane.** Routine, judgement or escalation (see the lane table earlier in this chapter). If in doubt, choose the higher lane.
3. **Gather the facts.** Order details, dates and what was promised, each with its source in the record.
4. **Draft, then strip out anything not in the facts.** An assistant may draft; you remove any apology that admits fault where policy does not allow it, and any offer not on the approved list.
5. **Send, then log.** Record the outcome, the time taken, and whether the draft needed changes. The count of drafts sent unchanged feeds the quality review.

## Checklist

- [ ] Each enquiry is assigned to a lane.
- [ ] The knowledge base is current and dated.
- [ ] Escalation contacts are named.
- [ ] A human reviews each draft until the error rate is known and acceptable.
- [ ] Complaints are never answered by AI alone.

## Common mistakes

- **Letting a chatbot answer legal or safety questions.**
- **Hiding that a reply was AI-assisted** where local rules require disclosure. Check the rules for your market.
- **Not updating the knowledge base** after a policy change.
