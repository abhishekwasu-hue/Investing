# Chapter 5: Bank Reconciliation

A bank reconciliation proves that your books and your bank agree, or explains exactly why they do not. It is the single most useful control in a small business's bookkeeping. This chapter shows the method step by step, the arithmetic you should always check yourself, and how AI can help match items without deciding what is correct.

## The reconciliation method

Start from the bank statement closing balance and the ledger closing balance for the same date. Then:

1. **Start from the bank balance.** Add deposits in transit (recorded in the ledger, not yet in the bank).
2. **Subtract outstanding payments.** Subtract cheques or payments recorded in the ledger but not yet cleared at the bank.
3. **Compare the result with the ledger balance.** They must agree.
4. **If they do not agree,** list each difference with its cause and the document that proves it. Differences that cannot be explained are investigated before the period closes.

The reconciled balance is the adjusted bank balance. It must equal the adjusted ledger balance.

Items that the bank has recorded but your ledger has not (for example bank charges, interest or a bank error) are entered in the ledger, with their documents, until both sides agree; the worksheet in this package covers only the bank-side adjustments, so record ledger-side adjustments separately.

## The worksheet arithmetic

The reconciliation is a sum. For example, with hypothetical figures in no currency:

| Item | Amount |
|---------------------------------------|------------------------------|
| Bank statement closing balance | 12,400 |
| Add: deposits in transit | 800 |
| Less: outstanding payments | (1,150) |
| Adjusted bank balance | 12,050 |
| Ledger closing balance | 12,050 |
| Difference | 0 |

Check the subtraction yourself. A reconciliation whose difference is not zero is not complete, even if the tool reports that it is.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) recalculates the adjusted balance and the difference with formulas. Test it on your own statement before relying on it.

## Which side does the item belong to?

Before you start, sort every difference into one of two groups. The group tells you whether to adjust the bank side of the worksheet or to make an entry in the ledger.

| Reconciling item | Where it sits | What you do |
|----------------------------------------------------|--------------------------|----------------------------------------------------|
| Deposit in transit (recorded, not yet credited by the bank) | Bank side | Add to the bank balance on the worksheet |
| Outstanding payment (recorded, not yet cleared) | Bank side | Subtract from the bank balance on the worksheet |
| Bank charge or interest on the statement, not in the ledger | Ledger side | Enter in the ledger with the statement line as the document |
| Receipt on the statement with no ledger entry | Ledger side | Identify the payer from a document, then enter; if unidentified, hold in Unknown |
| Payment on the statement the ledger does not have | Ledger side | Find the document or ask who made it; never leave unexplained |
| Bank error | Bank side | Query the bank in writing; list the item until corrected |
| Ledger error (wrong amount or date) | Ledger side | Correct with a dated adjustment and a reason |

## A full worked reconciliation

The example uses the fictional business "Meadowbrook Candles", whose month is walked through in Chapter 11. All amounts are fictional and in one unnamed currency. The statement and ledger are as at the same date, the last day of the month.

**Step 1: the bank side.** The statement closing balance is 20,285. The ledger shows a deposit of shop takings of 400 made on the last day that the statement does not yet show, and two cheques that have not cleared: 1,150 to a wax supplier and 300 to a professional adviser.

| Step | Amount |
|----------------------------------------------------|------------------------------:|
| Bank statement closing balance | 20,285 |
| Add: deposit in transit (shop takings banked on the last day) | 400 |
| Less: cheque 1 not yet cleared | (1,150) |
| Less: cheque 2 not yet cleared | (300) |
| **Adjusted bank balance** | **19,235** |

**Step 2: the ledger side.** The ledger's own bank balance is 18,480. Comparing it with the statement line by line shows two items on the statement that the ledger does not have: a bank charge of 45, and a receipt of 800 from a customer who paid directly and sent no remittance advice.

| Step | Amount |
|----------------------------------------------------|------------------------------:|
| Ledger bank balance before reconciliation | 18,480 |
| Less: bank charges on the statement, not yet in the ledger | (45) |
| Add: customer receipt on the statement, not yet in the ledger | 800 |
| **Adjusted ledger balance** | **19,235** |
| Difference (adjusted bank minus adjusted ledger) | 0 |

**Step 3: compare.** Adjusted bank 19,235 equals adjusted ledger 19,235, so the difference is zero.

**Step 4: make the ledger entries.** The bank charge is entered as Debit Bank charges 45, Credit Bank 45, with the statement line as its document. The receipt is entered as Debit Bank 800, Credit Receivables 800, applied to the customer's oldest open invoice once the customer confirms which invoice it settles. Until the customer confirms, the receipt is held against the customer's account as an unallocated payment, not forced onto an invoice. Both entries carry a reference to the statement line and the date.

Test the arithmetic yourself: 20,285 + 400 - 1,150 - 300 = 19,235, and 18,480 - 45 + 800 = 19,235.

**What the reconciliation did not prove.** It proves that the bank and the ledger agree. It does not prove that the 400 deposit really is takings, or that the receipt of 800 belongs to the invoice you think. Those need their own documents.

## A reconciliation that does not close

Now a second, smaller example with a difference left over.

| Step | Amount |
|------------------------------------|------------------------------:|
| Bank statement closing balance | 20,350 |
| Add: deposit in transit | 600 |
| Less: cheque 1 | (420) |
| Less: cheque 2 | (975) |
| **Adjusted bank balance** | **19,555** |
| Ledger balance | 19,530 |
| **Difference** | **25** |

The difference is 25: the ledger is 25 lower than the adjusted bank balance. Do not adjust anything yet. Work through the causes in a fixed order:

1. **Re-add the worksheet.** 20,350 + 600 - 420 - 975 = 19,555. The arithmetic is right.
2. **Check each reconciling item against its document.** The deposit of 600 and both cheques are confirmed.
3. **Use the direction of the difference.** The ledger is *lower* than the bank. That points to money the bank has received that the ledger lacks, or to a payment the ledger recorded for more than the bank paid. A missing bank charge would point the other way: it would leave the ledger *higher* than the bank.
4. **Compare every statement line, one by one, with the ledger.** One statement line, a transfer of 25 from a customer settling a small balance, has no ledger entry.
5. **Enter it in the ledger** as Debit Bank 25, Credit Receivables 25, with the statement line as its document. The ledger becomes 19,530 + 25 = 19,555, and the difference is zero.

The size of the difference gave a clue, but the cause was found in the documents. If step 4 had found nothing, the difference stays open and is reported at the close as an unexplained item, not absorbed into another account.

## Transposition errors

Two swapped digits change a number by a multiple of nine. The table shows four fictional cases. Every difference divides by 9 exactly.

| Recorded | Should be | Difference | Difference / 9 | Pattern |
|-------------------------------------:|------------------------------:|--------------------------------------------:|--------------------------------------------:|---------------------------------|
| 1,890 | 1,980 | 90 | 10 | swap of two digits |
| 4,520 | 4,250 | 270 | 30 | swap of two digits |
| 731 | 713 | 18 | 2 | swap of two digits |
| 6,080 | 6,008 | 72 | 8 | swap of two digits |

The test is a clue. A difference divisible by 9 does not prove a swap (many unrelated differences are), and a swap that happens to produce a difference that is not shown here still needs the document. Use it to decide *where to look first*, never to adjust a figure.

## Items that stay open

An outstanding payment that has not cleared for several statements deserves attention. The payee may have lost it, or it may be recorded in the wrong period. Decide a review point (for example, any item older than one statement period is listed and queried) and write it into your procedure; the right period depends on your payment methods. Never delete a stale item to make a reconciliation close.

## The reconciliation sign-off

Each reconciliation carries a block that a reviewer can check in half a minute:

| Field | Entry |
|--------------------------------------------------|--------------------------------------|
| Account and statement date | Named and dated |
| Statement balance and ledger balance | Both shown |
| Reconciling items listed with their documents | Yes, each with a reference |
| Difference after adjustments | Zero, or the explained amount |
| Prepared by, date | Name and date |
| Reviewed by, date | A different person, where possible |

## Matching with AI

AI can suggest matches between bank lines and ledger lines by amount, date and description. Matching is a suggestion. A person confirms every match, and checks each unmatched line.

**Prompt (untested in this environment):**

```
Match these bank lines to ledger lines. A match needs the same amount and a date within three days; the description may differ. For each bank line, give the matching ledger line ID, or write "NO MATCH" with the reason. Show the amounts for each proposed match. Do not adjust any balance. Bank lines: [paste]. Ledger lines: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## When the difference is not zero

Common causes include timing differences (a payment recorded on one day, cleared on another), bank charges not yet recorded, and transcription errors where digits are transposed. Find the cause from the document, not from the size of the difference. A difference that is an exact multiple of nine often indicates a transposition, but confirm it against the document before adjusting.

## Hypothetical example

*A hypothetical landscaping business ("Green Row", a fictional name) reconciled its account and found a difference of 90. The owner checked the supplier invoice and found the amount was recorded as 1,890 in the ledger and 1,980 on the bank line. The ledger entry was corrected with a dated adjustment and the document reference added.*

## Checklist

- [ ] The reconciliation starts from the bank statement closing balance and the ledger balance for the same date.
- [ ] Each reconciling item has a document.
- [ ] The arithmetic is checked by a person.
- [ ] Any difference is explained before the period closes.

## Common mistakes

- **Forcing a reconciliation to zero with an unexplained adjustment.**
- **Accepting a tool's match without checking the amounts.**
- **Reconciling against the wrong date.**
