# Chapter 15: Controls, Audit Trail and Privacy

Controls are the checks that stop errors and fraud from going unnoticed. An audit trail is the record that lets someone else see who did what, when, and why. Privacy is the discipline of limiting who sees financial data and what leaves your business. Together they make your books credible. This chapter sets out a practical control set for a small business, an audit trail standard, and data-handling rules for AI use.

## A control set for a small business

| Control | What it prevents | How to evidence it |
|-----------------------------------------------|------------------------------------------|----------------------------------------------------|
| Two-person review of payments | Unauthorised or duplicate payment | Approval recorded with name and date |
| Monthly reconciliation | Unexplained differences | Signed reconciliation with explanations |
| Bank detail change check | Payment fraud | Confirmation record through a separate channel |
| Locked closed periods | Silent changes | Adjustment log with reasons |
| Access review | Former staff or unneeded access | Quarterly list of users and roles, reviewed |
| Backup and restore test | Data loss | Dated test record |

Start with the first three. Add the rest as the business grows.

## Who does what in a small team

In a business with two or three people, full separation of duties is not possible, so assign tasks to keep the most dangerous combinations apart. The matrix shows a fictional split between an owner, a bookkeeper and a part-time assistant. A tick means the person may do it; the final column says what the owner reviews to compensate.

| Task | Owner | Bookkeeper | Assistant | Compensating review |
|--------------------------------------------------|:--------------------------:|:--------------------------------------------:|:-----------------------------------------:|----------------------------------------------------|
| Open post and capture documents | | | Yes | Capture log reviewed by bookkeeper |
| Enter invoices and payments in the ledger | | Yes | | Owner reviews the payments list |
| Approve a payment | Yes | | | Owner is the approver; the bookkeeper cannot approve own entries |
| Release the payment at the bank | Yes | | | Bank approval needs the owner |
| Add or change a supplier's bank details | Yes | | | Call-back to a known number; log entry |
| Reconcile the bank | | | | Prepared by the bookkeeper; reviewed and signed by the owner |
| Hold petty cash | | | Yes | Bookkeeper reconciles the box |
| Post adjustments after close | | Yes | | Owner reviews every one |

The principle: the person who can *enter* a payment should not be the only person who can *approve and release* it, and the person who reconciles should not be the person who handles the cash being reconciled.

## Common fraud patterns and the control that answers each

Describing a pattern does not mean it is likely in your business. It means a control exists for a reason.

| Pattern | How it appears in the records | Control that answers it |
|------------------------------------------------|----------------------------------------------------|----------------------------------------------------|
| Fake supplier or changed bank details | New payee, or a bank detail change shortly before a payment | Confirm through a known number; second approval; log the change |
| Duplicate invoice paid | Same supplier and invoice number twice, or amount repeated with a changed number | Check by invoice number; payments list reviewed |
| Invoice split to stay under a limit | Several invoices from one supplier, each just under an approval limit | Limits apply to the order, not the invoice; review a list by supplier |
| Personal spending as business | Receipts with a vague purpose; items outside the business | Purpose field; review of claims by someone other than the claimant |
| Cash not banked | Gaps between the till report and deposits | Count-and-bank routine; compare deposits with reports |
| Payroll to a person who has left | A name on the payroll summary not on the staff list | Monthly comparison of the summary with the staff list |
| Altered documents | Digits that do not fit the font, totals that do not add | Arithmetic check; query the supplier for a fresh copy |

If a record shows one of these, the response is to stop and ask, not to accuse. There can be an innocent explanation, and in any event the next step (preserve the records, inform the owner, take advice on how to proceed) should not be improvised.

## When something goes wrong

1. **Stop and preserve.** Do not delete, edit or tidy the records involved.
2. **Write down what is known.** Facts and dates only; mark guesses as guesses.
3. **Tell the owner the same day**, and the accountant promptly.
4. **Limit further loss.** For a payment fraud, contact the bank immediately; speed matters, and your bank can tell you what is possible.
5. **Take advice** on reporting duties and on insurance, which depend on your jurisdiction and policy.
6. **After the event, change the control**, not only the person.

## The audit trail standard

For each entry that matters (payments, adjustments, reconciliations, changes to bank details), record:

- what changed;
- who made the change;
- when it was made;
- why (in one sentence, with a document reference);
- who reviewed it, where review applies.

A tool's activity log can be part of the trail, but it does not replace your own reasons and reviews. Keep the trail with the records it describes.

## Privacy and data handling

Financial data is sensitive. Decide:

- who may see bank and payroll details (name the roles);
- how documents are shared with the accountant and by what secure method;
- how long records are kept, as your accountant advises;
- what is removed from documents before they go into any AI tool;
- which data-protection law applies to the personal data you hold (in India, the Digital Personal Data Protection Act 2023 and its Rules); ask a qualified adviser what it requires of your business.

Redact account numbers, card numbers, personal identifiers and any health or payroll details that are not needed for the task. Keep an original copy of unredacted documents where your records rules require it, stored securely.

Redaction is best done manually or with a tool that runs on your own device, BEFORE any text reaches a cloud AI tool. If you use an AI tool to help, test it only on synthetic text containing fake numbers, never on real documents.

Manual redaction checklist: remove bank account numbers, card numbers, national identification numbers, email addresses, phone numbers and salary figures. Re-read the redacted text yourself, because any automated scanning can miss items.

## Review of the controls

Every quarter, check each control against its evidence. A control that has no evidence for a quarter has not operated; record that and fix it.

## Scoring your controls

A simple self-check keeps the control set honest. List each control; for each one, ask whether you have evidence of it operating in the last quarter. Score one for yes, zero for no. A fictional business scored its eight controls:

| Control | Evidence in the last quarter? | Score |
|-----------------------------------------------|--------------------------------------------------|:--------------------------:|
| Two-person review of payments | Yes, approvals recorded | 1 |
| Monthly reconciliation | Yes, signed sheets | 1 |
| Bank detail change check | Yes, one change, confirmed by phone | 1 |
| Locked closed periods | Yes, adjustment log kept | 1 |
| Access review | No, not done this quarter | 0 |
| Backup and restore test | No, backups run but never restored | 0 |
| Petty cash reconciliation | Yes, three reconciliations | 1 |
| Payroll staff list check | Yes, three months | 1 |
| **Total** | | **6 of 8** |

The score is 6 / 8 = 75%. The number is less useful than the two zeros: an access review and a restore test are due. A control without evidence has not operated, so the owner schedules both for the next month and records the date they were done. Do not average the score away; each control is meant to work on its own.

## Backup and restore

Data you cannot get back is a risk. A backup that has never been restored is a hope, not a control. Once a quarter, restore a copy to a separate location and check that you can open it and that the key totals agree with the live records; record the date, who did it and the result. Keep at least one copy somewhere other than the device you work on. Decide who may restore and how access to backups is protected, because a backup contains the same sensitive data as the original.

## Hypothetical example

*A hypothetical wholesale florist ("Stem & Stock", a fictional name) found that a supplier's bank details had been changed by email. The control requiring confirmation through a separate channel stopped the payment; the owner phoned the supplier using the number from the original contract, and the change was found to be fraudulent. The example is hypothetical and illustrates the control, not a claim about any particular case.*

## Checklist

- [ ] The control set is written, with evidence for each control.
- [ ] Payments and bank detail changes are checked by a second person.
- [ ] The audit trail records what, who, when and why.
- [ ] Redaction happens before any document goes to an AI tool.

## Common mistakes

- **Controls without evidence.**
- **Changing bank details on an email request alone.**
- **Sending unredacted financial documents to general tools.**
