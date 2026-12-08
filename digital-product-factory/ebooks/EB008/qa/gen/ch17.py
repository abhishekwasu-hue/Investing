from h import *
SLUG = "ch17-delegation-and-handover-templates.md"

def build():
    value, rate = Dm(60), Dm(25)           # fictional: value of own hour, helper's hourly cost
    own, theirs = Dm(5), Dm(7)             # hours if I do it; hours the helper takes
    brief_first, brief_repeat = Dm(1), Dm("0.25")
    review = theirs * Dm("0.2")            # 20% of helper time to review
    assert review == Dm("1.4")
    rows = []; cum = Dm(0)
    for run in range(1, 6):
        b = brief_first if run == 1 else brief_repeat
        saved = own - b - review
        gain = saved * value; cost = theirs * rate; net = gain - cost; cum += net
        rows.append([run, f(b, 2), f(saved, 2), f(gain, 0), f(cost, 0), f(net, 0), f(cum, 0)])
    assert [r[5] for r in rows] == ["-19", "26", "26", "26", "26"] or [r[5] for r in rows] == ["-19", "27", "27", "27", "27"], [r[5] for r in rows]
    t1 = tbl(["Run", "Brief (h)", "My hours saved", "Value of those hours", "Helper cost", "Net", "Cumulative"], rows, [1, 2, 2, 3, 2, 2, 3])
    first_pos = next(r[0] for r in rows if Dm(r[6]) > 0)
    assert first_pos == 2
    # break-even helper cost per hour for run 2
    saved2 = own - brief_repeat - review
    be = saved2 * value / theirs
    assert q(be, 2) == Dm("28.71")
    # handover coverage
    tasks, covered = 18, 14
    pct = q(Dm(covered) / tasks * 100, 1); assert pct == Dm("77.8")
    return f"""# Chapter 17: Delegation and Handover Templates

Chapter 6 covered delegating a task to a tool. Many entrepreneurs also delegate to people: an assistant, a freelancer, a partner, a family member who helps with the business. The same principles apply, with one addition: a person can ask questions and take responsibility, and you owe them a clear brief. This chapter gives you a brief, a way to count the cost of delegating honestly, a scale of how much authority to hand over, and a handover note for when you are away. Employment and contractor rules differ by place, and this book does not cover them; ask a qualified adviser before engaging someone on a continuing basis.

## What to delegate first

Start with work that is repeatable, has a clear "done", and where an error is cheap to find and fix. Keep, at least for now, work that depends on your judgement of a client, anything that commits you legally or financially, and anything involving data you are not permitted to share.

## The brief: seven lines

| Line | What to write |
|---|---|
| **Outcome** | What exists when the task is done, in one sentence |
| **Why** | The purpose, so they can make small decisions |
| **Inputs** | The files and facts they may use, and what they may not see |
| **Done means** | The checks the result must pass (format, length, accuracy) |
| **Authority level** | One of the levels below |
| **Check-ins** | When you will look, and what you will look at |
| **Deadline and budget** | The date, and the hours or amount agreed |

A brief that does not fit on one page is two tasks.

## Four levels of authority

Say which level applies. Most failures come from the person assuming a higher level than you intended.

| Level | Meaning | Example |
|---|---|---|
| 1 | Do exactly this | "Send the attached invoice to the client." |
| 2 | Find options and recommend; I decide | "Find three venues and tell me which you prefer and why." |
| 3 | Decide, then tell me | "Reschedule the call if the client asks; tell me afterwards." |
| 4 | Decide; no report needed | Routine items you have handed over completely |

Start at level 1 or 2 for a new person or a new kind of task. Move up after you have seen the work at the lower level.

## Counting the cost of delegating honestly

Delegation has three costs that people forget: the time to write the brief, the time to review the result, and the fact that a newcomer is slower than you. The comparison below uses fictional numbers and your own hour valued at an assumed 60 units; the helper costs 25 units an hour. The task takes you 5 hours, the helper 7. The first brief takes 1 hour; later runs need 15 minutes to update it. Review takes 20% of the helper's time ({f(review, 1)} hours).

### Worked example: a repeated monthly task

{t1}

The first run loses money (a net of -19), because the brief is written once. From run {first_pos} the task earns {rows[1][5]} each time and the cumulative result turns positive. The helper's cost per hour at which run 2 would just break even is {f(be, 2)} units. Above that, delegating that task costs more than it returns on these assumptions.

Two cautions. "Value of my hour" is a planning convention, not income: the hours saved are worth that amount only if you use them on work you can sell or on rest you need. And a delegated task that comes back wrong costs more than the table shows. Track the number of corrections per run (Chapter 19) and revisit the numbers after three runs.

## A written procedure for repeat tasks

When a task recurs, write it once as a procedure. Do it yourself while writing, so the steps are the real ones.

1. **Name and purpose** in one line.
2. **Trigger:** what starts it (a date, an email, a form).
3. **Steps,** numbered, each starting with a verb and naming the tool or file.
4. **Checks:** what to confirm before sending or finishing.
5. **If something is unusual:** who to ask, and what not to decide alone.
6. **Last updated** and by whom.

Never put passwords or access codes in a procedure. Use your password manager's sharing feature or an equivalent method, and give each person their own access.

**Prompt (untested in this environment):**

```
{SAFE}
Turn these rough notes into a numbered procedure with the six headings: Name and purpose, Trigger, Steps, Checks, If something is unusual, Last updated. Use only the steps in my notes, keep my wording where possible, and mark any step you add or reorder as ADDED or REORDERED so that I can check it. Do not invent tools, names or deadlines; if a detail is missing, write MISSING. Notes: [paste]
```

Walk through the procedure yourself, step by step, before handing it over. Any step you must fix is a step the tool changed or missed.

## A handover note for when you are away

Before a holiday or a period of illness, a short note lets someone keep the business running. Write it while well, keep it current, and tell the person where it is.

| Section | Content |
|---|---|
| **Who covers what** | Names and the level of authority for each area |
| **Calendar** | Commitments in the next four weeks, with the person to contact |
| **Recurring tasks** | A list with the procedure for each |
| **Decisions that can wait** | What must not be decided in your absence |
| **Emergencies** | What counts as one, and how to reach you or a back-up |
| **Access** | How access is arranged, never the secrets themselves |

### Worked example: checking coverage

A fictional owner lists 18 recurring tasks and finds written procedures for 14. Coverage is 14 divided by 18, or {f(pct, 1)}%. The four uncovered tasks go to the top of the next week's plan, and she does not go on leave until they have a procedure or an explicit "can wait" note. Coverage is a useful number only if every procedure has been tried by someone other than its author.

## Hypothetical example

*A fictional translator ("Yuki Tanaka") hired a freelancer for formatting. Her first brief had no "done means" line, and the files came back in the wrong layout. She added a one-page checklist of the layout rules and a level-2 limit (the freelancer asks before changing a style). The next three deliveries needed no corrections.*

## Checklist

- [ ] Each delegated task has a seven-line brief.
- [ ] The authority level is stated.
- [ ] Review time is counted in the cost.
- [ ] Repeat tasks have a written procedure that someone else has tried.
- [ ] The handover note is current and contains no secrets.

## Common mistakes

- **Handing over a task without a "done means" line.**
- **Counting the helper's hours but not the briefing and review.**
- **Writing passwords into a procedure.**
"""
