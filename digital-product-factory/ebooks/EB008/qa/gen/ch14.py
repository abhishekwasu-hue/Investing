from h import *
import math
SLUG = "ch14-inbox-email-and-document-triage.md"

def build():
    arrivals = 55; windows = 2; win_min = 30; handle = Dm("1.5")
    def cap(windows=2, win_min=30, handle=Dm("1.5")): return int(Dm(windows * win_min) / handle)
    assert cap() == 40
    backlog5 = (arrivals - cap()) * 5
    assert backlog5 == 75
    def clear(arr, c):
        s = c - arr
        return "never (it keeps growing)" if s <= 0 else f"{math.ceil(Dm(backlog5) / s)} days"
    scen = [("Today: 2 windows, 1.5 min each, 55 a day", arrivals, cap()),
            ("Add a third 20-minute window", arrivals, int(Dm(2 * 30 + 20) / Dm("1.5"))),
            ("Reply templates: 1.0 min each", arrivals, cap(handle=Dm(1))),
            ("Filters: 20% fewer arrivals (44 a day)", 44, cap()),
            ("Filters and templates together", 44, cap(handle=Dm(1)))]
    assert [s[2] for s in scen] == [40, 53, 60, 40, 60]
    rows = [[n, a, c, (c - a) if c >= a else f"{c - a}", clear(a, c)] for n, a, c in scen]
    assert [r[4] for r in rows] == ["never (it keeps growing)"] * 2 + ["15 days", "never (it keeps growing)", "5 days"]
    assert 44 == int(55 * Dm("0.8"))
    t1 = tbl(["Scenario", "Arrivals a day", "Handled a day", "Surplus a day", "Days to clear 75"], rows, [6, 2, 2, 2, 3])
    return f"""# Chapter 14: Inbox, Email and Document Triage

Chapter 3 made email a source rather than the inbox, and Chapter 4 set the four outcomes. This chapter applies them to the two streams that fill most working days: messages and documents. It adds the arithmetic of a backlog, which explains why a pile keeps growing even when you work hard, and a safe routine for using AI to summarise what arrives.

## Why the pile grows: arrivals against handling capacity

An inbox is a queue. If items arrive faster than you handle them, the backlog grows by the difference every day, however well you triage. Three numbers decide it: arrivals per day, handling time per item, and the minutes you give to the queue each day. Measure them for one week by counting, not guessing.

### Worked example: a fictional shop owner's message queue

Fictional figures: 55 messages arrive a day. She handles messages in two 30-minute windows and takes 1.5 minutes per message, so she can handle {cap()} a day. Each day the backlog grows by {arrivals - cap()}, and after five working days it is {backlog5} messages. Hard work does not fix this; only a change to one of the three numbers does.

{t1}

The third window, which looks like the natural answer, still leaves a daily shortfall of {arrivals - 53}. The faster handling route (templates for the recurring replies) closes the gap and clears the backlog in 15 days. Reducing arrivals alone does not clear it, because 44 a day is still more than 40. Doing both clears it in 5 days. The lesson is to look at the arithmetic before adding hours.

## Message triage rules

- **Process in the windows only.** Outside them the inbox stays closed (Chapter 5).
- **One touch where possible.** Open an item only when you can give it an outcome: reply now (if the reply takes under two minutes), schedule, delegate, or file or delete.
- **Sort by sender class, not by feeling.** Keep a short list of senders whose messages are always read in the next window (clients with live work, family, one or two suppliers). Everything else waits for the end of the window.
- **Filters and folders are a one-time cost.** Spend 30 minutes once to move newsletters and automatic notices out of the inbox. Review the filters each quarter, because a filter can hide something you need.
- **Templates for repeat replies.** Write the five replies you send most often once. Edit them when facts change.

## Reply templates

| Situation | Template skeleton |
|---|---|
| Request needing time | "Thank you. I can do this by [date]. If the date does not work, tell me by [date]." |
| Not now | "I cannot take this on at the moment. [One-line reason or none.]" |
| Need information | "To do this I need: 1. [item] 2. [item]. I will start when I have both." |
| Handing over | "[Name] will handle this from now on. I have copied them with the background." |
| Confirming a decision | "To confirm: we decided [decision], [owner] will [action] by [date]." |

Keep the tone of your own writing. A template is a starting point you can edit, not a script.

## Document triage

Documents arrive as attachments, downloads, photographs and forwarded files. They need a decision on arrival, or they become a folder nobody opens.

| Type | Outcome | Where it goes | Action to record |
|---|---|---|---|
| Needs a decision or signature | Schedule | Capture inbox, with the due date | What exactly must be decided |
| Reference you will search for later | File | Project or client folder | Name using the pattern below |
| Needs payment or a response by a date | Schedule | Capture inbox with the date | Date and amount |
| Duplicate or superseded | Drop | Delete after checking the newer one is complete | None |
| Contains sensitive personal or financial data | File carefully | Restricted folder | Who may open it |

**A naming pattern.** Use the date written year-month-day first, then the project, then a short description, then a version: `2026-11-04_brochure_proof_v2`. Date-first names sort in order without a tool. Do not put personal identifiers or account numbers in a file name.

**A retention note.** How long you must keep a record depends on the kind of record and on where you operate, and this book cannot tell you. Do not delete business records on a schedule you made up; ask your accountant or adviser what applies to you, and write the answer in your filing note.

## Summarising a document with AI, safely

A summary is useful for deciding whether to read a document, and not for replacing it. Never rely on a summary of a contract, an invoice, a medical or legal document or anything with figures that you will act on. Read the original.

For ordinary working documents, use this routine:

1. Remove names, contact details and numbers you do not need to share, or use a synthetic copy.
2. Ask for a summary in a fixed shape, with quotes from the document.
3. Open the original and check every date, amount, name and commitment in the summary.
4. Record the check in your capture note, with the date.

**Prompt (untested in this environment):**

```
{SAFE}
Summarise the document below in at most 120 words as a list of: what it asks of me, any date, any amount, any deadline. Quote the exact words from the document for each date and amount. If something is not stated in the document, write NOT IN DOCUMENT. Do not infer, calculate or advise. Document: [paste]
```

Check each quoted date and amount against the original before you act.

## Hypothetical example

*A fictional photographer ("Lucia Ortega") counted 55 messages a day for a week and handled 40. She wrote five reply templates, moved two newsletters and a booking-system notice out of the inbox with filters, and kept the two windows. In week two her backlog stopped growing.*

## Checklist

- [ ] I counted arrivals, handling time and window minutes for one week.
- [ ] My handling capacity is at least my arrivals.
- [ ] Repeat replies are written as templates.
- [ ] Filters are reviewed every quarter.
- [ ] Any AI summary is checked against the original before I act.

## Common mistakes

- **Adding hours to a queue whose arithmetic does not close.**
- **Filing documents under names that only make sense today.**
- **Acting on a summary of a contract or invoice.**
"""
