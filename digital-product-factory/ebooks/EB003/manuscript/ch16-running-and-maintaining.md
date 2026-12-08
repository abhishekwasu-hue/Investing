# Chapter 16: Running and Maintaining Your Workflows

A workflow that worked in the test can still go wrong later. The tool changes, the policy it reads is updated, the staff member who set it up leaves, or the work itself shifts. This chapter turns the testing and measuring of the last chapters into a small routine you can keep up.

## The workflow register

Keep one page that lists every live workflow. If a workflow is not on the register, it is not live.

| Field | Why it is there |
|-----------------------------------|-----------------------------------|
| Number, name, and prompt version | So everyone runs the same wording |
| Owner and checker | A named person for each, not a team |
| Source documents and their dates | The policy or price sheet the workflow reads, and when it was last confirmed |
| Data tier (Chapter 14) | Tells a new user how to prepare the input |
| Tool and the data setting recorded, with the date | The setting is re-read when the plan or the terms change |
| Date of last test and its result | See the drift rule below |
| Next review date | A date, not "regularly" |

## The drift rule

Save your test set and its last results. Re-run the set when any of these happens: the tool or model changes, the prompt is edited, a source document is updated, or three months have passed. Compare with the last run using a rule written in advance. The example rule: pause the workflow if any critical failure appears, or if the number of passes drops by 2 or more.

Worked example: a workflow passed 19 of 20 cases at its last test. After a tool update it passes 16 of 20, a drop of 3. The drop is at least 2, so the workflow is paused, every output goes back to manual handling, and the failed cases are read to find the pattern. Had it passed 18, a drop of 1, the rule would not fire; the result is logged and watched, not ignored. The rule is arbitrary but written, which is what makes it useful: nobody has to argue on the day.

## The review calendar

| When | What | Time |
|---------------------------|-----------------------------|---------------|
| Every week, during the first four weeks of a workflow | Ten-minute review: errors found, corrections, anything odd | 10 min per workflow |
| Every month | Spot check: read 3 outputs per live workflow against their sources; update the failure log; update the monthly measure table (Chapter 13) | See below |
| Every quarter | Re-run each test set; confirm data settings; confirm source dates; drop what is unused | 30 to 45 min per workflow |
| Once a year | Re-score the workflows (Chapter 11); read the register as a new starter would | Half a day |

## What monthly checks cost

Checking is a cost, so count it. With 8 live workflows, 3 sampled outputs each, and 5 minutes per output, the monthly spot check takes 8 x 3 x 5 = 120 minutes, which is 2 hours. In Chapter 13 the three example workflows saved 2.71 hours a month. Taking the spot check from that figure leaves 0.71 hours. The numbers mix invented sets of workflows, so do not read them as a result; read them as a prompt to do the sum for your own business. If the check costs most of the saving, either the workflow is not worth running or the spot check can be thinner for steady, low-risk workflows.

## When someone leaves or a role changes

- The register names who owns and checks each workflow. Update it the day the role changes.
- Hand over the card (Chapter 17), the test set and the failure log, not just the prompt.
- The new owner re-runs the test set once and signs the register.
- Remove the old person's access to the tool account.

## Retiring a workflow

Stop a workflow when any of these is true: it has not run for three months; its source document no longer exists; the check takes as long as the manual task; or errors that reached the outside were not fixed by a prompt change. Mark it Retired on the register with the date and the reason. Keep its card and test set for a year; you may need them when the task returns.

## Change log

| Date | Workflow | Change | Reason | Re-tested? | By |
|---------|-------------|---------------------|-----------|---------------|-------|
|  |  | Prompt, source, tool or owner |  | Yes or no |  |

Every row with "No" in the Re-tested column is a risk you have chosen to carry; give it a date to close.

## Prompt for turning the register into a calendar

**Prompt (untested in this environment):**
```
Use synthetic or redacted data only. From the workflow register below, list each workflow with its next test date, next spot-check date and owner. Return a table with columns: Workflow, Owner, Next test, Next spot check, Overdue (yes or no). Use only the dates in the register and today's date, [today's date]. If a date is missing, write MISSING and do not guess. Register: [paste]
```

**Check:** compare the overdue column with the register by eye for three rows.

## Checklist

- A register naming owner, checker, sources and next review for every live workflow.
- A saved test set and its last result for each.
- A written drift rule and a record of the date it was last applied.
- Review calendar with weekly, monthly, quarterly and yearly slots.
- A change log; every change either re-tested or given a closing date.

## Common mistakes

- Treating the first successful test as permanent.
- Updating a policy without re-running the workflow that reads it.
- Letting the person who set up the workflow leave without a handover.
- Counting savings and forgetting the cost of review.
