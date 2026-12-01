# Chapter 14: Measuring AI ROI

Return on investment (ROI) from AI means the net benefit compared with the cost, over a period you have defined. Many small businesses either assume AI pays off or stop using it after one bad week. Neither is a measurement. This chapter gives a simple method you can run with a spreadsheet and a timer.

## Step 1: Define the cost

Include all of these, in your currency:

- Subscription or seat fees (monthly equivalent)
- Usage or credit charges
- Setup time (hours × your hourly cost)
- Training time
- Checking time for AI output (this is often the largest and most forgotten cost)
- Tax on the subscription, where applicable

## Step 2: Define the benefit

Benefits must be measurable. Use one of:

- Hours saved per week (baseline minus new time, net of checking time)
- Fewer errors (count per month, before and after)
- Faster response (median minutes, before and after)
- Revenue change that you can attribute to a specific change (be cautious; many factors change at once)

## Step 3: Measure a baseline

Measure the current process for at least two weeks before you change anything. Use the same definitions afterwards. Keep a log: date, task, start time, end time, errors, who did it.

## Step 4: Run the test for a fixed period

Six to eight weeks is a common minimum for a process that happens weekly. Shorter tests can mislead, especially for sales, where a slow month is normal. Do not change the prompt, tool and process all at once; you will not know what caused the change.

## The ROI worksheet

| Item | Before | After | Notes |
|---|---|---|---|
| Hours per week on the task | | | From timed log |
| Checking time per week | 0 | | Include review time |
| Net hours saved per week | | | Before − (after + checking) |
| Value of an hour (your cost) | | | Your own figure |
| Weekly value of time saved | | | Net hours × value |
| Monthly tool cost | | | Include tax if applicable |
| Error count per month | | | Same definition both periods |
| Errors cost (your estimate, with basis) | | | Keep the basis written |

**Monthly net benefit** (in currency) = (weekly value of time saved × 4.33) − monthly tool cost − other monthly costs.

**ROI ratio** (a number without units) = net benefit over the same period ÷ total cost over that period. Report the two separately: the net benefit is money, the ROI ratio is a ratio.

*Example arithmetic (hypothetical, in no currency):* if net hours saved are 5 per week, the hour value is 20, and the tool costs 40 per month, then weekly value = 100; monthly value ≈ 100 × 4.33 = 433; net = 433 − 40 = 393. The result is only as reliable as the timed log behind the 5 hours.

## The decision rule

- **Continue** when net benefit is positive for two consecutive measurement periods and error count has not risen.
- **Revise** when time is saved but errors rose, or when the benefit depends on unpaid checking.
- **Stop** when net benefit is negative after the test period with a clean measurement.

## Prompt: Analyse your log (use with your own data)

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my weekly time log for [task], before and after AI use (CSV below).
1. Calculate the average minutes per week for each period. Show the arithmetic.
2. Calculate the net saving after checking time.
3. State whether the sample (number of weeks) is enough to draw a conclusion, and why.
Do not extrapolate beyond the data.
[paste CSV]
```

Recompute the averages yourself. Also ask whether the difference could be normal week-to-week variation.

## Hypothetical example

*A hypothetical printing shop logged email-quote preparation for six weeks before and six weeks after using a drafting prompt. The average fell from 210 to 130 minutes per week, but checking time was 35 minutes, so the net saving was 45 minutes a week. The shop's monthly tool cost was small compared with that saving, so it continued and measured error counts for another six weeks. All figures are hypothetical.*

## Checklist

- [ ] Total cost includes checking time.
- [ ] Baseline was measured before the change.
- [ ] Measurement period is fixed in advance.
- [ ] Benefits use the same definitions before and after.
- [ ] A continue, revise or stop decision is written with the date.

## Common mistakes

- **Counting only subscription cost.**
- **Measuring for a single week.**
- **Attributing sales changes to AI** without a comparison group or other controls.
