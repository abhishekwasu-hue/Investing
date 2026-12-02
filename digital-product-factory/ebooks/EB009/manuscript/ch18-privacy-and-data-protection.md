# Chapter 18: Privacy and Data Protection in Automations

Automations move data between systems, often including personal data about customers, staff and suppliers. Every new connection is a new place where data is copied, stored or processed, sometimes by a provider in another country. Data protection laws in many countries set duties for how personal data is collected, used, shared, kept and deleted. This chapter gives general practices that support those duties. It is not legal advice: the rules depend on your country, sector and customers, and you should confirm your obligations with a qualified adviser.

## Map where personal data goes

Extend the data map (Chapter 2) with three columns for each field: is it personal data, which systems receive it, and why. Then draw the flow for each automation from intake to storage, including AI steps, logs, notifications and backups. Many owners are surprised by how many places a single enquiry ends up.

## Collect and copy less

- Collect only the fields the purpose needs (Chapter 13).
- Pass only the fields each step needs; a notification needs a record identifier, not the full enquiry.
- Use identifiers in logs (Chapter 7).
- Do not send personal data to an AI step unless the task needs it and the provider's terms allow it; redact or replace names where the task does not.

## Check each provider

For each platform and app in the flow, record from its own current pages, with the date: where data is processed and stored, whether it acts as a processor on your behalf and offers terms for that, how it handles security, whether content sent to AI features is kept or used for training, and how you can delete data. If any answer is unclear, ask the provider in writing, and do not send personal data through that step until you are satisfied.

## Retention and deletion

Decide how long each kind of data is kept, with your adviser, and write it on the design card. Automations often leave copies behind: in run history, exception lists, notification emails and test sheets. Include these in your retention rule and in a deletion routine. When a person asks you to delete or correct their data, you need to find every copy; the data flow map makes that possible.

## Security basics

- Use minimum access for every connection (Chapter 8).
- Turn on two-step sign-in for every platform account.
- Limit who can see run histories that contain personal data.
- Remove access promptly when people leave.

## When something goes wrong

If personal data is sent to the wrong person or system, or an account is compromised, act quickly: stop the automation, record what happened and which data was involved, and take advice on whether you must tell the people affected or an authority. Some laws set short time limits for notification: in the UK, for example, a notifiable breach must be reported to the regulator without undue delay and not later than 72 hours after becoming aware of it (see References). Then fix the cause and add a matrix case so it cannot recur unnoticed.

## Hypothetical example

*A hypothetical dental clinic mapped the flow for its booking automation and found that full booking details, including the reason for the visit, were copied into notification emails to three staff members and kept in the platform's run history. The clinic changed notifications to show only a booking identifier and time, limited run-history access to the practice manager, and set a retention rule for the exception list after taking advice. The details are invented for illustration.*

## Checklist

- [ ] The data map marks personal data and every system that receives it.
- [ ] Each step receives only the fields it needs.
- [ ] Provider terms are recorded with dates; unclear answers are resolved before use.
- [ ] Retention covers run histories, exception lists and notifications.
- [ ] I know the steps to take if data goes to the wrong place.

## Common mistakes

- **Full personal details in notifications and logs.**
- **Forgetting copies in run history and test sheets.**
- **Sending personal data to an AI step by default.**
