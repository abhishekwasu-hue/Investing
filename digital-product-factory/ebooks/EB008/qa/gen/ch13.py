from h import *
SLUG = "ch13-meetings-agendas-minutes-and-follow-up.md"

def build():
    # recurring meetings of a fictional four-person studio: (name, people, minutes, times per month, decisions made per month)
    M = [("Monday stand-up", 4, 30, 4, 1), ("Client status call", 3, 45, 4, 3), ("Team catch-up", 4, 60, 4, 3),
         ("Supplier call", 2, 30, 2, 2), ("Planning review", 4, 90, 1, 5)]
    rows = []; tot_ph = Dm(0); tot_dec = 0
    for n, p, m, t, d in M:
        ph = Dm(p) * Dm(m) / 60 * t
        tot_ph += ph; tot_dec += d
        rows.append([n, p, m, t, f(ph, 1), d, f(ph / d, 1)])
    assert [r[4] for r in rows] == ["8.0", "9.0", "16.0", "2.0", "6.0"]
    assert tot_ph == 41 and tot_dec == 14
    per_dec = [Dm(r[4]) / r[5] for r in rows]
    worst = rows[per_dec.index(max(per_dec))][0]; best = rows[per_dec.index(min(per_dec))][0]
    assert worst == "Monday stand-up" and best == "Supplier call"
    avg = q(tot_ph / tot_dec, 1); assert avg == Dm("2.9")
    t1 = tbl(["Meeting", "People", "Minutes", "Per month", "Person-hours", "Decisions", "Hours per decision"], rows, [5, 2, 2, 2, 3, 3, 3])
    # shortening the stand-up
    new_ph = Dm(4) * Dm(15) / 60 * 4; saved = Dm(8) - new_ph
    assert (new_ph, saved) == (4, 4)
    # load as share of capacity for one person attending all
    owner_hours = sum(Dm(m) * t for _, p, m, t, d in M) / 60
    assert owner_hours == Dm("11.5")
    share = q(owner_hours / (Dm(160)) * 100, 1)       # 4 weeks x 40 h
    assert share == Dm("7.2")
    return f"""# Chapter 13: Meetings, Agendas, Minutes and Follow-Up

A meeting is a tool for a small number of purposes: making a decision, resolving a disagreement, sharing something that needs discussion, or building a working relationship. Most other purposes can be served by a written message. This chapter gives you a test for whether to hold a meeting, a one-page agenda, a minutes format that produces actions rather than text, a way to measure what your recurring meetings cost, and a safe way to use AI to tidy notes.

## Meeting or message?

Ask these questions in order. Stop at the first "yes".

| Question | If yes |
|---|---|
| Can the topic be settled by one written message and a reply? | Write the message |
| Is it only information going one way? | Send a short note or recording |
| Does the topic need real-time back and forth, or is there a disagreement? | Hold a meeting |
| Does it need a decision from more than one person? | Hold a meeting, with a named decision-maker |

A meeting without a named decision-maker usually ends in "let's think about it". Name the person before the invitation goes out.

## The one-page agenda

An agenda earns its place by changing what people prepare. Send it at least a day before, when possible, and include four things:

1. **Purpose in one sentence.** "Decide whether to accept the new project." Not "Discuss the project."
2. **Decision or output wanted.** What exists at the end that did not exist at the start.
3. **Items with minutes.** The times add up to the meeting length, with a few minutes spare.
4. **Preparation.** What each person reads or brings, with a link.

If you cannot write the purpose in one sentence, the meeting is not ready to be held.

## Minutes that produce actions

Minutes are not a transcript. Keep them to one page with five headings:

| Heading | Content |
|---|---|
| **Decisions** | What was decided, in one line each, and who decided |
| **Actions** | Verb-first line, one owner, one due date |
| **Open questions** | What remains undecided, and who will bring what, by when |
| **Next meeting** | Date, or "none needed" |
| **Source** | Where the notes came from (your handwritten notes, a shared document) |

Send the minutes within 24 hours while memory is fresh. An action with no owner or no date is not yet an action; add it to your capture inbox (Chapter 3) only after both are filled in.

### Worked example: from raw notes to actions

*Fictional raw notes:* "Ana to look at the logo files. Decided to go with option B for the brochure. Budget still not clear. Ravi sends proofs Friday. Maybe move the launch?"

*Minutes, as the reader would see them:*

| Type | Line | Owner | Due |
|---|---|---|---|
| Decision | Use option B for the brochure | Team | Decided |
| Action | Check the logo files for print resolution | Ana | Wednesday |
| Action | Send the brochure proofs | Ravi | Friday |
| Open question | Is the budget confirmed? | Owner to ask | Before next meeting |
| Open question | Move the launch date? | No owner yet; decide at next meeting | Next meeting |

Notice what was added: a verb and a measurable check for Ana, a due day for the actions, and an owner for the budget question. Notice what was not added: any fact that the notes did not contain. "Look at the logo files" became "check ... for print resolution" only because the person who took the notes knows that was the purpose; if you do not know, ask.

## The cost of a recurring meeting

The cost is attendance time, whatever hourly value you place on it. Multiply people by minutes by occurrences in a month, then divide by the decisions the meeting actually produced. Decisions are counted from the minutes, not remembered.

### Worked example: a fictional four-person studio

{t1}

The meetings use {f(tot_ph)} person-hours a month for {tot_dec} recorded decisions, or {f(avg)} person-hours per decision on average. The Monday stand-up costs the most per decision ({f(max(per_dec))} person-hours) and the supplier call the least ({f(min(per_dec))}). That does not mean the stand-up is worthless; it exists to share information. It does mean the stand-up should be tested: if it is cut from 30 to 15 minutes, its monthly cost falls from 8.0 to {f(new_ph)} person-hours, a saving of {f(saved)} person-hours. If you attend all five meetings yourself, they take {f(owner_hours)} hours a month, which is {f(share)}% of 160 scheduled hours.

Use this table to decide, not to punish. Shorten, merge or move to writing the meeting with the highest cost per decision, then measure again in a month.

## Recording and AI note-takers

If you record a meeting or use a transcription tool, tell the participants first and get their agreement. Rules on recording differ by place and by situation, and this book cannot tell you what applies to you; ask a qualified professional if the meeting involves clients, employees or sensitive topics. Do not paste a transcript with names, health or financial details into a tool without checking the tool's data settings and removing what is not needed (Chapter 20).

**Prompt (untested in this environment):**

```
{SAFE}
Turn these meeting notes into minutes with five headings: Decisions, Actions, Open questions, Next meeting, Source. Each action must have an owner and a due date from the notes; if either is missing, write MISSING and do not guess it. Do not add any fact, name or number that is not in the notes, and mark any line you cannot match to the notes as NOT IN NOTES. Notes: [paste]
```

Read the output against your own notes line by line before sending it. A tool that fills a missing owner with a plausible name has just created a false commitment.

## Hypothetical example

*A fictional coach ("Tariq Nasser") added the question "what will exist at the end?" to every invitation. Within a month he cancelled two recurring calls whose answer was "nothing", and moved a third to a monthly written update.*

## Checklist

- [ ] Each meeting passes the meeting-or-message test.
- [ ] The invitation carries a one-sentence purpose and a named decision-maker.
- [ ] Minutes go out within 24 hours with an owner and a due date for every action.
- [ ] Recurring meetings are costed once a quarter.
- [ ] Participants are told before any recording or transcription.

## Common mistakes

- **Inviting people to be informed rather than to decide.**
- **Minutes that record talk instead of decisions and actions.**
- **Letting a tool assign owners.**
"""
