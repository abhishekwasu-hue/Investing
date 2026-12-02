# Chapter 22: Working with a Freelancer or Developer

As the portfolio grows, you may hire a freelancer to build no-code automations, or hand a complex one to a developer. Outside help can save time and add skill, but only if the work is specified clearly, tested against your own standard, and handed back in a form you can run without them. The method in this book provides most of what you need: the design card is the brief, the matrix is the acceptance test, and the folder and runbook are the handover.

## Write the brief from the design card

Give the freelancer the design card, the data map, sample test data (synthetic or redacted, never live customer data), the matrix you will use to accept the work, and your rules on credentials, logs and approvals. State what is not included. Ask for questions in writing before work begins, and update the card with the answers.

## Agree how acceptance works

Agree in advance that the work is accepted when every case in the matrix passes on your test data, with evidence, in your own account. Add cases for anything specific to the request. If you pay in stages, link each payment to a milestone you can check, such as the first matrix pass. Take advice on contract terms where the work is significant.

## Keep ownership and access with the business

- The automations should be built in the business's own platform account, not the freelancer's.
- Give the freelancer their own user access at the lowest level needed, never your password (Chapter 8).
- Connections should use the business's accounts or service accounts.
- Remove the freelancer's access when the work is accepted, or set an end date.

## What to receive at handover

1. The updated design card and data map.
2. The completed matrix with evidence.
3. A runbook covering the situations in Chapter 20.
4. A list of every connection, its account and its permissions.
5. A note of any limits, costs or provider settings they relied on, with the pages and dates.

Before final acceptance, pause and restore the automation yourself using the runbook.

## Reviewing the work

You do not need to be a builder to review the work. Check that each step on the card exists in the flow, that the log records every run, that exception and alert routes work in the forced-failure case, and that no credentials appear in any step's text. An AI tool can help compare the card with a written description of the flow, using the prompt in Chapter 4.

## When to bring in a developer

Consider a developer when an automation needs complex logic that the no-code builder handles poorly, very high volumes, detailed security controls, or connections the platform does not offer. Give the developer the same folder. The matrix and the log standard still apply, whatever technology they use.

## Hypothetical example

*A hypothetical events company hired a freelancer to build a supplier-booking automation. The brief was the design card and a twelve-case matrix. At the first review, two cases failed: a duplicate booking and a missing alert on forced failure. The freelancer fixed both, the full matrix passed with evidence in the company's own account, and the company removed the freelancer's access after paying the final milestone. The details are invented for illustration.*

## Checklist

- [ ] The brief includes the card, map, synthetic test data and acceptance matrix.
- [ ] Acceptance means every case passes, with evidence, in my account.
- [ ] The work is built in the business's account with personal, minimal access.
- [ ] Handover includes card, matrix, runbook, connection list and notes.
- [ ] The freelancer's access is removed at the end.

## Common mistakes

- **Automations built in the freelancer's own account.**
- **Accepting work on a demonstration instead of the matrix.**
- **No runbook at handover.**

## Closing note

No-code automation is a set of ordinary business disciplines applied to workflows: clear purpose, clean data, tests, controls, costs and review. The tools will change. The method in this book is designed to outlast any single product.
