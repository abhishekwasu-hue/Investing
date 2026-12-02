# Chapter 3: GST-Ready Document Routines

GST, the goods and services tax in India, requires specific information on invoices, returns and records. The exact requirements depend on your business, your turnover, your registration and your supply, and they change. This chapter does not explain GST rates, thresholds, return filing or e-invoicing applicability, because those must come from your accountant or tax adviser and from the official GST portal on the day you act. It shows how to build a document routine that makes your professional's work easier and reduces errors, with AI used for drafting and checking, never for tax decisions.

## The routine

1. **Capture:** every sales invoice, purchase bill and expense receipt is captured within a set time (for example, weekly) with a file name and a status (Captured, Drafted, Checked, Sent to accountant).
2. **Draft:** an AI tool may extract fields from a bill or draft an invoice from the order record. The fields are: supplier or customer name and identifiers as they appear on the document, invoice number and date, description, quantities, values, and any tax amounts shown.
3. **Check:** a person compares each drafted field to the original document. Where net, tax and total do not add up, the document is queried.
4. **Hand over:** the checked documents go to your accountant in the monthly pack (Chapter 19), with the query list.

Tax law requires invoices, bills and records to be kept for a period it sets, and longer in some cases. Ask your accountant for your retention period and do not delete any tax document before it ends.

## Fields to check by hand

- Your business name, address and identifiers exactly as registered.
- The customer's identifiers, where the invoice type requires them.
- The invoice number sequence, with no gaps or duplicates.
- Place of supply and any state details as your accountant advises.
- Tax lines: rate, amount and total, checked by recalculation.
- The HSN code for goods or the service code, with the number of digits your accountant tells you to show.
- Whether tax is payable on reverse charge, where your accountant says this applies.

The arithmetic check is simple: net amount plus tax amount should equal the total, apart from any rounding or other lines printed on the document. A difference you cannot explain goes on the query list. The tax rate must be confirmed by your accountant for each product or service, not taken from a tool.

**Prompt (untested in this environment):**

```
From the document text below, extract these fields exactly as printed: seller name, seller identifier, buyer name, buyer identifier, invoice number, invoice date, description lines, HSN or service code, place of supply, reverse charge (yes/no as printed), quantity, unit price, taxable value, tax lines (name, rate, amount), total. If a field is not printed, write "NOT PRINTED". Check that taxable value plus tax equals total and write YES or NO. Do not decide any tax rate or treatment. Document: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## Invoice sequence

Keep as few invoice series as you can (one is simplest), as your accountant advises. Each invoice number must be used only once, and the law sets rules on how numbers run and when a new series starts; ask your accountant for yours. A cancelled invoice is recorded as cancelled, not deleted. Changes to an issued invoice follow the procedure your accountant gives you, such as a credit note or a debit note.

## A document status tracker

Keep a simple tracker with one row per document and its status. At the month end, count the documents at each status before sending the pack. *Hypothetical example:*

| Status | Sales invoices | Purchase bills | Expense receipts | Total |
|---|---|---|---|---|
| Captured | 0 | 3 | 5 | 8 |
| Drafted | 0 | 2 | 0 | 2 |
| Checked | 142 | 61 | 38 | 241 |
| Sent to accountant | 0 | 0 | 0 | 0 |
| **Total** | **142** | **66** | **43** | **251** |

Ten documents are not yet checked (8 captured and 2 drafted). The pack can go to the accountant with those ten listed as pending, or after they are checked; the accountant decides which.

## The arithmetic check, worked

The check compares only figures printed on the document. *Hypothetical example:* a purchase bill shows taxable value ₹24,500, tax lines of ₹2,205 and ₹2,205, and a total of ₹28,910. The check: 24,500 + 2,205 + 2,205 = 28,910, so the arithmetic agrees. It does not say whether the rate or the type of tax is correct for the supply; that is for your accountant. A bill where the figures do not add up goes on the query list with the difference.

## Checking the invoice sequence

Sort the month's sales invoices by number and look for gaps and repeats. *Hypothetical example:* numbers run from 1201 to 1343, which is 143 numbers, but only 142 invoices are in the tracker. The missing number, 1287, was an invoice cancelled on the day of issue and never recorded. It is now recorded as cancelled, with the reason, following the accountant's instructions.

## The query list

Each query has: the document, the field, what is wrong or unclear, and the question for the accountant. Keep queries short and specific: "Bill 4471 from the packaging supplier: total ₹11,800 does not equal the printed taxable value plus tax (₹11,600). Ask supplier for a corrected bill?"

## Hypothetical example

*A hypothetical packaging supplier ("Carton Works", a fictional name) found two invoices in one month with the same number, issued from two different billing tools. The owner moved all invoicing to one tool with a locked sequence, and recorded the duplicate with the accountant's instructions. The checked document pack went to the accountant on time for the first time that quarter, in the owner's own record.*

## Checklist

- [ ] Documents are captured on a fixed schedule with a status.
- [ ] Every drafted field is checked against the original.
- [ ] Net plus tax equals total for every document, checked by a person.
- [ ] Tax rates and invoice requirements are confirmed by my accountant.

## Common mistakes

- **Taking tax rates from an AI tool or a blog.**
- **Two billing tools issuing numbers without control, so the same number is used twice.**
- **Deleting cancelled invoices.**
