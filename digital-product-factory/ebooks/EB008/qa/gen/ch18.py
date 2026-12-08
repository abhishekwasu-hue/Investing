from h import *
import math
SLUG = "ch18-focus-time-budgeting.md"

def build():
    cats = ["Client work", "Business admin", "Sales and marketing", "Learning", "Messages and email", "Personal"]
    mins = [1230, 360, 420, 90, 510, 60]
    total = sum(mins); assert total == 2670
    shares = [Dm(m) / total * 100 for m in mins]
    assert [f(s, 1) for s in shares] == ["46.1", "13.5", "15.7", "3.4", "19.1", "2.2"]
    assert f(shares[0], 2) == "46.07"          # matches the Appendix A tutorial value
    tgt = [50, 12, 16, 5, 14, 3]; assert sum(tgt) == 100
    tmins = [int(q(Dm(t) * total / 100, 0)) for t in tgt]
    assert tmins == [1335, 320, 427, 134, 374, 80], tmins
    assert sum(tmins) == total
    rows = []
    for c, m, s, t, tm in zip(cats, mins, shares, tgt, tmins):
        rows.append([c, m, f(s, 1) + "%", f"{t}%", tm, f"{tm - m:+d}"])
    t1 = tbl(["Category", "Logged minutes", "Share", "Target share", "Target minutes", "Change (min)"], rows, [5, 3, 2, 3, 3, 3])
    blocks = Dm(tmins[0]) / 90; assert q(blocks, 1) == Dm("14.8")
    nblocks = math.ceil(blocks); assert nblocks == 15
    per_day = nblocks // 5; assert per_day == 3
    msg_day = Dm(tmins[4]) / 5; assert q(msg_day, 1) == Dm("74.8")
    cur_msg_day = Dm(mins[4]) / 5; assert cur_msg_day == Dm("102")
    # switches
    before = [14, 11, 16, 9, 12]; after = [9, 8, 10, 7, 8]
    sb, sa = sum(before), sum(after); assert (sb, sa) == (62, 42)
    drop = q(Dm(sb - sa) / sb * 100, 1); assert drop == Dm("32.3")
    rec = 5; lost_b = sb * rec; lost_a = sa * rec
    assert (lost_b, lost_a) == (310, 210)
    share_lost = q(Dm(lost_b) / total * 100, 1); assert share_lost == Dm("11.6")
    t2 = tbl(["Day", "Switches before", "Switches after"], [[d, b, a] for d, b, a in zip(["Mon", "Tue", "Wed", "Thu", "Fri"], before, after)] + [["**Total**", f"**{sb}**", f"**{sa}**"]], [3, 3, 3])
    return f"""# Chapter 18: Focus-Time Budgeting

Chapter 2 measured where your time went. Chapter 5 protected blocks. This chapter connects the two with a budget: a deliberate target for how your logged time should be shared, converted into minutes and blocks, with a way to count task switching in your own work. It uses the synthetic week from Appendix A, so every figure can be reproduced in the audit worksheet.

## Why a budget, not a wish

"I should spend less time on messages" cannot be checked. "Messages take 14% of my logged time, down from 19%" can. A budget is a set of shares that add to 100%, stated before the week starts, compared with what the log shows at the end of it. It is not a promise to be perfect. It is the reference you measure the gap against.

## From shares to minutes

Take your audit's total logged minutes. Multiply each target share by the total. The result is the minutes each category should receive in a week of the same length.

### Worked example: the Appendix A week

The audit week logged {total} minutes ({f(Dm(total)/60, 1)} hours). The fictional owner set targets by asking what the business needs: more time for client work and learning, less for messages and admin.

{t1}

Client work gains {tmins[0]-mins[0]} minutes and messages lose {mins[4]-tmins[4]} minutes. The target minutes add up to the same {total}. The targets must be reachable: this owner did not set messages at 5%, because her fictional clients expect replies within hours.

## From minutes to blocks

Client work needs {tmins[0]} minutes. In 90-minute blocks that is {f(blocks, 1)} blocks, so plan {nblocks} blocks, or {per_day} a day. If your calendar cannot hold {per_day} blocks a day, the target is not a budget; it is a hope. Return to Chapter 11 and test the plan against your capacity before you commit to it.

Messages fall from {f(cur_msg_day, 0)} minutes a day to about {f(msg_day, 0)} minutes a day. That is a cut of {f(cur_msg_day - msg_day, 0)} minutes a day, and it will not happen by willpower; it needs the changes in Chapter 14 (windows, templates, filters).

Do not change all six shares in one month. Chapter 10 limits the monthly review to one change. Pick the target that matters most this quarter, hold the others where they are, and update the budget at the next audit.

## Counting task switches in your own work

Many people find that moving between tasks costs them something. You do not need a study to test it for your own work. For one week, make a tally mark each time you stop one task and start another before finishing, and write the total each evening. Measure also how long you take to get back to the previous task; take a typical number from a few observations.

### Worked example: a week of tallies

{t2}

The weekly count fell from {sb} to {sa}, a drop of {f(drop, 1)}%. If returning to a task takes about {rec} minutes (a fictional value; measure yours), switching cost {lost_b} minutes before and {lost_a} minutes after, and the earlier figure equals {f(share_lost, 1)}% of the {total} logged minutes. Neither figure proves that switching caused the difference between the weeks: the weeks had other differences too. Treat the tally as a trend you track for yourself, and look for the change in your own log over several weeks.

## Setting the shape of the day

With blocks and windows counted, draw the day on one page: the focus blocks first, the message windows next, then admin and meetings in the remaining time. Put the most demanding block where your own energy log (Chapter 5) says your best hours are. If you cannot say where those are, guess once, record how each block goes for two weeks, and adjust.

## What the budget cannot do

It cannot create hours. If every target is reasonable and the week still does not fit, the answer is a smaller load (Chapter 12's not-doing list), not a tighter schedule. If your work leaves you exhausted or unwell, a budget is the wrong tool; speak to a qualified health professional, and do not use this chapter's figures as a standard for how much anyone should work.

**Prompt (untested in this environment):**

```
{SAFE}
Here are my logged minutes per category and my target shares: [paste]. Return a table with columns: category, logged minutes, share of total, target minutes, change in minutes. Show every calculation, round shares to one decimal place, and check that the shares add to 100 percent. Do not suggest targets and do not comment on whether they are suitable. Mark any number you cannot reproduce as NOT IN INPUT.
```

Recompute two rows by hand before you rely on the table.

## Hypothetical example

*A fictional landscape designer ("Pieter Jansen") budgeted three 90-minute design blocks a day and discovered in week one that his calendar could hold only two. He moved a recurring call, cut a standing meeting to half its length, and reached three on four days out of five by week three.*

## Checklist

- [ ] The budget uses the shares from my own audit.
- [ ] Target shares add to 100%.
- [ ] Targets are converted to minutes and blocks that fit the calendar.
- [ ] Only one share is changed this month.
- [ ] I count task switches for one week, and record how long I need to resume.

## Common mistakes

- **Setting targets that no calendar could hold.**
- **Changing every category at once.**
- **Reading one week's tally as proof of cause.**
"""
