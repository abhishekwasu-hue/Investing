# Chapter 2: Product Data Quality

Every retail automation depends on product data: SKUs, names, sizes, colours, prices, costs, suppliers and stock locations. If the data is inconsistent, automated replenishment, listings and reports are inconsistent too. Data quality work is the first and least glamorous step, and AI tools are useful here, because they can find inconsistencies quickly, as long as a person approves every change.

## The product data standard

Write one standard for each product record. A simple version has these fields, each with a rule:

| Field | Rule |
|---|---|
| SKU | Unique; never reused after a product is discontinued |
| Name | Follows the naming pattern: type, attribute, size (for example, "Shelf, oak, 80 cm") |
| Attributes | Colour, size and material from fixed lists |
| Cost price | The supplier price excluding tax, dated |
| Selling price | The current price, dated, matching the price list |
| Supplier | One named primary supplier, with supplier code |
| Stock location | Shop floor, back room, online warehouse |
| Status | Active, seasonal, discontinued |

## Finding inconsistencies

Export the product list and check for:

- duplicate SKUs or near-duplicate names;
- missing attributes;
- prices that differ between the price list and the shelf label;
- costs that changed without a dated record;
- discontinued items still shown as active.

AI can help find these by comparing rows against the rules. The output is a list for review, not a set of changes.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are product records (CSV below) and the product data standard. For each record, list each breach of the standard by row number and field, with the rule breached. Do not correct any value. List possible duplicates as pairs of row numbers with the reason. Standard: [paste]. Records: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Changing data safely

Make changes in a copy of the product list. Record each change with the old value, the new value, the date, the person who approved it, and the reason. Import the changed file only after a sample of ten records has been checked against the source documents (supplier invoice, price list).


## A product data standard, filled in

Every item record should have the same fields, filled the same way. A hypothetical standard for a small shop:

| Field | Rule | Example |
|---|---|---|
| Item code | Unique; letters and numbers only; never reused | HM-101 |
| Name | Type, key attributes, size; no abbreviations | Cushion cover, linen, sage, 45 cm |
| Unit | The unit you sell and count in | Each |
| Supplier and supplier code | As on the supplier's invoice | Supplier code LC45-SG |
| Cost | Latest invoice cost per unit, with date | 12.50 (date) |
| Price | Current price, from the price change record (Chapter 6) | 29.00 |
| Category | From the fixed category list | Soft furnishings |
| Barcode | As printed on the item, if any | — |
| Status | Active, discontinued or seasonal | Active |

*Hypothetical standard.* Write the rule for each field, not just its name. The rule is what lets a person or a tool find inconsistencies.

## A data clean-up, worked

Take an export of all items and check each field against its rule. Typical findings: the same item entered twice with different names ("Cushion 45 sage" and "Cushion cover, linen, sage, 45 cm"); costs not updated after a supplier price rise; discontinued items still marked active. An AI tool can list possible duplicates and fields that break a rule; a person confirms each change. Fix the data in small batches, and keep the export from before the clean-up so that any mistake can be reversed.


## Drafting descriptions from the record

AI tools can draft product descriptions quickly, but a description is a set of claims about the product. Draft only from the product record and the supplier's documents, and check the draft line by line. A simple rule: every fact in the description (material, size, care, origin, safety) must match a field in the record or a line in the supplier's specification. Anything else is removed or marked for the owner to confirm. Keep the approved description in the product record, so that every channel uses the same text.

## Hypothetical example

*A hypothetical stationery shop ("Paper Lantern", a fictional name) found 41 products with prices that differed between the till and the price list. The owner checked each one against the dated price change record, corrected 36 entries, and recorded the five others as queries for her own decision, because they had no dated record. After the import, a sample of ten products matched the price list.*

## Checklist

- [ ] The product data standard is written and used.
- [ ] Inconsistencies are listed for review, not changed automatically.
- [ ] Changes are logged with old value, new value, date and approver.
- [ ] A sample of records is checked against source documents before import.

## Common mistakes

- **Automated bulk edits without a copy and a sample check.**
- **Reusing SKUs.**
- **Prices with no date.**
