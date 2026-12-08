# Appendix C: Templates You Can Copy

Plain templates for the routines in this book. C1 and C8 are forms to copy; C2 to C7 list the columns of a sheet to set up, one row per item. They hold no example figures or recommendations, and none is a tested workbook. Record the date and initials on every use.

## C1. Design card

| Field | Entry |
|---|---|
| Name and purpose | |
| Owner and a second person | |
| Trigger and how fast it reacts (source and date read) | |
| Steps, each: when [condition], [action] using [data], record [result] in [log] | |
| Data map location | |
| AI step: task, fixed output, validation, approval point | |
| Human approval points | |
| Errors: exception, retry (count, waits, total), alert (who, one-line text) | |
| Expected runs and limits (exception rate, failure rate, oldest exception) | |
| Switch-off step (first switch; tested on) | |
| Version, last review date | |

## C2. Test plan

One row per test. Columns, in order:

| Column | What goes in it |
|---|---|
| Test | An ID such as T1 |
| Std case | Which of the eight standard cases it extends |
| What is tried | The synthetic input, with exact values |
| Expected | Written before Run 1 |
| Run 1, Run 2 | PASS or FAIL for each run |
| Evidence | A screenshot name, log line or row export |
| Date, initials | Who ran it and when |

## C3. Defect log

One row per failed test. Columns: ID; found by (test ID); what happened; cause; fix; date re-tested and result of the whole plan.

## C4. Change log

One row per change, written before the change. Columns: number; date; change and reason; version before and after; test result; approved by (name and date); outcome (done, rolled back, withdrawn).

## C5. Run log

One row per run. Columns: run number; date and time; automation and version; record ID (never a name); outcome (success, exception, retried, failed or duplicate); step that failed; message. The outcome counts must add up to the number of rows.

## C6. Connection register

One row per connection. Columns: ID; connection; access level granted; owner (role); last used; days idle at the review date; decision (keep, narrow, remove) with its date.

## C7. Weekly review line

One line per automation per week. Columns: week; runs expected; runs logged; outcomes as success / exception / retried / failed; row check (OK or does not add up); exception rate; failure rate; oldest open exception in days; flags; decision; initials.

## C8. Incident note

| Item | Entry |
|---|---|
| What happened, in one sentence | |
| First failed run and time | |
| Time found, and by what | |
| Items affected (list of identifiers) | |
| Switch used and time | |
| Fix and version | |
| Clean-up done, by whom, checked by | |
| One change to the design card | |
