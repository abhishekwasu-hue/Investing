# Chapter 4: Document Capture and Review

Most bookkeeping errors start before anything reaches the ledger: a receipt is lost, an invoice is entered with the wrong date, or two copies of the same bill are recorded. A capture routine stops these errors at the source. This chapter sets out a simple intake process for documents, and a review step that uses AI for drafting and a person for approval.

## The intake routine

1. **Collect:** all documents go to one inbox or folder within a set time after receipt (for example, weekly).
2. **Name:** each file follows one pattern, such as YYYY-MM-DD_Supplier_Amount.
3. **Record:** each document is entered as a line in the capture log with a status: Captured, Drafted, Reviewed, Posted, or Query.
4. **Link:** the document is linked to its bank line or ledger entry when posted.

The capture log is the working record. It shows at any time which documents are waiting for review.

## Duplicates and missing documents

Check for duplicates before entering a document: same supplier, same amount, same date within a few days. A duplicate found after posting is an adjustment; prevent it in capture.

For a bank line with no document, record a Query, and ask the supplier or the person who made the payment for the document. Do not guess the purpose of the payment.

## Drafting and reviewing with AI

AI can read a document image or text and draft its fields. The reviewer checks each drafted field against the original document. The tool's output is never posted without that check.

**Prompt (untested in this environment):**

```
From the document text below, extract: Date, Supplier name, Invoice number, Net amount, Tax amount, Total, Currency. If a field is not visible, write "NOT VISIBLE". Check that net plus tax equals total; write YES or NO. Do not decide the category. Document text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```

## The review rule

Every drafted entry is reviewed against its document for: date, supplier, amount, tax, currency, and category. The reviewer initials or ticks the capture log. Where the arithmetic check says NO, the entry goes to Query, not to posting.

The field list above is a general starting point. Add every field your local invoice rules require (for example tax registration numbers and tax breakdowns); ask your accountant for the list.

## A capture log in practice

The table is a small capture log for six supplier documents from a fictional business (all figures fictional; the tax amounts are copied from the documents as printed, and this book does not compute tax). Two checks are applied to every row before anything is posted: does net plus tax equal the total, and has the same supplier and invoice number been seen before?

| Doc | Supplier | Invoice no. | Net + tax (as printed) | Printed total | Net + tax = total? | Duplicate? |
|-------------------|-------------------------------------|---------------------------------|-------------------------------------|---------------------------------:|------------------------------|--------------------------------------------|
| D-01 | Wickfield | W-2207 | 900 + 90 | 990 | Yes | - |
| D-02 | Glasswerks | G-5531 | 640 + 64 | 704 | Yes | - |
| D-03 | Wickfield | W-2207 | 900 + 90 | 990 | Yes | Duplicate of D-01 |
| D-04 | BoxCo | B-118 | 350 + 35 | 395 | No (off by 10) | - |
| D-05 | Hale & Pike | HP-77 | 300 + 30 | 330 | Yes | - |
| D-06 | Glasswerks | G-5540 | 410 + 41 | 450 | No (off by 1) | - |

Read the result row by row:

- **D-03 is a duplicate of D-01.** Same supplier, same invoice number, same amounts. It is not posted. Note in the log that it is a duplicate, keep the file, and do not delete it, so the decision can be reviewed.
- **D-04 fails the arithmetic.** 350 + 35 = 385, but the total printed is 395, a difference of 10. Query the supplier; do not post either figure until the document is explained.
- **D-06 fails by 1.** 410 + 41 = 451, the total printed is 450. A difference this small can be a rounding rule on the document, a typing slip in the draft or an error by the supplier. Compare with the original image. If the original shows 451, correct the draft; if the original shows 450, query the supplier.

Notice that the duplicate check uses the supplier and the invoice number, not the amount alone. Two different invoices can carry the same amount; one invoice sent twice cannot carry two numbers.

## Status definitions

Give each status in the capture log a meaning that does not depend on who is reading it:

| Status | Meaning | Who moves it on | Exit condition |
|------------------------------|----------------------------------------------------|------------------------------------|----------------------------------------------------|
| Captured | File saved and named | Whoever received it | Fields entered or drafted |
| Drafted | Fields drafted by a person or a tool | Bookkeeper | Reviewer has compared with the original |
| Reviewed | Each field checked against the original | Reviewer, not the drafter | Posted to the ledger |
| Posted | Entered in the ledger, linked to its document | Bookkeeper | None; changes are adjustments |
| Query | Something is missing or inconsistent | Owner or bookkeeper | Answer recorded, then back to Drafted |

A document may sit in Query; it may not sit unrecorded. The age of the oldest Query is a useful number for the monthly close.

## When the document is not an invoice

Not every payment comes with an invoice. For each type, decide in advance what counts as evidence:

| Payment type | Evidence to keep | Note |
|------------------------------------------|----------------------------------------------------|----------------------------------------------------|
| Supplier invoice | The invoice | Check number and arithmetic |
| Till or card receipt | The receipt, with the purpose written on it | Faded receipts: photograph at once |
| Subscription | The vendor's invoice or statement for the period | A card line alone is not evidence of what was bought |
| Cash payment | Signed voucher and receipt (Chapter 8) | A voucher without a receipt is a Query |
| Transfer to a person | Written request or contract and the approval | Confirm bank details through a separate channel |
| Bank charge or interest | The bank statement line | The statement is the document |

## Hypothetical example

*A hypothetical cafe ("Two Spoons", a fictional name) collected receipts in a shoebox. After introducing a weekly collection, a naming pattern and the capture log, the owner found three duplicate supplier bills in the first month. The duplicates were caught at capture, not after posting. The first month's receipts took about an hour to capture, against several hours of catch-up work the previous quarter, in the owner's own estimate.*

## Checklist

- [ ] Documents are collected on a fixed schedule.
- [ ] One naming pattern is used.
- [ ] The capture log shows status for every document.
- [ ] Every drafted entry is checked against its original document.

## Common mistakes

- **Keeping receipts in a shoebox.**
- **Posting drafted entries without checking the document.**
- **Not recording Queries**, which hides missing evidence.
