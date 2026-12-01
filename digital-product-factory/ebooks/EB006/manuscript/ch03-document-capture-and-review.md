# Chapter 3: Document Capture and Review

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


## A weekly intake routine

Capture works best as a fixed routine rather than a pile that is dealt with at month end.

| When | Task | Output |
|---|---|---|
| Daily (5 minutes) | Photograph or forward every receipt and invoice received | Documents in the intake folder |
| Twice a week (20 minutes) | Draft entries from new documents; mark missing fields | Draft entries with flags |
| Weekly (30 minutes) | Review every draft against its document; check for duplicates; chase missing documents | Reviewed entries; a chase list |
| Month end | Confirm the intake folder is empty or every item is explained | Ready for reconciliation (Chapter 4) |

## Duplicate rules, written down

Duplicates arrive when the same invoice is emailed and posted, or when a receipt and an invoice describe the same purchase. Write rules that anyone can apply:

1. Same supplier, same invoice number: a duplicate. Keep one; note the other.
2. Same supplier, same amount, dates within a few days of each other, no invoice number on one: a possible duplicate. Check the documents before entering.
3. A receipt and an invoice for the same purchase: enter the invoice; attach the receipt as supporting evidence.

*Worked example (synthetic):* two documents from the same stationery supplier for the same amount, one dated the 4th with invoice number 1182 and one dated the 6th with no number. Rule 2 applies. The reviewer opens both: the second is a delivery note for invoice 1182. Only one entry is made, and the delivery note is attached.


## Reviewing an extracted invoice, field by field

When a tool extracts fields from a document, the reviewer compares each field with the document itself, not with the tool's summary. A synthetic example:

| Field | Extracted | On the document | Reviewer's note |
|---|---|---|---|
| Supplier | Northline Packaging | Northline Packaging Ltd | Match (name format only) |
| Invoice number | 4471 | 4417 | **Mismatch: digits swapped** |
| Date | 12th | 12th | Match |
| Net amount | 380.00 | 380.00 | Match |
| Tax amount | 76.00 | 76.00 | Match; treatment confirmed by bookkeeper, not by the tool |
| Total | 456.00 | 456.00 | Match; net + tax = total checked |

*Synthetic document.* The swapped invoice number would have defeated the duplicate check (rule 1 above) if the same invoice arrived again. The reviewer corrects the field and records the correction, so that the error rate of the tool can be tracked over time.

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
