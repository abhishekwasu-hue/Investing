# Chapter 21: A Staff Training Plan and Shift Handover Notes

Chapter 8 argued that a tool introduced without the people who use it fails. This chapter gives a plan you can run: a four-week training schedule, a competency check with a worked scoring example, role cards, and a handover note filled in for a made-up shift. It is written for owners of small teams where one person trains the rest, and where people read different languages best.

## A four-week plan

Train for one task, not for "AI". Each person learns the same task end to end before any second task is added.

| Week | Focus | What the trainee does | Who checks |
|---------|----------------|--------------------------------|-------------------|
| 1 | Safety and one task | Learns the three-light card; does one task with the trainer beside them; practises redaction on invented text | Trainer, same day |
| 2 | One task, own pace | Does the task alone on invented cases, then on real low-risk cases; every output is checked | Checker, every output |
| 3 | Check step | Learns to check a draft against the source; finds planted errors in invented drafts | Trainer scores |
| 4 | Handover and escalation | Writes a handover note; practises the escalation call; competency check | Owner signs off |

Hold sessions in the language the trainee reads best (Chapter 13). Use the real forms and the real order sheet, with invented customers until the trainee is ready. Keep each session short, about half an hour, and finish with the trainee doing the step, not watching it.

## The competency check

At the end of week four, ask each trainee to do five tasks on invented cases while the owner watches. Score each task from 0 to 3: 0 not done or unsafe, 1 done with help on every step, 2 done with one prompt, 3 done alone and correctly. Decide the pass mark before the check. The rule here is a total of at least 12 out of 15 and a score above zero on the check step. Write it before you see the results.

The five tasks are T1 redact a message, T2 draft a reply from the card, T3 check a draft against the source, T4 record the order, T5 escalate an exception.

| Trainee (invented) | T1 | T2 | T3 | T4 | T5 | Total (max 15) | Result |
|---------------|:-----:|:-----:|:-----:|:-----:|:-----:|-----------------:|------------|
| Trainee 1 | 3 | 3 | 3 | 3 | 2 | 14 | Pass |
| Trainee 2 | 2 | 2 | 1 | 3 | 3 | 11 | Not yet |
| Trainee 3 | 3 | 3 | 0 | 3 | 3 | 12 | Not yet |

Trainee 1 passes with 14. Trainee 2 scores 11, which is below the pass mark, and needs more practice on the check step and on reading drafts. Trainee 3 reaches 12, which meets the total, but scored 0 on checking a draft against the source, so the rule says not yet: a person who cannot check must not work unsupervised on customer messages, whatever the total. Both trainees repeat the check after more practice, and the owner notes what changed in the training for the next group.

## Role cards

Give each role a half-page card, with pictures or short phrases where that helps.

| Role | Does | Must not |
|---------------|-----------------------------|-----------------------------|
| Owner of the process | Sets the rule and the rate card; decides exceptions; reviews the log weekly | Skip the review, or approve an exception by chat without recording it |
| User | Operates the tool on approved tasks; redacts; records the order | Send anything unchecked to a customer; paste red-list data |
| Checker | Compares every output with the source before it is used; logs corrections | Check from memory; approve a draft they did not read |
| Shift lead | Reads the handover; assigns pending work; tells the owner of incidents | Assume a draft left by the last shift was checked |

## The shift handover note

When work spans shifts, the next person must not guess what happened. A handover note is a short form, filled at the end of each shift and signed by both people. An invented example for a two-shift workshop:

| Handover item | Entry (invented example) |
|----------------------------|------------------------------------------|
| Date and shift | Evening shift to morning shift |
| Tool-assisted work done | 14 customer replies drafted and checked; 3 reminders drafted |
| Pending, with owner | 2 quotes drafted, not yet checked: first thing, checker |
| Outputs needing a check | Reply to order ref 218: price differs from card; held |
| Exceptions raised to owner | One request for a price not on the card, raised, awaiting answer |
| Incidents or near misses | None |
| Signed out by / signed in by | Evening lead / morning lead |

A tool may help to tidy a handover into the form; the person fills facts from the order sheet, not from memory, and the incoming lead reads the note aloud against the pending list before signing.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn the shift notes below into a handover form with exactly these headings: tool-assisted work done; pending with owner; outputs needing a check; exceptions raised to owner; incidents or near misses. Use only the notes. If a heading has nothing under it, write NONE. Do not add items. Keep each line under 20 words, in [language].
Mark any statement you cannot match to the input above as NOT IN INPUT.
Notes: [paste]
```

## The cost of training

Training takes time, and the time has a cost, which belongs in the worksheet (Chapter 19). In this plan, five people attending four half-hour sessions is 5 x 2 = 10 hours of attendance; a trainer's time is extra. If each person's time is valued at the invented Rs 150 an hour and each person spends four hours in all, including practice, the training time is 5 x 4 x 150 = Rs 3,000.00. Count it, and do not hide it.

## Keep the training alive

Ask every user, every two weeks, what slowed them down or what the tool got wrong, and change the card. Rotate the checker role among trained people so that one person's absence does not stop the work. When a new person joins, use the same four weeks.

## Worked example: a fictional bakery with two languages

*A fictional bakery ("Sample Bakes", an invented name) trained its counter staff on order-taking replies in the language each person reads best. The owner found that two of the five staff were more comfortable with a card of short phrases and pictures than with prose. She redrew the cards, kept the check step in the same place on both, and had the shift lead read the handover aloud at the change of shift. At the four-week check, she recorded the scores in the table, repeated the check for the one person who scored zero on the check step, and kept the card changes in a dated list.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] One task is trained at a time, in the trainee's best language, on invented cases first.
- [ ] The competency pass mark, with a rule on the check step, is written before the check.
- [ ] Each role has a card; checkers rotate.
- [ ] Every shift change has a signed handover note, read aloud against the pending list.
- [ ] Training time is costed in the worksheet.

## Common mistakes

- **Training on several tasks at once.**
- **Passing someone on the total although they cannot check.**
- **Assuming the next shift knows what the last shift left.**
