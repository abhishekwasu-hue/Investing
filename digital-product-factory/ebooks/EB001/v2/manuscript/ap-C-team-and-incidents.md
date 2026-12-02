# Appendix C: Leading Your Team and Handling AI Errors

The chapters of this book are written for the owner. In most small businesses, though, the owner is not the only person who will use an AI tool. A receptionist drafts replies, a bookkeeper categorises transactions, a sales assistant writes follow-ups. Whether AI helps or harms the business depends on how those people use it every day, and on what happens on the day an AI draft goes wrong.

This appendix covers two things the chapters touch on only briefly: bringing a team into AI use in a controlled way, and handling an error once it has reached a customer, a payment or a record. Chapter 13 gives the one-page staff rules; this appendix shows how to introduce them, train against them, check that they are followed, and respond when they are not.

## C1. Three roles, whatever the size of the team

Even in a business of two people, separate three roles for every AI-assisted task. One person may hold more than one role, but the roles should be written down.

| Role | What the role does | What the role must not do |
|---|---|---|
| User | Runs the prompt, using approved inputs only, and records the output. | Send, pay or change a record on the strength of an unchecked draft. |
| Checker | Compares the draft with its source and approves, corrects or rejects it. | Check their own draft for payments, legal documents, personal data or significant customer commitments. Routine low-risk replies built only from approved answers, with redacted data, may be self-checked if another person reviews a sample each month. |
| Owner of the task | Decides whether the task uses AI at all, sets the rules and reviews the results monthly. | Delegate the decision to keep or stop the task. |

The rule that a person should not check their own draft matters most where an error is costly. In a one-person business it is not always possible. A delay between drafting and checking, and reading the output against the source line by line, is an optional practice for low-risk work only; it is not equivalent to an independent check. For anything that reaches a payment, a legal document, personal data or a significant customer commitment, either arrange a check by another person (a trusted colleague, your bookkeeper or adviser) or defer the step until such a check is possible.

## C2. Introducing AI to the team in five steps

A tool introduced without explanation or rules is easy to misunderstand or misuse. A short, deliberate introduction reduces both risks.

1. **Explain the purpose in one sentence.** Name the task and the reason. For example: "We will use an assistant to draft first replies to booking questions, so that replies go out the same morning." Avoid vague statements about transforming the business.
2. **Show the working rule.** Draft, check, decide (Chapter 1). Show one example in which the draft was wrong and the check caught it. People trust a process more when they see it fail safely.
3. **Agree what stays with people.** List the decisions the tool never makes: refunds, prices, complaints about safety, anything legal, anything involving personal data that has not been redacted. Write the list on the one-page staff rules.
4. **Train on synthetic examples.** Use invented customers and invented numbers for every practice task (section C3). No real personal data is used in training.
5. **Review after four weeks.** Ask each person what worked, what did not, and what they stopped doing. Record the answers on the governance page (Chapter 15).

## C3. A one-hour training session

The session below fits a small team in one hour. Run it before anyone uses the tool on real work.

| Time | Activity | Output |
|---|---|---|
| 0–10 min | Purpose and working rule; the list of decisions that stay with people. | Everyone can state the rule in their own words. |
| 10–20 min | The data rules: what may be pasted, what must be redacted, which account and settings to use (Chapter 13). | Each person has checked the settings on their own account. |
| 20–40 min | Practice: each person runs two prompts from the prompt library on synthetic inputs. | Two drafts per person, saved. |
| 40–55 min | Checking: people swap drafts and check them against the synthetic source, marking every unsupported statement. | A list of the errors found. |
| 55–60 min | Questions, and who to ask when unsure. | A named contact. |

Keep the drafts and the list of errors from the session. They are the start of your own record of how the tool fails on your kind of work, which is more useful than any general list.

## C4. A practical skill check

Before a person uses the tool on live work, ask them to complete five short synthetic tasks. The check is practical, not a test of knowledge about AI.

1. Redact a short customer message that contains a name, a phone number and an order number, before pasting it.
2. Run a reply prompt from the business facts sheet, and mark any statement in the draft that is not on the sheet.
3. Check a draft invoice explanation against its invoice and find the one deliberate error you planted in it.
4. Decide, for three short requests, which can be drafted by the tool and which must go to a person, and say why.
5. Record the time taken and the result in the log format your business uses.

**Pass rule:** all five completed, the planted error found, no personal data pasted, and the three routing decisions consistent with your written list. A person who does not pass repeats the task with a colleague, not alone.

## C5. Answering the team's concerns honestly

People raise concerns about AI tools for good reasons. Answer them with what your business has actually decided, not with general reassurance.

- **"Will this replace my job?"** Say what the tool is being used for and what it is not. If you have not decided the wider question, say so. Do not promise what you have not decided.
- **"What if it gets something wrong and I get blamed?"** Explain the checker role and the incident process (section C6): an error that passes a check is a process failure first, and the process is fixed.
- **"Is it safe to put customer details in it?"** Show the data rules and the settings you checked, with the date you checked them. If a type of data is not allowed, say so plainly.
- **"It takes longer to check than to write it myself."** Sometimes that is true. Measure it (Chapter 14). If the net time saved is not positive after the test period, stop using the tool for that task.

## C6. When an AI error reaches a customer or a record

Sooner or later a draft with an error will be sent, paid or recorded. The aim is not to pretend this will never happen, but to find it quickly, limit the harm, and change the rule that let it through.

**What counts as an incident.** Any case in which an AI-assisted output, after the check, caused or could have caused: a wrong statement to a customer; a wrong amount paid, invoiced or recorded; personal data shared where it should not have been; or a commitment the business did not intend to make.

**Three severity levels.** Use simple levels so that people can decide quickly.

| Level | Examples | Who is told, and when |
|---|---|---|
| Low | A typo or a tone problem in a customer message; an internal summary with a minor error that was corrected before use. | Task owner, at the next weekly review. |
| Medium | A wrong date, price or quantity sent to a customer; a miscategorised transaction found at month end. | Task owner, the same day. |
| High | Personal data shared in error; a payment made to the wrong account or for the wrong amount; a commitment with legal or financial effect. | The owner of the business immediately, and your professional adviser where needed. |

**The response, in six steps.**

1. **Stop.** Pause the task that produced the error until step 6 is complete.
2. **Contain.** Prevent further harm: recall or correct the message, stop the payment if possible, restrict access to shared data.
3. **Correct.** Put the record right and tell the affected customer or supplier what was wrong and what you have done, in plain words.
4. **Check obligations.** If personal data was involved, check with your adviser whether you must notify anyone. Notification rules differ between countries and change over time; this book does not state them.
5. **Record.** Write the incident in the log below, the same day.
6. **Fix the rule.** Change the prompt, the check, the inputs or the decision list so that the same error is caught next time. Restart the task only when the fix is written down, tested on synthetic cases that reproduce the original error, and approved by the task owner.

**The incident log.**

| Field | What to write |
|---|---|
| Date and task | When it happened, and which AI-assisted task produced the output. |
| What happened | The output, what was wrong, and who or what it reached. |
| Level | Low, medium or high. |
| How it was found | By the checker, by the customer, at month end, or another way. |
| Containment and correction | What was done, and when. |
| Root cause | The prompt, the input, the check, or the decision list. |
| Rule change | What was changed to prevent a repeat, and who approved it. |
| Restart date | When the task resumed. |

**Prompt (untested in this environment): drafting a short incident summary for the log.**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the notes below, fill these fields for an incident log: what happened, who or what it reached, how it was found, what was done and when. Use only the facts in the notes. Write NOT IN NOTES for any field the notes do not answer. Do not suggest a root cause; a person decides that. Notes: [paste]
```

## C7. The monthly team review

Once a month, spend twenty minutes with everyone who uses the tool. Keep the agenda fixed so that the review takes place even in busy months.

1. **Results.** The measure for each AI-assisted task (Chapter 14), against its baseline.
2. **Incidents.** Every entry in the incident log, and whether its rule change has worked.
3. **Near misses.** Errors caught by the checker. These show where the prompt or inputs are weak, before an incident occurs.
4. **Settings and costs.** Any change to the tool's terms, settings or price since the last review.
5. **Decisions.** Keep, change or stop each task, with the reason recorded on the governance page.

## Hypothetical example

*A hypothetical four-person bakery with a catering service ("Crumb & Co.", a fictional name) introduced an assistant for drafting replies to catering enquiries. The owner ran the one-hour session using invented enquiries and invented prices. In the swap-and-check exercise, two of the four drafts quoted a delivery charge that was not on the facts sheet; the team added "Do not quote delivery charges" to the prompt before any live use.*

*In the third week, a reply sent to a real customer gave the wrong date for a tasting session. The checker had compared the price and menu against the facts sheet but not the date against the calendar. The owner logged a medium-level incident, called the customer the same day, and added the calendar to the checker's list of sources. At the monthly review the team found no repeat. The figures and events are invented for illustration.*

## Checklist

- [ ] User, checker and task owner are written down for every AI-assisted task.
- [ ] The team has had the one-hour session, using synthetic data only.
- [ ] Each person has passed the five-task skill check before live use.
- [ ] Concerns have been answered with the business's actual decisions.
- [ ] Incident levels, the six-step response and the incident log are in place.
- [ ] The monthly team review has a fixed date and agenda.

## Common mistakes

- **Giving everyone access on the same day without training.** Errors arrive before rules do.
- **Checking your own draft for costly work.** The same blind spot that made the error misses it.
- **Treating an incident as one person's fault.** The process failed; fix the rule.
- **Restarting a paused task before the fix is written, tested and approved.** The same error returns.
- **Skipping the review in a busy month.** That is when near misses are most likely.
