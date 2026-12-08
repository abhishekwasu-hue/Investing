from h import *
SLUG = "ch21-four-fictional-founders-worked-through.md"

def build():
    # Case A
    t1_tot, t2_tot = 2400, 2250
    m1, m2 = Dm(24) / 100 * t1_tot, Dm(15) / 100 * t2_tot
    assert (m1, m2) == (576, Dm("337.5"))
    saved_wk = (m1 - m2) / 60; assert q(saved_wk, 1) == Dm("4.0") and q(saved_wk, 2) == Dm("3.98")
    q12 = saved_wk * 12; assert q(q12, 1) == Dm("47.7")
    # Case B
    before = 2 * 60 * 5; after = 2 * 30 * 5 + 2 * 60 * 1
    assert (before, after) == (600, 420)
    saved_b = Dm(before - after) / 60; pct_b = Dm(before - after) / before * 100
    assert (saved_b, pct_b) == (3, 30)
    # Case C
    claims, conf, part, notf = 14, 9, 3, 2
    assert conf + part + notf == claims
    pc = q(Dm(conf) / claims * 100, 1); assert pc == Dm("64.3")
    ai_err = q(Dm(2) / 6 * 100, 1); assert ai_err == Dm("33.3")
    # Case D
    d1, d1t = 26, 50; d2, d2t = 17, 20
    r1 = Dm(d1) / d1t * 100; r2 = Dm(d2) / d2t * 100
    assert (r1, r2) == (52, 85)
    return f"""# Chapter 21: Four Fictional Founders, Worked Through

These four cases are invented. Names, businesses and figures belong to the examples only; they are not results from real people, and they do not predict what any method will do for you. Each case follows the method of a different part of the book, with the arithmetic shown so you can repeat it with your own numbers. The fourth case is one in which the first attempt failed, because that is a common experience.

## Case 1: Amara, a solo marketing consultant (the audit and the budget)

**Situation.** Amara works alone for six clients. She suspected that messages ate her week but had no figure. She ran the one-week audit from Chapter 2 with six categories. The week logged {t1_tot} minutes, and messages and email were 24% of it, which is {f(m1, 0)} minutes.

**Action.** She followed the rules in Chapters 5 and 14: two message windows, five reply templates, two filters. She repeated the audit 12 weeks later. That week logged {t2_tot} minutes and messages were 15%, or {f(m2, 1)} minutes.

**Arithmetic.** The difference is {f(m1, 0)} minus {f(m2, 1)}, which is {f(m1 - m2, 1)} minutes, or {f(saved_wk, 2)} hours, in the week. Over a 12-week quarter at that rate the figure would be {f(q12, 1)} hours. The calculation assumes the week was typical, which two audit weeks cannot show.

**What she did with the time.** She booked the hours into two 90-minute outreach blocks (Chapter 18). She changed nothing outside the message routine that quarter, in line with the one-change rule from Chapter 10.

**What the case does not show.** It does not show that outreach brought clients, and it does not show that the change will last. It shows how to put the measured hours in a form you can plan with.

## Case 2: Jonas and Lee, a two-person product studio (meetings and delegation)

**Situation.** Jonas and Lee met for 60 minutes each weekday morning, a stand-up that had grown into a work session. That is 2 people times 60 minutes times 5 days, or {before} person-minutes (10 hours) a week.

**Action.** They applied the meeting-or-message test (Chapter 13). They kept a 30-minute stand-up on four days and replaced the fifth with one 60-minute planning meeting with a written agenda and minutes. The new week is 2 x 30 x 4 plus 2 x 60 x 1, which is {after} person-minutes.

**Arithmetic.** {before} minus {after} is {before - after} person-minutes, or {f(saved_b, 0)} hours a week, {f(pct_b, 0)}% of the earlier meeting time. They also delegated the monthly stock count to a part-time helper using the brief and authority levels of Chapter 17, starting at level 1.

**What the case does not show.** The meeting time fell. Whether the work improved is a different question, and they chose to track missed deadlines for a quarter rather than assume it.

## Case 3: Sasha, a freelance writer (research and verification)

**Situation.** Sasha writes market briefs for small firms. Using the claim log from Chapter 16, she logged every factual claim in a 3,000-word draft. There were {claims}.

**Action.** She checked each one against its original source. Nine were confirmed, three were confirmed only in part (the source gave a narrower figure than the draft), and two could not be found at all.

**Arithmetic.** The confirmed share was {conf} of {claims}, or {f(pc, 1)}%. She corrected the three partial claims to match their sources and removed the two she could not find. Separately, she tested a summarising prompt on six numbers she knew; two came back wrong, a {f(ai_err, 1)}% error rate on that small test. She kept the prompt, and added the rule that every number in a summary is checked in the original before it enters a draft.

**What the case does not show.** Six numbers is far too small a test to describe how the tool will behave on other documents. It shows why the check step exists.

## Case 4: Omar, who started everything at once (a first attempt that failed)

**Situation.** Omar started the 90-day plan from Chapter 10 on a Monday. In the first two weeks he set up a capture inbox, a task app, a decision journal, a weekly review, a scorecard and four AI prompts. He recorded triage on {d1} of {d1t} working days over the first 10 weeks, a rate of {f(r1, 0)}%, below the book's suggested 80% mark.

**Review.** At the first monthly review he counted what he had set up and compared it to what he used. He used the inbox and nothing else regularly. The review gave him a single change for the next month: drop everything but the inbox and the daily triage.

**Action.** For 20 working days he ran only that. He recorded triage on {d2} of {d2t} days, {f(r2, 0)}%. He then added one more element, the focus block, and kept the rest off the list until the next review.

**Arithmetic.** {d1} of {d1t} is {f(r1, 0)}%; {d2} of {d2t} is {f(r2, 0)}%. All numbers are fictional. The point is that the book's own rule, one change at a time, is the rule that rescued the plan.

## Reading across the cases

| Case | Method used | Measure | Limit |
|---|---|---|---|
| 1. Amara | Audit and message rules | Minutes per week | Two weeks only |
| 2. Jonas and Lee | Meeting test, delegation brief | Person-minutes per week | Output not measured |
| 3. Sasha | Claim log, number check | Share confirmed | Tiny AI test |
| 4. Omar | One change at a time | Triage rate | Self-recorded |

None of these measures is an outcome in money or satisfaction. They are process measures you control. Add an outcome measure only when you can collect it without distorting the work.

**Prompt (untested in this environment):**

```
{SAFE}
Here are my two audits, with categories and minutes for each: [paste]. Return a table with the columns: category, first audit minutes, second audit minutes, change in minutes, change in hours. Show the arithmetic and check that each audit's column adds to its stated total. Do not give a reason for any change, and mark any figure you cannot reproduce as NOT IN INPUT.
```

Recalculate two lines with a calculator before using the table.

## Hypothetical example

*A fictional reader ("Esi Boateng") ran Case 1's method on her own log. Her first audit showed 31% for messages. She set one change, a second message window instead of four, and repeated the audit after a month rather than after twelve weeks. Her number moved less than Amara's, and she wrote "month two" in her decision journal rather than drop the change.*

## Checklist

- [ ] I can state my own baseline in minutes, not only in feelings.
- [ ] I choose one change at a time.
- [ ] I state what my measure does not show.
- [ ] I repeat a measurement before I believe a difference.

## Common mistakes

- **Copying a case's numbers as a target.**
- **Starting everything at once.**
- **Calling a process measure an outcome.**
"""
