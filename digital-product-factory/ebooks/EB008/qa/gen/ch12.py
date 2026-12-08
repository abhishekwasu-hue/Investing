from h import *
SLUG = "ch12-prioritisation-frameworks-with-worked-scoring.md"

def build():
    # (name, value, urgency, risk of not doing, effort points)
    T = [("Send the overdue quote", 4, 5, 4, 1), ("Write a case study", 5, 2, 1, 5),
         ("Renew the domain name", 2, 5, 5, 1), ("Redesign the pricing page", 5, 2, 2, 3),
         ("Tidy the shared folders", 1, 1, 1, 2), ("Answer a supplier query", 2, 4, 2, 1), ("Fix the broken contact form", 5, 1, 2, 1),
         ("Learn a new design tool", 3, 1, 1, 3), ("Write to ten past clients", 4, 2, 1, 3)]
    def score(t, w): return Dm(w[0] * t[1] + w[1] * t[2] + w[2] * t[3]) / Dm(t[4])
    WA, WB = (3, 2, 1), (1, 3, 1)
    def rank(w):
        sc = {t[0]: score(t, w) for t in T}
        order = sorted(T, key=lambda t: (-sc[t[0]], -t[2], t[4]))   # ties: urgency, then shorter effort
        return sc, [t[0] for t in order]
    sA, oA = rank(WA); sB, oB = rank(WB)
    # hand checks
    assert sA["Send the overdue quote"] == Dm(3*4 + 2*5 + 4) / 1 == 26
    assert q(sA["Write a case study"], 1) == Dm("4.0")      # (15+4+1)/5
    rows = []
    for t in T:
        rows.append([t[0], t[1], t[2], t[3], t[4], f(sA[t[0]], 1), oA.index(t[0]) + 1, f(sB[t[0]], 1), oB.index(t[0]) + 1])
    moved = [t[0] for t in T if oA.index(t[0]) != oB.index(t[0])]
    top3A, top3B = oA[:3], oB[:3]
    enter = [n for n in top3B if n not in top3A]; leave = [n for n in top3A if n not in top3B]
    assert enter == ["Answer a supplier query"] and leave == ["Fix the broken contact form"], (enter, leave)
    ENTER = f"Under set B, '{enter[0]}' enters the top three and '{leave[0]}' leaves it. That is the case where the score cannot decide alone: a high-value, low-urgency fix and a low-value, near-deadline reply swap places when you move the weight from value to urgency, so you need a human reason."
    t1 = tbl(["Task", "V", "U", "R", "E", "Score A", "Rank A", "Score B", "Rank B"], rows, [7, 1, 1, 1, 1, 2, 2, 2, 2])
    # effort-adjusted vs not
    return f"""# Chapter 12: Prioritisation Frameworks with Worked Scoring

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

{t1}

Under set A the order is: {", ".join(f"{i+1}. {n}" for i, n in enumerate(oA))}.

Under set B it becomes: {", ".join(f"{i+1}. {n}" for i, n in enumerate(oB))}.

{len(moved)} of the {len(T)} tasks change position between the two sets. The first three under set A are {", ".join(top3A)}; under set B they are {", ".join(top3B)}.

## What the sensitivity test tells you

Check how stable the top of the list is. If the same three tasks lead under every sensible weight set, the decision is robust and the debate is over. If a task enters or leaves the top three when the weights move, the score alone cannot decide it, and you need a human reason. In the example, the top three under the two sets share {len(set(top3A) & set(top3B))} of 3 tasks. {ENTER}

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
{SAFE}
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
"""
