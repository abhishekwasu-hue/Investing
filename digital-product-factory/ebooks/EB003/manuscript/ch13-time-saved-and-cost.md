# Chapter 13: Measuring Time Saved and What It Costs

Every workflow card in this book ends with one measure. This chapter shows how to turn those measures into a decision: is the workflow worth keeping once the checking time and the tool cost are counted? The currency in the examples is "CU", an invented unit. Every figure is invented.

## Measure what actually happens

Take five ordinary runs of the manual method and time each one from start to finish. Then take five runs of the AI-assisted method, and time all of it: preparing the input, waiting, reading the output, checking it against the source, correcting it, and entering the result. The check is the part people leave out, and leaving it out turns a loss into an apparent gain.

Write the start and finish points down and use the same ones every time. Five runs give a rough mean, not a precise one; record the lowest and highest as well.

## Worked example

Three workflows were timed over five runs each. The minutes are invented.

| Workflow | Runs a month | Manual mean (min) | With AI, check included (min) | Saved per run (min) | Hours saved a month |
|-----------------------|----------:|----------:|------------:|---------:|---------:|
| 4 Meeting agenda from an open-issues list | 8 | 15.0 | 10.4 | 4.6 | 0.61 |
| 32 Order status reply from tracking facts | 60 | 5.0 | 3.4 | 1.6 | 1.60 |
| 41 Invoice-to-purchase-order match | 10 | 31.0 | 28.0 | 3.0 | 0.50 |

Calculations: mean manual minutes are the five times added and divided by five, and hours saved a month are runs x minutes saved per run / 60. Added together, the three workflows save 2.71 hours a month on these numbers.

Look at the third row. Invoice matching saves 3.0 minutes a run on average, yet the individual with-AI times (27, 31, 29, 26, 27) include one run of 31 minutes, as long as the manual mean. A saving this small, with a high error cost, is exactly where a check can swallow the gain. The measured number supports a cautious verdict: keep the workflow on a trial, and keep checking every output.

## Put a value on the hours

Choose a value per hour and state it. In the example it is 15 CU an hour, an invented figure. Use your own number, and use a conservative one: the hour is only worth that if it is spent on work that earns or saves money.

| Item | Working | Result |
|------------------------------------|-------------------|---------------:|
| Hours saved a month | from the table | 2.71 h |
| Value of hours saved | 2.71 x 15 CU | 40.70 CU |
| Tool cost a month (invented) |  | 20.00 CU |
| **Net benefit a month** | 40.70 - 20.00 | **20.70 CU** |
| Set-up effort, once (6 hours of writing and testing, invented) | 6 x 15 CU | 90.00 CU |
| **Payback of set-up** | 90 / 20.70 | **4.35 months** |

## Stress-test the result

Two questions show how fragile the gain is.

1. **Half the volume.** If the runs fall to half, hours saved fall to 1.36, the value to 20.35 CU, and the net to 0.35 CU a month. The benefit is almost gone.
2. **Break-even hours.** The tool cost of 20 CU is covered by 1.33 hours a month (20 / 15). Below that, the tool costs more than it saves. At one third of the volume the net is -6.43 CU.

This is why Chapter 11 puts volume first. A workflow that runs rarely can be a good idea and a poor investment.

## What the measure does not show

- It does not show quality. Two minutes saved on a reply that upsets a customer is a loss. Pair every time measure with the error measure from Chapter 12.
- It does not show effects on other people's time. If staff spend longer fixing the output downstream, the saving moved; it did not appear.
- It does not show whether the freed hours were used well. That is a management decision.

## A monthly measure table

| Workflow | Runs | Mean minutes with AI, check included | Corrections per 10 runs | Errors that reached the customer or a record | Keep, change or drop |
|-------------|--------:|---------------:|---------------:|-------------------:|-----------|
| (number and name) |  |  |  |  |  |

Fill one row per live workflow each month. The last column is a decision, not a feeling.

## Checklist

- Five manual runs and five AI-assisted runs timed with the same start and finish.
- Checking and correcting time included in the AI-assisted time.
- Value per hour stated, conservative and your own.
- Half-volume and break-even calculations done before committing.
- Time measure always paired with an error measure.

## Common mistakes

- Timing the tool's output and ignoring the check.
- Using a high hourly value to make a weak case look strong.
- Comparing the best AI run with the average manual run.
- Reading a fall in minutes as a rise in quality.
