# Chapter 7: Errors, Logs and Alerts

Automations fail. A connection drops, a field changes name, a customer enters an unexpected value, or an external service is unavailable. The difference between a manageable failure and a serious one is whether anyone knows it happened, what it affected, and how to recover. This chapter sets out the error routes, the log standard, the alert rule, and the weekly check that keeps failures visible.

## Three error routes

Every automation has three routes for problems:

1. **Exception route:** records that fail validation go to a list for a person to fix. Nothing is sent or changed for them.
2. **Retry route:** temporary failures (a service unavailable) are retried a fixed number of times, with the wait between tries written down.
3. **Alert route:** any failure that is not resolved by the first two routes sends an alert to the named owner.

## The log standard

Every run writes one log line with: run identifier, date and time, automation name and version, trigger record identifier, outcome (success, exception, retried, failed), the step that failed (if any), and the message text for the failure. Logs are kept for the period your record rules require.

Logs must not contain full customer data where a record identifier is enough. Use identifiers in logs and keep personal data in the source system.

## The alert rule

An alert should be sent when:

- an automation fails and is not retried successfully;
- the exception queue has more items than a threshold you set;
- an automation has not run when it should have.

Write the alert message in one line that names the automation, the time and the record identifier. An alert that cannot be acted on is noise.

## The weekly check

Once a week, the owner reviews: the number of runs, the number of exceptions and failures, the oldest unresolved exception, and any automation that did not run on schedule. Record the check in the log, with the date and the initials of the person who did it.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this run log for the last seven days (run ID, automation, outcome, step), produce a summary table: total runs per automation, count of success, exception, retried and failed outcomes, and the rate of each (show arithmetic). List any automation with no run in the period. Log: [paste]
```

## Hypothetical example

*A hypothetical wedding-stationery shop ("Ink & Vow", a fictional name) had an automation that emailed order confirmations. The weekly log check showed three failed runs in one week, all with the same step error: the email service rejected messages with an empty subject. The owner added a default subject, re-ran the three failed records from the exception route, and set an alert for any future failure.*

## Checklist

- [ ] Every automation has exception, retry and alert routes.
- [ ] Log lines follow the standard, and use record identifiers.
- [ ] Alerts name the automation, time and record.
- [ ] The weekly check is recorded.

## Common mistakes

- **Failures that are not logged.**
- **Alerts with no named recipient.**
- **Retrying a failure that needs a person to fix.**
