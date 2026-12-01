# Chapter 10: Controls, Audit Trail and Privacy

Controls are the checks that stop errors and fraud from going unnoticed. An audit trail is the record that lets someone else see who did what, when, and why. Privacy is the discipline of limiting who sees financial data and what leaves your business. Together they make your books credible. This chapter sets out a practical control set for a small business, an audit trail standard, and data-handling rules for AI use.

## A control set for a small business

| Control | What it prevents | How to evidence it |
|---|---|---|
| Two-person review of payments | Unauthorised or duplicate payment | Approval recorded with name and date |
| Monthly reconciliation | Unexplained differences | Signed reconciliation with explanations |
| Bank detail change check | Payment fraud | Confirmation record through a separate channel |
| Locked closed periods | Silent changes | Adjustment log with reasons |
| Access review | Former staff or unneeded access | Quarterly list of users and roles, reviewed |
| Backup and restore test | Data loss | Dated test record |

Start with the first three. Add the rest as the business grows.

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
- what is removed from documents before they go into any AI tool.

Redact account numbers, card numbers, personal identifiers and any health or payroll details that are not needed for the task. Keep an original copy of unredacted documents where your records rules require it, stored securely.

**Prompt (untested in this environment):**

```
Scan the text below for: bank account numbers, card numbers, national identification numbers, email addresses, phone numbers, and salary figures. For each, show the line number and the type of data, and replace the value with [REDACTED]. Return the redacted text. Text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Check the redaction yourself, because automated scanning can miss items.

## Review of the controls

Every quarter, check each control against its evidence. A control that has no evidence for a quarter has not operated; record that and fix it.


## Separating duties in a very small team

Full separation of duties needs more people than most small businesses have. The table shows a practical split for an owner and one bookkeeper; where one person must do two roles, a review by the other compensates.

| Activity | Bookkeeper | Owner | Compensating review |
|---|---|---|---|
| Set up or change supplier bank details | Prepares | Approves after phone confirmation | Owner checks the change log monthly |
| Prepare payment run | Prepares | Approves | Owner sees the hold list |
| Make payments | — | Releases in the bank | Bookkeeper reconciles against the approved list |
| Record sales and receipts | Records | — | Owner reviews the aged receivables monthly |
| Make adjustments | Drafts with notes | Approves | Accountant sees the adjustment list |
| Reconcile the bank | Prepares | Reviews and signs | — |

*Hypothetical allocation.*

## The audit trail, field by field

For every entry, the record should show: the date entered; who entered it; the source document reference; whether a tool suggested the category and what the reviewer decided; any later change, with who changed it, when and why. Most accounting systems record some of this automatically; check what yours records, and keep the rest in a simple log.


## Data minimisation for finance records

Finance work handles personal and sensitive data. For each type, decide what you need, who may see it, and where it is kept.

| Data | Keep only what you need | Who may see it | Never |
|---|---|---|---|
| Customer contact and billing details | Name, billing address, invoice contact | Bookkeeper, owner | Paste into unapproved tools |
| Customer bank or card details | Ideally none; let the payment provider hold them | Payment provider only | Store in spreadsheets or emails |
| Supplier bank details | Current details with confirmation record | Bookkeeper, owner | Change without phone confirmation |
| Employee pay and bank details | As required for payroll | Owner, payroll provider | Share beyond payroll purposes |
| Identity numbers | Only where the law requires | As required | Keep longer than required |

*Hypothetical allocation; confirm legal requirements with your adviser.* Review the table yearly with the records retention plan.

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
