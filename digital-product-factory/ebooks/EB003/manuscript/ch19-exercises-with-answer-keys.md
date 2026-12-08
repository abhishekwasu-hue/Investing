# Chapter 19: Exercises with Answer Keys

Fourteen exercises that use the methods of Chapters 11 to 18. Do each by hand first. All figures are invented, and every answer was computed and checked by script before it was written here. Where an answer is a judgement, the key gives a reasonable answer, not the only one.

## The exercises

**1. Choose waves.** Using the rule in Chapter 11, give the hours a month, the risk and the verdict for four workflows. (A) 10 runs a month, 12 manual minutes each, error cost 2, data tier 2. (B) 6 runs, 40 minutes, error cost 3, tier 3. (C) 30 runs, 6 minutes, error cost 1, tier 1. (D) 3 runs, 20 minutes, error cost 1, tier 1.

**2. Apply a pass rule.** The rule is no critical failure and at least 18 passes of 20. A workflow passes 19 of 20, and the one failure is an invented refund window. Is it ready?

**3. Read a clean run.** A workflow passes 30 of 30 test cases. What failure rate can you still not rule out, using the method of Chapter 12 (95%, exact)?

**4. Hours saved.** A task takes 22 minutes by hand on average and 14 minutes with AI, check included. It runs 30 times a month. How many hours a month are saved?

**5. Net benefit.** With the hours from exercise 4, an hour valued at 18 CU and a tool cost of 45 CU a month, what is the net benefit a month? How many hours a month cover the tool cost?

**6. Chain arithmetic.** Five steps, each correct 92% of the time. What is the chance the final output is correct with no checks? Now a person checks each step and catches 75% of errors: what is it?

**7. Redact.** Redact this invented message for workflow 34 and write the placeholder table: "Dear shop, I am Dev Mehta, flat 9, Rose Court. My card ending 4417 was charged twice for order 7710. Call me on 555-0100-2299."

**8. Tie out receipts.** Find the row that does not tie, and give the corrected total and the stated total.

| Row | Net | Tax | Stated total |
|---------:|---------------:|-------------:|----------------------------:|
| 1 | 100.00 | 18.00 | 118.00 |
| 2 | 250.00 | 45.00 | 295.00 |
| 3 | 80.00 | 14.40 | 94.40 |
| 4 | 60.00 | 10.80 | 71.80 |
| 5 | 40.00 | 7.20 | 47.20 |

**9. Reorder point.** Usage is 12 units a day, the supplier takes 9 days and safety stock is 30 units. What is the reorder point?

**10. Drift.** A workflow passed 18 of 20 at its last test. After a tool update it passes 15 of 20. The rule: pause if passes drop by 2 or more, or any critical failure appears. What happens?

**11. Seeded errors.** Five known errors were planted among 20 outputs; the checker found four. What is the detection rate? The team's target is 90%. What next?

**12. Calendar clash.** Events on one day are below. Find the overlaps, the sum of durations and the time actually spent in meetings.

| Event | Start | End |
|-----------------------:|------------------------|----------------------|
| 1 | 09:00 | 10:00 |
| 2 | 09:30 | 10:30 |
| 3 | 11:00 | 12:00 |
| 4 | 11:45 | 12:15 |
| 5 | 14:00 | 15:00 |

**13. Judgement.** A colleague says: "20 clean test runs prove the workflow is safe." Reply in three sentences.

**14. Two versions.** Prompt A passed 15 of 20 cases and prompt B passed 16 of 20 on the same cases. B passed 3 cases that A failed, and A passed 2 that B failed. Which prompt do you keep?

## Answer key

1. A: 2.00 h, risk 4, Wave 2; B: 4.00 h, risk 6, Wave 3; C: 3.00 h, risk 2, Wave 1; D: 1.00 h, risk 2, Not now.

2. No. One critical failure fails the rule, however high the pass rate. Fix the prompt or the source and re-test on new cases.

3. About 9.5% (the quick 3 / 30 estimate gives 10%). Thirty clean results cannot rule out a failure rate of that size, so the check on each real output stays.

4. 30 x (22 - 14) / 60 = 4.0 hours a month.

5. Value 4 x 18 = 72 CU; net 72 - 45 = 27 CU a month. Break-even hours: 45 / 18 = 2.5 hours a month.

6. Without checks: 0.92 to the power 5 = 65.9%. With checks: the surviving error per step is 8% x 25% = 2%, so 0.98 to the power 5 = 90.4%.

7. Example: "Dear shop, I am [PERSON_1], [ADDRESS_1]. My card ending [CARD_1] was charged twice for order [ORDER_1]. Call me on [PHONE_1]." The table maps each placeholder to its real value, kept only by you. A pattern search for long digit runs should return nothing, and a read-through must confirm no name or address remains.

8. Row 4: net 60.00 + tax 10.80 = 70.80, but the stated total is 71.80. The stated totals add to 626.40; the corrected total is 625.40. The net column sums to 530.00 and the tax column to 95.40, and 530.00 + 95.40 = 625.40.

9. 12 x 9 + 30 = 138 units. (Reorder point = usage during the supplier's lead time + safety stock; see Chapter 6.)

10. Passes fell by 3, which is at least 2, so the workflow is paused, outputs go back to manual handling, the five failed cases are read for a pattern, and the register and the failure log are updated before it restarts.

11. 4 / 5 = 80%, below the 90% target. Change the check (shorter batches, source and output side by side, a checklist of what to confirm) and run a new trial. Five planted errors is a small trial.

12. Overlaps: event 1 and 2 overlap by 30 minutes; events 3 and 4 by 15 minutes. Sum of durations: 270 minutes (4.5 hours). Time actually in meetings: 225 minutes (3.75 hours), because the overlapping periods count once. A summary that adds the durations overstates the time by 45 minutes. Any clash is confirmed by hand before anything is moved.

13. Twenty clean results lower the worry but cannot show zero failures: they are compatible with a failure rate near 14%. The check on live outputs and the monthly spot check stay. The workflow is also only tested on the cases you chose, so add new cases when the inputs change.

14. The versions differ on 5 cases: B better on 3, A better on 2. That is a one-case difference in pass count and a thin basis. Either may be kept; record that the evidence is small, run a fresh 20 cases, and prefer the one whose failures are not critical.
