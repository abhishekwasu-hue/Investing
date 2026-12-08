from h import *
import datetime as dt, statistics, math

# ---------------------------------------------------------------- Chapter 15
def ch15():
    base, factor, cap, attempts = 1, 2, 10, 5
    rows = []; cum_cap = 0; cum_unc = 0
    for n in range(1, attempts + 1):
        unc = base * factor ** (n - 1); capw = min(unc, cap)
        cum_cap += capw; cum_unc += unc
        rows.append((n, unc, capw, cum_cap))
    assert [r[1] for r in rows] == [1, 2, 4, 8, 16] and [r[2] for r in rows] == [1, 2, 4, 8, 10]
    assert cum_cap == 25 and cum_unc == 31
    jit_lo, jit_hi = 0.8 * cum_cap, 1.2 * cum_cap
    assert (jit_lo, jit_hi) == (20.0, 30.0)
    tbl_retry = tbl(["Attempt", "Wait before it, no cap (min)", "Wait with cap of 10 (min)", "Running total with cap (min)"], rows, ["r", "r", "r", "r"])
    # daily exception counts, 20 working days; two real incidents on day 9 and day 16
    daily = [2, 3, 1, 2, 4, 2, 3, 2, 14, 3, 2, 1, 3, 2, 4, 2, 21, 3, 2, 2]
    assert len(daily) == 20
    med = statistics.median(daily); mean = sum(daily) / 20
    assert med == 2.0 and sum(daily) == 78 and mean == 3.9
    def alerts(th): return sum(1 for d in daily if d > th)
    th_rows = []
    for t in (1, 2, 3, 5, 8, 13, 20):
        caught9 = 14 > t; caught16 = 21 > t
        th_rows.append((t, alerts(t), "yes" if caught9 else "no", "yes" if caught16 else "no"))
    chk = {t: alerts(t) for t in (1, 2, 3, 5, 8, 13, 20)}
    assert chk == {1: 18, 2: 9, 3: 4, 5: 2, 8: 2, 13: 2, 20: 1}, chk
    tbl_th = tbl(["Alert if more than", "Days alerted of 20", "Catches day 9 (14)", "Catches day 16 (21)"], th_rows, ["r", "r", "c", "c"])
    # heartbeat
    exp_per_day = 10; actual = [10, 10, 9, 10, 8, 10]; missing = [exp_per_day - a for a in actual]
    assert sum(missing) == 3
    # incident timeline
    t0 = dt.datetime(2026, 11, 17, 10, 15); t1 = dt.datetime(2026, 11, 17, 13, 40); t_alert = dt.datetime(2026, 11, 17, 10, 45)
    dur = t1 - t0; assert dur == dt.timedelta(hours=3, minutes=25)
    lag = t_alert - t0; assert lag == dt.timedelta(minutes=30)
    arrivals = 37; recovered = 33; manual = 4
    assert recovered + manual == arrivals
    return f"""# Chapter 15: Errors, Retries and Alerts in Depth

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

{tbl_retry}
Without the cap the waits are 1 + 2 + 4 + 8 + 16 = {cum_unc} minutes; with the cap of 10, the last wait is 10 and the total is 1 + 2 + 4 + 8 + 10 = {cum_cap} minutes. If a tool adds up to 20% either way as jitter, the total ranges from 0.8 x {cum_cap} = {jit_lo:.0f} to 1.2 x {cum_cap} = {jit_hi:.0f} minutes. After the last attempt, the item goes to the exception queue and the alert route fires. Decide the number from the business, not the tool: if an order confirmation is useless after an hour, 25 to 30 minutes of retrying is acceptable, and a four-hour retry plan is not.

**Retry only if a repeat is safe.** The same article notes that operations with side effects are not safe to retry unless they are idempotent. For you this means: before enabling retries on a step that sends a message or creates a record, check that the key and duplicate path from Chapter 13 are in place. Otherwise a retry after a timeout can send two messages.

## Setting an alert threshold

An alert that fires every day is soon ignored. An alert that never fires is no alert. For a count-based alert (the exception queue holds more than N items today), use your own history. The invented figures below are daily exception counts over 20 working days: 2, 3, 1, 2, 4, 2, 3, 2, **14**, 3, 2, 1, 3, 2, 4, 2, **21**, 3, 2, 2. Total {sum(daily)}, mean {mean:.1f}, median {med:.0f}. Days 9 and 16 were real incidents (14 and 21 exceptions); the rest were ordinary.

{tbl_th}
At "more than 1" the alert would have fired on {chk[1]} of 20 days, mostly for ordinary days, which is how alerts get ignored. At "more than 5", it fires on {chk[5]} days, exactly the two incidents. At "more than 13" it still catches both, but would have missed a smaller incident of, say, 9. A reasonable rule from this history: start at a threshold a few times the median, review it after a month, and write the reason on the design card. Statistical rules of thumb are not needed for a business of this size; the history and a pencil are.

Write each alert as one line that a half-awake person can act on: automation name, what happened, how many items, where to look, and the owner's name. "Failure" alone is noise.

## The silent failure: counting what should have happened

Some failures send no error because nothing ran. A paused schedule, an expired connection that disables a trigger, or a changed source can leave a perfectly quiet automation that has been dead for days. The defence is a **heartbeat**: compare the runs you expect with the runs the log shows. An hourly automation running ten times a day should log 10 runs. The invented week below shows 10, 10, 9, 10, 8 and 10: {sum(missing)} runs missing, on two days. The review asks one question: why? Write the expected count on the design card, and let the weekly check (Chapter 19) compare it with the log.

## A worked incident

*An invented repair shop's ("Spanner & Co", a fictional name) intake automation stopped on the morning of 17 November 2026. Its connection to the booking sheet had expired, a "lost permission" error. The first failed run was at 10:15, the alert reached the owner at 10:45 (a 30-minute gap, because the alert was configured on the half-hourly check) and the connection was repaired at 13:40, so the outage lasted 3 hours 25 minutes. During that time, {arrivals} new requests arrived. The log listed them; {recovered} were re-run from the exception queue after a check that none had been processed twice, and {manual} had to be entered by hand because their source forms had been edited meanwhile ({recovered} + {manual} = {arrivals}). The review after the incident changed two things: the alert now fires on the first lost-permission error, and the design card names a second person who can reconnect the account.*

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
"""

# ---------------------------------------------------------------- Chapter 16
def ch16():
    cases = [
      # id, std case, what is tried, expected, first result, fix
      ("T1", 1, "Complete valid enquiry", "Row added; owner notified; log: success", "PASS"),
      ("T2", 2, "Name missing", "Exception queue with reason; no row", "PASS"),
      ("T3", 2, "Email missing", "Exception queue with reason; no row", "PASS"),
      ("T4", 3, "Date typed 07/12/2026", "Exception queue; date not guessed", "FAIL"),
      ("T5", 3, "Phone with spaces and a dash", "Cleaned to digits; row added", "PASS"),
      ("T6", 4, "Same request ID submitted twice", "One row; second logged as duplicate", "FAIL"),
      ("T7", 5, "Quantity 500", "Accepted (limit included)", "PASS"),
      ("T8", 5, "Quantity 501", "Exception queue", "PASS"),
      ("T9", 5, "Quantity 0", "Exception queue", "PASS"),
      ("T10", 5, "Message field empty", "Row added with empty note", "PASS"),
      ("T11", 6, "Band value E (not on list)", "Review queue; not mapped", "PASS"),
      ("T12", 7, "Amount above approval limit", "Approval requested; nothing sent", "PASS"),
      ("T13", 8, "Notification step disconnected", "Failure logged; alert sent; no row left half-written", "FAIL"),
      ("T14", 1, "Form submitted outside office hours", "Same as T1", "PASS"),
      ("T15", 3, "Name with an apostrophe and an accent", "Stored unchanged", "PASS"),
      ("T16", 4, "Same person, a different request ID", "Two rows (different requests)", "PASS"),
    ]
    n = len(cases); fails1 = [c for c in cases if c[4] == "FAIL"]; passes1 = n - len(fails1)
    assert (n, len(fails1), passes1) == (16, 3, 13)
    std_cov = sorted({c[1] for c in cases}); assert std_cov == list(range(1, 9))
    per_std = {k: sum(1 for c in cases if c[1] == k) for k in range(1, 9)}
    assert sum(per_std.values()) == 16
    tbl_cases = tbl(["Test", "Std case", "What is tried", "Expected (written first)", "Run 1"],
                    [(c[0], c[1], c[2], c[3], c[4]) for c in cases], ["l", "c", "l", "l", "l"])
    defects = [("D1", "T4", "Date 07/12/2026 stored as 7 December", "Rule for date format missing in the data map", "Added format rule; any other format goes to exceptions"),
               ("D2", "T6", "Two rows for one request ID", "No lookup before create", "Added lookup by request ID; log 'duplicate'"),
               ("D3", "T13", "Alert sent but one row existed without owner notified", "Row created before notification step", "Moved the log and notification into one step order; wrote row last")]
    tbl_def = tbl(["ID", "Found by", "What happened", "Cause", "Fix"], defects, ["l", "l", "l", "l", "l"])
    # AI step test: 40 labelled examples. rows = true label; cols = Billing, Delivery, Product, Other, Review
    labels = ["Billing", "Delivery", "Product", "Other"]
    M = {"Billing": [8, 1, 0, 0, 1], "Delivery": [1, 8, 0, 0, 1], "Product": [0, 1, 7, 1, 1], "Other": [1, 0, 1, 7, 1]}
    assert all(sum(v) == 10 for v in M.values())
    correct = sum(M[l][i] for i, l in enumerate(labels)); review = sum(v[4] for v in M.values())
    wrong = 40 - correct - review
    assert (correct, review, wrong) == (30, 4, 6)
    cm_rows = [(l, *M[l], sum(M[l])) for l in labels]
    tbl_cm = tbl(["True label", "Called Billing", "Called Delivery", "Called Product", "Called Other", "Sent to review", "Total"], cm_rows, ["l", "r", "r", "r", "r", "r", "r"])
    colsum = [sum(M[l][i] for l in labels) for i in range(4)]
    assert colsum == [10, 10, 8, 8]
    prec = [M[l][i] / colsum[i] for i, l in enumerate(labels)]
    assert [round(p, 3) for p in prec] == [0.8, 0.8, 0.875, 0.875]
    # zero-failure bound
    def ub(n, conf=0.95): return 1 - (1 - conf) ** (1 / n)
    zb = [(k, f"{ub(k)*100:.1f}%", f"{300/k:.1f}%") for k in (20, 30, 50, 100)]
    assert [r[1] for r in zb] == ["13.9%", "9.5%", "5.8%", "3.0%"], zb
    assert zb[2][2] == "6.0%"
    tbl_zb = tbl(["Test cases, all correct", "Upper bound on the true error rate (95%)", "Quick rule 3 / n"], zb, ["r", "r", "r"])
    return f"""# Chapter 16: Writing and Running a Test Plan

Chapter 6 introduced eight standard test cases and the rule that expected results are written before a run. This chapter shows a complete plan for one automation, how failures are logged and fixed, how to test an AI step with a table of counts, and how little a clean run of test cases proves. The automation and every figure are invented. No live automation or AI tool was run to produce the results shown; they illustrate how to record a plan, and your own plan will have your own cases.

## From eight standard cases to a full plan

The eight standard cases are the frame. For each automation, add at least one case per rule on the design card and one per edge of every limit (just inside, at, and just outside). An enquiry-intake automation with a required-field rule, a date rule, a quantity limit of 1 to 500, a band list and a duplicate rule needs far more than eight rows. The plan below has {n}. The column "Std case" maps each row to the standard case it extends; the counts are {', '.join(f'case {k}: {v}' for k, v in per_std.items())}, total {sum(per_std.values())}, so every standard case has at least one row.

{tbl_cases}
## Reading the first run

Run 1 shows {passes1} passes and {len(fails1)} failures, 13 + 3 = {n}. The failures are the useful part of the plan: they are the bugs found before a customer found them. Each goes into a defect log with its cause and its fix. Record them in the same form every time:

{tbl_def}
After the fixes, the **whole plan** is run again, all {n} cases, not just T4, T6 and T13. The reason is regression: a fix can break something that passed. In the example, moving the log step in D3 could have affected T1, so T1 is re-run too. Record Run 2 beside Run 1 and mark the date, the version of the design card and the tester. A plan with 16 of 16 on the current version is the go-live condition from Chapter 6.

## Testing an AI step

An AI step is tested differently, because the same input may not always give the same output and because the answer is a judgement. The plan: collect a set of real-looking, **synthetic or redacted** examples whose correct label you decided in advance, run each through the step, and fill in a table of counts. The invented test below has 40 examples, 10 per label, with a fixed list of four labels plus a route to human review when the step cannot decide:

{tbl_cm}
Reading it: {correct} of 40 correct (8 + 8 + 7 + 7), {review} sent to review (1 + 1 + 1 + 1), and {wrong} confidently wrong (1 + 1 + 2 + 2). The last number is the one that matters, because a confident wrong label travels onward unless a rule or a person stops it. {wrong} of 40 is {wrong / 40 * 100:.0f}%. Per label, of the items the step called Billing, 8 of 10 truly were; Delivery 8 of 10; Product 7 of 8; Other 7 of 8. The mistakes are not spread evenly: look at which labels get confused and fix the label definitions or the examples in the prompt before accepting the step.

What this test does not show: whether 40 examples are representative of the real mix, whether a new model version or an edited prompt behaves the same (so repeat the test after any change), and what happens on kinds of message nobody thought to include. Decide the acceptance rule before the run, for example "no more than 2 confident errors in 40, and every error must be in a label that a person approves before use", and apply it as written.

## What a clean run proves, and how little

If an AI step or a rule gets every case in a test right, the true error rate is not zero. If the cases were independent and representative (a strong assumption that a hand-made list rarely satisfies), a run with no errors in n cases still allows an error rate up to about 1 - 0.05^(1/n) at 95% confidence. That is a calculation, not a measurement of your business:

{tbl_zb}
The "3 / n" shortcut is the same idea in its common approximate form. The lesson is plain: twenty clean cases still leave room for an error rate of one in seven. That is the reason Chapter 5 asks for a human approval point before any customer or money action, and the reason this book never treats a test result as a guarantee.

## Prompt: turn a design card into test cases

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is a design card with its rules and limits. Write test cases as a table with columns: test ID, standard case number from this list (1 normal, 2 missing required field, 3 wrong format, 4 duplicate, 5 edge value, 6 unexpected label, 7 human route, 8 forced failure), what is tried (synthetic values only), and the expected result. Include for each limit one case just inside, one at and one just outside. Do not write actual results. Mark any rule that is too vague to test as UNTESTABLE AS WRITTEN. Card: [paste]
```

## Hypothetical example

*A hypothetical bakery ("Crumb Lane", a fictional name) tested a label step on 30 messages and got 29 right and 1 wrong. The owner wrote in the plan that the one wrong message was a customer complaint labelled as a general question, and added a rule: any message containing a complaint word goes to a person whatever the label. The test was re-run after the prompt and the rule changed, and the count was recorded with the date.*

## Checklist

- [ ] Every rule and every limit on the card has at least one test case.
- [ ] Expected results are written before Run 1.
- [ ] Every failure is in the defect log with its cause and fix.
- [ ] The whole plan is re-run after any fix.
- [ ] An AI step has a count table and an acceptance rule written beforehand.
- [ ] A clean test is described as "no errors found in n cases", not "no errors".

## Common mistakes

- **Writing expected results after seeing the actual ones.**
- **Re-running only the cases that failed.**
- **Reading a clean run as a guarantee.**
"""

# ---------------------------------------------------------------- Chapter 17
def ch17():
    review = dt.date(2026, 12, 1)
    conns = [("C1", "Form tool to sheet", "Edit one named sheet", "Owner", "2026-11-28", "Sheet editor"),
             ("C2", "Sheet to email sender", "Send from one shared mailbox", "Owner", "2026-11-30", "Mailbox send only"),
             ("C3", "Old CRM trial", "Full account", "Former assistant", "2026-06-02", "Admin"),
             ("C4", "Document store", "Read and write one folder", "Owner", "2026-11-25", "Folder editor"),
             ("C5", "Calendar", "Read free/busy", "Owner", "2026-09-10", "Read only"),
             ("C6", "AI service key", "Used by label step", "Owner", "2026-11-29", "Usage-limited key"),
             ("C7", "Payments dashboard", "Read reports", "Owner", "2026-08-15", "Read only")]
    out = []
    for cid, name, use, owner, last, role in conns:
        d = dt.date.fromisoformat(last); days = (review - d).days
        flag = "Review: unused 90 days or more" if days >= 90 else "In use"
        out.append((cid, name + (f" ({owner.lower()})" if owner != "Owner" else ""), role, last, days, "Review" if days >= 90 else "In use"))
    days = [r[4] for r in out]
    assert days == [3, 1, 182, 6, 82, 2, 108], days
    flagged = [r[0] for r in out if r[5] == "Review"]
    assert flagged == ["C3", "C7"]
    tbl_reg = tbl(["ID", "Connection", "Access level", "Last used", "Days idle", "Result"], out, ["l", "l", "l", "l", "r", "l"])
    return f"""# Chapter 17: Permissions, Secrets and Data Hygiene

**Read this first.** This chapter is general educational guidance prepared with AI assistance. It has not been reviewed by a security specialist, a lawyer or any other licensed professional, and it is not security, legal or data-protection advice. Rules about personal and financial data differ by country and sector, and breach and notification duties can apply to you. If your automation handles personal, health or financial data, or customer logins, take advice from a qualified person before you rely on it. Chapter 8 introduced the credentials rules; this chapter adds a register, a review routine and handling rules.

## Three principles

**Least privilege.** Give each connection only the access its steps need. OWASP's Secrets Management Cheat Sheet, an industry guide for developers, states the principle as "Enforce the principle of least privilege across all secrets infrastructure." In a no-code setting that means a connection that only appends rows to one sheet, not one that can read the whole drive, and a mailbox that can send from one address, not the owner's whole inbox. Whether your tools offer such narrow access varies by product and plan, so read what each connection will be able to do on the screen where you grant it, and record it.

**One home for every secret.** A password, key or token (a **secret**) lives in the place designed to hold it, such as the automation tool's own connection store or a password manager. It does not go in a design card, a sheet, a chat message, an email, a prompt or a screenshot. The OWASP guide makes the same point for developers: secrets should not be hard-coded into files and configuration where they can leak.

**Assume it can leak, and plan the response.** The same guide says rotation "must be triggered immediately upon suspected compromise" (in its words, for automated rotation of secrets). For a small business the plain version is: if a key may have been seen by someone who should not have it, replace it first and investigate afterwards.

## A connection register

List every connection each automation uses, with its owner, what it can do, and when it was last used. Review it on a fixed date. The invented register below was reviewed on 1 December 2026, with a rule written beforehand: a connection idle for 90 days or more is reviewed for removal.

{tbl_reg}
The days idle are computed from the review date: C3 last used 2 June 2026 is 182 days idle; C7, 15 August, is 108; C5, 10 September, is 82 and stays for now (it will cross 90 days on 9 December unless it is used). Two of seven connections are flagged: C3, an old trial that still holds full admin access under the name of a former assistant, and C7. The register shows the real risk: the most dangerous connection in the list is not the busy one but the forgotten one. For C3, the owner removes the connection in the issuing service, not only in the automation tool, and records the date.

## What never goes where

| Never put this | In here | Do this instead |
|---|---|---|
| Passwords, keys, tokens | Design cards, sheets, chat, prompts, screenshots, emails | Use the tool's connection store or a password manager |
| Full customer records | A prompt to an AI service | Redacted or synthetic examples; send identifiers and amounts only when the step needs them |
| Full personal data | A run log | Record identifiers; keep the data in the source |
| Live keys | A "test" copy | Use a separate test account or test data |
| Admin logins | Day-to-day connections | A named account with narrower rights |

**Screenshots and shared examples.** A screenshot of a flow, a log or an error can contain a key, a customer's name, an email address or a link that grants access. Before sharing one, enlarge it and read every line; crop it; black out the rest. Treat a screenshot posted in a group chat as published.

**Prompts.** Never tell a reader, a colleague or yourself to paste a real customer record into an AI tool to "see if it works". Test with synthetic records first. Whether and how a given AI service stores or learns from what you send depends on the provider and the plan; read that service's own current terms before sending anything real, and keep a dated note of what you read. This book does not state any provider's data practices.

## People coming and going

| Event | Actions |
|---|---|
| New helper joins | Create their own named account with the narrowest role; do not share the owner's login |
| Helper leaves | Remove their access in each service the same day; reassign ownership of each automation they owned; review the connections they created and replace any secret they could see |
| Tool or service is no longer used | Remove the connection in the issuing service; record the date in the register |
| Key may have been exposed | Replace it first; update the stored connection; check each service's own activity or usage view for use you do not recognise; record what happened |

## Prompt: review a redacted register

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not include any password, key, token, link that grants access, name or contact detail. Use short labels such as C1 and C2.
Below is a connection register with columns: ID, access level, last used date, owner role. Today's date is [date]. For each row, compute the days idle and show the arithmetic. List each row idle for [number] days or more, and each row whose access level is wider than its stated use. Return a table with columns: ID, days idle, concern in one line. Mark any row with a missing date as MISSING. Do not suggest tools. Register: [paste]
```

## Hypothetical example

*A hypothetical tuition centre ("Learn Path", a fictional name) shared a screenshot of a failing flow in a parents' group to ask for help. A parent noticed that the screenshot showed a link that opened the centre's enquiry sheet without a login. The centre replaced the link, changed its sharing settings to named people, and added a rule to the design card: every screenshot is read at full size and cropped before it leaves the office.*

## Checklist

- [ ] Every connection has an owner, a stated purpose and the narrowest access that works.
- [ ] No secret appears in any card, sheet, prompt, chat or screenshot.
- [ ] The register is reviewed on a fixed date with a written idle-days rule.
- [ ] Leavers' access is removed on the day, in each service.
- [ ] Test runs use test accounts and synthetic records.
- [ ] A qualified person has been asked about any personal, health or financial data.

## Common mistakes

- **Sharing the owner's admin login "just for now".**
- **Posting a screenshot without reading it at full size.**
- **Removing a connection from the tool but not from the service that issued it.**
"""

# ---------------------------------------------------------------- Chapter 18
def ch18():
    drills = [14, 9, 6]; mean = sum(drills) / 3
    assert round(mean, 2) == 9.67
    ks = [("Pause the trigger", "Stops new runs; items already running continue", "Under a minute", "Items that arrive meanwhile may wait or be missed; decide which"),
          ("Switch off the automation", "Stops all runs", "Under a minute", "Anything in progress; check the log"),
          ("Disconnect the account", "Cuts access even if the flow is still on", "A few minutes", "Other automations using the same connection also stop"),
          ("Manual-mode flag in the sheet", "Flow checks a cell and does nothing if it says STOP", "Seconds", "Needs the check in step 1 of the flow and a test of it"),
          ("Approval gate left closed", "Drafts are made but nothing is sent", "Seconds", "Only covers steps after the gate")]
    tbl_ks = tbl(["Switch", "What it does", "Time to apply", "Watch out"], ks, ["l", "l", "l", "l"])
    live = dt.datetime(2026, 11, 3, 9, 10); found = dt.datetime(2026, 11, 3, 12, 50)
    window = found - live; assert window == dt.timedelta(hours=3, minutes=40)
    runs = [dt.datetime(2026, 11, 3, h, m) for h, m in [(9, 15), (9, 40), (10, 5), (10, 20), (10, 55), (11, 10), (11, 30), (11, 50), (12, 5), (12, 20), (12, 40), (8, 55), (13, 5)]]
    affected = [r for r in runs if live <= r <= found]
    assert len(affected) == 11, len(affected)
    # change log rows
    chg = [("C-07", "14 Oct", "Add 'delivery date' field to the sheet map", "v1.2 to v1.3", "Matrix 16/16", "Done"),
           ("C-08", "3 Nov", "Change message wording; add band E", "v1.3 to v1.4", "Matrix 15/16 (T11 failed); rolled back 12:55", "Rolled back"),
           ("C-09", "5 Nov", "Re-do C-08 with band mapping fixed", "v1.3 to v1.5", "Matrix 17/17", "Done")]
    tbl_chg = tbl(["No", "Date (2026)", "Change", "Version", "Test result", "Outcome"], chg, ["l", "l", "l", "l", "l", "l"])
    log = [("1", "09:02", "REQ-3101", "success", "-", "-"),
           ("2", "09:17", "REQ-3102", "exception", "validate date", "Date not YYYY-MM-DD"),
           ("3", "09:31", "REQ-3103", "success", "-", "-"),
           ("4", "10:44", "REQ-3104", "retried", "send mail", "Service not answering; ok on try 2"),
           ("5", "11:20", "REQ-3105", "success", "-", "-"),
           ("6", "11:48", "REQ-3106", "failed", "send mail", "Connection expired"),
           ("7", "13:05", "REQ-3107", "success", "-", "-"),
           ("8", "13:40", "REQ-3107", "duplicate", "lookup", "Same request ID as run 7")]
    from collections import Counter
    c = Counter(r[3] for r in log); assert c == {"success": 4, "exception": 1, "retried": 1, "failed": 1, "duplicate": 1} and sum(c.values()) == 8
    tbl_log = tbl(["Run", "Time", "Record", "Outcome", "Step", "Message"], log, ["r", "l", "l", "l", "l", "l"])
    return f"""# Chapter 18: Rollback, Kill Switches and Logs You Can Use

Chapter 9 required that every change keep the previous version and that restoring it be tested once. This chapter makes those two ideas practical: ways to stop an automation quickly, how to practise a rollback, and what well-kept change and run logs look like. The business and its figures are invented.

## Five ways to stop

An automation that cannot be stopped in minutes is a liability. Decide, per automation, which switch you will use first, write it on the design card as the switch-off step, and test it once in a test copy.

{tbl_ks}
Pick the narrowest switch that stops the harm. If wrong messages are going out, the approval gate or the pause is enough. If a key is exposed, disconnecting the account matters more than anything inside the flow. The "manual-mode flag" works only if you built the check into the flow and tested it; it is a design choice, not a feature to assume.

## Versions that you can name

Give each version a number and keep the earlier one: v1.0 for the first live version; a small edit (wording, a limit) raises the second number (v1.1); a change to the steps or the data map raises the first (v2.0). Record in the change log which version is live. If your tool keeps its own history, check how to restore from it and what it restores (steps only, or also settings and connections?), and write that down after you try it.

## A rollback drill

A rollback is useful only if it works under pressure. Do a drill each quarter on a test copy: set a stopwatch, put the live version aside, restore the previous one, run the full matrix, and write the time. The invented drill times were {drills[0]}, {drills[1]} and {drills[2]} minutes, mean ({drills[0]} + {drills[1]} + {drills[2]}) / 3 = {mean:.1f} minutes. The first was slow because nobody knew where the old version lived; the notes after drill 1 fixed that. Keep the times on the card: they tell you whether "restore in minutes" is true.

## When a bad version is live: sizing the clean-up

*In the invented example below, a changed message went live on 3 November 2026 at 09:10 and was found wrong at 12:50: a window of 3 hours 40 minutes. The run log shows 13 runs on that day; two of them (08:55 and 13:05) fall outside the window. That leaves {len(affected)} runs inside it, and those {len(affected)} items are the clean-up list: check each outgoing message, correct what must be corrected, and note each in the log. The arithmetic matters because it turns "something went wrong this morning" into a list of exactly who to check.*

## A change log that works

One line per change, written before the change is made and completed after. Each change here was approved in writing by the owner before it went live; a real log has an approver column:

{tbl_chg}
Look at C-08: the matrix failed one case (T11, a band value not handled), the change was rolled back at 12:55 and the version went back to v1.3. Nothing is hidden. C-09 repeats the change with the fix and a test plan of 17 cases (one new case was added for the failure). A change log with only successes tells you nothing.

## A run log that works

One line per run, with the fields from Chapter 7. Eight invented lines, all from the enquiry-intake automation, version v1.5, on 9 November 2026 (those three fields are repeated on every real line; they are shown once here to save width):

{tbl_log}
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
"""
