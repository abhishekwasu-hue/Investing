# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the method and do not describe real results. Each case shows the starting problem, the steps taken with the chapters they draw on, the figures in the case's own records, the result, the risks and limitations, and how a person checked the work.

## B1. A clinic builds an enquiry intake

**Original problem and existing process.** A hypothetical dental clinic's receptionist copied web enquiries into a sheet by hand, about 70 a week at 3 minutes each: 210 minutes a week.

**What it did.** The clinic wrote a data map and design card (Chapters 2–3), made the phone and reason fields required on the form (Chapter 13), and built the intake on test copies (Chapter 4). Notifications showed only an enquiry identifier, not the reason for the visit (Chapter 18).

**Test record.** The first matrix run passed 7 of 8 cases; the duplicate case failed when a patient submitted twice. After a check on the submission identifier, the full matrix was re-run and all 8 passed (Chapter 6).

**Result (hypothetical, in the case's own record).** In the first live month, one run failed when the sheet connection dropped; it was retried and alerted as designed. Weekly handling fell to exceptions and checks.

**Risks and limitations.** The clinic handles health-related personal data, so it checked the platform's processing terms and took advice before go-live.

**Human verification.** The practice manager checked every row by hand on the first live day and the weekly log thereafter.

## B2. A shop changes an automation safely

**Original problem and existing process.** A hypothetical gift shop wanted to add a delivery-date field to its order confirmation messages.

**What it did.** The owner copied the live automation, made the change on the copy, and re-ran the full matrix rather than only the message case (Chapter 9). The duplicate case failed because the new field was not included in the duplicate check; this was fixed and all cases were re-run.

**Result.** The change went live as version 1.1 with the previous version kept. During the three-day watch period, no failures were logged.

**Risks and limitations.** A partial re-test would have missed the duplicate failure, which would have sent some customers two confirmations.

**Human verification.** The owner read every confirmation sent during the watch period.

## B3. A garage adds an AI labelling step

**Original problem and existing process.** A hypothetical car-repair garage's manager sorted service requests by hand into five types each morning.

**What it did.** The garage added an AI step that returned exactly one of five labels or OTHER, with validation against the list and a review queue for anything unclear (Chapter 5). It tested 30 requests, recorded expected and returned labels, then added two example descriptions to the prompt and tested 30 new requests.

**Figures (hypothetical).** First test: 26 of 30 correct (86.7%), 2 incorrect, 2 unclear. Second test: 28 of 30 correct (93.3%), 0 incorrect, 2 unclear routed to review.

**Result.** Labels were used only to sort the morning list; no message to customers depended on them.

**Risks and limitations.** Thirty items per test is a small sample; the garage set a rule to re-test after any change to the prompt or model.

**Human verification.** The manager reviewed every unclear item and a weekly sample of ten labelled items.

## B4. A florist fixes a silent report

**Original problem and existing process.** A hypothetical florist's daily orders report ran on time for a week while its source sheet had stopped updating after a column was renamed.

**What it did.** The report gained a "data last updated" line and a refusal to send if the source was more than a day old (Chapter 16). A daily reconciliation compared form submissions with rows added (Chapter 19), and column names were placed under change control (Chapter 12).

**Figures (hypothetical).** In the first reconciliation after the fix: 41 submissions in, 38 successes, 2 exceptions and 1 duplicate: 38 + 2 + 1 = 41, balanced.

**Result.** Two later source problems were caught on the day they occurred, by the florist's own record.

**Risks and limitations.** The reconciliation catches lost records, not wrong values; the weekly sample check still matters.

**Human verification.** The owner reads the reconciliation line each morning before the report.

## B5. A practice hands over its automations

**Original problem and existing process.** A hypothetical accountancy practice's office manager, who had built six automations, gave notice.

**What it did.** Before she left, the practice created a folder and runbook for each automation (Chapter 20), moved every connection from her personal account to a service account with minimum access (Chapter 8), and used the handover checklist. The new owner paused and restored each automation using only the runbook.

**Figures (hypothetical).** Six automations handed over; two runbooks were corrected after the new owner hesitated at the same step; all six restore tests passed.

**Result.** No automation stopped when the leaver's account was closed.

**Risks and limitations.** Runbooks go out of date; the practice now updates them at every change request.

**Human verification.** The practice partner signed off the access list after the leaver's access was removed.
