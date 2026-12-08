from h import *
import math
SLUG = "ch22-exercises-with-answer-keys.md"

def build():
    A = {}   # answers
    # 1 audit shares
    mins = [900, 300, 450, 120, 480, 90]; cats = ["Client work", "Business admin", "Sales and marketing", "Learning", "Messages and email", "Personal"]
    tot = sum(mins); assert tot == 2340
    sh = [f(Dm(m) / tot * 100, 1) for m in mins]; assert sh == ["38.5", "12.8", "19.2", "5.1", "20.5", "3.8"]
    assert sum(Dm(s) for s in sh) == Dm("99.9")      # rounding
    A[1] = f"Total {tot} minutes ({f(Dm(tot)/60,1)} hours). Shares: " + ", ".join(f"{c} {s}%" for c, s in zip(cats, sh)) + ". The rounded shares add to 99.9%, because of rounding, which is acceptable; the unrounded shares add to 100%. Messages (20.5%) are the second-largest category."
    # 2 capacity
    base = 40; fixed = Dm(5) + Dm("2.5") + 2 * Dm("0.25") * 5; rem = base - fixed; buf = rem * Dm("0.25"); pl = rem - buf
    assert (fixed, rem, buf, pl) == (10, 30, Dm("7.5"), Dm("22.5"))
    A[2] = f"Message windows: 2 x 0.25 x 5 = 2.5 hours. Fixed items: 5 + 2.5 + 2.5 = {f(fixed)} hours. Left: 40 - 10 = {f(rem)}. Buffer: 25% of {f(rem)} = {f(buf)}. Plannable: {f(pl)} hours."
    # 3 ratio
    est = [3, 5, 2, 8]; act = [4, 6, 3, 11]; ratio = Dm(sum(act)) / sum(est); assert (sum(est), sum(act)) == (18, 24)
    r2 = q(ratio, 2); assert r2 == Dm("1.33"); adj = q(Dm(6) * r2, 1); assert adj == Dm("8.0")
    A[3] = f"Totals: estimates {sum(est)}, actuals {sum(act)}. Ratio = {sum(act)} / {sum(est)} = {r2} (two places). A 6-hour estimate becomes 6 x {r2} = {f(Dm(6)*r2, 2)}, or {f(adj)} hours."
    # 4 fit
    adjs = [Dm("4.0"), Dm("5.5"), Dm("3.0"), Dm("2.5"), Dm("3.5")]; plannable = Dm("14.0"); cum = Dm(0); dec = []
    for a in adjs:
        if cum + a <= plannable: cum += a; dec.append(("commit", cum))
        else: dec.append(("defer", None))
    assert [d[0] for d in dec] == ["commit", "commit", "commit", "defer", "defer"] and cum == Dm("12.5")
    # strict order: after 12.5, 2.5 would make 15.0 > 14.0 -> defer; 3.5 -> defer
    A[4] = "Running totals: 4.0, 9.5, 12.5. The fourth task would make 15.0 (over 14.0) and the fifth would make 16.0, so both are deferred, even though a smaller task could fit if you skipped ahead: the rule is to commit in priority order. Spare hours: 1.5."
    assert Dm("14.0") - cum == Dm("1.5") and cum + Dm("2.5") == 15 and cum + Dm("3.5") == 16
    # 5 + 6 scoring
    T = [("Reply to a client", 3, 4, 3, 1), ("Plan the autumn offer", 5, 2, 2, 2), ("File the receipts", 2, 3, 3, 2)]
    def sc(t, w): return Dm(w[0] * t[1] + w[1] * t[2] + w[2] * t[3]) / t[4]
    a = {t[0]: sc(t, (3, 2, 1)) for t in T}; b = {t[0]: sc(t, (1, 3, 1)) for t in T}
    assert a == {"Reply to a client": 20, "Plan the autumn offer": Dm("10.5"), "File the receipts": Dm("7.5")}
    assert b == {"Reply to a client": 18, "Plan the autumn offer": Dm("6.5"), "File the receipts": Dm("7.0")}
    A[5] = "(3 x V + 2 x U + R) / E: Reply to a client = (9+8+3)/1 = 20.0; Plan the autumn offer = (15+4+2)/2 = 10.5; File the receipts = (6+6+3)/2 = 7.5. Order: reply, plan, file."
    A[6] = "(V + 3 x U + R) / E: Reply = (3+12+3)/1 = 18.0; Plan = (5+6+2)/2 = 6.5; File = (2+9+3)/2 = 7.0. Order: reply, file, plan. The last two swap places, so the choice between them needs a human reason, not the score."
    # 7 meeting cost
    ph = Dm(6) * 50 / 60 * 4; assert ph == 20; per = ph / 2; assert per == 10
    A[7] = "6 people x 50 minutes = 300 person-minutes = 5 person-hours a meeting; x 4 = 20 person-hours; / 2 decisions = 10 person-hours per decision. The number is a prompt to test whether the meeting should be shorter or written, not a verdict."
    # 8 queue
    cap = int(Dm(3 * 20) / Dm("1.2")); assert cap == 50; grow = 70 - cap; bl = grow * 5; assert (grow, bl) == (20, 100)
    cap2 = int(Dm(3 * 20) / Dm("0.8")); assert cap2 == 75; sur = cap2 - 70; days = math.ceil(Dm(bl) / sur); assert (sur, days) == (5, 20)
    A[8] = f"(a) Capacity is 3 x 20 / 1.2 = {cap} a day; the backlog grows by {grow} a day, to {bl} after five days. (b) With 0.8 minutes per message capacity is 3 x 20 / 0.8 = {cap2}, a surplus of {sur} a day, and clearing {bl} takes {days} working days."
    # 9 percent
    assert Dm(100 - 80) / 80 * 100 == 25 and Dm(22 - 20) / 20 * 100 == 10
    A[9] = "(a) (100 - 80) / 80 = 25%. (b) 20% to 22% is a rise of 2 percentage points, and a relative rise of 2 / 20 = 10%."
    # 10 reading
    h = Dm(120) / 24 + Dm(60) / 60; assert h == 6; wk = h / 2; assert wk == 3
    A[10] = "Read: 120 / 24 = 5.0 hours. Skim: 60 / 60 = 1.0 hour. Dropped pages cost nothing. Total 6.0 hours; at 2 hours a week that is 3 weeks. Without the sort, 220 pages at 24 an hour would be 9.2 hours (220 / 24 = 9.17)."
    assert q(Dm(220) / 24, 1) == Dm("9.2")
    # 11 calibration
    bands = {70: (10, 6), 90: (5, 4)}
    r70 = Dm(6) / 10 * 100; r90 = Dm(4) / 5 * 100; assert (r70, r90) == (60, 80)
    A[11] = "70% band: 6 of 10 = 60%, a gap of 10 points below the label. 90% band: 4 of 5 = 80%, a gap of 10 points below. Both bands are small samples, so note the pattern and watch it; do not change your confidence on this evidence."
    # 12 delegation
    own, theirs, rate, val = Dm(4), Dm(6), Dm(20), Dm(50); rev = theirs * Dm("0.25"); assert rev == Dm("1.5")
    s1 = own - 1 - rev; n1 = s1 * val - theirs * rate; s2 = own - Dm("0.5") - rev; n2 = s2 * val - theirs * rate
    assert (s1, n1, s2, n2) == (Dm("1.5"), -45, 2, -20)
    be = s2 * val / theirs; assert q(be, 2) == Dm("16.67")
    A[12] = f"Run 1: hours saved 4 - 1 - 1.5 = 1.5; value 75; cost 120; net -45. Run 2: 4 - 0.5 - 1.5 = 2.0; value 100; cost 120; net -20. On these assumptions delegating does not pay in run 2 either: the helper would have to cost {f(be, 2)} an hour or less to break even. The decision may still be right for other reasons (a task you dislike, or a skill you lack), but the numbers do not support it on cost alone."
    # 13 handover
    c = q(Dm(15) / 21 * 100, 1); assert c == Dm("71.4"); A[13] = f"15 / 21 = {f(c,1)}%. Six tasks need a procedure or an explicit 'can wait' note before leave begins."
    # 14 scorecard
    tri = q(Dm(15) / 18 * 100, 1); fd = q(Dm(12) / 18 * 100, 1); mf = q(Dm(40) / 54 * 100, 1)
    assert (tri, fd, mf) == (Dm("83.3"), Dm("66.7"), Dm("74.1"))
    A[14] = f"Triage rate 15 / 18 = {f(tri,1)}%. Focus-day rate 12 / 18 = {f(fd,1)}%. Must-finish: 18 x 3 = 54 possible; 40 / 54 = {f(mf,1)}%. Triage meets the 80% mark and focus days do not."
    # 15 switches
    b0 = [10, 12, 9, 15, 8]; a0 = [7, 8, 6, 9, 8]; assert (sum(b0), sum(a0)) == (54, 38)
    dr = q(Dm(54 - 38) / 54 * 100, 1); assert dr == Dm("29.6"); lost = (54 - 38) * 4; assert lost == 64
    A[15] = f"Before 54, after 38; a fall of 16, or {f(dr,1)}%. At 4 minutes per resumption that is 16 x 4 = 64 minutes in the week. This is a tally of one person, not proof of cause."
    # 16 test record
    e = [0, 2, 1, 0, 3]; assert sum(1 for x in e if x) == 3 and sum(e) == 6 and q(Dm(6) / 5, 1) == Dm("1.2")
    A[16] = "3 of 5 runs had at least one error; 6 errors in total; 1.2 errors per run. The check found them all, which shows the check works; it does not show the next run will be clean."
    # 17 budget
    T17 = [45, 15, 20, 5, 12, 3]; assert sum(T17) == 100; m17 = [int(Dm(t) * 2000 / 100) for t in T17]; assert m17 == [900, 300, 400, 100, 240, 60] and sum(m17) == 2000
    assert Dm(900) / 90 == 10
    A[17] = "Minutes: 900, 300, 400, 100, 240, 60 (total 2,000). Client work is 900 / 90 = 10 blocks, or 2 a day."
    # 19 percent claim
    assert Dm(500 - 200) / 200 * 100 == 150
    A[19] = "(a) (500 - 200) / 200 = 150%. (b) Ask: 200 and 500 of what, over which period, from which source? A 150% rise from 2 to 5 sales is a different statement from 200 to 500."
    assert Dm(5 - 2) / 2 * 100 == 150
    ex = {
     1: f"A log shows these minutes: {', '.join(f'{c} {m}' for c, m in zip(cats, mins))}. Find the total and each share to one decimal place. Do the rounded shares add to 100? Why or why not?",
     2: "A person works 5 days of 8 scheduled hours. Meetings take 5 hours, admin 2.5 hours, and there are two 15-minute message windows a day. The buffer is 25% of what remains after the fixed items. How many hours are plannable?",
     3: "Four finished tasks had estimates of 3, 5, 2 and 8 hours, and actuals of 4, 6, 3 and 11. What is the ratio, to two decimal places? What is the corrected value of a new 6-hour estimate?",
     4: "Plannable hours are 14.0. Corrected task hours, in priority order, are 4.0, 5.5, 3.0, 2.5 and 3.5. Which tasks are committed, and how many hours are spare?",
     5: "Score three tasks with (3 x V + 2 x U + R) / E. Reply to a client: V 3, U 4, R 3, E 1. Plan the autumn offer: V 5, U 2, R 2, E 2. File the receipts: V 2, U 3, R 3, E 2. Give the order.",
     6: "Score the same three tasks with (V + 3 x U + R) / E. What changes from Exercise 5, and what should you do about it?",
     7: "A weekly 50-minute meeting has 6 attendees and ran for 4 weeks. It produced 2 recorded decisions. How many person-hours did it use, and how many per decision?",
     8: "70 messages arrive a day. You handle them in three 20-minute windows at 1.2 minutes each. (a) How fast does the backlog grow, and what is it after five days? (b) If templates cut handling to 0.8 minutes, how many working days to clear that backlog?",
     9: "(a) A figure rises from 80 to 100. What is the percentage rise? (b) A share rises from 20% to 22%. State the rise in percentage points and as a relative percentage.",
     10: "A reading queue has 120 pages to read in full at 24 pages an hour, 60 pages to skim at 60 an hour and 40 pages to drop. How many hours, and how many weeks at 2 hours a week? How many hours if all 220 pages were read in full?",
     11: "Ten entries stated 70% confidence and 6 came true. Five stated 90% and 4 came true. Give the rate and the gap for each band, and say what you would do with the result.",
     12: "You value your hour at 50 and a helper costs 20 an hour. The task takes you 4 hours and the helper 6. The first brief takes 1 hour and later ones 0.5. Review takes 25% of the helper's time. Work out the net in runs 1 and 2, and the break-even helper rate for run 2.",
     13: "An owner has 21 recurring tasks and written procedures for 15. What is the coverage, and what should happen before leave?",
     14: "In 18 working days, triage happened on 15, a focus block was recorded on 12, and 40 must-finish items were completed (three possible a day). Give the three rates. Which meet the 80% mark?",
     15: "Daily switch tallies were 10, 12, 9, 15 and 8 before a change, and 7, 8, 6, 9 and 8 after. Give the totals, the percentage fall, and the minutes at 4 minutes per resumption. What does the result not show?",
     16: "A prompt was run five times, with 0, 2, 1, 0 and 3 errors found by your check. How many runs had an error, how many errors in all, and how many per run? What can you conclude?",
     17: "A week of 2,000 logged minutes has target shares of 45, 15, 20, 5, 12 and 3 percent. Give the minutes, and the number of 90-minute blocks for the 45% category.",
     18: "Name the data class (green, amber or red) for each of these, and say whether to paste it: (a) a paragraph you invented; (b) a client's invoice with their account number; (c) your own draft price list; (d) the text of a public web page; (e) a spreadsheet of staff names and salaries.",
     19: "A blog says 'sales grew 150%'. (a) If the earlier figure was 200, what is the later one? (b) Which two questions should you ask before repeating it?",
     20: "A tool's summary says a supplier agreed to deliver 'by the end of the month for 500 units'. Your original says 'we hope to deliver around month end; quantity to be confirmed'. List what is wrong, and say what you do next.",
    }
    A[18] = "(a) Green: paste is fine after you have read the tool's terms. (b) Red: do not paste; use a synthetic copy with the same layout. (c) Amber: paste only what the task needs, after checking the tool's data settings. (d) Green: public text, but the claims in it still need checking. (e) Red: personal data about other people; do not paste."
    A[20] = "Three differences: 'hope to' became 'agreed'; 'around month end' became 'by the end of the month'; 'quantity to be confirmed' became '500 units'. The summary turned a hope into a commitment. Do not use the summary. Quote the original in your own notes, ask the supplier to confirm date and quantity in writing, and record the confirmed terms."
    out = []
    for i in range(1, 21):
        out.append(f"**Exercise {i}.** {ex[i]}\n")
    ans = []
    for i in range(1, 21):
        ans.append(f"**Answer {i}.** {A[i]}\n")
    return f"""# Chapter 22: Exercises with Answer Keys

These twenty exercises let you practise the methods in Chapters 11 to 21. Try each on paper before you read the answer. All figures are fictional and every answer was recalculated and checked. Where an exercise has a judgement in it, the answer key explains the reasoning and does not give the only possible answer.

## Exercises

{chr(10).join(out)}
## Answer key

{chr(10).join(ans)}
## How to use this chapter

Do the exercises in order across a week, three or four a day. If an answer differs from yours, find the line where the two diverge. Most differences are a rounding choice or a misread number. If you find that the method itself is unclear, return to the chapter named in the exercise's topic and read its worked example again.

## Checklist

- [ ] I attempted every exercise before reading its answer.
- [ ] I found the line where my answer diverged.
- [ ] I repeated one exercise with my own numbers.

## Common mistakes

- **Reading the answer before trying the exercise.**
- **Treating a rounding difference as an error of method.**
- **Skipping the judgement exercises because they have no single number.**
"""
