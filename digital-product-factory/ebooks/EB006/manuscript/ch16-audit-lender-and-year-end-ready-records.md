# Chapter 16: Audit-, Lender- and Year-End-Ready Records

At some point someone outside the business will want to see your records: an accountant preparing year-end accounts, a lender considering a loan, a tax authority asking a question, an auditor if one is required, or a buyer if you sell. Whether any of these applies to you, and what each may ask for, depends on your jurisdiction, your size and your contracts. This chapter does not tell you what is required. It shows how to keep records so that any such request can be answered from files you already have, and how to test your own records the way a reviewer might. Nothing here makes your books audited, reviewed or certified; only a qualified professional can provide such an opinion.

## What "ready" means

Records are ready when a stranger could follow a transaction from the report to the document without asking you. Four properties make that possible:

1. **Traceable.** Every figure in a report leads to a ledger entry, and every entry to a document or bank line.
2. **Complete.** Nothing known is missing; open Queries are listed, with ages.
3. **Consistent.** Definitions, charts and methods are the same from month to month, with changes noted.
4. **Explained.** Adjustments, estimates and judgements carry a reason and a working.

## A records index

An index lists every category of record, where it lives, who is responsible and how long you keep it. The retention period is set by your accountant and the rules that apply to you; this book does not give one. A fictional index:

| Record | Where kept | Owner | Retention (as advised) | Last checked |
|----------------------------------------------------|--------------------------------------------|------------------------------------|------------------------------------------|---------------------------------|
| Sales invoices and credit notes | Accounting file and capture folder | Bookkeeper | Per accountant | Monthly close |
| Supplier invoices and receipts | Capture folder, linked to ledger | Bookkeeper | Per accountant | Monthly close |
| Bank and card statements | Statements folder | Bookkeeper | Per accountant | Monthly close |
| Reconciliations and close sign-offs | Close folder by month | Owner | Per accountant | Monthly close |
| Payroll summaries and filings | Payroll provider and a restricted folder | Owner | Per accountant | Quarterly |
| Contracts, loan agreements, leases | Contracts folder | Owner | For the life of the contract and beyond, as advised | Annually |
| Stock count sheets | Count folder | Bookkeeper | Per accountant | At each count |
| Procedures, policies and advice notes | Procedures folder | Owner | Current plus superseded versions | Annually |

Store records so they are readable when needed. A file in a format you can no longer open is not a record. Keep personal data secure and dispose of it as your data-protection obligations and your accountant advise.

## Roll-forwards

A roll-forward explains how a balance moved from opening to closing, using only the movements. It is the most efficient way to show that a balance is complete, and an easy check on yourself. Using the fictional month in Chapter 11:

| Receivables roll-forward | Amount |
|----------------------------------------------------|------------------------------:|
| Opening balance | 6,200 |
| Add: invoices issued | 21,400 |
| Less: receipts applied (3,900 + 9,000 + 800) | (13,700) |
| **Closing balance** | **13,900** |

| Payables roll-forward | Amount |
|----------------------------------------------------|------------------------------:|
| Opening balance | 4,100 |
| Add: purchases invoiced | 7,800 |
| Less: payments made | (7,100) |
| **Closing balance** | **4,800** |

Check: 6,200 + 21,400 - 13,700 = 13,900, which agrees to the aging report. 4,100 + 7,800 - 7,100 = 4,800, which agrees to the payables list. When a roll-forward does not land on the ledger balance, there is an entry missing or misposted; find it before the year-end pack goes out.

## Testing your own records by sampling

A reviewer cannot check every transaction, so reviewers sample. You can do the same. The method:

1. **Define the population.** For example, all payments made in the quarter. Count them.
2. **Choose a sample size** that you can finish; ten to twenty items is a practical start for a small business. This book does not claim a size gives any statistical confidence.
3. **Choose the items without bias.** One simple way is a fixed interval with a random start: divide the population by the sample size to get the interval, pick a start at random between one and the interval, and take every item at that interval.
4. **Trace each item** from the ledger to the document, and from the document to the bank line.
5. **Record the result** item by item, with the reason for any exception.

A fictional population of 240 payments and a sample of 12:

| Population | Sample size | Interval | Random start | Items selected (position in list) |
|--------------------------------------------:|------------------------------:|-------------------------------------|------------------------------:|----------------------------------------------------|
| 240 | 12 | 240 / 12 = 20 | 7 | 7, 27, 47, 67, 87, 107, 127, 147, 167, 187, 207, 227 |

The interval is 240 / 12 = 20, and starting at position 7 selects positions 7, 27, 47 and so on up to 227. Check that the last item, 227, is within the 240 positions and that the next one (247) would fall outside. For each of the twelve, ask:

| Test | Pass if |
|--------------------------------------------|----------------------------------------------------|
| Document exists and is legible | You can open it and read the key fields |
| Amount agrees | Ledger, document and bank line show the same amount |
| Date is in the right period | Posted in the period the document relates to |
| Supplier and invoice number are right | Match the document |
| Approved by the right person | Approval is recorded and within the limit |
| Coded sensibly | Category matches the document |

Count exceptions and list them. If two of twelve fail, you cannot conclude the whole population has a 17% failure rate, but you have found two real problems and a reason to look more closely. Fix the cause (the missing approval, the miscoding habit) as well as the items.

## Preparing for a lender

A lender decides on its own criteria, and asks for its own list. Ask for that list before preparing anything. Records that may help the conversation, whatever the lender asks for, include: bank statements and the reconciliations, the closed monthly reports, aging lists, a cash forecast with its assumptions (Chapter 13), loan statements for existing borrowing, and a short explanation of any unusual item. Present figures from the closed months only, say how they were prepared, and never describe unreviewed figures as audited or reviewed. If the figures are not yet reconciled, say so.

## Preparing for an audit or review

If your jurisdiction or a contract requires an audit or a review, the auditor or reviewer will say what they need. Ask early and ask for the request list in writing. Preparation often includes (follow the actual request list): the year's closes, a trial balance, supporting schedules (roll-forwards, aging lists, stock count, loan and asset schedules), contracts, minutes or owner decisions, and the answers to questions about unusual entries. Answer only what is asked, with a document; do not offer opinions that you cannot support.

## Year-end readiness checklist

| Step | Done by | Evidence |
|----------------------------------------------------|------------------------------------------|-------------------------------------|
| Last month closed and signed | Owner | Close file |
| All twelve reconciliations in one folder | Bookkeeper | Folder index |
| Roll-forwards for receivables, payables and any loan | Bookkeeper | Schedules |
| Stock count at year end and valuation working | Owner, with accountant's guidance | Count sheets |
| Open Queries cleared or listed | Owner | Query list with ages |
| Accountant's information request answered | Bookkeeper | Cover note |
| Procedures and advice notes up to date | Owner | Dated notes |

## Using AI for index and checklist work

AI can turn a folder listing into an index table and can draft a sampling worksheet. It cannot check that a document supports an entry. That is your trace.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted lists only. No names, account numbers or personal data.
Below is a numbered list of [number] payments (position, date, amount). Select a sample of [size] using a fixed interval: interval equals the list length divided by the sample size, rounded down; start at position [start]. List the selected positions and show the arithmetic for the interval. Then create a blank table with one row per selected item and columns: Position, Document found, Amount agrees, Period right, Approved, Notes. Do not mark any cell as passed. List: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

Verify the selected positions with a calculator, and fill the table yourself from the documents.

## Worked example

*A hypothetical landscaping firm ("Green Row", fictional) was asked by a lender for the last six months of records. Because each month had a signed close folder, an index and roll-forwards, the owner assembled the request in an afternoon, and a missing approval found in her own sample of twelve payments was fixed before anyone else looked. The example is hypothetical and shows the method.*

## Checklist

- [ ] A records index lists each record, its location, owner and retention advice.
- [ ] Roll-forwards for receivables and payables agree to the ledger.
- [ ] A sample of payments is traced from ledger to document to bank at least once a year.
- [ ] Requests from lenders and reviewers are answered from closed months only.
- [ ] Figures are never described as audited or reviewed unless a professional has said so in writing.

## Common mistakes

- **Waiting for the request before assembling the records.**
- **Describing unreviewed figures as audited or reviewed.**
- **Fixing an exception in the sample but not its cause.**
- **Giving a lender figures from an unreconciled month.**
