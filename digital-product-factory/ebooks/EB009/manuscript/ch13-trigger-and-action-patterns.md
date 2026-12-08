# Chapter 13: Trigger and Action Patterns

Almost every no-code automation is built from a small set of patterns. Knowing the patterns by name lets you design before opening a tool, check a design card for gaps, and recognise why a build misbehaves. This chapter is tool-agnostic: it describes the ideas, not any product's screens or settings. Whether and how your own tool supports each pattern, how fast it reacts, and what limits apply are things to read in its current documentation and to test, and none of them is assumed here.

## The patterns at a glance

| Pattern | Plain meaning | Main risk | What to test |
|---|---|---|---|
| Event trigger | Starts when something happens (a form is submitted, a row is added) | Fires twice, or for edits as well as new items | Submit once; submit twice; edit an old row |
| Schedule trigger | Starts at set times | Misses a run; runs when the data is not ready | Run on time; run with nothing new to do |
| Check-for-new trigger | The tool looks at intervals for new items | Delay between the item arriving and the run | Measure the delay with ten records |
| Filter | Lets the item continue only if a condition is true | The condition is wrong at the edges | Values just below, at, and above the limit |
| Branch | Sends items down different paths by rule | Two rules match; no rule matches | An item that matches two; an item that matches none |
| Lookup | Fetches a value from a list or sheet | The key is missing or matches two rows | Missing key; duplicate key; extra spaces |
| Delay or wait | Pauses until a time or a condition | The wait is lost if the flow is changed | Change the flow during a wait in a test copy |
| Loop or batch | Repeats for each item in a list | Too many items for one run; one bad item stops the rest | 0 items; 1 item; more than the batch size |
| Approval | Waits for a person | Nobody answers; the item expires | Leave one unanswered and see what happens |
| Log | Writes the outcome | Missing for failed runs | Force a failure and look for the line |

## Triggers: when does it start?

An **event trigger** starts the automation when something new happens in an app. A **schedule trigger** starts it at set times, for example every morning or each Monday. Some tools implement an event trigger by **checking for new items at intervals**; others are told about the event by the other app at once. Which your tool does, and how often it checks, is a documented detail of your tool and your plan. If it checks at intervals, an item waits between zero and the interval, and on average half of it:

| Check interval (min) | Range of wait (min) | Average wait (min) |
|-----------------------:|------------------------|--------------------:|
| 1 | 0 to 1 | 0.5 |
| 5 | 0 to 5 | 2.5 |
| 15 | 0 to 15 | 7.5 |
| 60 | 0 to 60 | 30 |

The table is arithmetic about an interval you must look up. It makes one design point: if a task must start within five minutes of an event, a tool that checks every 15 minutes cannot promise it. Record the interval you found, its source and the date on the design card.

## Duplicates and the idempotence habit

An operation is **idempotent** if doing it several times has the same effect as doing it once. MDN's glossary defines the term this way for HTTP methods: "the intended effect on the server of making a single request is the same as the effect of making several identical requests". An engineering article on retries from Amazon makes the practical point: operations with side effects are not safe to repeat unless they are idempotent. Neither is a statement about your tool, but the lesson transfers to every automation. If a step can run twice for the same item (because a trigger fired twice, because a person re-submitted a form, or because you re-run a failed batch), the design must make the second run harmless.

The simplest habit is a **key**: an identifier that is unique per real-world item, such as a request number. Before creating anything, look the key up. If it exists, do nothing and log "duplicate". The table shows twelve arrivals of eight distinct requests:

| Arrival | Request ID | Action |
|----------------:|---------------------|-------------------------------|
| 1 | R101 | New: create row |
| 2 | R102 | New: create row |
| 3 | R102 | Duplicate: log, do nothing |
| 4 | R103 | New: create row |
| 5 | R104 | New: create row |
| 6 | R101 | Duplicate: log, do nothing |
| 7 | R105 | New: create row |
| 8 | R106 | New: create row |
| 9 | R106 | Duplicate: log, do nothing |
| 10 | R106 | Duplicate: log, do nothing |
| 11 | R107 | New: create row |
| 12 | R108 | New: create row |

Eight rows are created and four are logged as duplicates (12 - 8 = 4). Without the lookup, the sheet would hold twelve rows and the customer for R106 would receive three confirmation messages. Prefer a step that **updates or creates by key** over a step that only creates. Do not use a name, an email or a time as a key if two real items can share it.

## Branches: first match wins, and say what happens if none do

Write branching rules as a numbered list and state the order. The first rule that matches decides; later rules are not consulted. Always finish with an "otherwise" rule so nothing falls through unseen. Six invented enquiries run through four rules:

| ID | Amount | Topic | Repeat | First rule that matched | Goes to |
|-------|----------:|-----------|:---------:|--------------------|------------------|
| E1 | 12,000 | quote | no | Otherwise | General queue |
| E2 | 80,000 | refund | yes | Amount over 50,000 | Owner review |
| E3 | 3,000 | refund | no | Topic is refund | Refund queue |
| E4 | 9,000 | quote | yes | Customer type is repeat | Account manager |
| E5 | 50,000 | quote | no | Otherwise | General queue |
| E6 | 50,001 | quote | no | Amount over 50,000 | Owner review |

Look at E5 and E6: the rule says "over 50,000", so 50,000 does not go to the owner and 50,001 does. That is the edge case that Chapter 6 case 5 exists to test. Look at E2: it matches three rules (over 50,000, refund, repeat), but only the first applies. If the owner would rather have refunds above the limit in the refund queue, the rule order is the whole change.

## Loops and batches

A step that repeats for each item in a list needs three tests: an empty list, a one-item list, and a list larger than any limit your tool applies. Also decide what happens when item 7 of 20 fails: stop, or log it and carry on. The safer default for business records is to carry on and put the failed item in the exception queue (Chapter 7), so one bad row does not hide thirteen good ones. When a limit exists, process in batches: 130 waiting rows with a batch size of 50 take 3 runs of 50, 50 and 30 rows (50 + 50 + 30 = 130).

## Delays and approvals

Add a delay when a condition needs time to become true (a payment arrives, a customer replies). State the maximum wait and what happens at the end of it: send a reminder, escalate, or close and log. An approval step is a delay with a person on the other end; the same rule applies. "Wait for approval forever" is not a design.

## Prompt: review a design for missing patterns

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is a design card written as numbered steps. For each step, answer yes or no and quote the step: (1) can it run twice for the same item, and does the card say what prevents harm; (2) does it have an otherwise path when no condition matches; (3) does it say what happens when it fails; (4) does it say how long a wait lasts and what follows. Return a table with one row per step. Mark anything the card does not say as NOT STATED. Do not suggest new steps. Card: [paste]
```

## Hypothetical example

*A hypothetical florist ("Petal Post", a fictional name) built a booking confirmation with a check-for-new trigger and no key. When a customer pressed "submit" twice, two rows and two confirmations followed. The fix was one lookup step on the request number, placed before the create step, and a log line reading "duplicate". The florist added case 4 (duplicate) of the matrix with a real double-submit and kept it for every future change.*

## Checklist

- [ ] The trigger type is named, and how fast it reacts is read from the tool's documentation and measured.
- [ ] Every create step has a key and a duplicate path.
- [ ] Every branch has an order and an "otherwise" path.
- [ ] Loops are tested with 0, 1 and more-than-the-limit items.
- [ ] Every wait has a maximum and an end action.

## Common mistakes

- **Using a name or a time as the key.**
- **A branch with no "otherwise".**
- **Letting one failed item stop the whole batch with no log.**
