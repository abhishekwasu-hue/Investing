# Chapter 9: Conversation Quality Control

Quality control is how the team knows whether the standards are being kept in practice. It is not punishment. It is a regular, small sample of conversations checked against a written scorecard, with the results used to change the process, the knowledge base or the training. The same method applies to human replies and to AI-assisted replies. Chapter 18 works the sampling, scoring and calibration arithmetic through.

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

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Score this conversation on five items: Accurate, Complete, Promise-safe, Tone, Next step. Use YES, PARTLY or NO. For each item, quote the message text that supports the score. Use the approved answers and the brand voice card below. Approved answers: [paste]. Voice card: [paste]. Conversation: [paste]
Return the answer as short labelled sections, in plain text.
```

## Acting on results

Every error pattern has one of four causes: the knowledge base is wrong or missing, the process is unclear, the person needs training, or the tool drafted badly. Name the cause in the log. Fix the cause, not the individual case.

## Coaching with practice

Role-play practice can help new team members handle difficult conversations. Use an AI tool to play a customer with a fixed scenario, and have the person practise the reply, then compare it to the approved answer. Practice is not a substitute for the knowledge base.

**Prompt (untested in this environment):**

```
Play a customer in this scenario: [describe, e.g. a late delivery with no tracking update]. Stay in character and write one message at a time. Do not reveal the approved answer. After each of my replies, do not comment unless I type "FEEDBACK". Scenario limits: do not invent order numbers or dates.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

## Hypothetical example

*A hypothetical furniture retailer ("Oak & Lane", a fictional name) sampled ten conversations a week. In the first four weeks, the most common error was "Promise-safe": delivery dates given in replies that the record did not contain. The cause was an out-of-date delivery calendar. The owner updated the calendar, and the team added a rule that dates come only from the record. In the next four weeks, the number of promise errors in the sample fell.*

## Checklist

- [ ] The five-item scorecard is in use.
- [ ] Weekly sampling includes AI-assisted and human replies.
- [ ] The AI checker has been tested against human scores before use.
- [ ] Each error pattern has a named cause and a fix.

## Common mistakes

- **Scoring only the bad cases.**
- **Using the checker's score without a human check.**
- **Blaming individuals for system errors.**
