# Chapter 20: Documentation, Runbooks and Handover

An automation that only one person understands is a risk to the business. If that person is ill, on holiday or leaves, a failure can go unnoticed or unfixed for days. Good documentation is short, kept in one place, and written for the person who has to act in a hurry. This chapter describes the automation folder, the runbook for each automation, the access list, and a handover checklist.

## One folder per automation

Keep, for each automation, one folder outside the platform (Chapter 11) holding:

- the design card (Chapter 3) and data map (Chapter 2);
- the current testing matrix and evidence (Chapter 6);
- the change log (Chapter 9);
- the runbook (below);
- the cost calculation (Chapter 8).

A portfolio register (Chapter 10) links to each folder.

## The runbook

A runbook tells someone what to do when something happens. Keep it to one or two pages:

| Situation | What to do |
|---|---|
| Pause the automation | Exact steps, and what happens to new inputs while it is paused |
| An alert arrives | Where to look in the log; the three most common causes and fixes |
| The exception list grows | How to work through it; when to pause |
| Restore the previous version | Steps, and the test to run after restoring (Chapter 9) |
| A connected account stops working | Who owns the account; how to reconnect with minimum access |
| A customer complains about a message or document | How to find what was sent from the log (Chapter 14) |

Write the runbook in plain steps and test it once: ask someone else to pause and restart the automation using only the runbook, and note where they hesitate.

## The access list

Record who can view, edit and approve each automation, which accounts each connection uses, and who owns those accounts. Review it at the quarterly review alongside credentials (Chapter 8). The access list is what makes it possible to remove a departing person's access completely.

## Handover

When ownership of an automation changes, use a checklist:

1. The new owner reads the design card, runbook and change log.
2. The old and new owners run the weekly check together.
3. The new owner pauses and restarts the automation using the runbook.
4. Connections made with the old owner's accounts are moved to a service account or the new owner's, with minimum access (Chapter 8).
5. Alerts and approval queues are redirected to the new owner.
6. The portfolio register and access list are updated.
7. The old owner's access is removed when the handover is complete.

## Keeping documents current

Documentation goes out of date quietly. Link updates to events that already happen: every change request updates the card and the runbook; every quarterly review checks the last-review dates; every incident adds its cause and fix to the runbook.

## Hypothetical example

*A hypothetical accountancy practice's office manager built six automations and then left. Two of them used connections made with her personal account, which stopped working when her account was closed, and nobody knew how to pause the invoice-filing automation that began failing. Afterwards, the practice created a folder and runbook for each automation, moved every connection to a service account, and added the handover checklist to its leaver process. The details are invented for illustration.*

## Checklist

- [ ] Each automation has a folder with card, map, matrix, change log, runbook and cost.
- [ ] The runbook was tested by someone other than its author.
- [ ] An access list records viewers, editors, approvers and connection accounts.
- [ ] Handover follows the checklist, including access removal.
- [ ] Documents are updated at every change, review and incident.

## Common mistakes

- **Connections tied to one person's account.**
- **Runbooks nobody has tried.**
- **Documentation updated only when someone remembers.**
