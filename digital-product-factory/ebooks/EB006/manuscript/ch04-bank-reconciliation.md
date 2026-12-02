# Chapter 4: Bank Reconciliation

A bank reconciliation proves that your books and your bank agree, or explains exactly why they do not. It is the single most useful control in a small business's bookkeeping. This chapter shows the method step by step, the arithmetic you should always check yourself, and how AI can help match items without deciding what is correct.

## The reconciliation method

Start from the bank statement closing balance and the ledger closing balance for the same date. Then:

1. **Start from the bank balance.** Add deposits in transit (recorded in the ledger, not yet in the bank).
2. **Subtract outstanding payments.** Subtract cheques or payments recorded in the ledger but not yet cleared at the bank.
3. **Compare the result with the ledger balance.** They must agree.
4. **If they do not agree,** list each difference with its cause and the document that proves it. Differences that cannot be explained are investigated before the period closes.

The reconciled balance is the adjusted bank balance. The adjusted bank balance must equal the ledger balance once any bank-only items (such as bank charges or interest) have been entered in the ledger, each with the statement as its document.

## The worksheet arithmetic

The reconciliation is a sum. For example, with hypothetical figures in no currency:

| Item | Amount |
|---|---|
| Bank statement closing balance | 12,400 |
| Add: deposits in transit | 800 |
| Less: outstanding payments | (1,150) |
| Adjusted bank balance | 12,050 |
| Ledger closing balance | 12,050 |
| Difference | 0 |

Check the subtraction yourself. A reconciliation whose difference is not zero is not complete, even if the tool reports that it is.

The workbook supplied with this book (EB006_reconciliation_and_aging.xlsx) recalculates the adjusted balance and the difference with formulas. Test it on your own statement before relying on it.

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


## The worksheet, worked through

The reconciliation workbook supplied with this book uses these synthetic figures:

| Line | Amount |
|---|---|
| Bank statement closing balance | 12,400 |
| Add: deposits in transit | 800 |
| Less: outstanding payments | 1,150 |
| Adjusted bank balance | 12,050 |
| Ledger closing balance | 12,050 |
| Difference | 0 |

The adjusted bank balance is 12,400 + 800 − 1,150 = 12,050, which agrees with the ledger, so the status cell reads "Reconciled". If any of the four input cells is blank, the status reads "INCOMPLETE INPUT" instead; a blank never counts as zero.

## When the difference is not zero: a worked investigation

Suppose the outstanding payments were actually 1,235, so the adjusted bank balance is 11,965 and the difference against the ledger is 85. Work through the possible causes in a fixed order:

1. **Timing items.** Is a payment or deposit missing from the in-transit or outstanding lists? Compare the lists with the ledger entries made near the period end.
2. **Bank-only items.** Bank charges, interest or direct debits that appear on the statement but not in the ledger.
3. **Ledger-only items.** Entries in the ledger with no bank line: a payment recorded but never made, or recorded twice.
4. **Errors in amounts.** Two digits swapped (for example 58 entered as 85) produce a difference divisible by 9; it is a useful clue, not a proof.

*Synthetic example:* the reviewer finds an 85 bank charge on the statement that was never entered in the ledger. After the entry is made (with the statement as its document), the ledger and the adjusted bank balance agree. The reconciliation records the item, the document and the date it was found.


## Cash and card accounts

Reconciliation applies to every account that holds or moves money, not only the main bank account.

- **Business card accounts.** Reconcile the card statement to the ledger each month in the same way: statement balance, adjusted for transactions not yet on the statement, compared with the ledger. Every card transaction needs a receipt; chase missing receipts before the close.
- **Cash on hand.** Count cash at a fixed time, record the count signed by the counter, and compare it with the cash records. Investigate any difference above a small threshold you set, and record the outcome.
- **Payment platforms.** Money held by a payment platform before it reaches the bank is an account too. Reconcile the platform's statement of payouts and fees to the ledger, and the payouts to the bank.

List every account on one page with its owner and reconciliation day, so that none is forgotten at the close.

## Hypothetical example

*A hypothetical landscaping business ("Green Row", a fictional name) reconciled its account and found a difference of 90. The owner checked the supplier invoice, which was for 1,980; the ledger had recorded 1,890. The ledger entry was corrected with a dated adjustment and the document reference added.*

## Checklist

- [ ] The reconciliation starts from the bank statement closing balance and the ledger balance for the same date.
- [ ] Each reconciling item has a document.
- [ ] The arithmetic is checked by a person.
- [ ] Any difference is explained before the period closes.
- [ ] The statement's opening balance agrees with last month's reconciled closing balance, and last month's outstanding items have cleared or been investigated.
- [ ] The reconciliation is reviewed, signed and dated by someone other than the person who prepared it.

## Common mistakes

- **Forcing a reconciliation to zero with an unexplained adjustment.**
- **Accepting a tool's match without checking the amounts.**
- **Reconciling against the wrong date.**
