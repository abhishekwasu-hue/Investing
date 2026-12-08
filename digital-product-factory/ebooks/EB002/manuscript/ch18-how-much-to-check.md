# Chapter 18: How Much to Check: Sampling and the Cost of Errors

Chapter 6 gave three levels of checking and a rule that a question can be removed from a checklist after it has caught nothing for twenty deliveries. Twenty is a convenient number, not a measured one. This chapter explains what a run of clean checks can and cannot tell you, how to choose a sampling rate by comparing hours, and how to sample at fixed intervals without bias.

## What a clean run proves

Suppose you check n deliveries and find no errors. Does that mean your error rate is zero? No. Even if the true rate were 5%, a run of clean checks is possible.

The statistical "rule of three" gives a rough upper limit. If an event never occurs in n independent trials, the 95% upper confidence bound on its rate is about 3 divided by n. The exact bound is the rate p for which (1 - p) raised to the power n equals 0.05.

| Clean checks in a row (no errors) | Exact 95% upper bound on the error rate | Rule of three (3 divided by n) |
|---------------------------------|--------------------------|---------------------------------|
| 5 | 45.1% | 60.0% |
| 10 | 25.9% | 30.0% |
| 20 | 13.9% | 15.0% |
| 30 | 9.5% | 10.0% |
| 60 | 4.9% | 5.0% |
| 100 | 3.0% | 3.0% |

**Reading the table.** Twenty clean checks in a row are consistent with a true error rate as high as 13.9%. You need about 60 clean checks to say the rate is probably below 5%. Chapter 6's rule of removing a question after twenty clean deliveries should be read as a prompt to look again, not as proof that the risk is gone.

**Conditions.** The calculation assumes each check is independent and made on a random sample of the process. It assumes the checker would have found an error if one existed. If your checks are weak, a clean run says little. If errors cluster (a new tool, a new client type), earlier clean runs do not carry over.

## The cost of checking: a worked comparison

More checking costs more time. Less checking lets more errors reach clients, and fixing an error after the client has seen it costs more than fixing it before delivery. The right level depends on four numbers from your own records. Fictional values:

- 4 errors per 100 deliveries if nothing is checked
- A check takes 0.25 hours and catches 80% of the errors in the item checked
- An error caught before delivery takes 0.5 hours to fix
- An error found by the client takes 3 hours to fix

| Share of deliveries checked | Checks | Errors caught | Errors reaching clients | Total hours per 100 deliveries |
|--------------------------------------------|------------------------------|------------------------------|-------------------------------------|--------------------------------------------|
| 0% | 0 | 0.00 | 4.00 | 12.00 |
| 10% | 10 | 0.32 | 3.68 | 13.70 |
| 20% | 20 | 0.64 | 3.36 | 15.40 |
| 50% | 50 | 1.60 | 2.40 | 20.50 |
| 100% | 100 | 3.20 | 0.80 | 29.00 |

In this case checking nothing costs the fewest hours (12.00 per 100 deliveries), because errors are rare and cheap enough to fix later. That is not an argument for skipping checks. It shows that the answer depends on the inputs, and those inputs leave out the client's loss of trust, which is real but hard to put into hours.

Change two inputs: 20 errors per 100 deliveries and 6 hours to fix an error found by the client.

| Share of deliveries checked | Total hours per 100 deliveries (20 errors, 6 hours per escaped error) |
|--------------------------------------------|--------------------------------------------|
| 0% | 120.00 |
| 10% | 113.70 |
| 20% | 107.40 |
| 50% | 88.50 |
| 100% | 57.00 |

Now checking every delivery is the cheapest option: 57.00 hours against 120.00 with no checking. The change comes from the error rate and the cost of an escaped error, not from the checking time.

**Method for your own numbers.**

1. Take error counts per 100 deliveries from your log (Chapter 6).
2. Time a check and a fix from your ledger (Chapter 15).
3. Fill in the same table with your values.
4. Choose the sampling rate with the lowest total hours, then raise it if the error would harm a client in a way hours do not capture (money, safety, confidentiality, reputation).

## Fixed-interval sampling

Choose every k-th delivery, starting at a random point between 1 and k. A random start prevents a pattern, such as always checking Mondays' work.

| Deliveries per month | Check share | Check every | Starting point (random 1 to interval) | Items checked |
|--------------------------------------------|--------------------------|--------------------------|-----------------------------------------|--------------------------------------|
| 20 | 25% | 4th | 3 | 3, 7, 11, 15, 19 |
| 40 | 20% | 5th | 2 | 2, 7, 12, 17, 22, 27, 32, 37 |

Raise the rate after an error and keep it raised until a stretch of clean checks that you set in advance. Write the rule down so that you do not apply it only when you feel nervous.

## What to check hardest

Spend checking time where errors have occurred (Chapter 6) and where an error costs most: figures, names, dates, prices, quotes, and anything the client will rely on. A formatting slip and a wrong price are not the same cost.

## Prompt: Build a checklist from my error log

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Error log rows (deliverable, what went wrong, where caught): [paste].
Return a checklist of yes-or-no questions, one per distinct error type, in a numbered list under 15 words each.
Base every question on a row; quote the row number. Do not add questions that no row supports.
```

Compare the questions with your log, and add any question you know is missing.

## Worked example

*A fictional proofreader ("Jun Park") had 12 clean checks of a new template workflow and wanted to stop checking it. Using the table logic, 12 clean checks leave the 95% upper bound at about 22%. She continued checking one in two until she reached 30 clean checks (upper bound 9.5%), then moved to one in five with a random start. The numbers are computed; the proofreader is fictional.*

## Checklist

- [ ] I know that a clean run gives an upper limit on the error rate, not zero.
- [ ] I have costed my own checking against escaped errors with my numbers.
- [ ] I use a random start and a written rule for raising the sampling rate.
- [ ] I check hardest where errors have occurred and where they cost most.

## Common mistakes

- **Stopping a check after twenty clean runs without looking at the bound.**
- **Using a sampling rate that never changes after an error.**
- **Counting only hours, and ignoring harm that hours do not capture.**
