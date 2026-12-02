# Chapter 19: Reliability: Duplicates, Retries and Reconciliation

Automations run in a world of dropped connections, slow services, double clicks and changing records. A reliable automation produces the right result once, even when its input arrives twice or a step fails halfway. This chapter explains the main reliability problems in plain terms and the no-code techniques that handle them: duplicate checks, careful retries, handling partial failures, and a daily reconciliation that compares what came in with what went out.

## Duplicates

The same event can reach an automation more than once: a person submits a form twice, a trigger fires again after a record is edited, or a retry repeats a step that had in fact succeeded. Protect against duplicates by:

- giving each incoming record a unique identifier and checking it against the destination before creating anything;
- choosing triggers carefully, for example new records only rather than new or updated (Chapter 4);
- logging duplicates rather than silently ignoring them, so that a rising count is visible.

An automation that can safely receive the same input twice and produce one result is much easier to retry and repair.

## Retries

A temporary failure, such as a service that is briefly unavailable, often succeeds if tried again. Retry rules should state the number of attempts, the wait between them (waiting longer each time is gentler on busy services), and what happens after the last attempt: the item goes to the exception list and the owner is alerted. Never retry a step that failed because of bad data; it will fail again. Check before retrying a step that may have partly succeeded, such as sending a message.

## Partial failures

When a flow has several steps, a failure in the middle can leave things half done: a row created but no notification sent, or a message sent but not logged. For each step on the design card, write what state the business is in if the flow stops right after it, and how to complete or undo the work. Where possible, order steps so that the most important record is created first and the log records each step as it completes.

## Limits and timeouts

Platforms and apps limit how many requests can be made in a period, and how long a step may run. Large batches can hit these limits and fail partway. Check the limits on each provider's own pages, record them on the design card, and process large jobs in smaller batches with a log line for each.

## Daily reconciliation

A reconciliation compares counts at each end. *Hypothetical example:* yesterday the form received 64 submissions. The run log shows 64 runs: 59 success, 4 exceptions and 1 duplicate. The enquiry sheet gained 59 rows. In = 64; accounted for = 59 + 4 + 1 = 64; rows added match successes. If the numbers do not balance, something was lost or duplicated, and the reconciliation shows where to look. A simple version can itself be automated as a scheduled report (Chapter 16), with an alert when the counts differ.

## Testing reliability

Add matrix cases for: the same record sent twice, a record edited after creation, a step forced to fail on the first attempt and succeed on the second, a step that fails on every attempt, and a batch larger than usual. Check the log and the reconciliation after each.

## Hypothetical example

*A hypothetical online craft shop found occasional double shipments. The order automation's trigger fired again when an order was edited to add a gift note. The shop changed the trigger to new orders only, added a check of the order identifier against the shipping sheet, and began a daily reconciliation of orders received against shipping rows. Double shipments stopped appearing in its records. The details are invented for illustration.*

## Checklist

- [ ] Every record has an identifier checked before creating anything.
- [ ] Retry rules state attempts, waits and the final route.
- [ ] Each step's partial-failure state and recovery are written.
- [ ] Provider limits are recorded; large jobs run in batches.
- [ ] A daily reconciliation balances inputs and outcomes.

## Common mistakes

- **Retrying data errors.**
- **Triggers that fire on updates as well as new records.**
- **No count comparing what came in with what went out.**
