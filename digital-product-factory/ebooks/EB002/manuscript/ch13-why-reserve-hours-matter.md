# Chapter 13: Why Reserve Hours Matter

Chapter 4 told you to plan about 70% of your sellable hours and keep the rest as a reserve. That figure is a working rule, not a law. This chapter shows why a reserve is needed at all, using two small pieces of arithmetic from queueing theory, the study of waiting lines. They do not predict your week. They show the shape of the problem, so that you can judge the rule against your own records instead of taking it on trust.

## Work waits when you are nearly full

Imagine requests arriving at random and you handling them one at a time. If you are booked for half your time, a new request often finds you free. If you are booked for nearly all your time, a new request usually finds you busy, and it joins a line that is slow to clear.

In the simplest textbook model (one worker, requests arriving at random, job lengths varying at random) the average wait before work starts is the length of one average job multiplied by a factor: the booked share divided by one minus the booked share. At 70% booked the factor is 2.33. At 90% it is 9.

| Share of your time already booked | Average wait as a multiple of one job | Average wait for a 2-hour job (hours) |
|---------------------------------|-------------------------------------|---------------------------------|
| 50% | 1.00 | 2.0 |
| 60% | 1.50 | 3.0 |
| 70% | 2.33 | 4.7 |
| 80% | 4.00 | 8.0 |
| 90% | 9.00 | 18.0 |
| 95% | 19.00 | 38.0 |

*Figures are computed from that formula for a 2-hour average job. They illustrate the shape of the curve. Real work does not follow the model's assumptions exactly.*

**What to take from the table.** The wait does not grow in a straight line. Moving from 50% to 70% booked adds 2.7 hours to the average wait in this example. Moving from 70% to 90% adds 13.3 hours. The last few per cent of your time are the most expensive ones.

**What the table does not show.** It does not prove that 70% is the right figure for you. The model assumes one worker, random arrivals, random job lengths and no priorities. Your work may arrive in batches, have fixed deadlines, or vary less than the model assumes. The correct figure for your business is the one your own weekly review supports (Chapter 4).

## What a reserve looks like in hours

The same arithmetic in hours, for an owner with 22 sellable hours a week:

| Planned share | Planned hours | Reserve hours |
|---------------------------------|---------------------------------|---------------------------------|
| 100% | 22.0 | 0.0 |
| 90% | 19.8 | 2.2 |
| 80% | 17.6 | 4.4 |
| 70% | 15.4 | 6.6 |
| 60% | 13.2 | 8.8 |

At 70% planned, the reserve is 6.6 hours. That is most of one working day in a week, held back for rework, urgent requests and the errors that Chapter 6 teaches you to expect.

## Little's law: how many projects are open at once

A second piece of arithmetic gives a rule for limiting work in progress. For any stable system, the long-term average number of items in the system equals the average arrival rate multiplied by the average time an item stays in the system. This is known as Little's law, and it holds without assumptions about the order of work or the shape of the arrival pattern, provided the averages are stable over the period you measure.

For a solo business the items are projects, the arrival rate is new projects per week, and the time is the weeks a project stays open from agreement to final handover.

**Worked example (fictional).** A designer takes on 0.8 new projects a week and each stays open 3 weeks on average. Average open projects: 0.8 x 3 = 2.4. She has decided that more than 2 open projects at once is too many, because her quality errors rise above that level in her own log. She has two ways to reach a cap of 2:

| Case | New projects per week | Weeks a project stays open | Projects open at once |
|------------------------------------|-------------------------------------|---------------------------------|-------------------------------------|
| Today | 0.80 | 3.0 | 2.4 |
| Cap of 2 by shortening time open | 0.80 | 2.5 | 2.0 |
| Cap of 2 by accepting fewer | 0.67 | 3.0 | 2.0 |

She can shorten the time each project stays open to 2.5 weeks (clearer briefs, quicker feedback rounds) or accept 0.67 new projects a week instead of 0.8. Mixing the two also works. The point is that the cap is not a wish: the three numbers are linked, and changing one forces a change in another.

## Setting a work-in-progress limit

1. Count your open projects at the end of each week for eight weeks.
2. Record, for each project, the date agreed and the date of final handover. The average of the gaps is your time in the system.
3. Count new projects agreed per week. The average is your arrival rate.
4. Compare the product of the last two numbers with your average open count. If they differ a lot, the period was not stable; measure again.
5. Choose a cap, and write it in your capacity limits (Chapter 9).

A waiting list is a legitimate way to enforce a cap. A prospective client who is told "I can start on the 14th" is a better outcome than one who is told yes and receives late work.

## Prompt: Check my planned load against my limits

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My sellable hours this week: [number]. Planned share: [percentage]. Open projects: [number]. Project cap: [number].
Work list (one line each: item, hours estimated, deadline): [paste].
Return a table with columns: planned hours, reserve hours, open projects against the cap, and a YES or NO for each of these two tests: planned hours at or below the planned share, open projects at or below the cap.
Show the arithmetic. If an estimate is missing, write NO ESTIMATE instead of guessing.
```

Check the totals yourself with a calculator. The prompt only organises numbers you supply.

## Worked example

*A fictional bookkeeper ("Rhea Menon") logged eight weeks. She planned 90% of sellable hours in weeks 1 to 4 and 70% in weeks 5 to 8. In the first four weeks she finished 9 of 16 planned priorities; in the second four she finished 13 of 16. Her notes attributed the difference to fewer midweek collapses. Eight weeks and one person are not proof of cause. She kept 70% as her working figure and decided to re-measure after a quarter.*

## Checklist

- [ ] I know my planned share and my reserve in hours.
- [ ] I counted open projects weekly for at least eight weeks.
- [ ] I calculated arrivals multiplied by time open and compared it with my count.
- [ ] I have a written cap on open projects and a response for a new request above the cap.

## Common mistakes

- **Reading the queue table as a forecast.** It shows a pattern, not your future.
- **Cutting the reserve in a busy month.** That is when waiting grows fastest.
- **Setting a cap with no way to enforce it.** Decide what you will say to a new client first.
