# Chapter 15: Documents and Files

Automations can create documents from templates, file incoming attachments in the right folder, and extract information from receipts or forms. These tasks save a great deal of handling, and they also create risks: a document with a wrong figure, a file in the wrong client's folder, or an extracted amount that nobody checked. This chapter covers document generation, file naming and routing, extraction with validation, and keeping files under control.

## Generating documents from templates

A document template, such as a quote, a letter or a certificate, has fixed text and fields filled from your data, like a message template (Chapter 14). Keep templates in one folder, with version numbers, and lock the fixed text. For documents that commit the business to anything, such as quotes, contracts or invoices, put an approval point before the document is sent, with the source data shown beside it.

## Naming and routing files

Decide a naming rule and apply it in every automation: for example, client identifier, document type, date in year-month-day order and version, such as C0142_quote_2026-03-14_v1. Route files to folders by the identifier, never by a name typed by a person, because two clients can share a name. Log the destination of every file the automation saves.

## Extracting information from documents

Extracting fields from receipts, invoices or forms is a common AI step. Treat it like any other AI step (Chapter 5): a fixed list of fields, a fixed output format, and validation before use. Useful checks include:

| Field | Check |
|---|---|
| Date | Valid, not in the future, within the expected period |
| Supplier | On the approved supplier list, or routed to review |
| Total | Greater than zero; equal to the sum of lines plus tax where both are extracted |
| Tax amount | Consistent with the rate rules you have set with your adviser, or routed to review |
| Reference number | Matches the expected pattern; not already recorded (duplicate check) |

*Hypothetical example.* Of 50 test receipts, extraction passed validation on 43. The 7 that failed went to review: 4 had handwritten totals, 2 were photos taken at an angle, and 1 was a duplicate. The owner kept the review queue and asked staff to photograph receipts flat.

## Keeping files under control

- Store originals as well as extracted data, so any figure can be checked against its source.
- Keep files for the period your record rules require, and delete them when that period ends, following a written rule.
- Limit access to folders holding personal or financial documents.
- Back up the folders, and test a restore (the companion book *The Entrepreneur's Working Day with AI*, Chapter 16, covers backups for the owner's own files).

## Testing document automations

Add document cases to the matrix: a template field empty, a very long value, special characters in names, a file with the same name as an existing file, and an unreadable attachment. Open every generated test document and read it in full before go-live.

## Hypothetical example

*A hypothetical training provider generated completion certificates from a sheet. A test revealed that course names longer than 40 characters ran off the edge of the certificate. The template was changed to allow two lines, a matrix case was added for long names, and every certificate in the first live week was checked by hand. The details are invented for illustration.*

## Checklist

- [ ] Templates are versioned and locked; committing documents pass approval.
- [ ] Files follow one naming rule and are routed by identifier.
- [ ] Extracted fields are validated, with a review queue.
- [ ] Originals are kept for the required period and access is limited.
- [ ] Generated test documents were read in full.

## Common mistakes

- **Routing files by names people type.**
- **Using extracted figures without validation.**
- **Discarding the original after extraction.**
