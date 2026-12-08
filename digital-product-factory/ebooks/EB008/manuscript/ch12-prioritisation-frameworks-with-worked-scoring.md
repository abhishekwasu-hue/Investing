# Chapter 12: Prioritisation Frameworks with Worked Scoring

Chapter 4 gave three rules for ranking: deadline, then value, then effort. Those rules are enough when you have a handful of items. When twenty items compete, and several look equally important, a short scoring method makes the reasoning visible and repeatable. This chapter builds one from four plain inputs, applies it to nine fictional tasks, and shows how sensitive the ranking is to the weights you choose. The score is an aid for thinking, not an authority; you may override it, as long as you write down why.

## Four inputs, each on a small scale

Score each task on four things. Use whole numbers and keep the scales short, because a scale of 1 to 100 only adds false precision.

| Input | Scale | Question |
|---|---|---|
| **Value (V)** | 1 to 5 | If this is done well, how much does it move the business? |
| **Urgency (U)** | 1 to 5 | How soon does a real, external deadline or cost arrive? |
| **Risk of not doing (R)** | 1 to 5 | What goes wrong, and how badly, if it is left? |
| **Effort (E)** | 1, 2, 3 or 5 points | Up to 1 hour is 1, up to 3 hours is 2, up to 8 hours is 3, more than 8 is 5. |

Urgency is only about external deadlines and costs. A task is not urgent because someone is pressing you; Chapter 5's urgent list covers that case.

## The score

**Score = (weight V x V + weight U x U + weight R x R) divided by E**

Dividing by effort asks what you get per unit of effort, so a quick, useful task rises above a large, useful one, which is what you want when choosing what to start. Weight set A, used in the first worked example, is V 3, U 2, R 1. The weights express what your business needs this month and should be stated before scoring, not adjusted afterwards to rescue a favourite.

### Worked example: nine tasks, two weight sets

Weight set B is V 1, U 3, R 1, which you might use in a month where deadlines are the main danger. Ties are broken by higher urgency, then lower effort.

| Task | V | U | R | E | Score A | Rank A | Score B | Rank B |
|----------------------|---|---|---|---|------|------|------|------|
| Send the overdue quote | 4 | 5 | 4 | 1 | 26.0 | 1 | 23.0 | 1 |
| Write a case study | 5 | 2 | 1 | 5 | 4.0 | 7 | 2.4 | 8 |
| Renew the domain name | 2 | 5 | 5 | 1 | 21.0 | 2 | 22.0 | 2 |
| Redesign the pricing page | 5 | 2 | 2 | 3 | 7.0 | 5 | 4.3 | 5 |
| Tidy the shared folders | 1 | 1 | 1 | 2 | 3.0 | 9 | 2.5 | 7 |
| Answer a supplier query | 2 | 4 | 2 | 1 | 16.0 | 4 | 16.0 | 3 |
| Fix the broken contact form | 5 | 1 | 2 | 1 | 19.0 | 3 | 10.0 | 4 |
| Learn a new design tool | 3 | 1 | 1 | 3 | 4.0 | 8 | 2.3 | 9 |
| Write to ten past clients | 4 | 2 | 1 | 3 | 5.7 | 6 | 3.7 | 6 |

Under set A the order is: 1. Send the overdue quote, 2. Renew the domain name, 3. Fix the broken contact form, 4. Answer a supplier query, 5. Redesign the pricing page, 6. Write to ten past clients, 7. Write a case study, 8. Learn a new design tool, 9. Tidy the shared folders.

Under set B it becomes: 1. Send the overdue quote, 2. Renew the domain name, 3. Answer a supplier query, 4. Fix the broken contact form, 5. Redesign the pricing page, 6. Write to ten past clients, 7. Tidy the shared folders, 8. Write a case study, 9. Learn a new design tool.

5 of the 9 tasks change position between the two sets. The first three under set A are Send the overdue quote, Renew the domain name, Fix the broken contact form; under set B they are Send the overdue quote, Renew the domain name, Answer a supplier query.

## What the sensitivity test tells you

Check how stable the top of the list is. If the same three tasks lead under every sensible weight set, the decision is robust and the debate is over. If a task enters or leaves the top three when the weights move, the score alone cannot decide it, and you need a human reason. In the example, the top three under the two sets share 2 of 3 tasks. Under set B, 'Answer a supplier query' enters the top three and 'Fix the broken contact form' leaves it. That is the case where the score cannot decide alone: a high-value, low-urgency fix and a low-value, near-deadline reply swap places when you move the weight from value to urgency, so you need a human reason.

Always keep the one-line reason. For each of the top five tasks write why you scored V, U and R as you did. If you cannot write the reason in one line, you do not know the score.

## Where scoring misleads

- **False precision.** The scores come from judgement. A difference of one point in a total is not a difference you can trust; treat items within a point or two of each other as tied and choose by the Chapter 4 rules.
- **Effort inflation.** A task given a large effort so it will not be started scores low. Check any task that has sat in the inbox for three reviews.
- **Missing dependencies.** A task that blocks three others should be scored on what it unlocks. Add a note and raise V accordingly.
- **Scoring only the visible.** Maintenance and relationships do not show up as urgent, so they never win a scoring round. Reserve a fixed number of hours in the weekly budget (Chapter 11) for them and keep them out of the competition.

## The not-doing list

A ranking has two ends. Items that score lowest and have scored low for three reviews in a row go to a not-doing list with the date and a reason. The list is evidence that you chose. Each quarter, scan it once; if an item has become urgent, restore it with a fresh score.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are my tasks with scores for value, urgency, risk and effort, and the weights I chose: [list]. Check my scores for inconsistency only. Return a table of tasks whose scores seem to conflict with each other or with my one-line reasons, and say why in one sentence each. Do not re-score any task, do not change my weights, and mark any claim you cannot match to my input as NOT IN INPUT.
```

The tool is used as a second reader of your reasoning. The scores remain yours.

## Hypothetical example

*A fictional bookkeeper ("Imani Okafor") scored 14 open tasks and found that three tasks she had been avoiding all scored in the top five once the "risk of not doing" column was added. She started with the shortest of the three. The scores did not tell her what to feel; they showed her what she had been steering around.*

## Checklist

- [ ] Weights are written down before scoring.
- [ ] Each of the top five scores has a one-line reason.
- [ ] The top three were checked under a second weight set.
- [ ] Items within a point or two are treated as tied.
- [ ] The not-doing list is reviewed once a quarter.

## Common mistakes

- **Changing the weights after seeing the result.**
- **Scoring urgency from who is asking, not from the deadline.**
- **Treating a small score gap as a decision.**
