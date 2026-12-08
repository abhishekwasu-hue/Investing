# Chapter 18: Rollback, Kill Switches and Logs You Can Use

Chapter 9 required that every change keep the previous version and that restoring it be tested once. This chapter makes those two ideas practical: ways to stop an automation quickly, how to practise a rollback, and what well-kept change and run logs look like. The business and its figures are invented.

## Five ways to stop

An automation that cannot be stopped in minutes is a liability. Decide, per automation, which switch you will use first, write it on the design card as the switch-off step, and test it once in a test copy.

| Switch | What it does | Time to apply | Watch out |
|--------------|----------------------|-------------------|----------------------|
| Pause the trigger | Stops new runs; items already running continue | Under a minute | Items that arrive meanwhile may wait or be missed; decide which |
| Switch off the automation | Stops all runs | Under a minute | Anything in progress; check the log |
| Disconnect the account | Cuts access even if the flow is still on | A few minutes | Other automations using the same connection also stop |
| Manual-mode flag in the sheet | Flow checks a cell and does nothing if it says STOP | Seconds | Needs the check in step 1 of the flow and a test of it |
| Approval gate left closed | Drafts are made but nothing is sent | Seconds | Only covers steps after the gate |

Pick the narrowest switch that stops the harm. If wrong messages are going out, the approval gate or the pause is enough. If a key is exposed, disconnecting the account matters more than anything inside the flow. The "manual-mode flag" works only if you built the check into the flow and tested it; it is a design choice, not a feature to assume.

## Versions that you can name

Give each version a number and keep the earlier one: v1.0 for the first live version; a small edit (wording, a limit) raises the second number (v1.1); a change to the steps or the data map raises the first (v2.0). Record in the change log which version is live. If your tool keeps its own history, check how to restore from it and what it restores (steps only, or also settings and connections?), and write that down after you try it.

## A rollback drill

A rollback is useful only if it works under pressure. Do a drill each quarter on a test copy: set a stopwatch, put the live version aside, restore the previous one, run the full matrix, and write the time. The invented drill times were 14, 9 and 6 minutes, mean (14 + 9 + 6) / 3 = 9.7 minutes. The first was slow because nobody knew where the old version lived; the notes after drill 1 fixed that. Keep the times on the card: they tell you whether "restore in minutes" is true.

## When a bad version is live: sizing the clean-up

*In the invented example below, a changed message went live on 3 November 2026 at 09:10 and was found wrong at 12:50: a window of 3 hours 40 minutes. The run log shows 13 runs on that day; two of them (08:55 and 13:05) fall outside the window. That leaves 11 runs inside it, and those 11 items are the clean-up list: check each outgoing message, correct what must be corrected, and note each in the log. The arithmetic matters because it turns "something went wrong this morning" into a list of exactly who to check.*

## A change log that works

One line per change, written before the change is made and completed after. Each change here was approved in writing by the owner before it went live; a real log has an approver column:

| No | Date (2026) | Change | Version | Test result | Outcome |
|---------|-----------|--------------------|-----------------|------------------|----------------|
| C-07 | 14 Oct | Add 'delivery date' field to the sheet map | v1.2 to v1.3 | Matrix 16/16 | Done |
| C-08 | 3 Nov | Change message wording; add band E | v1.3 to v1.4 | Matrix 15/16 (T11 failed); rolled back 12:55 | Rolled back |
| C-09 | 5 Nov | Re-do C-08 with band mapping fixed | v1.3 to v1.5 | Matrix 17/17 | Done |

Look at C-08: the matrix failed one case (T11, a band value not handled), the change was rolled back at 12:55 and the version went back to v1.3. Nothing is hidden. C-09 repeats the change with the fix and a test plan of 17 cases (one new case was added for the failure). A change log with only successes tells you nothing.

## A run log that works

One line per run, with the fields from Chapter 7. Eight invented lines, all from the enquiry-intake automation, version v1.5, on 9 November 2026 (those three fields are repeated on every real line; they are shown once here to save width):

| Run | Time | Record | Outcome | Step | Message |
|-------:|----------|-------------|--------------|------------------|-------------------|
| 1 | 09:02 | REQ-3101 | success | - | - |
| 2 | 09:17 | REQ-3102 | exception | validate date | Date not YYYY-MM-DD |
| 3 | 09:31 | REQ-3103 | success | - | - |
| 4 | 10:44 | REQ-3104 | retried | send mail | Service not answering; ok on try 2 |
| 5 | 11:20 | REQ-3105 | success | - | - |
| 6 | 11:48 | REQ-3106 | failed | send mail | Connection expired |
| 7 | 13:05 | REQ-3107 | success | - | - |
| 8 | 13:40 | REQ-3107 | duplicate | lookup | Same request ID as run 7 |

Outcomes: success 4 (runs 1, 3, 5, 7), exception 1, retried 1, failed 1, duplicate 1: 4 + 1 + 1 + 1 + 1 = 8, the number of lines. The two lines with the same record ID (3107, runs 7 and 8) are the duplicate path working. The log holds identifiers and a short message, not names or contact details. Run 6 ends in an alert because "failed" is the alert route; run 4 needs no alert but shows a temporary problem worth counting in the weekly review.

## Prompt: check a log against its counts

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account numbers before pasting.
Below is a run log with an outcome column and a total of runs I recorded. Count the lines for each outcome (success, exception, retried, failed, duplicate), show the arithmetic, and say whether the counts add up to the recorded total. List each line with a missing field. Return a table with columns: outcome, count. Mark anything you cannot find as NOT IN LOG. Do not guess missing values. Total recorded: [number] Log: [paste]
```

## Hypothetical example

*A hypothetical photo studio ("Frame & Light", a fictional name) timed its first rollback drill at 22 minutes because the old version had been overwritten. After that the studio saved a dated copy of each version before every change and wrote the file's name in the change log. The next drill took 7 minutes.*

## Checklist

- [ ] Each automation has a named first switch, tested once.
- [ ] Versions are numbered and the live version is in the change log.
- [ ] A rollback drill is done each quarter and the time is recorded.
- [ ] The change log includes failed and rolled-back changes.
- [ ] Run-log counts add up to the recorded total.

## Common mistakes

- **Overwriting the only copy of the working version.**
- **Writing the change log afterwards, from memory.**
- **Logging names and contact details instead of identifiers.**
