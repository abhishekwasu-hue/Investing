# Chapter 20: Safe-Use Rules and an Incident One-Pager

Chapter 7 explained your duties as a business that handles personal data and set out practical steps. This chapter turns them into rules a shift worker can follow at the counter, and a one-page plan for the day something goes wrong. It does not restate the Act or the Rules. It does not say what notices you owe, to whom or by when after a data breach. Those depend on your facts, and the answer is for your lawyer. What this chapter provides is the discipline: know what must never go into a tool, redact before you paste, record what happened, and tell the owner at once.

## The three-light rule

Sort what staff handle into three groups and write the groups on a card by the phone or the counter.

- **Green.** Information that is already public or about your products and prices: your rate card, product descriptions, your own opening hours. Safe to put into an approved tool.
- **Amber.** Information about customers, suppliers or staff that could identify someone: names with order details, phone numbers, delivery addresses. Allowed in an approved tool only after redaction, or when the owner has checked the tool's terms for your plan and approved it in writing.
- **Red.** Anything in the table below. Never goes into a chat tool, whatever the plan.

| Category | Examples | Safer way |
|--------------------|-------------------------|-------------------------|
| Passwords, PINs and one-time codes | Bank, UPI, email, tool logins, codes received by message | Never paste or share; no exception |
| Account and card details | Account numbers, card numbers, UPI handles, cheque images | Remove or mask; use a placeholder such as [ACCOUNT] |
| Identity documents | Scans or photos, identity numbers | Do not upload; ask your lawyer before any use |
| Customer lists and phone numbers | Exports of customers, addresses, order histories | Use a few rows with invented names; keep the real list in your own system |
| Staff records | Salary, attendance, medical, disciplinary matters | Keep with the owner; do not paste |
| Health and similar sensitive details | Medical notes, test results | Do not paste; take advice first |
| Confidential commercial terms | Supplier contracts, tenders, price agreements | Summarise without the numbers, or use invented ones |
| Another person's private messages | Screenshots of a customer's family or personal chat | Do not share; quote only what the business needs |

## Redact before you paste

Redaction means replacing identifying details with placeholders before the text leaves your control, so the tool gets the structure and none of the identity. Keep a private key (a small sheet in your own system) that maps placeholders back to real values; never put that key into a tool.

**Original (invented):** "Ravi Kulkarni, phone 98xxxxxx01, wants 40 cartons delivered to 12 Market Lane by Friday; he paid Rs 5,000 advance by UPI, reference 4411."

**Redacted for the tool:** "[CUSTOMER 1], phone [PHONE 1], wants 40 cartons delivered to [ADDRESS 1] by [DATE 1]; paid Rs [ADVANCE] advance by UPI, reference [REF 1]."

Ask the tool to draft with the placeholders, and then replace them yourself. Check that you did not leave a name in a signature, a file name or an image. Photos of documents contain more than the line you meant to share.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short reply to this message in [language]. Keep every placeholder in square brackets exactly as written; do not invent names, numbers or dates to replace them. Message: [redacted text] Facts available: [redacted facts] Return the reply as plain text of no more than 80 words with every placeholder unchanged.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Settings and accounts

Before any real data goes into a tool, read the tool's terms and settings for your plan on that day, and record what you find, with the date: what the vendor says about keeping content, using it to improve its models and deleting it. Use a business account with a second login step, not a personal one shared with family. Give each person their own login. Remove access on the day a person leaves. Do not rely on a setting someone else says is off; check it yourself.

## The incident one-pager

An incident is anything that exposes or might expose personal or confidential data, or sends a wrong message or payment. The aim in the first hour is to stop the spread and record the facts, not to find blame.

1. **Stop.** Stop the activity that is causing it. Close the session, pause the template, remove the access.
2. **Tell.** Tell the owner at once, by phone. Do not wait for the end of the shift.
3. **Record.** Write what happened, when you found it, who was involved, what data was involved and what you did. Use the log below. Do not delete evidence.
4. **Contain.** Change passwords, sign out of sessions, ask a recipient to delete a message where that is reasonable.
5. **Advise.** The owner asks the lawyer or other professional what duties arise and what must be told to whom, and writes down the advice and the date. Do not guess a deadline from a book or a chat tool.
6. **Fix and learn.** Fix the cause, change the rule or the card, and tell the team what changed.

| No. | Found (date, time, by whom) | What happened, and what data was involved | Action taken, and advice taken (who) | Fix and date closed |
|--------|--------------|----------------------|-------------------|-----------|
| 1 |  |  |  |  |
| 2 |  |  |  |  |

## Five incidents, and the first half hour

| What happened | First 30 minutes | Record |
|-----------------------|-----------------------|-----------------------|
| A quote with a wrong price was sent to a customer | Stop further sends from that template; message the customer to correct in writing; hold the order if needed | Incident log: what, who, when, correction sent |
| A staff member pasted a customer list into a tool not approved for it | Stop use; close the session; note what was pasted and where; tell the owner; do not paste more | Incident log; ask your lawyer what the tool's terms and the law require |
| A one-time code was read out to a caller | Contact the bank at once on the number printed on your card or statement; change passwords; tell the owner | Incident log; bank reference number |
| A phone with the business chats was lost | Use the account's remote sign-out; change passwords; tell the owner; list which chats were on the phone | Incident log; list of contacts affected |
| A customer says a message was sent to the wrong person | Check the chat; ask the sender to delete if possible; apologise in writing; find out how it happened | Incident log; the cause and the fix |

## Practice the plan

Once a quarter, hold a ten-minute drill. Read out one scenario from the table. Ask each person what they would do first and whom they would tell. Note where the answers differ, correct the card, and record the drill. A plan that nobody has rehearsed is a plan on paper.

## Worked example: a fictional repair shop's near miss

*A fictional mobile repair shop ("Sample Repairs", an invented name) used an AI tool to tidy customer messages. One evening an assistant pasted a full chat export, with customers' phone numbers, into a free tool to summarise it. He realised his mistake at once and told the owner. The owner opened the log, noted what had been pasted and into which tool, asked the shop's lawyer what the tool's terms and the law required, and wrote the advice in the log. The shop added a rule that exports are never pasted, a redaction card by the counter, and a monthly ten-minute drill. The log recorded the cause as a rushed shift without a card, and the fix as the card.*

The example is fictional and describes a method, not a legal conclusion.

## Checklist

- [ ] The three-light card is displayed where staff work.
- [ ] Staff know the red list and where the redaction key is kept.
- [ ] Tool terms and settings for our plan are read and dated.
- [ ] Each person has their own login; leavers lose access the same day.
- [ ] The incident one-pager is printed, and the owner's phone number is on it.
- [ ] A drill is held each quarter and recorded.

## Common mistakes

- **Pasting a whole chat export "just to summarise".**
- **Waiting for the end of the shift to tell the owner.**
- **Guessing the legal deadline from a book or a chat tool.**
