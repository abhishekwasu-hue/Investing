# Chapter 9: Change Control and Maintenance

An automation that works today will need changing: a form gets a new field, a supplier changes its file format, a plan changes its limits, a staff member wants one more step. Each change is a risk, because it can break something that was working. Change control is a simple routine that makes changes safe: every change is written, tested, approved and logged, and the previous version can be restored.

## The change routine

1. **Request:** the change is written on the design card's change log, with the reason and the owner's approval.
2. **Change copy:** the change is made on a copy of the automation, not on the live version.
3. **Test:** the matrix from Chapter 6 is re-run in full.
4. **Approve:** the owner approves the change in writing, with the date and the test record.
5. **Deploy:** the change replaces the live version. The previous version is kept.
6. **Watch:** the log is checked daily for three working days after the change.
7. **Close:** the change log entry is marked complete, with the outcome.

## Versions

Give each version a number and keep the previous version, either as a copy or as the platform's version history. Restoring a previous version should take minutes, and should be tested once.

## Maintenance schedule

- **Weekly:** log check (Chapter 7).
- **Monthly:** review the exception queue, the running cost and the count of runs against plan.
- **Quarterly:** review credentials (Chapter 8), the design cards and the test matrix, and retire any automation no longer needed.
- **When a source or destination changes:** re-run the matrix before the next live run.

## When to stop or hand over

Stop an automation when its process has ended, when its error rate stays above the level you set after two changes, or when its running cost exceeds its value by a margin you have agreed. If the process has become complex enough to need a developer, hand the design card to one, and keep the matrix and the log.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a change request for this automation (below), its current design card and the matrix results. Summarise: what changes in the steps, which matrix cases must be re-run, and what the owner must approve. Do not approve or deploy anything. Request: [paste] Card: [paste] Matrix: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

## Hypothetical example

*A hypothetical pet-grooming booking business ("Groom Diary", a fictional name) changed its confirmation automation to add a new appointment field. The owner made the change on a copy, re-ran all eight cases, and found that the duplicate case failed because the new field was not part of the duplicate check. The check was updated, the full matrix re-run and passed, and the change was approved and deployed.*

## Checklist

- [ ] Every change is written, copied, tested, approved and logged.
- [ ] The previous version is kept and its restoration has been tested.
- [ ] The maintenance schedule is in the calendar.
- [ ] Stop and hand-over rules are written.

## Common mistakes

- **Editing the live automation directly.**
- **Re-running only the changed step.**
- **No record of who approved a change.**
