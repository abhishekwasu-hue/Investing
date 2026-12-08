# Chapter 12: Response Times and Workload, Worked Out

Chapter 6 says: measure for two weeks, publish a standard you met at least 80% of the time, and report the median. This chapter shows how to do that arithmetic on a real log, where the traps are, and how to check that the team has the capacity to keep the standard it publishes. All case data below is invented.

## Step 1: decide what the clock counts

Before any number is calculated, write the clock rules. A standard is only meaningful if everyone counts the same way. A sample set of rules, which you should replace with your own:

- **Working hours only.** The example business is open Monday to Friday, 09:00 to 17:00. Time outside those hours does not count.
- **Start.** The clock starts when the enquiry arrives, or at opening time if it arrives outside hours.
- **Acknowledgement stops the acknowledgement clock.** The first reply that confirms receipt.
- **Answer stops the answer clock.** The first reply that substantively answers the question, as Appendix A also records.
- **Waiting on the customer pauses the clock.** Chapter 15 shows how.

Calendar hours are the trap. Case S05 below arrived on Thursday 8 October at 15:50 and was answered on Monday 12 October at 10:30. That is 90.7 calendar hours, but only 10.67 working hours, because the weekend and the overnight closures are not counted. Reporting calendar hours would call a one-working-day case "four days late".

## Step 2: log every case with times

The log needs three timestamps per case: received, acknowledged, answered. Fourteen cases from two fictional weeks (5 to 14 October 2026):

| Case | Tier | Received | Ack. hours | Answer hours | Standard | Within |
|---------|-----------|----------------|------------:|-------------:|--------------:|------------|
| S01 | Standard | 05 Oct 09:40 | 0.58 | 5.83 | 24 | yes |
| S02 | Standard | 05 Oct 14:05 | 1.92 | 4.92 | 24 | yes |
| S03 | Standard | 06 Oct 16:30 | 0.83 | 13.67 | 24 | yes |
| S04 | Standard | 07 Oct 11:00 | 0.67 | 5.75 | 24 | yes |
| S05 | Standard | 08 Oct 15:50 | 1.33 | 10.67 | 24 | yes |
| S06 | Standard | 09 Oct 10:20 | 1.67 | 6.00 | 24 | yes |
| S07 | Standard | 12 Oct 09:30 | 0.50 | 8.25 | 24 | yes |
| S08 | Standard | 12 Oct 13:00 | 0.83 | 15.00 | 24 | yes |
| S09 | Standard | 13 Oct 16:15 | 1.25 | 66.75 | 24 | NO |
| S10 | Standard | 14 Oct 10:10 | 0.67 | 7.83 | 24 | yes |
| P01 | Priority | 06 Oct 09:15 | 0.50 | 3.75 | 8 | yes |
| P02 | Priority | 08 Oct 12:30 | 1.50 | 7.50 | 8 | yes |
| P03 | Priority | 13 Oct 15:40 | 1.67 | 7.33 | 8 | yes |
| P04 | Priority | 14 Oct 11:20 | 0.83 | 13.67 | 8 | NO |

Standards used: Standard tier, acknowledge within 8 working hours and answer within 24 (three working days of 8 hours); Priority tier, acknowledge within 4 and answer within 8. These are examples. Chapter 6's tier criteria apply to your own business.

## Step 3: summarise with the right measure

For the ten Standard cases the hours to answer, sorted, are 4.92, 5.75, 5.83, 6.00, 7.83, 8.25, 10.67, 13.67, 15.00, 66.75.

| Measure | Value | Comment |
|---|---|---|
| Mean (average) | 14.47 hours | Pulled up by one long case |
| Median | 8.04 hours | The middle of the sorted list, here the average of the 5th and 6th values |
| Longest case | 66.75 hours | Case S09 |
| Mean without the longest | 8.66 hours | Shows how much one case moved it |
| Median without the longest | 7.83 hours | Barely moves |

The median describes a typical case. The longest case still matters: it is a customer who waited, and the weekly review (Chapter 5) should read it. Report both, but set the standard from a measure that is not driven by one case.

## Step 4: set a standard you can keep

Chapter 6 says to promise what you met at least 80% of the time. One way to find that number is the 80th percentile by nearest rank: sort the cases, find the position 0.8 times the number of cases, round up, and read the value. With ten Standard cases the position is 8, and the value is 13.67 hours. In the baseline, 80% of the Standard cases were answered in 13.67 hours or less.

That gives a defensible starting point, and the owner may round up to a figure customers understand. The example standard of 24 working hours is above 13.67, so the baseline suggests it is achievable. Whether the long case S09 was an exception or a pattern is the question for the weekly review. Do not delete the long case to make the number look better.

## Step 5: measure against the standard

Using the standards above:

| Tier | Cases within the answer standard | Median hours to answer |
|---|---|---|
| Standard | 9 of 10 | 8.04 |
| Priority | 3 of 4 | 7.42 |
| All cases | 12 of 14 (85.7%) | |

Cases outside the standard: S09, P04. The median acknowledgement across all fourteen cases is 0.83 working hours and the longest is 1.92. Fourteen cases is a very small sample, so these figures describe these two weeks and nothing wider. Keep the log running, and the numbers become more stable.

**Check:** recompute one case by hand each week, and check that the log's formulas ignore blank cells. Appendix A shows the spreadsheet method.

## Step 6: check the capacity

A standard that the team cannot staff will fail however well it is written. A simple check uses three numbers: contacts per day, minutes to handle one contact, and the productive minutes one person has in a day.

Fictional example: 32 contacts a day, 9 minutes each, one person with 360 productive minutes of an 8-hour day (the rest is meetings, breaks and other work).

| Case | Contacts a day | Minutes needed | Productive minutes | Load |
|---|---|---|---|---|
| Normal day | 32 | 288 | 360 | 80% |
| Busy day, 36 contacts | 36 | 324 | 360 | 90% |
| Busier, 40 contacts | 40 | 360 | 360 | 100% |

At 40 contacts a day the one person has no slack at all, and any contact that takes longer than average creates a backlog. A design rule used in this book, which you should set yourself, is to plan staffing for a load of about 80% on a normal day. At 40 contacts a day that means 2 people.

A backlog also builds slowly. If 44 contacts arrive each day and the team can handle 40, the difference is 4 a day, which is 20 contacts after a week, or 0.5 of a day of the team's capacity, and it keeps growing while the gap lasts. The queue is invisible until customers complain, so count the open cases at the same time each day.

## Step 7: what to do when the standard is missed

Weekly, list the cases outside the standard and name the cause: arrived outside hours, wrong routing, waiting on information, no approved answer, or too few people. A cause is useful if it leads to one change. If the main cause is capacity, the standard must be relaxed or the capacity raised. Do not ask the team to work faster.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the case list below, produce a table with each case, the tier, and the cause category I gave. Group the cases outside the standard by cause and count them. Do not calculate response times and do not suggest causes; use the cause column as written. Cases: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table, then one line giving the total.
```

The prompt asks for grouping and counting only. Do the time arithmetic in the spreadsheet, where it can be checked.

## Hypothetical example

*A fictional furniture restorer set a 24-hour standard on a guess. After logging for two weeks she found her own median answer time was 5 working hours but one in five answers took over three days, always for enquiries that needed a photo from the customer. She changed the clock rules so that waiting on the customer pauses the clock, and added a request for a photo to the acknowledgement. The standard stayed at 24 hours.*

## Checklist

- [ ] The clock rules are written: working hours, start, stop and pause.
- [ ] Every case has received, acknowledged and answered timestamps.
- [ ] The standard is based on a measured baseline, and the median is reported with the longest case.
- [ ] Capacity has been checked against the number of contacts a day.

## Common mistakes

- **Counting calendar hours** for a business that is closed at night and at weekends.
- **Removing long cases** from the log.
- **Promising a standard without checking capacity.**
