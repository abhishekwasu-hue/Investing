# Chapter 15: Ticket Triage, Priority and Escalation

Chapter 7 gave a one-page escalation matrix. This chapter adds the part below it: how each incoming case gets a priority, how the clock runs on it, and when it climbs to a more senior person without anyone having to remember. A "ticket" here means any customer case in your shared record, whether it came by email, phone, chat or a message to a social account.

## The ticket record

Each case has these fields, in the order a person reads them:

| Field | Rule |
|---|---|
| Ticket number | Assigned when logged, never reused |
| Received | Date and time the customer wrote, not the time you saw it |
| Channel | Email, phone, chat, in person, other |
| Customer and order reference | Reference only; keep personal data to what is needed |
| Category | One from your list (for example question, fault, delivery, billing, complaint) |
| Urgency and impact | Chosen from the matrix below, with a one-line reason |
| Priority | Derived from the matrix, not chosen |
| Owner | One named person |
| Status | New, Open, Waiting on customer, Resolved, Closed |
| Next step and date | Always filled in while the case is open |

## Priority from urgency and impact

A common problem is that every case feels urgent to the person handling it. A matrix separates two questions. **Urgency:** how soon does something go wrong if nothing is done? **Impact:** how much is affected: safety, money, many people, a key customer? Score each as High, Medium or Low, and look up the priority:

| Urgency / Impact | High impact | Medium impact | Low impact |
|----------------------------|---------------------|---------------------|---------------------|
| High | P1 | P2 | P3 |
| Medium | P2 | P3 | P3 |
| Low | P3 | P3 | P4 |

The rule behind the grid: High is 3, Medium is 2, Low is 1; a total of 6 is P1, 5 is P2, 3 or 4 is P3 and 2 is P4. A safety issue or a threat skips the grid and goes straight to the owner under Chapter 7.

Each priority has a first-response target and a resolution target, in working hours. These are examples that the owner sets from the baseline in Chapter 12:

| Priority | First response (working hours) | Resolution target (working hours) | Typical case |
|---------------|------------------|--------------------|-------------------------------------|
| P1 | 1 | 4 | Safety, no service, wrong charge to a card, a threat |
| P2 | 4 | 8 | Order at risk of missing a fixed date |
| P3 | 8 | 24 | Question or fault with a workaround |
| P4 | 24 | 40 | Suggestion, small request, no deadline |

## Twelve tickets, triaged

The same fictional shop receives these tickets in a day. The priority comes from the grid, not from the volume of the customer's message.

| Ticket | Summary | Urgency | Impact | Priority |
|------------|-------------------------------------|--------------|------------|---------------|
| T01 | Installed sign loose and overhanging footpath | High | High | P1 |
| T02 | Event banner needed Friday, proof not yet approved | High | Medium | P2 |
| T03 | Invoice shows wrong total | Medium | Medium | P3 |
| T04 | Asks for opening hours at holiday time | Low | Low | P4 |
| T05 | Colour on printed proof looks different | Medium | Medium | P3 |
| T06 | Complaint: installer arrived late, customer upset | Medium | High | P2 |
| T07 | Wants to change delivery address next week | Medium | Low | P3 |
| T08 | Asks if a past design can be reused | Low | Low | P4 |
| T09 | Card charged twice | High | High | P1 |
| T10 | Needs a copy of an old invoice | Low | Medium | P3 |
| T11 | Sign delivered damaged, event tomorrow | High | High | P1 |
| T12 | Suggests a new sign material | Low | Low | P4 |

Counts by priority: P1: 3, P2: 2, P3: 4, P4: 3. Three P1 tickets in a day would overwhelm most small teams, which is why the escalation ladder below exists, and why a business reviews whether the same cause keeps producing P1 cases.

**Check:** if two people triage the same ticket differently, the definitions of urgency and impact are unclear. Write an example for each cell of the grid.

## The escalation ladder

Escalation should be automatic and time-based. A simple three-step ladder:

1. **At the first-response time:** if the ticket has no reply, the triage owner is alerted.
2. **At twice the time:** the service lead takes it over.
3. **At three times the time:** the owner is informed.

The times follow working hours, so a case received on Friday evening is counted from Monday morning. Two examples from the fictional shop, with the due times calculated from its 09:00 to 17:00 weekday clock:

| Case | Response due: triage owner alerted | Twice the time: service lead | Three times: owner |
|-----------------------------|---------------------|---------------------|-------------------|
| P1 received Fri 16:30 | Mon 09:30 | Mon 10:30 | Mon 11:30 |
| P2 received Wed 15:00 | Thu 11:00 | Thu 15:00 | Fri 11:00 |

For the P1 received Fri 16:30, only 30 minutes remain that day, so the first-response time of one working hour falls at Mon 09:30, on the Monday. A real P1 needs a person the same day under the matrix in Chapter 7; the arithmetic only shows how the clock behaves. That is one reason to write an out-of-hours rule for the cases that cannot wait.

For the P2 received Wed 15:00 14 Oct, two hours remain that day, so the four-hour response falls at Thu 11:00 15 Oct.

## Pausing the clock

When the team is waiting for the customer, the resolution clock should not run. Write the pause rules, or the numbers punish the team for the customer's delay.

A fictional P2 case: received Monday 12 October at 10:00, first reply at 11:30 asking for a photo, the customer sends the photo on Wednesday 14 October at 14:30, and the case is resolved on Thursday 15 October at 12:00.

| Measure | Working hours |
|---|---|
| Received to resolved, clock never paused | 26 |
| Waiting on the customer (Monday 11:30 to Wednesday 14:30) | 19 |
| Counted against the resolution target | 7 |

The target for P2 is 8 working hours, so the case met it. Without the pause it would have shown as 26 hours and counted as a miss. Record the pause start and end in the ticket, and re-open the clock when the customer replies. If the customer does not reply, the close rule applies: after a set number of working days with no reply, send one last message and close.

## Duplicates, reopened and linked tickets

- **Duplicates:** if the same customer sends the same problem twice, link the second to the first and answer once.
- **Reopened:** if the customer replies after closure about the same problem, reopen the original; do not create a new ticket, and flag it in the weekly review as a possible incomplete fix.
- **Linked:** if one fault affects many customers, create one parent ticket and link the others, so one fix and one message cover them.

## Using AI for triage

AI can suggest category, urgency and impact from the customer's words, as with routing (Chapter 2). The priority itself is derived from the grid, and a person confirms it. Never let AI close a ticket.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
For the customer message below, suggest a category from this list [paste list], and an urgency and impact of High, Medium or Low. For each, quote the words from the message that support it. If the message mentions injury, danger, a legal claim, a threat or a data request, reply only "ESCALATE TO OWNER" with the quoted words. Do not decide the priority. Message: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled lines.
```

Check the first twenty suggestions against your own judgement, as in Chapter 2, and re-check whenever the categories change.

## Hypothetical example

*A fictional garden-furniture seller treated every complaint as urgent, so delivery damage and general queries competed for attention. After adopting the grid, she found in her own log that most tickets were P3, and that two P1 cases a week were both from damaged deliveries. She changed the courier packaging instruction and kept the triage. The example is hypothetical.*

## Checklist

- [ ] Every ticket has urgency, impact, and a priority derived from the grid.
- [ ] Targets are in working hours and the clock rules are written.
- [ ] The escalation ladder has three steps with named people.
- [ ] Waiting on the customer pauses the clock and is recorded.

## Common mistakes

- **Letting the loudest customer set the priority.**
- **No pause rule**, so the numbers blame the team for customer delay.
- **Closing tickets without telling the customer.**
