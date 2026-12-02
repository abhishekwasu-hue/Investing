# Chapter 11: Customer Records in One Place

A small business may know its customers well but keep the knowledge in many places: a notebook at the counter, contacts on two phones, WhatsApp chats, and the billing software. When a customer calls, nobody can see their past orders, payments or complaints in one view. AI tools can help draft replies and summaries, but only if there is one reliable customer record to draw from. This chapter shows how to build that record in a simple sheet before considering any customer-management software.

## The customer master

Keep one sheet, the customer master, with one row per customer:

| Column | Notes |
|---|---|
| Customer ID | Created once, never reused (for example, C0001) |
| Name as on invoices | Exactly as your billing records show it |
| Contact person | For business customers |
| Mobile number | One main number; others in a notes column |
| Preferred language | From the language plan (Chapter 2) |
| Channel | Phone, WhatsApp, shop, marketplace |
| Billing details | As your accountant advises for the invoice type |
| Credit terms | Agreed in writing (Chapter 14) |
| Messages consent | Whether the customer agreed to receive offers, with the date (Chapter 16) |
| Owner | The staff member who looks after the customer |
| Notes | Short, factual, dated |

Use the customer ID on the order sheet, invoices, payment records and the complaint log, so every record can be joined.

## Cleaning duplicates

The same customer often appears more than once: with and without a business name, with two phone numbers, or with spelling differences. Sort by mobile number and by name, mark likely duplicates, and merge them by hand after checking with the staff member who knows the customer. *Hypothetical example:* a distributor's first list had 612 rows. Sorting by mobile number found 47 rows that duplicated another row, so the master held 612 − 47 = 565 customers. Two of the 47 were different people sharing a family phone, and were kept separate, giving 567.

An AI tool can suggest likely duplicates from a list with personal details replaced by codes, but a person decides each merge.

## What not to keep

Keep only what the business needs for its stated purposes (Chapter 7). Do not copy identity documents into the master. Do not keep personal opinions about customers in notes. Remove customers on request, following the request log and your lawyer's advice on what must be retained.

## Using the record

Before replying to a customer, the staff member looks at the master: language, past orders, open invoices, open complaints. When an AI tool drafts a reply, give it only the fields the reply needs, such as the language, the product and the price from the rate card, and not the full row.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below is a list of customer rows with names replaced by codes. Identify rows that may be the same customer, using the same number code, similar business names or the same address code. For each pair, give the row numbers and the reason. Do not merge or delete anything. List: [paste]
```

## Keeping it current

Add new customers on the day of the first order. Review the master monthly: new duplicates, missing languages, customers with no order in a year (contact them or mark inactive, and decide with your lawyer whether their data should now be deleted). Limit edit access to the staff who need it, and keep version history on.

## Hypothetical example

*A hypothetical tile showroom kept customers in three places. After building a customer master with IDs, it linked each open invoice to a customer ID and found eleven old invoices that had never been followed up because the customer appeared under two names. The owner's collections routine (Chapter 14) began from the master the following month. The details are invented for illustration.*

## Checklist

- [ ] One customer master with a permanent customer ID.
- [ ] The ID is used on orders, invoices, payments and complaints.
- [ ] Duplicates are merged by a person after checking.
- [ ] Only needed data is kept; consent for offers is recorded with the date.
- [ ] The master is reviewed monthly.

## Common mistakes

- **Merging duplicates automatically.**
- **Copying identity documents into the sheet.**
- **Giving an AI tool the whole customer row.**
