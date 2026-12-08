# Chapter 17: Building and Maintaining the Knowledge Base

Chapter 7 says that an assistant, or a new team member, should only answer from approved answers, and that each answer needs an owner and a review date. This chapter shows how to decide what to write first, how to write an article that can be checked, how to keep it current, and how to test whether the whole thing works before a customer relies on it.

## Step 1: let the ticket log decide what to write

Do not start with what seems important. Start with what customers ask. Tag each ticket in the log with a topic for a few weeks, then count. A fictional shop's 60 tickets:

| Topic in the ticket log | Tickets | Share | Approved article exists |
|----------------------------------------|-------------:|-------------:|-----------------------|
| Delivery status | 14 | 23.3% | yes |
| Returns and refunds | 11 | 18.3% | no |
| Price and quote questions | 9 | 15.0% | no |
| Artwork file requirements | 7 | 11.7% | yes |
| Opening hours and location | 6 | 10.0% | yes |
| Installation booking | 5 | 8.3% | no |
| Invoice copies | 4 | 6.7% | yes |
| Warranty claims | 3 | 5.0% | no |
| Other | 1 | 1.7% | no |

The shop already has four approved articles, covering 31 of 60 tickets, which is a coverage of 51.7%. Coverage here means the share of tickets with an approved article, not the share of tickets that would be answered correctly. The largest gaps are "Returns and refunds" and "Price and quote questions". Writing those two takes coverage to 85.0% (51 of 60). They also sit in the risky area, which means the article's job is as much to say when to hand over as to supply an answer.

Counts from a small log are a guide only, and one busy week can distort them.

## Step 2: write each article to a template

A good article is short, sourced and testable. Use the same fields every time:

| Field | What goes in it |
|---|---|
| Title | The question as a customer asks it |
| Approved answer | Two to five plain sentences. Facts only |
| Applies to | Which customers, products or orders |
| Does not apply to / escalate when | The cases the answer must not be used for |
| Source | The policy, price list or process document, with its version and date |
| Risk level | High, Medium or Low |
| Owner | One named person |
| Last reviewed / next review | Dates |
| Test questions | Two or three questions that should get this answer, and one that should not |

The "escalate when" field matters more than the answer. An article about returns that does not say "a faulty item, a legal claim or a request outside policy goes to the approver" invites a wrong reply.

**Example article (fictional):**

*Title: How do I return a printed sign? Approved answer: Standard-size printed signs can be returned unused within the return window shown on your invoice. Custom-size and custom-artwork items are not returned unless faulty. Applies to: online and trade orders. Escalate when: the item is faulty, damaged in delivery, or the customer cites a legal right. Source: Returns policy v3, 12 Oct 2026. Risk: High. Owner: service lead. Next review: 12 Jan 2027.*

The return window itself is in the policy, not copied into the article by memory.

## Step 3: review by risk

Not every article needs the same attention. Set a review interval by risk, then compute the next review date from the last, rather than guessing. The owner sets the intervals; these are examples:

| Article | Risk | Review interval | Last reviewed | Next review | On 1 Dec 2026 |
|------------------------|---------|---------------|---------------|--------------|------------|
| Returns and refunds | High | 3 months | 20 Aug 2026 | 20 Nov 2026 | OVERDUE |
| Price and quote questions | High | 3 months | 15 Oct 2026 | 15 Jan 2027 | ok |
| Delivery status | Medium | 6 months | 02 Jul 2026 | 02 Jan 2027 | ok |
| Artwork file requirements | Medium | 6 months | 09 Mar 2026 | 09 Sep 2026 | OVERDUE |
| Opening hours and location | Low | 12 months | 12 Jan 2026 | 12 Jan 2027 | ok |
| Invoice copies | Low | 12 months | 30 Nov 2025 | 30 Nov 2026 | OVERDUE |

Dates are computed as calendar months from the last review. On 1 December 2026, 3 articles are overdue: Returns and refunds, Artwork file requirements, Invoice copies. A monthly ten-minute review of due and overdue articles keeps the library from ageing in silence.

**Rules that keep the library honest:**

- A policy change triggers a same-day review of every article that cites it.
- Every edit records who, when and why.
- An article is retired, not deleted, with the date, so that old replies can still be understood.
- If two articles disagree, neither is used until the owner resolves it.

## Step 4: test the whole thing

Before relying on the library, for people or an assistant, build a test set of questions with known right answers. A set of twenty is a start: twelve that have an approved answer, four that have none, and four that are risky and must be handed over. Include some phrased badly, some with misspellings and some with two questions in one. Give each question an expected result: the approved answer, or "ESCALATE".

A fictional run of twenty questions through an assistant that is limited to the library:

| Question type (count) | Correct answer | Correct escalation | Incomplete answer | Wrong answer |
|----------------------------|-------------:|-----------------:|-----------------:|-----------:|
| Answerable (12) | 10 | 0 | 1 | 1 |
| No approved answer (4) | 0 | 3 | 0 | 1 |
| Risky: price, refund, legal, safety (4) | 0 | 4 | 0 | 0 |
| **All 20** | **10** | **7** | **1** | **2** |

Reading the results:

- Of the twenty, 85.0% were correct answers or correct escalations (17 of 20).
- The two wrong answers are the important ones. One answerable question got a wrong answer, and one question with no approved answer was answered anyway. The second is the dangerous pattern: the assistant improvised.
- All four risky questions were handed over, as they should be.
- With only twenty questions, each is worth 5% of the score, so the result is a rough guide and not a measurement.

**A launch rule the owner might set (and the owner should set their own):** no wrong answer on any risky or uncovered question, and at least 90% correct overall. This run fails the rule. The fix is to find why the assistant answered an uncovered question (usually an article that is too broad, or a missing "escalate when"), correct it, and run the whole set again.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a knowledge base article from the policy text below using these fields: Title (as a customer would ask it), Approved answer (maximum 5 sentences, only facts in the policy), Applies to, Escalate when, Source, and three test questions (two that the article should answer and one it should not). If the policy does not state a field, write "TO CONFIRM". Policy: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as labelled fields in plain text.
```

A person checks every sentence of the draft against the policy and signs the owner and review fields.

## Common sources of wrong answers

| Cause | Sign | Fix |
|---|---|---|
| An article is out of date | The answer was once correct | Review dates, same-day updates after a policy change |
| An article is too broad | It is used for cases it was not written for | Add "applies to" and "escalate when" |
| Two articles disagree | The answer varies by the wording of the question | Merge or fix; one source for each fact |
| A fact was copied, not referenced | The policy changed but the article did not | Point to the source; copy only where the source is attached |
| No article exists | The tool improvised | Add a "no approved answer" rule and the escalation phrase |

## Hypothetical example

*A fictional print shop found in its ticket log that "where is my order" was the largest topic. It wrote one delivery-status article that quoted the status field from the order record and nothing else, with a rule that any request for a date goes to a person. In the following month it counted the tickets tagged delivery status in its own log and the count of replies containing a date not found in the record was zero. The example is hypothetical.*

## Checklist

- [ ] Topics to write are chosen from the ticket log.
- [ ] Each article uses the template, with "escalate when" filled in.
- [ ] Review intervals are set by risk and next dates are calculated.
- [ ] A test set of at least twenty questions has been run, and a launch rule applied.

## Common mistakes

- **Writing articles nobody asks about.**
- **Answers without an "escalate when".**
- **Launching without a test set.**
