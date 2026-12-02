# Chapter 21: Measuring Value

Automation is worth doing when it saves time, reduces errors or makes the business faster for customers, at a cost that is lower than those gains. The only way to know is to measure before and after. This chapter sets out a small set of measures, a worked comparison, and how to report results honestly, including when they are mixed.

## The measures

| Measure | How to record it | Before | After |
|---|---|---|---|
| Time spent | Minutes per occurrence × occurrences, from a short log | Manual handling | Exceptions, approvals and checks |
| Error rate | Errors found ÷ items handled | From a sample check | From the log and complaints |
| Response time | Time from input to output | From records or a sample | From the log |
| Running cost | Platform and app costs per month (Chapter 8) | Zero or existing tools | Current plan at current volume |

Measure the "before" figures for one or two weeks before go-live (Chapter 1). Measure the "after" figures for at least a month after the automation has settled, because the first weeks include extra checking.

## A worked comparison

*Hypothetical example.* For an invoice-reminder automation with an approval point:

| Measure | Before | After |
|---|---|---|
| Invoices needing reminders per month | 60 | 60 |
| Minutes per reminder | 6 (find invoice, write, send) | 1.5 (review and approve the draft) |
| Total minutes | 60 × 6 = 360 | 60 × 1.5 = 90, plus 30 for checks and exceptions = 120 |
| Reminders sent late (more than 3 days after due) | 18 of 60 | 2 of 60 |
| Running cost per month | 0 | Within the existing plan |

Time saved is 360 − 120 = 240 minutes, or 4 hours a month. Late reminders fell from 30 percent (18 ÷ 60) to about 3 percent (2 ÷ 60). Whether payments arrived sooner is a separate question, and needs its own measure from payment dates over several months; the reminder data does not show it.

## Reporting honestly

- State the period, the volume and how each figure was measured.
- Separate what the data shows from what you expect it to show.
- Include the time spent on checks and exceptions; leaving it out overstates the saving.
- Note other changes in the same period, such as a quiet season or a new staff member, that could explain part of the difference.

## When results are mixed

An automation may save time and raise errors, or cost more than it saves and still reduce late responses. Record the trade-off and decide at the portfolio review (Chapter 10) with the owner's priorities in view. Possible decisions include improving the automation, narrowing its scope to the cases it handles well, or retiring it.

## Hypothetical example

*A hypothetical recruitment agency measured its candidate-intake automation after two months. Handling time fell by about a third, but the error rate in candidate records rose, because the AI step mislabelled some job categories. Rather than reporting only the time saved, the owner recorded both results, added validation against the agency's category list, and measured again the following month. The details are invented for illustration.*

## Checklist

- [ ] Baseline figures were measured before go-live.
- [ ] After figures cover at least a month after settling.
- [ ] Checking and exception time is included.
- [ ] Reports separate what the data shows from expectations.
- [ ] Mixed results are recorded and decided at the review.

## Common mistakes

- **Claiming savings without a baseline.**
- **Leaving out checking time.**
- **Assuming one improvement causes another without measuring it.**
