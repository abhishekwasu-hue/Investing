# Chapter 4: Bank Reconciliation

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
|---|---|
| Bank statement closing balance | 12,400 |
| Add: deposits in transit | 800 |
| Less: outstanding payments | (1,150) |
| Adjusted bank balance | 12,050 |
| Ledger closing balance | 12,050 |
| Difference | 0 |

Check the subtraction yourself. A reconciliation whose difference is not zero is not complete, even if the tool reports that it is.

The worksheet in this package (EB006_reconciliation_and_aging.xlsx) recalculates the adjusted balance and the difference with formulas. Test it on your own statement before relying on it.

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
