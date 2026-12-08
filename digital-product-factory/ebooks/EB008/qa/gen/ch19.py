from h import *
SLUG = "ch19-review-rituals-and-a-scorecard.md"

def build():
    wk = [("Clear the week's loose ends: capture inbox to zero outcomes", 5), ("Look back: actual hours against the plan (Chapter 11)", 10),
          ("Check commitments: open delegated tasks, waiting-for list", 10), ("Look ahead: calendar for the next two weeks", 10),
          ("Choose and score next week's tasks (Chapter 12)", 5), ("Write the plan on one page", 5)]
    assert sum(m for _, m in wk) == 45
    dy = [("Mark finished items and move unfinished ones with a reason", 3), ("Empty the capture inbox to outcomes", 3), ("Write tomorrow's three", 2), ("Close the work tools", 2)]
    assert sum(m for _, m in dy) == 10
    t_wk = tbl(["Step", "Minutes"], [[a, b] for a, b in wk] + [["**Total**", "**45**"]], [10, 2])
    t_dy = tbl(["Step", "Minutes"], [[a, b] for a, b in dy] + [["**Total**", "**10**"]], [10, 2])
    # four months of a fictional scorecard
    D = [("Month 1", 21, 14, 12, 41, 63, 38), ("Month 2", 20, 15, 14, 44, 60, 27),
         ("Month 3", 22, 18, 17, 52, 66, 19), ("Month 4", 21, 19, 18, 55, 63, 11)]
    rows = []; tri = []
    for m, days, t, fd, done, tot, stale in D:
        assert tot == 3 * days
        tri.append(Dm(t) / days * 100)
        rows.append([m, f"{t} of {days}", f(Dm(t) / days * 100, 1) + "%", f(Dm(fd) / days * 100, 1) + "%", f(Dm(done) / tot * 100, 1) + "%", stale])
    assert [r[2] for r in rows] == ["66.7%", "75.0%", "81.8%", "90.5%"]
    assert [r[3] for r in rows] == ["57.1%", "70.0%", "77.3%", "85.7%"]
    assert [r[4] for r in rows] == ["65.1%", "73.3%", "78.8%", "87.3%"]
    first_ok = next(D[i][0] for i in range(4) if tri[i] >= 80); assert first_ok == "Month 3"
    t1 = tbl(["Month", "Days with triage", "Triage rate", "Days with a focus block", "Must-finish completed", "Inbox items older than 14 days"], rows, [2, 3, 2, 3, 3, 3])
    return f"""# Chapter 19: Review Rituals and a Scorecard

A system decays when nobody looks at it. Chapter 10 set a monthly review. This chapter adds the two shorter rituals that feed it, a daily shutdown and a weekly review, and a four-measure scorecard to read over a quarter. Rituals are short on purpose. A ritual that takes an hour a day will be abandoned by the second week.

## The daily shutdown (10 minutes)

Do it at the end of the working day. The aim is to leave work with an empty head and a plan for tomorrow.

{t_dy}

## The weekly review (45 minutes)

Do it at a fixed time, with the calendar and the capture inbox open. The first three steps look back; the last three look forward.

{t_wk}

The weekly review is where the capacity budget (Chapter 11), the scored list (Chapter 12), the decision journal (Chapter 15) and the delegated tasks (Chapter 17) meet. If it regularly runs over, one of those parts has grown too large and should be simplified.

## The quarterly review (about two hours)

Once a quarter, repeat the time audit (Chapter 2) and compare it with the last one. Then answer five questions in writing:

1. Which of the targets in my budget (Chapter 18) did I reach, and which did I not?
2. Which recurring tasks cost more than they return (Chapter 17)?
3. What is on the not-doing list, and has anything on it become urgent?
4. Which decisions from the journal fell due, and what did I learn?
5. What one change will I make next quarter?

## A four-measure scorecard

Choose a few measures you can collect in under a minute a day. Measures that need analysis will not be kept up. Four that follow from this book:

| Measure | How to collect it |
|---|---|
| **Triage rate** | Days the triage session happened, divided by working days |
| **Focus-day rate** | Days with at least one recorded focus block, divided by working days |
| **Must-finish completion** | Must-finish items completed, divided by 3 per working day |
| **Stale inbox** | Items in the capture inbox older than 14 days, counted at month end |

### Worked example: four months of a fictional scorecard

{t1}

Triage reaches the book's suggested 80% mark in {first_ok} ({f(tri[2], 1)}%). The stale count falls from 38 to 11. Read the table by direction, not by single cells: all four measures moved the right way over four months. The table does not say why. The owner changed her routine and, in month 3, took on one fewer client, and either could have helped.

## When a measure becomes the goal

A measure is a signal. If you start completing easy tasks to lift "must-finish completion", or marking a focus block when you only sat at the desk, the number improves and the work does not. Protect against this in two ways. Choose measures you collect honestly for yourself rather than ones you report to anyone else. And once a quarter ask one question about each number: what would I do differently if I wanted this number up without the work improving? If the answer is easy to think of, add a check or replace the measure.

## Rest is part of the system

A review that shows 100% on every line is a warning, not a prize. Schedule rest, a day off in the week and time away in the year, in the plan itself, before work is added. If you are unable to rest, or work is affecting your health, the system will not fix it. Speak to a qualified health professional. This book gives general guidance on planning and is not health or wellbeing advice.

**Prompt (untested in this environment):**

```
{SAFE}
From my weekly review notes below, return a list with three headings: Done, Carried over (with the reason I wrote), Decisions needed. Use only my wording. Do not add tasks, reasons or judgements, and mark any line you cannot match to my notes as NOT IN NOTES. Notes: [paste]
```

Compare the list with your notes line by line before you use it as the next week's start.

## Hypothetical example

*A fictional accountant-turned-consultant ("Chidi Eze") kept the scorecard for a quarter. In month two he noticed that the weekly review kept running to 90 minutes. He found that his decision journal had 31 entries past their review date. He cleared them in one session, and the weekly review returned to 45 minutes.*

## Checklist

- [ ] The daily shutdown takes ten minutes or less.
- [ ] The weekly review has a fixed time and an agenda.
- [ ] The quarterly review repeats the time audit.
- [ ] The scorecard has four measures I can collect in under a minute a day.
- [ ] Rest days and time away are in the plan.

## Common mistakes

- **Skipping the weekly review when the week was bad.**
- **Adding measures until the scorecard needs its own review.**
- **Reading a trend as proof of cause.**
"""
