# Chapter 7: AI Sales Management

Sales for a small business is a sequence: a lead arrives, someone responds, a quote is sent, the customer decides, and the relationship continues. AI can help at each step, but it works best on the routine parts of the sequence. This chapter covers lead handling, quotes, follow-up and a weekly pipeline review. The sales-specific playbook for a team is covered in the companion title *Sales and Customer Service with AI for Small Teams*.

## Map your sales sequence

Write each step in your current process with the time it takes and the typical wait:

| Step | Current owner | Typical time | Where things get stuck |
|---|---|---|---|
| Lead received | | | |
| First reply | | | |
| Qualifying questions | | | |
| Quote | | | |
| Follow-up | | | |
| Decision and payment | | | |

In many small teams the **first reply** and the **follow-up** are the slowest steps. Measure your own; they are often the easiest to speed up with a human approval step.

## Prompt: First reply to an enquiry

**Prompt (untested in this environment):**

```
Business facts: [paste price list, lead times and service areas].
An enquiry has arrived: [paste enquiry].
Write a reply that:
- thanks the customer in one sentence,
- answers only the questions covered by the facts,
- asks up to two qualifying questions (budget range, deadline),
- states that a person will confirm the quote within [time].
Under 120 words. If the enquiry asks for something not in the facts, write "NEEDS HUMAN" and list what is missing.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

## Qualifying questions

Qualifying means finding out whether a lead fits what you sell. Use AI to draft questions, not to decide. Ask for the question list, then choose the ones you will use.

## Prompt: Follow-up sequence

**Prompt (untested in this environment):**

```
Customer: [first name only]. Quote sent on [date] for [item], value [amount in your currency].
Write three follow-up messages:
1. Day 3: short check-in, offer to answer questions.
2. Day 7: mention one specific benefit from the quote. No pressure.
3. Day 14: final message, offer to close the enquiry if they are no longer interested.
Use only the facts above. Under 80 words each.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```

Send each message yourself after review. Automated sequences are covered in Chapter 12 and carry more risk of sending to the wrong person.

## Pipeline review with AI

Once a week, export your open leads from your CRM or spreadsheet with four columns: name, stage, last contact date and value. Then:

**Prompt (untested in this environment):**

```
Here is my pipeline export (CSV below). Today's date is [date].
1. List leads with no contact in the last 7 days.
2. Count leads and total value by stage. Show your arithmetic.
3. Suggest one action per lead, limited to: call, send follow-up, close, or no action.
Do not invent any value not in the export.
[paste CSV]
```

**Check the output:** recompute the totals in your spreadsheet. AI can misadd numbers; the totals are only trusted after you have checked them.

## Sales metrics to track

- Time from enquiry to first reply
- Share of enquiries that receive a quote
- Share of quotes accepted
- Average value of an accepted quote (in your currency)
- Number of follow-ups before a decision

Use the same definitions each week, so trends mean something.

## Hypothetical example

*A hypothetical plumbing business received about 30 enquiries a week, and first replies often took a day. After using the first-reply prompt with the owner's approval step, the median first reply fell to under two hours during working hours. The owner then measured quote acceptance over the next month and found it unchanged, which meant speed alone did not change the outcome; the next test was a clearer price range on the quote itself. This example is hypothetical.*

## Checklist

- [ ] Every AI reply is reviewed before it is sent.
- [ ] Follow-ups are personal and reference only facts I have confirmed.
- [ ] I recompute pipeline totals myself.
- [ ] I track response time and acceptance rate weekly.

## Common mistakes

- **Automatic follow-ups to customers who already replied.**
- **Promising availability or delivery dates the business cannot meet.**
- **Using AI pipeline summaries without checking the data.**
