# Chapter 20: A Worked 90-Day Cycle

Chapter 10 gave the phases and exit checks. This chapter runs the whole cycle once, from a blank page to a written decision, using the fictional Fernbank Print Studio and invented data. It shows what the records look like at each exit check, how the keep, change or stop rule is applied, and what the next cycle's single test becomes. Nothing here reports a result that any real business achieved. The point is the order of the steps and the habit of writing the rule before the data arrives.

## Phase 1, weeks 1 to 2: write the rules first

By the end of week 2, Fernbank's owner has these on paper.

- **Audience:** gift buyers (Chapter 11), the highest of three scored candidates, with the note that the lead disappears if margin is weighted far above other criteria.
- **Offer:** a five-field statement. The next step is "request a quote".
- **Channel:** a mailing list as primary, a small set of social posts as secondary.
- **Cadence:** alternating guide and email, from the capacity plan in Chapter 12: 4.8 production hours a week.
- **Measures:** weekly visits, enquiries, quotes sent and quotes accepted, with the denominators written (Chapter 13).
- **Decision rule, written now:** keep the primary channel if, over the last four weeks of the cycle, the average of accepted quotes per week is at least 4.0 and at least 80 percent of the planned pieces in phases 2 and 3 were published. If accepted quotes fall below 4.0 but enquiries hold, change the reply step first. If both fall below the threshold after two changes, stop.
- **Test card for phase 3:** to be written at the end of phase 2, with the sample-size table from Chapter 14 beside it.

The threshold of 4.0 is Fernbank's own choice, set from a break-even calculation (Chapter 13) and a wish for margin. It is not a standard for any business. The exit check for phase 1 is that every field is filled and every definition is written.

## Phases 2 and 3: the weekly record

The log below is the twelve-week record. Weeks 1 and 2 are the baseline, before any new content was published. Planned and published counts show the cadence. The other columns are the weekly counts defined in Chapter 13.

{{cyc_weekly}}

Two weeks missed a piece: week 6 and week 11. The cause column in the log said "waiting for photos from a supplier" and "approver away". Neither was a failure of effort. Both point to a process fix: ask suppliers for photos earlier, and name a second approver.

{{cyc_cad}}

Phase 2 (weeks 3 to 6) published 7 of 8 planned pieces, phase 3 (weeks 7 to 10) 8 of 8, and phase 4 (weeks 11 to 12) 3 of 4. Across phases 2 and 3 together that is 15 of 16, or {{cad23}}. The exit check for phase 2, 80 percent of the cadence with every claim in the register, was met on the cadence. The register part of the check is a separate, human check: the monthly audit from Chapter 18.

## The test in phase 3

At the start of phase 3, the owner chose a test at the step with the highest rate, because Chapter 14's table showed that a test of the visit-to-enquiry rate was out of reach for her volume. She tested the reply to an enquiry: template reply against a same-day phone call, assigned alternately by order of arrival. After 30 enquiries in each group the record was:

{{exp_reply}}

The 16.7-point gap looks large, but with 30 per group the exact test gives a p-value of {{fisher}}: the gap could easily be chance. The result in the log is "unclear at 30 per version". The owner kept both, because the call costs her time, and wrote that to detect a rise from 18.4 to 30 percent she needs about {{n_reply}} enquiries per version. At her enquiry volume that is about {{weeks_reply}} weeks, so the next cycle will continue the same test instead of starting a new one.

## Phase 4: the numbers and the decision

At the end of week 12 she compared the first four weeks with the last four.

{{cyc_meas}}

Her rule, written in week 2, had two parts. The average of accepted quotes in weeks 9 to 12 was 6.0 a week against a threshold of 4.0, and cadence in phases 2 and 3 was {{cad23}} against 80 percent. Both were met, so the rule says **keep** the primary channel. She wrote the decision in the log before reading any explanation of why it happened.

The costs for the whole cycle came to this.

{{cyc_econ}}

Over twelve weeks, 54 accepted quotes at a contribution of 81 each give {{contrib12}}; after marketing cost of {{cost12}}, {{ret12}} remains, and the marketing cost per accepted quote is {{cpa12}}. These figures count only the sales that came through quotes. They leave out repeat orders, referrals and the value of the list, and they do not prove that the marketing caused the rise: weeks 3 and 4 already overlap the start of publishing, and other things changed (a seasonal gift period, a new supplier) that the log also records. The decision rule worked because it was written first, not because it proves cause.

## The decision note

One page, written the same day.

| Item | Entry |
|------------------------------|----------------------------------------------------|
| Decision | Keep the mailing list as primary channel |
| Rule used | Accepted quotes per week at least 4.0 over weeks 9 to 12; 80 percent cadence in phases 2 and 3 |
| Result | 6.0 a week; 93.8 percent cadence |
| What we do not conclude | That the content caused the rise; the reason is not established |
| Changes to cards | Delivery cut-off added to offer statement; "elevate" added to words we avoid |
| Next cycle: one test | Continue the reply test to {{n_reply}} enquiries per version |
| Fixes to the process | Ask suppliers for photos earlier; name a second approver |
| Review date | Day 90 of the next cycle |

## Prompt: Turn the log into a decision-note draft

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my 12-week log: [paste table]. Here is my decision rule, written before the cycle: [paste]. Return a draft decision note as labelled sections: Decision rule, Result (with arithmetic), Cadence share, What we do not conclude, Open questions for the owner. Show every calculation. Do not recommend a decision; only report what the rule says. Check that every number in the note appears in the log, and mark any that does not as NOT IN INPUT.
```

Recompute the weekly average yourself. The tool reports what the rule says; you decide.

## Worked example: a cycle where the rule said change

A hypothetical translation freelancer ran the same twelve weeks. Her enquiry rate held, but accepted quotes stayed below her threshold. Her rule, written first, said to change the reply step before changing the channel. She rewrote her quote template, then added a phone call offer. After four more weeks her accepted quotes were still below the threshold, and she decided to stop that channel and run the next cycle on a different one. The written rule made the unwelcome decision easier to take and easier to explain.

## Checklist

- [ ] The decision rule was written before the first publication.
- [ ] Every exit check was recorded with its evidence.
- [ ] The test result is recorded with its volume and called unclear when it is.
- [ ] The decision note says what is not concluded.
- [ ] The next cycle's single test is planned before this cycle ends.

## Common mistakes

- **Writing the threshold after you see the data.**
- **Reading an overlapping period as a clean before and after.**
- **Starting a new test before the old one has reached its volume.**
