# Chapter 15: Errors, Retries and Alerts in Depth

Chapter 7 gave every automation three routes (exception, retry and alert) and a weekly check. This chapter designs those routes properly: what kinds of error exist, what each deserves, how long to wait between retries, how many alerts are too many, and how to notice the failure that makes no noise at all. The figures are invented. The only outside statements are two, sourced in the text.

## Six kinds of error, six responses

| Kind | Example | Retry? | Route |
|---|---|---|---|
| Bad data | A required field is empty | No: the same data will fail again | Exception queue with the reason; a person fixes the source |
| Temporary service problem | The other app does not answer for a while | Yes, a limited number of times | Retry, then alert if still failing |
| Too many requests | The other app asks you to slow down | Yes, after the wait it names | Wait as told; reduce batch size |
| Lost permission | A connection has expired or been removed | No, until a person reconnects | Alert the owner at once |
| Logic error | The rule sends the wrong item to the wrong place | No | Switch off or pause; fix by change control (Chapter 9) |
| Silent failure | The automation did not run, or ran and did nothing | Not applicable | Heartbeat check (below) |

For the "too many requests" row, the idea is a standard one. MDN's reference describes the HTTP 429 status as indicating "the client has sent too many requests in a given amount of time", and says a `Retry-After` header "may be included" to say how long a client should wait. Many tools hide such details and show only a plain message. When your tool reports being rate limited, the safe response is the same: wait, then retry fewer items at a time. Check your own tool's documentation to see how it behaves, because that detail varies.

## How long to wait between retries

Retries are useful for rare, temporary failures, and they are not free. An engineering article from Amazon calls them "selfish" because they spend more of the server's time to raise one request's chance of success, and says they can worsen an overload. It recommends limiting the number of attempts, waiting longer after each failure (exponential backoff, usually with a maximum wait), and adding **jitter**, a little randomness so that many clients do not all retry at the same instant. Your no-code tool may or may not let you set these; many show a fixed retry count only. Design what you can control and record the tool's actual behaviour.

A schedule with a base wait of 1 minute, doubling each time, a cap of 10 minutes and five attempts:

| Attempt | Wait before it, no cap (min) | Wait with cap of 10 (min) | Running total with cap (min) |
|-------------:|------------------:|----------------:|------------------:|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 3 |
| 3 | 4 | 4 | 7 |
| 4 | 8 | 8 | 15 |
| 5 | 16 | 10 | 25 |

Without the cap the waits are 1 + 2 + 4 + 8 + 16 = 31 minutes; with the cap of 10, the last wait is 10 and the total is 1 + 2 + 4 + 8 + 10 = 25 minutes. If a tool adds up to 20% either way as jitter, the total ranges from 0.8 x 25 = 20 to 1.2 x 25 = 30 minutes. After the last attempt, the item goes to the exception queue and the alert route fires. Decide the number from the business, not the tool: if an order confirmation is useless after an hour, 25 to 30 minutes of retrying is acceptable, and a four-hour retry plan is not.

**Retry only if a repeat is safe.** The same article notes that operations with side effects are not safe to retry unless they are idempotent. For you this means: before enabling retries on a step that sends a message or creates a record, check that the key and duplicate path from Chapter 13 are in place. Otherwise a retry after a timeout can send two messages.

## Setting an alert threshold

An alert that fires every day is soon ignored. An alert that never fires is no alert. For a count-based alert (the exception queue holds more than N items today), use your own history. The invented figures below are daily exception counts over 20 working days: 2, 3, 1, 2, 4, 2, 3, 2, **14**, 3, 2, 1, 3, 2, 4, 2, **21**, 3, 2, 2. Total 78, mean 3.9, median 2. Days 9 and 16 were real incidents (14 and 21 exceptions); the rest were ordinary.

| Alert if more than | Days alerted of 20 | Catches day 9 (14) | Catches day 16 (21) |
|---------------:|-----------------:|:----------------:|:----------------:|
| 1 | 18 | yes | yes |
| 2 | 9 | yes | yes |
| 3 | 4 | yes | yes |
| 5 | 2 | yes | yes |
| 8 | 2 | yes | yes |
| 13 | 2 | yes | yes |
| 20 | 1 | no | yes |

At "more than 1" the alert would have fired on 18 of 20 days, mostly for ordinary days, which is how alerts get ignored. At "more than 5", it fires on 2 days, exactly the two incidents. At "more than 13" it still catches both, but would have missed a smaller incident of, say, 9. A reasonable rule from this history: start at a threshold a few times the median, review it after a month, and write the reason on the design card. Statistical rules of thumb are not needed for a business of this size; the history and a pencil are.

Write each alert as one line that a half-awake person can act on: automation name, what happened, how many items, where to look, and the owner's name. "Failure" alone is noise.

## The silent failure: counting what should have happened

Some failures send no error because nothing ran. A paused schedule, an expired connection that disables a trigger, or a changed source can leave a perfectly quiet automation that has been dead for days. The defence is a **heartbeat**: compare the runs you expect with the runs the log shows. An hourly automation running ten times a day should log 10 runs. The invented week below shows 10, 10, 9, 10, 8 and 10: 3 runs missing, on two days. The review asks one question: why? Write the expected count on the design card, and let the weekly check (Chapter 19) compare it with the log.

## A worked incident

*An invented repair shop's ("Spanner & Co", a fictional name) intake automation stopped on the morning of 17 November 2026. Its connection to the booking sheet had expired, a "lost permission" error. The first failed run was at 10:15, the alert reached the owner at 10:45 (a 30-minute gap, because the alert was configured on the half-hourly check) and the connection was repaired at 13:40, so the outage lasted 3 hours 25 minutes. During that time, 37 new requests arrived. The log listed them; 33 were re-run from the exception queue after a check that none had been processed twice, and 4 had to be entered by hand because their source forms had been edited meanwhile (33 + 4 = 37). The review after the incident changed two things: the alert now fires on the first lost-permission error, and the design card names a second person who can reconnect the account.*

## Prompt: summarise a week of the log

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this run log (date, automation, outcome, error kind, items affected), return a table with one row per automation and columns: runs expected (from my list below), runs logged, runs missing, exceptions, failures, and the most common error kind. Show the arithmetic for each count. List each day with fewer runs than expected. Mark any value you cannot find in the log as NOT IN LOG. Do not suggest causes. Expected runs per day: [paste] Log: [paste]
```

## Checklist

- [ ] Each kind of error on the design card has a route, and bad-data errors are never retried.
- [ ] Retries have a count, a growing wait, a maximum and a stated total.
- [ ] Retrying is enabled only on steps where a repeat is safe.
- [ ] Alert thresholds come from the log history and have a written reason.
- [ ] The expected run count is on the card and compared with the log.

## Common mistakes

- **Retrying bad data until the quota runs out.**
- **An alert with no named person.**
- **Never asking what should have run but did not.**
