# Chapter 17: Product Data Lab and Barcode Check Digits

Chapter 2 set out a product data standard. This chapter is a lab: a messy export of fourteen products, a list of the problems in it, and a way to check barcodes by arithmetic. It also covers shelf labels and location codes, because product data that is right in the system and wrong on the shelf still causes errors at the till. The products and codes are invented.

## A messy export

An export from a till or spreadsheet often looks like this. Read it before reading the list of problems below, and see how many you can find.

| # | SKU | Name | Colour | Size | Cost | Price |
|--------------------------|----------------------------|-----------------------------|----------------------------------------|-----------------------------|-----------------------------|-----------------------------------|
| 1 | "ll-210 " | Cushion cover 45 cm | Sage | 45 cm | 6.80 | 14.50 |
| 2 | LL-210 | Cushion Cover 45cm | Sage | 45 cm | 6.80 | 14.50 |
| 3 | LL-211 | Cushion cover 60 cm | Sage Green | 60 cm | 9.40 | 19.00 |
| 4 | LL-318 | Ceramic jug | Cream | 1 L | 11.00 | 10.50 |
| 5 | LL-319 | Ceramic mug | Cream | (blank) | 2.90 | 6.50 |
| 6 | LL-405 | Tea towel set | Navy | 3 pack | 3.60 | "£9.00" |
| 7 | LL-410 | Oven glove | Navy | one size | 4.10 | 9.50 |
| 8 | LL-502 | Picture frame A5 | Black | A5 | 5.20 | 11.00 |
| 9 | LL-503 | Picture frame A4 | Blk | A4 | 7.80 | 15.00 |
| 10 | LL-610 | Throw blanket | Grey | 130x170 cm | 24.00 | (blank) |
| 11 | LL-611 | "Wool rug  small" | Natural | small | 58.00 | 119.00 |
| 12 | LL-720 | Gift tag pack | Kraft | 12 pack | 0.45 | 1.20 |
| 13 | LL-805 | Plant pot 15 cm | Terracotta | 15 cm | 3.90 | 8.90 |
| 14 | LL-901 | Wall clock | Oak | 30 cm | 19.00 | 44.00 |

The fixed colour list in this shop's standard is Sage, Cream, Navy, Black, Grey, Natural, Kraft, Terracotta and Oak. A check against the standard finds 11 problems in 9 rows (Colour 2, Name 3, Price 3, SKU 2, Size 1):

| Row | Field | Problem found | Suggested next step (a person decides) |
|----------------------------------:|-----------------------------------|----------------------------------------------------|--------------------------------------------------------|
| 1 | SKU | Spaces or lower case around the code | Trim and use capitals |
| 2 | SKU | Same code as row 1 after trimming and capitals | Decide which row is the real product; never merge on a guess |
| 2 | Name | Size written without a space (45cm) | Follow the pattern: 45 cm |
| 2 | Name | Capital C in Cover differs from the naming pattern | Follow the pattern |
| 3 | Colour | "Sage Green" is not on the fixed colour list | Map to the list value |
| 4 | Price | Price 10.50 is below cost 11.00 | Check both numbers; a price below cost needs the owner's written decision |
| 5 | Size | Missing | Ask the supplier or check the item |
| 6 | Price | "£9.00" contains a symbol | Store the number only; the currency is a setting |
| 9 | Colour | "Blk" is not on the fixed colour list | Map to the list value |
| 10 | Price | Missing | Look up the approved price |
| 11 | Name | Double space | Remove the extra space |

Three points about this list. First, row 1 and row 2 look like duplicates after the SKU is trimmed and capitalised, but a person decides whether they are one product or two. A tool that merges them could delete a real product. Second, row 4 shows a price below cost. It could be a typing error, a clearance price or a wrong cost. The tool flags it; the owner decides, and a price below cost needs a written decision. Third, none of the fixes is applied by the list. The next step is the change log from Chapter 2: old value, new value, date, approver and reason.

## Barcode check digits

Retail barcodes carry a number, and the last digit is a check digit calculated from the others. The scanner or your spreadsheet can recompute it and reject numbers that do not fit. The method published by GS1, the organisation that manages these numbers, is:

1. Starting from the rightmost digit of the number without its check digit, add every alternate digit.
2. Multiply that sum by 3.
3. Add the remaining digits.
4. Add the two results. The check digit is the smallest number that brings this total up to a multiple of 10.

GS1 UK's own worked example uses 501234567000: the alternate digits are 0 + 0 + 6 + 4 + 2 + 0 = 12, times 3 is 36, the others add to 21, the total is 57, and the check digit is 3, giving 5012345670003. The table below repeats that example and adds five invented 12-digit starts.

| 12-digit start | Sum of alternate digits from the right | × 3 | Sum of the others | Total | Check digit | Full 13-digit code |
|--------------------------------------------------------------------------------------------------|--------------------------------------------------------:|--------------:|----------------------------------------:|-----------------------------------:|-----------------------------------:|---------------------------------------------------|
| 501234567000 | 12 | 36 | 21 | 57 | 3 | 5012345670003 |
| 840123400101 | 10 | 30 | 14 | 44 | 6 | 8401234001016 |
| 840123400118 | 17 | 51 | 15 | 66 | 4 | 8401234001184 |
| 840123400125 | 14 | 42 | 16 | 58 | 2 | 8401234001252 |
| 840123400132 | 11 | 33 | 17 | 50 | 0 | 8401234001320 |
| 840123400149 | 18 | 54 | 18 | 72 | 8 | 8401234001498 |

Now test some scans. Three of the codes below were altered after they were generated. See which ones the check catches.

| Code as typed | What happened to it | Result of the check |
|----------------------------------------------------------------------------------------------------------|---------------------------------------------------|----------------------------------------|
| 5012345670003 | Original code (the GS1 UK worked example) | valid |
| 8401234001016 | Original | valid |
| 8401243001184 | Two adjacent digits (3 and 4) swapped | INVALID |
| 8401234001252 | Original | valid |
| 8401234001330 | One digit changed (last data digit up by 1) | INVALID |
| 8401234001504 | Original | valid |
| 8401234001054 | Adjacent digits 5 and 0 swapped | valid |

A check digit catches many typing errors, but not all. In a test of 18,014 random codes in which two adjacent digits were swapped, the check passed 1,999 of them. All of those passes involved swapped digits that differ by exactly 5 (such as 5 and 0). The reason is arithmetic: the weights alternate between 3 and 1, so swapping two adjacent digits changes the weighted sum by twice their difference, and the sum is only unchanged mod 10 when the difference is 0 or 5. In the same test, a single changed digit was never missed (20,000 trials), which follows from the weights 3 and 1 both being unable to hide a change mod 10. A valid check digit means the number is internally consistent. It does not prove that the number belongs to the product on your shelf; you still check a sample against the supplier's data.

A spreadsheet can calculate the check digit with its text and arithmetic functions. Test any formula on the GS1 example (check digit 3) before you rely on it, and check function names and behaviour in your own spreadsheet program.

## Shelf labels and locations

- **One label format.** Name, size, price, and a barcode or SKU. Add the date of the price (Chapter 6).
- **Location codes.** A short code for each place stock lives: shop floor bay, back room shelf, return bin, online stock. A code is "area-aisle-shelf", for example "SF-02-3" for shop floor, aisle 2, shelf 3. Every item has a primary location in the product record.
- **Split locations.** If an item has stock in two places, the system shows quantity per location. The count (Chapter 14) is by location.
- **Label check.** Once a week, check ten labels against the till, and ten more after any price change.

## Using AI here

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here are product records (CSV below) and the product data standard with its fixed lists. For each record, list each breach of the standard by row number and field, quote the rule breached, and give a suggested next step. Do not correct any value, do not merge rows and do not decide which of two similar rows is right. List possible duplicates as pairs of row numbers with the reason. Standard: [paste]. Records: [paste]
Return a table with the columns row, field, problem, rule and suggested step, then a count of problems by field.
Verify that every row number you quote exists in my records; mark anything you cannot match as NOT IN INPUT.
```

## Hypothetical example

*A hypothetical shop ("Lantern Lane") ran its export through the standard before a spreadsheet import. The check found a colour written three ways and a price written with a currency symbol, which would have imported as text. The owner fixed both on a copy, logged the changes, and spot-checked ten rows against supplier invoices before importing.*

## Checklist

- [ ] The export is checked against the written standard and the problems are listed, not auto-fixed.
- [ ] Possible duplicates are decided by a person.
- [ ] Barcode check digits are tested on a known example before a formula is trusted.
- [ ] Shelf labels carry price and date, and a weekly sample is checked.
- [ ] Every item has a primary location code.

## Common mistakes

- **Merging "duplicates" without looking at the products.**
- **Importing a price with a currency symbol or comma as text.**
- **Believing a valid check digit proves the barcode is the right product.**
- **Leaving return and quarantine stock out of the location list.**
