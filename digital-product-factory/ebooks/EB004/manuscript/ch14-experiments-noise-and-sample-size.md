# Chapter 14: Experiments, Noise and Sample Size

Chapter 8 said a test with ten clicks cannot tell you much and asked you to write a minimum volume on the test card. This chapter shows where that number comes from, how large it is for realistic rates, what to do when your budget cannot reach it, and how to run a smaller test at the step in your funnel where small numbers are enough. You need no statistics course: a calculator and the formulas shown are enough, and every figure is reproduced from the same computation. All businesses and numbers are fictional.

## Noise: the same page, two different weeks

Run the same page for two weeks with nothing changed. The enquiry counts will still differ, because people arrive at random. That variation is **noise**. A test result only means something if the difference between versions is larger than the noise you would see anyway.

You can see noise in your own records without any software. Fernbank's eight weekly enquiry rates ran from 4.74 to 5.65 percent, a spread of about 0.9 points between its lowest and highest week. A gap of a few tenths of a point between two versions, measured over one or two weeks, is smaller than the gap between the page's own best and worst weeks.

## A simulation: two identical pages

To make the point, we can simulate two versions of a page that are exactly the same. Each version gets 400 visitors, and each visitor enquires with a 5 percent chance, the same for both. We repeat the comparison 2000 times with a fixed random seed so that the result can be reproduced.

- In 1150 of 2000 runs (57.5%), one version showed at least 20 percent more enquiries than the other (or one version had none while the other had some), even though the pages were identical.
- A standard two-proportion z-test at the 5 percent level called 106 runs (5.3%) significant, which is close to the 5 percent false-alarm rate the method promises.

The first bullet is the lesson. With 400 visitors per version and a 5 percent rate, each version expects 20 enquiries, and a "20 percent better" result is a difference of four enquiries. Such gaps appear by chance more often than not. If you had declared the larger version the winner, you would have been wrong more than half the time. A statistical test protects you from some of that, but only if you decide the sample size before you look.

## How many visitors does a test need?

For comparing two rates, a standard approximation (two-sided test at the 5 percent level, 80 percent power) is

n per version = (1.96 + 0.84)^2 x (p1 x (1 - p1) + p2 x (1 - p2)) / (p1 - p2)^2

where p1 is the current rate and p2 the rate you hope to detect. The exact z-values are 1.960 and 0.842; the table below uses them without rounding. A rule of thumb that is close for these cases is n = 16 x p x (1 - p) / d^2, where p is the average of the two rates and d is their difference. "80 percent power" means: if the real difference is the size you chose, you would see a clear result about four times in five. A simulation of the 5 to 6 percent case with the exact sample size below, run 600 times with a fixed seed, gave a clear result in 477 runs, close to four in five.

| Baseline rate | Relative lift to detect | Target rate | Visitors needed per version (exact formula) | Rule of thumb |
|-------------------------------------|-------------------------------------|------------------------------|-------------------------------------|--------------------------|
| 5% | +10% | 5.5% | 31,231 | 31,837 |
| 5% | +20% | 6.0% | 8,155 | 8,317 |
| 5% | +50% | 7.5% | 1,468 | 1,501 |
| 10% | +10% | 11.0% | 14,749 | 15,037 |
| 10% | +20% | 12.0% | 3,839 | 3,917 |
| 10% | +50% | 15.0% | 683 | 701 |
| 40% | +10% | 44.0% | 2,387 | 2,437 |
| 40% | +20% | 48.0% | 601 | 617 |
| 40% | +50% | 60.0% | 95 | 101 |

Read three lessons from the table.

1. **Small lifts need huge samples.** At a 5 percent baseline, detecting a 10 percent relative lift (5.0 to 5.5 percent) needs 31,231 visitors per version.
2. **Higher base rates need far fewer.** At a 40 percent baseline, detecting a 50 percent relative lift (40 to 60 percent) needs only 95 per version.
3. **The rule of thumb is close.** It is within 10 percent of the exact figure for every row, and slightly high.

These numbers describe the arithmetic of detecting a given difference. They say nothing about what lift is realistic for your business. Choosing "20 percent" is a decision about the smallest difference that would change what you do.

## Can the budget reach it?

Chapter 8's spend cap meets this table here. Fernbank wants to detect a rise from 5 to 6 percent in the visit-to-enquiry rate with a paid test.

| Item | Value |
|-----------------------------------------------------|------------------------------|
| Baseline visit-to-enquiry rate | 5% |
| Lift to detect | +20% relative (5% to 6%) |
| Visitors per version | 8,155 |
| Both versions | 16,310 |
| Assumed cost per visitor (fictional) | 0.60 |
| Spend needed | 9,786 |
| Spend cap | 150 |
| Visitors the cap buys | 250 |
| Share of the needed volume | 1.5% |

The cap of 150 buys about 250 visitors at the assumed cost of 0.60 each. That is 1.5 percent of the 16,310 visitors needed. Running the test would spend the cap and tell the owner almost nothing. This is the outcome Chapter 8 asked you to find before starting, not after.

## Move the test to where the rates are higher



If she cannot wait, she can still run a small trial for learning, not for a verdict. Here is what a 30-enquiry-per-version trial looks like.

| Version | Enquiries | Quotes accepted | Rate |
|------------------------------------|-----------------------------------------|-------------------------------------|-----------------------|
| Template reply | 30 | 6 | 20.0% |
| Same-day call | 30 | 11 | 36.7% |
| Difference (points) |  |  | 16.7 |

The difference is 16.7 points: 11 of 30 against 6 of 30. It looks large. Fisher's exact test, which compares exactly these counts, gives a p-value of 0.25: a difference this big would appear by chance about 25 times in 100 if the two replies were equally good. The correct note in the log is "unclear at this volume; keep collecting", not "the call wins". It is a reason to keep going with the same two versions, not a reason to switch.

## Write the decision rule before the test

A test card (Chapter 8) now has these lines, filled in before the first visitor arrives:

- the step being tested, with its numerator and denominator;
- the smallest difference that would change your action;
- the sample size per version from the table or formula;
- the date or count at which you stop, and nothing earlier;
- what you do if the result is clear for each version, and what you do if it is unclear.

Looking at the running totals is allowed. Acting on them early is the mistake: stopping when one version first looks ahead selects exactly the lucky runs the simulation showed.

## Prompt: Check a test card for hidden problems

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is my test card: [paste]. List every place where: the change is more than one thing, the measure has no numerator and denominator, the sample size is missing or not justified, the stop rule can be changed after the test starts, or the card predicts the result. Return a numbered list with the sentence quoted and one question for me to answer. Do not recalculate my sample size; mark it CHECK BY HAND if it is present.
```

Do the sample-size calculation yourself or with a calculator you trust, and keep the working with the card.

## Worked example: a test that was too small and was kept small on purpose

A hypothetical dog-grooming studio had about 60 bookings a month. The owner wanted to test two booking-page headlines. With that volume she calculated that the test needed far more bookings than she would see in a year. She wrote that the test could not give a verdict, and used the idea differently: she asked the next ten customers which headline version they preferred when shown both and wrote down their words. That is a conversation (Chapter 11), not a test, and she labelled it that way.

## Checklist

- [ ] I have looked at week-to-week variation in my own records.
- [ ] The test card states the smallest difference that would change my action.
- [ ] Sample size per version is written, with the working.
- [ ] The budget can reach it, or the test is moved to a step with a higher rate.
- [ ] The stop rule was written before the test and not changed.

## Common mistakes

- **Declaring a winner from a small gap.**
- **Choosing a lift because it is large enough to detect**, not because it would change your decision.
- **Stopping at the first moment one version leads.**
