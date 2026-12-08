# Chapter 20: Cost, Time Saved and Payback

Chapter 8 gave the running-cost formula. This chapter sets it beside the value of the time saved, so that you can answer "is this worth doing, and at what volume does it stop being worth it?" with arithmetic. **Every rate, price and plan term below is an invented example.** None is a statement about any platform. Take the real billing unit, the included amount and the overage rule from your platform's current price page on the day you decide, and write the date beside them.

## Step 1: running cost from volume

Monthly units = runs a month x billable steps per run. Cost = base price + overage on units above the included amount. The example plan: base Rs 1,500 a month, 2,000 units included, Rs 0.80 for each unit above. The example automation has 4 billable steps per run and runs 22 days a month.

| Runs per day | Runs a month | Units (runs x 4) | Units above 2,000 | Overage at Rs 0.80 | Monthly platform cost |
|-------------:|-------------:|----------:|---------:|---------------:|---------------:|
| 20 | 440 | 1,760 | 0 | Rs 0.00 | Rs 1,500.00 |
| 40 | 880 | 3,520 | 1,520 | Rs 1,216.00 | Rs 2,716.00 |
| 60 | 1,320 | 5,280 | 3,280 | Rs 2,624.00 | Rs 4,124.00 |
| 120 | 2,640 | 10,560 | 8,560 | Rs 6,848.00 | Rs 8,348.00 |

Check the 40-a-day row: 40 x 22 = 880 runs; 880 x 4 = 3,520 units; 3,520 - 2,000 = 1,520 above; 1,520 x 0.80 = Rs 1,216.00; plus the base Rs 1,500 gives Rs 2,716.00. At 20 runs a day the volume is inside the included units, so the cost is flat at the base price. Doubling the volume from 20 to 40 runs a day adds Rs 1,216 to the bill (Rs 1,500 to Rs 2,716), because the overage starts. Whether your tool's cost is flat, tiered or per use is the first thing to read.

## Step 2: the value of time saved

Use measured minutes (Chapter 12). The example: a person spent 7 minutes per case; after the automation the person spends 1 minute reading and approving. Net saving per run is 6 minutes, **after** the checking time, because checking is part of the new process. At an example staff cost of Rs 300 an hour, one run is worth 6 / 60 x 300 = Rs 30.

At 20 runs a day (440 a month) the monthly value is 440 x Rs 30 = Rs 13,200 (44 hours). Costs that do not change with volume are the base price Rs 1,500, upkeep of 2 hours for maintenance and fixes plus 1.5 hours for the weekly reviews of Chapter 19 (3.5 hours x Rs 300 = Rs 1,050). That makes Rs 2,550 in fixed monthly costs. Net per month: Rs 13,200 - Rs 2,550 = **Rs 10,650**.

The one-off build and test took 12 hours, 12 x Rs 300 = Rs 3,600. Payback is Rs 3,600 / Rs 10,650 = 0.34 months, about ten days. The break-even volume, where the value of the time saved equals the fixed costs, is Rs 2,550 / Rs 30 = 85 runs a month. The example automation at 440 runs is well above that.

## Step 3: the sensitivity that matters most

The estimate of minutes saved is the weakest number. Change only it:

| Net minutes saved per run | Value of time saved | Platform base plus upkeep | Net per month |
|--------------:|----------------:|-------------------:|------------------:|
| 1 | Rs 2,200.00 | Rs 2,550.00 | Rs -350.00 |
| 2 | Rs 4,400.00 | Rs 2,550.00 | Rs 1,850.00 |
| 3 | Rs 6,600.00 | Rs 2,550.00 | Rs 4,050.00 |
| 6 | Rs 13,200.00 | Rs 2,550.00 | Rs 10,650.00 |

At 1 minute saved per run the net is negative: 440 x 1 / 60 x 300 = Rs 2,200, less Rs 2,550 is Rs -350. At 2 minutes it is positive but thin. The break-even is 1.16 minutes per run: Rs 2,550 / 440 runs / Rs 300 x 60. The conclusion for an owner is not "automate" or "do not": it is "measure the minutes saved, because the decision depends on them". An automation whose only benefit is under about 1.2 minutes per run, at this volume and these costs, does not pay for itself in time alone. It may still be worth it for the errors it prevents or the speed it adds, in which case say so in the decision log, with the reason, and do not count the same benefit as both money and time.

## Step 4: when volume grows

At 60 runs a day (1,320 runs a month) the value is 1,320 x Rs 30 = Rs 39,600. The platform cost from the table is Rs 4,124.00, and upkeep labour Rs 1,050, so the net is Rs 39,600 - Rs 4,124.00 - Rs 1,050 = Rs 34,426.00. Growth helps because the marginal cost of a run (4 units x Rs 0.80 = Rs 3.20 above the included amount) is far below its value (Rs 30). The caution runs the other way: more volume means more failures to review, so re-read the weekly log (Chapter 19) when volume rises, and re-check the plan terms.

## What this arithmetic leaves out

- **Value that is not time:** fewer errors, faster replies, better records. Count them separately and say how you estimated them.
- **Hidden costs:** the time to fix a bad run, time spent when a platform changes, a second tool for logs, and AI-step charges (add them as a separate line if your tool bills AI steps separately).
- **Staff cost rate:** an hour of an owner's time is not always worth the same as an hour of a part-time helper's. Choose one stated rate and keep it.
- **Price changes:** platform plans, units and prices change. Recompute with the current page whenever the plan or the volume changes, and at every quarterly review (Chapter 10).

## Prompt: compute a cost and payback table

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Using only the figures below, compute: runs a month, units a month (runs x billable steps), units above the included amount, overage cost, monthly platform cost, value of time saved (net minutes per run / 60 x hourly cost x runs), fixed upkeep cost, net per month, payback in months for the build cost, and the break-even number of runs a month. Show the arithmetic for every line and return a table with columns: item, working, result. Mark any missing figure as MISSING and do not estimate it. Runs per day: [number]. Days per month: [number]. Billable steps per run: [number]. Included units: [number]. Base price: [amount]. Overage per unit: [amount]. Net minutes saved per run: [number]. Hourly cost: [amount]. Upkeep hours a month: [number]. Build hours: [number].
```

## Hypothetical example

*A hypothetical repair-parts seller ("Axle Row", a fictional name) estimated that its stock-alert automation would save 8 minutes a run. In the first month of measured data the saving was 1 minute, because staff re-checked every alert by hand. The owner did not switch it off: she wrote in the decision log that the net was negative, set a target of reducing hand-checks to a sample, and set a review in six weeks. At the review, the sample check was in place and the measured saving was 4 minutes.*

## Checklist

- [ ] The billing unit, included amount and overage are read from the current price page and dated.
- [ ] Monthly units are calculated at today's volume and at double.
- [ ] Minutes saved are measured, net of checking time.
- [ ] Break-even runs and break-even minutes per run are written down.
- [ ] Non-time benefits are listed separately with their basis.

## Common mistakes

- **Counting gross minutes saved, with no allowance for checking.**
- **Assuming cost scales in a straight line.**
- **Using last year's price page.**
