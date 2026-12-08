from h import *
import re

# ---------------------------------------------------------------- Chapter 11
def ch11():
    # (process, runs per month, minutes per run, F, R, D, S)  F=frequency R=rule clarity D=data readiness S=error safety (5 = a mistake is cheap and visible)
    P = [
     ("Website enquiry to enquiry sheet", 240, 4, 5, 5, 4, 4),
     ("Invoice reminder when 7 days overdue", 60, 6, 4, 5, 4, 3),
     ("File scanned documents into client folders", 440, 2, 5, 4, 3, 4),
     ("Booking confirmation message", 180, 3, 5, 5, 4, 3),
     ("Weekly sales summary from the order sheet", 4, 45, 2, 4, 4, 4),
     ("Label support emails by topic (AI step)", 300, 1.5, 5, 3, 3, 3),
     ("Approve a refund", 25, 10, 3, 2, 3, 1),
     ("Update stock counts from supplier file", 20, 20, 3, 4, 2, 3),
     ("Onboard a new employee (accounts and access)", 3, 90, 1, 3, 3, 1),
     ("Post-event thank-you email", 30, 5, 3, 5, 5, 4),
    ]
    def vband(minutes):
        return 1 if minutes < 60 else 2 if minutes < 180 else 3 if minutes < 480 else 4 if minutes < 960 else 5
    W = dict(F=1, R=2, D=2, S=2, V=1)
    assert sum(W.values()) == 8
    rows = []; res = {}
    for name, runs, mins, F, R, D, S in P:
        total_min = runs * mins
        V = vband(total_min)
        score = W["F"]*F + W["R"]*R + W["D"]*D + W["S"]*S + W["V"]*V
        if S <= 2: verdict = "Keep with a person"
        elif R < 3 or D < 3: verdict = "Fix first"
        elif score >= 33: verdict = "Build now"
        else: verdict = "Later"
        res[name] = (total_min, V, score, verdict)
        rows.append((name, f"{total_min:g}", V, F, R, D, S, score, verdict))
    cnt = {k: sum(1 for r in rows if r[8] == k) for k in ("Build now", "Later", "Fix first", "Keep with a person")}
    assert sum(cnt.values()) == 10
    # spot checks by hand
    assert res["Website enquiry to enquiry sheet"][:3] == (960.0, 5, 5+10+8+8+5)   # 36
    assert res["Invoice reminder when 7 days overdue"][:3] == (360, 3, 4+10+8+6+3)  # 31
    assert res["Weekly sales summary from the order sheet"][:3] == (180, 3, 2+8+8+8+3)  # 29
    assert cnt == {"Build now": 3, "Later": 4, "Fix first": 1, "Keep with a person": 2}
    assert res["File scanned documents into client folders"][2] == 31 and res["Booking confirmation message"][2] == 33 and res["Post-event thank-you email"][2] == 33
    assert res["Approve a refund"][:3] == (250, 3, 3+4+6+2+3)  # 18
    top = sorted(rows, key=lambda r: -r[7])
    grid = tbl(["Process", "Minutes a month", "Value band", "F", "R", "D", "S", "Score of 40", "Verdict"], rows,
               ["l", "r", "c", "c", "c", "c", "c", "r", "l"])
    return f"""# Chapter 11: Choosing What to Automate

Chapters 1 to 10 gave you the method for one automation. The harder question comes before it: with a dozen jobs that could be automated, which one first, which later, and which not at all? Part V adds tools for design, and this chapter gives the first of them, a scoring method you can run in an hour with a pencil or a spreadsheet. Every business name, number and score in this chapter is invented to show the arithmetic. They are not benchmarks and they are not measurements of any real business.

## Four questions and a gate

For each candidate process, answer four things on a scale of 1 to 5.

- **F, frequency.** How often does it happen? 1 is a few times a year; 5 is several times a day.
- **R, rule clarity.** Could you write the rule on one page so that a stranger would get the same answer? 1 is "it depends on my judgement"; 5 is a plain if-then rule.
- **D, data readiness.** Is the input already in a structured place with consistent values? 1 is scattered messages and paper; 5 is a form or sheet with required fields.
- **S, error safety.** If the automation gets one case wrong and nobody notices for a week, how bad is it? 5 means a cheap, visible, easily reversed mistake. 1 means money moves, a customer is wrongly refused, or a legal or personal-data issue follows.

A fifth number is computed, not guessed. **V, value band.** Multiply runs per month by minutes per run to get minutes a month. Then use the bands: under 60 minutes is 1; 60 to 179 is 2; 180 to 479 is 3; 480 to 959 is 4; 960 or more is 5. Use your own measured minutes where you have them, and a stated estimate where you do not.

The **score** is a weighted sum, with weights written down before you score: F x 1, R x 2, D x 2, S x 2, V x 1, for a maximum of 40. The weights say that clear rules, ready data and safe errors matter more than raw volume. Change the weights if your situation differs, but change them before you look at the results.

Then apply the **gate**, in this order:

1. If S is 2 or lower, the verdict is **Keep with a person**, whatever the score. An automation may still prepare information, but a person decides and acts.
2. Otherwise, if R or D is below 3, the verdict is **Fix first**: clarify the rule or clean the data, then score again.
3. Otherwise, a score of 33 or more is **Build now**, and anything lower is **Later**.

The 33-point line is an example; set yours so that no more than two or three processes land in "Build now" at once, because the 90-day plan in Chapter 10 adds one automation at a time.

## Ten processes, scored

The table scores ten invented processes for an invented business. The minutes columns come from the runs and minutes in the note below the table; the scores come from the weights above and were computed by a script, then spot-checked by hand.

{grid}
Inputs behind the first column, in the order shown: runs per month times minutes per run were 240 x 4, 60 x 6, 440 x 2, 180 x 3, 4 x 45, 300 x 1.5, 25 x 10, 20 x 20, 3 x 90 and 30 x 5.

Check one row by hand. "Website enquiry to enquiry sheet" has F=5, R=5, D=4, S=4. Its 240 runs of 4 minutes make 960 minutes, which is value band 5. The score is 5x1 + 5x2 + 4x2 + 4x2 + 5x1 = 5 + 10 + 8 + 8 + 5 = 36 of 40, and it passes both gates, so the verdict is Build now. Check another: "Approve a refund" has S=1, so the gate returns Keep with a person before the score (18 of 40) is even considered.

Result of the rule on these ten: {cnt['Build now']} Build now, {cnt['Later']} Later, {cnt['Fix first']} Fix first, {cnt['Keep with a person']} Keep with a person.

## What the scores do and do not tell you

The scores put a conversation on paper. They do not prove that a process is a good automation. Three cautions follow.

**The inputs are opinions.** Two people can give the same task a 3 and a 5 for rule clarity. Score together, and write one sentence of reason beside any 1, 2 or 5.

**Small changes can move a process across the line.** In the example, "Invoice reminder" and "File scanned documents" each score 31 of 40, two points under the line, while "Booking confirmation" and the thank-you email score 33 and sit on it. One point on one question would reorder them. A process within two or three points of the line is a judgement call; look at the reasons, not the number.

**A high score does not remove the need for the other chapters.** A "Build now" process still needs a data map (Chapter 2), a design card (Chapter 3) and the full test matrix (Chapter 6).

## Prompt: turn a rough list into a scoring sheet

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details, account numbers or passwords.
Below is my list of business processes, each with runs per month and minutes per run. Make a table with one row per process and these columns: process, minutes per month (runs x minutes), and value band using these bands: under 60 = 1, 60 to 179 = 2, 180 to 479 = 3, 480 to 959 = 4, 960 or more = 5. Show the arithmetic for each row. Leave the F, R, D and S columns empty for me to fill in. Mark any row with a missing number as MISSING INPUT. Do not guess any number. List: [paste]
```

## Worked example: a one-point disagreement

*An invented dental-lab office ("Bright Cast", a fictional name) scored "Invoice reminder when 7 days overdue" as S=3, because a reminder sent to a customer who has already paid is embarrassing but easily corrected. The office manager argued for S=2, because one wrong reminder to a large customer could cost goodwill. At S=3 the process scores 31 and lands in Later; at S=2 the gate sends it to Keep with a person. Either way it is not built first. They wrote down a middle path: start with the thank-you email and the enquiry sheet, and revisit the reminder as a draft that a person approves (Chapter 5) once those have four weeks of logged errors. The score did not settle the matter; it showed exactly what they disagreed about.*

## Checklist

- [ ] The scoring weights and the gate are written before any process is scored.
- [ ] Minutes a month come from measured or clearly estimated runs and minutes.
- [ ] Every process with S of 2 or lower is marked Keep with a person.
- [ ] No more than two or three processes are marked Build now at one time.
- [ ] Every 1, 2 and 5 has a one-sentence reason.

## Common mistakes

- **Scoring the exciting process instead of the repeated one.**
- **Moving the line after seeing the results.**
- **Treating a computed score as more reliable than the opinions behind it.**
"""

# ---------------------------------------------------------------- Chapter 12
def ch12():
    steps = [
     # (no, who, what, touch_min, wait_min)
     (1, "Customer", "Submits the website enquiry form", 0, 0),
     (2, "Office", "Notices the form email, opens it", 2, 95),
     (3, "Office", "Copies details into the enquiry sheet", 6, 0),
     (4, "Office", "Checks diary for the requested date", 3, 0),
     (5, "Owner", "Reads the sheet row, decides if it fits", 4, 240),
     (6, "Office", "Writes and sends the reply", 8, 0),
     (7, "Customer", "Reads and answers", 0, 720),
     (8, "Office", "Updates the sheet status", 2, 0),
    ]
    touch = sum(s[3] for s in steps); wait = sum(s[4] for s in steps)
    assert touch == 25 and wait == 1055
    cycle = touch + wait
    assert cycle == 1080
    share = touch / cycle
    assert round(share * 100, 1) == 2.3
    # internal-only cycle: exclude customer's own wait (step 7) -> time until reply is sent
    wait_internal = wait - 720
    reply_after = sum(s[3] + s[4] for s in steps[:6])  # steps 1..6
    assert reply_after == 2+95+6+3+4+240+8 == 358
    tbl_as = tbl(["No", "Who", "Action", "Touch (min)", "Wait before (min)"],
                 [(a, b, c, d, e) for a, b, c, d, e in steps], ["r", "l", "l", "r", "r"])
    # to-be
    steps2 = [
     (1, "Customer", "Submits the form", 0, 0),
     (2, "Automation", "Adds the sheet row, checks required fields, notifies the owner", 0, 1),
     (3, "Owner", "Reads the row, marks fits / does not fit", 4, 240),
     (4, "Automation", "Drafts the reply from the template; waits for approval", 0, 0),
     (5, "Office", "Reads the draft, edits, approves", 3, 60),
     (6, "Automation", "Sends the reply and updates the status", 0, 0),
    ]
    touch2 = sum(s[3] for s in steps2); wait2 = sum(s[4] for s in steps2)
    assert (touch2, wait2) == (7, 301)
    reply_after2 = touch2 + wait2
    assert reply_after2 == 308
    # explicit: as-is staff touch minutes per enquiry = 25; to-be = 7; difference 18
    assert touch - touch2 == 18
    per_month = 240
    hours_saved = per_month * (touch - touch2) / 60
    assert hours_saved == 72.0
    tbl_to = tbl(["No", "Who", "Action", "Touch (min)", "Wait before (min)"],
                 [(a, b, c, d, e) for a, b, c, d, e in steps2], ["r", "l", "l", "r", "r"])
    handoffs_as = sum(1 for i in range(1, len(steps)) if steps[i][1] != steps[i-1][1])
    handoffs_to = sum(1 for i in range(1, len(steps2)) if steps2[i][1] != steps2[i-1][1])
    assert (handoffs_as, handoffs_to) == (5, 5)
    return f"""# Chapter 12: Mapping the Process Before You Build

An automation copies a process. If the process is unclear, the automation will be a fast, quiet version of the confusion. A process map is a plain list of who does what, in what order, with how long each step takes and how long the work then waits. It takes an hour for a small process. It is the best evidence you will have for what to automate, and the baseline you will compare against later. The business and the figures in this chapter are invented for illustration.

## What to write down

Walk through the last real case with the person who did it, not the case as the procedure document says it should go. For each step write:

- **Who** acts: a person's role, a customer, or an app.
- **Action:** one verb and one object ("copies details into the sheet").
- **Touch time:** minutes of hands-on work, in whole minutes, from a short observation or the person's honest estimate.
- **Wait before:** minutes the work sat before this step began. Waiting is usually the larger number.
- **Where the data lives** at that point, and any decision made.

Three more things to mark on the map: each **handoff** (the work changes hands), each **decision** (somebody chooses between paths), and each **copy** (the same data typed or pasted into a second place). Copies are the most common source of errors that automation removes.

## The as-is map: an enquiry for a hire business

The invented business takes enquiries through a website form. The table is one real-looking case, not an average. The times are the minutes recorded for that case.

{tbl_as}
Add the columns. Touch time: 0 + 2 + 6 + 3 + 4 + 8 + 0 + 2 = {touch} minutes. Waiting: 0 + 95 + 0 + 0 + 240 + 0 + 720 + 0 = {wait} minutes. The cycle time from form to the customer's answer is {touch} + {wait} = {cycle} minutes, about 18 hours. Touch time is {touch} / {cycle} = {share*100:.1f}% of the cycle. The customer's own thinking time (720 minutes) is outside the business's control, so the figure that matters most is the time until the reply is sent, which is steps 1 to 6: 2 + 95 + 6 + 3 + 4 + 240 + 8 = {reply_after} minutes, just under six hours.

Two things stand out. First, 95 minutes passed before anybody noticed the form email, and 240 more before the owner looked at the row. Neither wait is work. An automation that adds the row and notifies the owner removes the copying (steps 3 and 8's update) and shortens the first wait. Second, the owner's decision in step 5 is a human judgement: whether the enquiry fits. It stays a human step.

## The to-be map

Redraw the same process with the automation in place, using the same columns. The waits you cannot change (the owner's reading time) are kept as they were, not wished away. The one-minute wait in step 2 is an assumption: how quickly your tool notices a new form entry depends on the tool and its settings, so read your tool's documentation and measure it in testing.

{tbl_to}
Touch time to-be: 0 + 0 + 4 + 0 + 3 + 0 = {touch2} minutes. Waiting: 1 + 240 + 60 = {wait2} minutes. Time until the reply is sent: {touch2} + {wait2} = {reply_after2} minutes, against {reply_after} before, a change driven mostly by the assumed shorter first wait. The staff touch time falls from {touch} to {touch2} minutes per enquiry, a difference of {touch - touch2} minutes. At 240 enquiries a month that is 240 x {touch - touch2} / 60 = {hours_saved:.0f} hours a month before subtracting the checking time (Chapter 20 shows how to net it off). The count of handoffs is {handoffs_as} before and {handoffs_to} after: automation does not remove the owner's decision or the approval, only the copying.

## From the map to the design card

Each row of the to-be map becomes one step on the design card (Chapter 3) in the form "When [condition], [action] using [data], and record [result] in [log]". Each place where data is copied becomes a row in the data map (Chapter 2). Each decision stays as a human approval point, or becomes an explicit rule only if you can write it so a stranger reaches the same answer.

## Prompt: turn notes into a step table

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste names, contact details or account numbers.
Below are my notes on one process. Turn them into a table with columns: number, who, action (one verb and one object), touch minutes, wait minutes before the step, and decision or copy marked yes or no. Use only what the notes say. Mark any missing time as MISSING and do not guess it. After the table, add the totals of touch minutes and wait minutes and show the arithmetic. Notes: [paste]
```

## Hypothetical example

*A hypothetical garden-centre office ("Green Row", a fictional name) mapped its special-order process and found a step nobody had listed: an assistant re-typed each order into a second sheet kept "for the van driver". The second sheet was the cause of two wrong-quantity deliveries in a quarter. The fix needed no tool: the driver's list became a filtered view of the first sheet, and the typing step disappeared before anything was automated.*

## Checklist

- [ ] The map follows a real recent case, not the written procedure.
- [ ] Every step has a who, one action, a touch time and a wait before it.
- [ ] Handoffs, decisions and copies are marked.
- [ ] Totals are added and the arithmetic is written down.
- [ ] The to-be map keeps human decisions and unchangeable waits as they were.

## Common mistakes

- **Mapping the procedure document instead of what happens.**
- **Counting only touch time and ignoring waits.**
- **Assuming the tool will react instantly without measuring it.**
"""

# ---------------------------------------------------------------- Chapter 13
def ch13():
    # polling delay
    intervals = [1, 5, 15, 60]
    prow = [(n, "0 to %d" % n, f"{n/2:g}") for n in intervals]
    assert prow[2] == (15, "0 to 15", "7.5")
    tbl_poll = tbl(["Check interval (min)", "Range of wait (min)", "Average wait (min)"], prow, ["r", "l", "r"])
    # dedupe example: incoming request IDs
    ids = ["R101", "R102", "R102", "R103", "R104", "R101", "R105", "R106", "R106", "R106", "R107", "R108"]
    seen = []; acts = []
    for i, x in enumerate(ids, 1):
        if x in seen: acts.append((i, x, "Duplicate: log, do nothing"))
        else: seen.append(x); acts.append((i, x, "New: create row"))
    assert len(ids) == 12 and len(seen) == 8
    dups = len(ids) - len(seen)
    assert dups == 4
    tbl_dedupe = tbl(["Arrival", "Request ID", "Action"], acts, ["r", "l", "l"])
    # routing: first-match-wins
    rules = [("Amount over 50,000", lambda e: e["amt"] > 50000, "Owner review"),
             ("Topic is refund", lambda e: e["topic"] == "refund", "Refund queue"),
             ("Customer type is repeat", lambda e: e["rep"], "Account manager"),
             ("Otherwise", lambda e: True, "General queue")]
    enq = [dict(i="E1", amt=12000, topic="quote", rep=False), dict(i="E2", amt=80000, topic="refund", rep=True),
           dict(i="E3", amt=3000, topic="refund", rep=False), dict(i="E4", amt=9000, topic="quote", rep=True),
           dict(i="E5", amt=50000, topic="quote", rep=False), dict(i="E6", amt=50001, topic="quote", rep=False)]
    out = []
    for e in enq:
        for name, f, dest in rules:
            if f(e): out.append((e["i"], f"{e['amt']:,}", e["topic"], "yes" if e["rep"] else "no", name, dest)); break
    assert [o[5] for o in out] == ["General queue", "Owner review", "Refund queue", "Account manager", "General queue", "Owner review"]
    tbl_route = tbl(["ID", "Amount", "Topic", "Repeat", "First rule that matched", "Goes to"], out, ["l", "r", "l", "c", "l", "l"])
    # batching
    rows_waiting, batch = 130, 50
    runs = -(-rows_waiting // batch)
    assert runs == 3 and [min(batch, rows_waiting - batch*i) for i in range(runs)] == [50, 50, 30]
    return f"""# Chapter 13: Trigger and Action Patterns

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

{tbl_poll}
The table is arithmetic about an interval you must look up. It makes one design point: if a task must start within five minutes of an event, a tool that checks every 15 minutes cannot promise it. Record the interval you found, its source and the date on the design card.

## Duplicates and the idempotence habit

An operation is **idempotent** if doing it several times has the same effect as doing it once. MDN's glossary defines the term this way for HTTP methods: "the intended effect on the server of making a single request is the same as the effect of making several identical requests". An engineering article on retries from Amazon makes the practical point: operations with side effects are not safe to repeat unless they are idempotent. Neither is a statement about your tool, but the lesson transfers to every automation. If a step can run twice for the same item (because a trigger fired twice, because a person re-submitted a form, or because you re-run a failed batch), the design must make the second run harmless.

The simplest habit is a **key**: an identifier that is unique per real-world item, such as a request number. Before creating anything, look the key up. If it exists, do nothing and log "duplicate". The table shows twelve arrivals of eight distinct requests:

{tbl_dedupe}
Eight rows are created and four are logged as duplicates (12 - 8 = {dups}). Without the lookup, the sheet would hold twelve rows and the customer for R106 would receive three confirmation messages. Prefer a step that **updates or creates by key** over a step that only creates. Do not use a name, an email or a time as a key if two real items can share it.

## Branches: first match wins, and say what happens if none do

Write branching rules as a numbered list and state the order. The first rule that matches decides; later rules are not consulted. Always finish with an "otherwise" rule so nothing falls through unseen. Six invented enquiries run through four rules:

{tbl_route}
Look at E5 and E6: the rule says "over 50,000", so 50,000 does not go to the owner and 50,001 does. That is the edge case that Chapter 6 case 5 exists to test. Look at E2: it matches three rules (over 50,000, refund, repeat), but only the first applies. If the owner would rather have refunds above the limit in the refund queue, the rule order is the whole change.

## Loops and batches

A step that repeats for each item in a list needs three tests: an empty list, a one-item list, and a list larger than any limit your tool applies. Also decide what happens when item 7 of 20 fails: stop, or log it and carry on. The safer default for business records is to carry on and put the failed item in the exception queue (Chapter 7), so one bad row does not hide thirteen good ones. When a limit exists, process in batches: 130 waiting rows with a batch size of 50 take {runs} runs of 50, 50 and 30 rows (50 + 50 + 30 = 130).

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
"""

# ---------------------------------------------------------------- Chapter 14
def check(rec):
    import re as _re
    r = []
    if not rec["name"].strip(): r.append("Name missing")
    digits = _re.sub(r"[ \-]", "", rec["phone"])
    if not (digits.isdigit() and len(digits) == 10): r.append("Phone not 10 digits")
    e = rec["email"]
    if not _re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", e): r.append("Email shape wrong")
    try:
        import datetime
        d = datetime.date.fromisoformat(rec["date"])
        if d < datetime.date(2026, 11, 1) or d > datetime.date(2027, 3, 31): r.append("Date outside window")
    except ValueError:
        r.append("Date not YYYY-MM-DD")
    q = rec["qty"]
    if not (q.isdigit() and 1 <= int(q) <= 500): r.append("Quantity not 1 to 500")
    if rec["band"] not in ("A", "B", "C", "D"): r.append("Band not in list")
    return r

def ch14():
    recs = [
     dict(id="R201", name="Sample A", phone="98765 43210", email="a@example.com", date="2026-12-05", qty="40", band="B"),
     dict(id="R202", name="", phone="9876543211", email="b@example.com", date="2026-12-06", qty="12", band="A"),
     dict(id="R203", name="Sample C", phone="98765-43212", email="c@example", date="2026-12-07", qty="25", band="C"),
     dict(id="R204", name="Sample D", phone="987654321", email="d@example.com", date="07/12/2026", qty="10", band="B"),
     dict(id="R205", name="Sample E", phone="9876543214", email="e@example.com", date="2026-12-09", qty="0", band="D"),
     dict(id="R206", name="Sample F", phone="9876543215", email="f@example.com", date="2026-12-10", qty="600", band="A"),
     dict(id="R207", name="Sample G", phone="9876543216", email="g@example.com", date="2026-12-11", qty="30", band="E"),
     dict(id="R208", name="Sample H", phone="9876543217", email="h@example.com", date="2025-12-12", qty="18", band="A"),
     dict(id="R209", name="Sample I", phone="98765 43218", email="i@example.com", date="2027-01-15", qty="75", band="C"),
     dict(id="R210", name="Sample J", phone="phone later", email="j@example.com", date="2026-12-14", qty="5", band="B"),
     dict(id="R211", name="Sample K", phone="9876543220", email="k@@example.com", date="2026-12-15", qty="50", band="D"),
     dict(id="R212", name="Sample L", phone="9876543221", email="l@example.com", date="2026-12-16", qty="500", band="A"),
    ]
    results = [(r["id"], check(r)) for r in recs]
    exp = {"R201": [], "R202": ["Name missing"], "R203": ["Email shape wrong"], "R204": ["Phone not 10 digits", "Date not YYYY-MM-DD"],
           "R205": ["Quantity not 1 to 500"], "R206": ["Quantity not 1 to 500"], "R207": ["Band not in list"],
           "R208": ["Date outside window"], "R209": [], "R210": ["Phone not 10 digits"], "R211": ["Email shape wrong"], "R212": []}
    assert dict(results) == exp
    ok = sum(1 for _, r in results if not r); bad = len(results) - ok
    assert (ok, bad) == (3, 9)
    reasons = sum(len(r) for _, r in results); assert reasons == 10
    rows = [(i, "; ".join(r) if r else "Accepted", "Exception queue" if r else "Continue") for i, r in results]
    tbl_res = tbl(["Request", "Rule results", "Route"], rows, ["l", "l", "l"])
    # invoice consistency check for AI-extracted values
    inv = [("INV-1", [1200, 800, 500], 2500, 0), ("INV-2", [4500, 1500], 6000, 0), ("INV-3", [300, 300, 300], 1000, 0),
           ("INV-4", [2000, 2000, 450], 4450, 0), ("INV-5", [750, 250], 1250, 0), ("INV-6", [1800, 200, 100], 2100, 0)]
    irows = []
    for n, lines, tot, _ in inv:
        s = sum(lines); ok_ = s == tot
        irows.append((n, " + ".join(map(str, lines)), s, tot, "Match" if ok_ else f"Differs by {abs(s-tot)}"))
    assert [r[4] for r in irows] == ["Match", "Match", "Differs by 100", "Match", "Differs by 250", "Match"]
    tbl_inv = tbl(["Document", "Extracted lines", "Sum of lines", "Extracted total", "Check"], irows, ["l", "l", "r", "r", "l"])
    return f"""# Chapter 14: Validation Rules in Practice

Chapter 2 asked for a data map and Chapter 5 for validation after every AI step. This chapter turns both into a working catalogue of rules, then applies them to a batch of records so you can see which rules catch what. A rule is a test with a yes or no answer that a person who cannot see the data could still apply. Every record, name and number here is synthetic.

## A catalogue of rules

| Kind of rule | Plain statement | Example | Watch out for |
|---|---|---|---|
| Presence | A required field has a value | Name is not empty after trimming spaces | A single space or a dash counts as filled unless you test for it |
| Type | The value is the right kind | Quantity is a whole number | "12 units" is text, not a number |
| Range | The number lies within limits | Quantity from 1 to 500 | Decide whether the limits are included |
| Length and shape | Digits, length or pattern | Phone has ten digits after removing spaces and dashes | The right length depends on your market; write your own rule |
| Date | A real date in one agreed format and window | YYYY-MM-DD, within the planning window | Day and month swapped in 07/12/2026 |
| List | The value is on the allowed list | Budget band is A, B, C or D | Capital letters, spaces, "Other" |
| Uniqueness | The key has not been seen before | Request number is new | Same person, different request |
| Cross-field | Two fields agree | Sum of lines equals total | Rounding; missing lines |
| Cross-system | The value exists in another list | Product code is in the price list | The list itself is out of date |

An email check that tests the shape (one @, something before it, a dot in the part after it) can only reject obvious typing errors; it cannot tell whether the address exists or belongs to the person. State that limit on the design card instead of implying more assurance.

## Applying the rules to twelve records

The example form rules, written before the test: name not empty; phone has exactly ten digits after removing spaces and dashes (an example rule for this form only); email has the shape above; date is YYYY-MM-DD and from 1 November 2026 to 31 March 2027; quantity is a whole number from 1 to 500; band is A, B, C or D. A script applied them to twelve synthetic records:

{tbl_res}
Counts: {ok} accepted and {bad} sent to the exception queue, from 12 records. The {bad} rejected records fired {reasons} failed rule results in total, because R204 failed two rules. Read the table for what it teaches. R206 (quantity 600) is a range failure, and R212 (quantity 500) passes because the rule includes 500, an edge case Chapter 6 asks you to test. R209 (date in January 2027) passes only because the rule's window runs to March 2027; the window itself is a business decision, so write it on the card. R204's date "07/12/2026" is rejected rather than guessed, because it could be 7 December or 12 July.

Two routes matter more than the rules. Every failing record goes to the exception queue with its reasons in plain words. No failing record is corrected by the automation unless a rule the owner has approved says how.

## Validating AI-extracted values

When an AI step reads a document and returns an amount and its lines, the cross-field rule is the strongest check, because it does not depend on trusting the reading. Six synthetic documents:

{tbl_inv}
Four match and two differ (INV-3 by 100, INV-5 by 250), so those two go to review. A match does not prove the reading is correct (two errors can cancel), and a difference does not say which number is wrong. It says: a person looks. Keep these checks beside Chapter 5's allowed-value and presence checks.

## Writing rules that a person can maintain

Write each rule on the design card in one line, with its reason: "Quantity 1 to 500: the largest order in the last year was 320." A rule without a reason is deleted by the next person who finds it annoying. Give each rule an owner for its limits, because limits change when the business does. When a rule rejects a legitimate record, do not loosen it silently; log the case, change the rule in the change log (Chapter 18), and re-run the matrix.

## Prompt: draft rules from a sample (for a person to approve)

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Do not paste real names, phone numbers, email addresses or account numbers.
Below is a list of form fields with five synthetic example values each. For each field, propose one validation rule in the kinds presence, type, range, shape, date or list. Return a table with columns: field, rule in one line, an example that passes, an example that fails, and what the rule cannot check. Mark any limit that depends on my business as OWNER TO DECIDE. Do not invent limits. Fields: [paste]
```

## Hypothetical example

*A hypothetical tailoring shop ("Stitch Line", a fictional name) found that its order form let customers type measurements in either centimetres or inches into one box. Orders were cut wrongly twice. The shop added a unit dropdown, a range rule for each unit, and a routing rule that sent any measurement outside the range to the shop's own review list. After the change, the matrix included one case for each unit and one for each end of the range.*

## Checklist

- [ ] Every rule has a one-line statement, an owner for its limits and a reason.
- [ ] Edge values (limits themselves, empty, zero) are in the test cases.
- [ ] Rejected records carry their reasons to the exception queue.
- [ ] AI-extracted amounts are checked against their lines or an independent total.
- [ ] The limits of each rule (what it cannot prove) are stated.

## Common mistakes

- **Accepting a value because it "looks right".**
- **Loosening a rule quietly after one false rejection.**
- **Treating a shape check as proof that an email or phone number is real.**
"""
