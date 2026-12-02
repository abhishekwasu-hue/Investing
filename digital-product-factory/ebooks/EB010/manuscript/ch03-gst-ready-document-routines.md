# Chapter 3: GST-Ready Document Routines

GST, the goods and services tax in India, requires specific information on invoices, returns and records. The exact requirements depend on your business, your turnover, your registration and your supply, and they change. This chapter does not explain GST rates, thresholds, return filing or e-invoicing applicability, because those must come from your accountant or tax adviser and from the official GST portal on the day you act. It shows how to build a document routine that makes your professional's work easier and reduces errors, with AI used for drafting and checking, never for tax decisions.

## The routine

1. **Capture:** every sales invoice, purchase bill and expense receipt is captured within a set time (for example, weekly) with a file name and a status (Captured, Drafted, Checked, Filed).
2. **Draft:** an AI tool may extract fields from a bill or draft an invoice from the order record. The fields are: supplier or customer name and identifiers as they appear on the document, invoice number and date, description, quantities, values, and any tax amounts shown.
3. **Check:** a person compares each drafted field to the original document. Where net, tax and total do not add up, the document is queried.
4. **Hand over:** the checked documents go to your accountant in the monthly pack (EB006, Chapter 9), with the query list.

## Fields to check by hand

- Your business name, address and identifiers exactly as registered.
- The customer's identifiers, where the invoice type requires them.
- The invoice number: consecutive, unique for the financial year, no duplicates; explain any gap.
- Place of supply and any state details as your accountant advises.
- Tax lines: rate, amount and total, checked by recalculation.

The arithmetic check is simple: net amount plus tax amount must equal the total. The tax rate must be confirmed by your accountant for each product or service, not taken from a tool.

**Prompt (untested in this environment):**

```
From the document text below, extract these fields exactly as printed: seller name, seller identifier, buyer name, buyer identifier, invoice number, invoice date, description lines, quantity, unit price, taxable value, tax lines (name, rate, amount), total. If a field is not printed, write "NOT PRINTED". Check that taxable value plus tax equals total and write YES or NO. Do not decide any tax rate or treatment. Document: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## Invoice sequence

Give every invoice a number that is consecutive and unique within the financial year, with no reuse. The rules allow one or more series; ask your accountant which series your business should use. A cancelled invoice is recorded as cancelled, not deleted. Changes to an issued invoice follow the procedure your accountant gives you, such as a credit note.

## Hypothetical example

*A hypothetical packaging supplier ("Carton Works", a fictional name) found two invoices in one month with the same number, issued from two different billing tools. The owner moved all invoicing to one tool with a locked sequence, and recorded the duplicate with the accountant's instructions. The checked document pack went to the accountant on time for the first time that quarter, in the owner's own record.*

## Checklist

- [ ] Documents are captured on a fixed schedule with a status.
- [ ] Every drafted field is checked against the original.
- [ ] Net plus tax equals total for every document, checked by a person.
- [ ] Tax rates and invoice requirements are confirmed by my accountant.

## Common mistakes

- **Taking tax rates from an AI tool or a blog.**
- **The same invoice number issued from two different tools.**
- **Deleting cancelled invoices.**
