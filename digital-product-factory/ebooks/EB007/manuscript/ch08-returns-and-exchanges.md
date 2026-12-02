# Chapter 8: Returns and Exchanges

Returns are a routine that touches money, stock and customer trust at once. Each return must be checked against the return policy, the item must be inspected, the stock record must be updated correctly, and the customer must be told what happens. Automation can route returns and draft replies; the eligibility decision and the refund remain with a person.

## The return routine

1. **Record:** the return is logged with order number, item SKU, reason and the customer's preferred outcome (refund, exchange, credit).
2. **Check eligibility:** against the written policy, by a person or by a rule the owner has approved.
3. **Inspect:** the item is inspected and graded: resaleable, resaleable with a mark, repair, or dispose.
4. **Update stock:** only resaleable items return to stock, with the correct location.
5. **Refund or exchange:** approved by the person responsible for money, and recorded.
6. **Close:** the customer is told the outcome; the case is closed in the record.

## Eligibility rules

Write the eligibility rules as conditions, for example: "returned within the set number of days, with proof of purchase, in unused condition, or defective on arrival." Any case that does not fit a rule goes to a person. A tool may classify a request against the rules, but may not decide a case outside them.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Policy: [paste return conditions]. Return request: [paste order details, reason, days since purchase, item condition as reported]. Classify as ELIGIBLE, NOT ELIGIBLE or NEEDS REVIEW. Quote the policy condition used. If the policy does not cover the case, choose NEEDS REVIEW. Do not promise a refund.
```

## Grading and stock

Grading decides whether the item can be sold again. Record the grade with a photo where your process requires it. Items graded as repair or dispose do not go back into the sellable stock count; they are held in a separate location so that they do not inflate stock figures.

## Customer messages

A reply for each outcome should state the decision, the amount or the exchange item, and the next step with a date. Draft the reply from the outcome record, not from the customer's message alone.

**Prompt (untested in this environment):**

```
Write a reply under 80 words for this return outcome: [outcome, amount or exchange item, next step, date]. Use only these facts. Do not add any term not listed.
```


## Grading returned items

Grade every returned item before it goes back into stock. A simple scale:

| Grade | Condition | Where it goes |
|---|---|---|
| A | Unused, original packaging, saleable as new | Back to stock |
| B | Unused, packaging damaged | Stock, possibly at a reduced price with a note |
| C | Used or slightly damaged | Clearance or repair, decided by a person |
| D | Faulty or unsaleable | Supplier return or write-off with an approved note |

*Hypothetical scale.* Grading is done by a person who has seen the item. A tool may record the grade, but it may update stock automatically for grade A only; a grade B item goes back to stock only after a person sets its price, and grades C and D stay out of the sellable count.

Customers' rights to return and refund are set by law in many countries and may differ for online and in-store purchases. In the European Union and the United Kingdom, for example, a customer who buys online generally has 14 days to cancel, while a customer who simply changes their mind about an item bought in a shop has no such general right. Your published policy and messages must be consistent with those rights; check the rules that apply to you with an official source or a qualified adviser.


## Reading the reasons for returns

Record a reason for every return from a short fixed list: wrong size, not as described, damaged on arrival, changed mind, faulty, and other. Review the reasons monthly by item. A pattern tells you where to act: "not as described" points at the product description or photographs (Chapter 2); "damaged on arrival" points at packaging or the courier; "wrong size" may point at missing size information. Treat a high return rate on one item as a data or product problem to fix, not only a cost to absorb.

## Hypothetical example

*A hypothetical stationery and art shop ("Easel Corner", a fictional name) found that returned items were being put back on the shelf before inspection. A grading step was added, and returns graded as repair were moved to a separate bin. The next stock count showed fewer variances on the sellable range, and the owner recorded the change in the log.*

## Checklist

- [ ] Each return is logged with reason and preferred outcome.
- [ ] Eligibility is checked against written conditions.
- [ ] Returned items are graded before going back to stock.
- [ ] Refunds and exchanges are approved and recorded.

## Common mistakes

- **Restocking before inspection.**
- **Automated refunds without eligibility checks.**
- **Replies drafted from the customer message rather than the outcome.**
