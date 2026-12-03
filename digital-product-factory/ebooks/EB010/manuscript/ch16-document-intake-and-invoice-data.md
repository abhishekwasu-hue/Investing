# Chapter 16: Document Intake and the Invoice-Data Checklist

Chapter 3 described a document routine for GST-ready records, prepared with your accountant. This chapter is a quality-control layer for any routine in which an AI tool reads documents, such as supplier bills, invoices, delivery challans and payment screenshots, and turns them into fields. A tool that reads a scanned bill can be fast and still wrong in small ways that surface months later. The method here is not about tax law; it is about catching mistakes in the data you extracted. It states no tax rate, threshold or filing rule. For every question about what your documents must contain, follow your accountant.

## The field checklist

List the fields your routine extracts. The generic set below suits most small businesses. Add or remove fields as your accountant advises.

| Field | Why it matters | How a person checks | Typical extraction error |
|------------------|--------------------|--------------------|---------------|
| Document type | Decides which routine and checks apply | Compare with the page header | Calling a quote an invoice |
| Document number | Lets you find and de-duplicate | Check against your sequence or the supplier's | Confusing 0 and O, 1 and 7 |
| Date | Fixes the period and payment window | Read day, month and year separately | Day and month swapped |
| Party name as printed | Identifies who issued or received it | Compare with the master list | Similar names merged or split |
| Party identifiers printed on it | Needed where the document type requires them (ask your accountant which) | Copy character by character, then recheck | One wrong character |
| Line items and quantities | The basis of the total | Compare each line with the source | A line dropped or doubled |
| Amount before tax, tax amount, total | Must reconcile with each other | Recompute: before tax plus tax equals total | Total correct, parts wrong |
| Payment reference | Needed for matching (Chapter 14) | Compare with the payment record | Reference digits transposed |

Two fields deserve a rule of their own. A **document number** is never reused, and a cancelled document is recorded as cancelled rather than deleted (Chapter 3). A **total** is never copied without recomputing, because a tool can read the total correctly and one of its parts wrongly, or the reverse.

## Check the arithmetic, not just the reading

For every document, recompute before tax plus tax and compare with the total shown. The tax percentage is typed from the document and confirmed with your accountant; the check below is arithmetic only. The percentages in this example are invented values typed from invented documents. They are not statements about any product or service.

| Document (invented) | Amount before tax | Tax % typed from document | Total shown | Recomputed total | Result |
|---------------|-------------:|------------:|-------------:|--------------:|------------|
| Doc 1 | 10,000.00 | 18 | 11,800.00 | 11,800.00 | matches |
| Doc 2 | 4,250.50 | 12 | 4,760.56 | 4,760.56 | matches |
| Doc 3 | 999.99 | 5 | 1,049.99 | 1,049.99 | matches |
| Doc 4 | 7,500.00 | 18 | 8,580.00 | 8,850.00 | differs by 270.00 |
| Doc 5 | 2,000.00 | 12 | 2,420.00 | 2,240.00 | differs by 180.00 |

Documents 1 to 3 agree to the paisa (document 3 shows how one paisa of rounding can arise, so decide with your accountant how rounding is handled and write the rule). Document 4 differs by Rs 270.00: the shown total 8,580.00 looks like a transposition of 8,850.00. Document 5 differs by Rs 180.00: a wrong tax figure, or a wrong total, or a different tax percentage on the page than the one typed. Neither is for the tool to settle. A person returns to the paper original and corrects the field, or queries the supplier.

## Sample, then widen

You cannot check every field of every document forever, and for a pilot you should not skip checks at the start. A practical pattern: check every document at the start (Level 2, Chapter 11). Once your log shows few errors, move to checking a fixed sample, and widen the sample or return to full checking whenever errors rise.

The example below is invented. A month's batch has 120 documents. The checker draws 24 (one in five, by picking every fifth document from the folder, not the ones that look easy) and checks all 8 fields in each, which is 192 fields.

| Field | Errors found in 24 documents |
|--------------------------------|-------------------------------------:|
| Document number | 0 |
| Date | 1 |
| Party name | 0 |
| Line amount | 2 |
| Total | 1 |
| Tax amount | 1 |
| Payment reference | 0 |
| Party identifier | 1 |
| **All fields** | **6 of 192** |

6 errors in 192 fields is a field error rate of 3.1%. Five of the 24 documents had at least one error, which is 20.8%. Say what these numbers are and are not. They describe this sample. A sample of 24 documents is small, and a different draw would give a different figure, so treat the result as a warning light, not a measurement of the whole batch. Say in advance what you will do: for example, if more than one document in ten in the sample has an error, check every document in the next batch and review the prompt. The threshold is the owner's own, written before the check. In this example the document error rate of 20.8% exceeds one in ten, so the rule says check everything next month.

## Fix the cause, not only the field

Each error found should be recorded with its type, the document, the corrected value and the cause: poor scan, handwriting, a crumpled page, a stamp over a number. Photograph documents flat, in daylight, with the whole page in frame. Keep a folder of the worst scans as a training set for your team. If the same error appears three times, change the process, not just the field.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the synthetic document text below, return a table with these fields: document type, document number, date, party name as printed, line items with quantity and amount, amount before tax, tax amount, total, payment reference. If a field is not clearly present, write NOT FOUND. Do not guess or calculate any field. Then, on a new line, write "Recomputed total:" followed by the sum of before-tax plus tax, and "Matches shown total: yes or no". Text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Privacy and retention of the documents

Supplier bills and customer documents contain names, phone numbers and sometimes account details. Follow Chapter 7 and Chapter 20 before uploading real documents to any tool, and keep originals under the retention periods your accountant gives you, not under the tool's defaults.

## Worked example: a fictional hardware dealer's error log

*A fictional hardware dealer ("Sample Hardware", an invented name) started with a full check of every supplier bill. After a month the clerk's error log showed that most corrections were to the date field, usually where the supplier used a different date format. The owner changed the prompt to ask for the date in three separate parts (day, month, year) and added a check step on dates. The following month's log, for the same clerk and the same suppliers, showed fewer date corrections and the checker's time per bill had fallen. The dealer then moved to sampling, with the rule that any month with a high count of errors returns to full checking.*

The example is fictional and describes a method, not a measured result.

## Checklist

- [ ] The field list is agreed with the accountant and written down.
- [ ] Before tax plus tax equals total is recomputed for every document in the check.
- [ ] The sample is drawn by a fixed rule, not by choice, and the widening rule is written first.
- [ ] Each error is logged with type and cause.
- [ ] Documents are photographed flat and complete.

## Common mistakes

- **Treating a sample result as a measurement of the whole batch.**
- **Fixing the value and leaving the cause.**
- **Choosing which documents to check by how easy they look.**
