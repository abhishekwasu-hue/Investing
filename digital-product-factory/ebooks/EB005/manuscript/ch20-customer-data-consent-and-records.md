# Chapter 20: Customer Data, Consent and Records

Sales and service teams handle personal data all day: names, phone numbers, addresses, order history, sometimes payment or health information. AI tools add a new question every time someone pastes text into a box. This chapter gives a practical way to decide what may go where, how to keep records tidy, and how to handle requests from customers about their data.

**Important.** This book was written with the help of AI and has not been reviewed by a lawyer or any other licensed professional. This chapter is general guidance and not legal advice. Rules on personal data, recording calls, marketing consent and customer rights differ by country and change. The retention periods, response periods and dates below are invented for arithmetic. Ask a qualified adviser what applies to your business before you rely on any of it.

## Step 1: know what you hold

List every place customer data lives and who can reach it. A fictional shop's inventory, as a template:

| Where | What it holds | Who can see it | Why it is held |
|---|---|---|---|
| Shared record (spreadsheet or CRM) | Names, contact details, case notes | Team | To serve the customer |
| Email inbox | Messages, attachments | Owner, office manager | Correspondence |
| Phone and messaging apps | Numbers, messages | Whoever owns the device | Quick contact |
| Accounting package | Invoices, payment records | Owner, bookkeeper | Legal and tax records |
| AI tool conversations | Whatever was pasted | The account holder, and the tool vendor under its terms | Drafting and summaries |

The last row is the new one. Find out, from the vendor's own terms, what the tool does with what is pasted: whether it keeps conversations, who can read them, whether they are used to improve the product, and where they are stored. This book makes no claim about any vendor, because terms change and differ by plan. Read the current terms for the plan you use and keep a note of the date you read them.

## Step 2: sort data into three classes

| Class | Examples | Rule for AI tools |
|---|---|---|
| Green: no personal data | Your own price list, policy text, generic templates, invented scenarios | May be used in any approved tool |
| Amber: low-risk personal data | A first name, an order number, a product | Remove or replace before pasting; use only in a tool your business has approved |
| Red: sensitive | Payment card numbers, bank details, passwords, identity numbers, health information, children's data, legal disputes | Never pasted into an AI tool. Handle in the system built for it |

Every prompt in this book begins with an input-safety line for this reason. A sensible default is to treat anything that would hurt a customer if it leaked as red.

## Step 3: redact before you paste, and check

Redaction means removing or replacing identifying details by hand before text goes anywhere else. A simple routine:

1. Replace names with labels such as CUSTOMER A.
2. Delete email addresses, phone numbers, street addresses and all long numbers.
3. Replace order numbers with a neutral code if they could identify a person.
4. Read the result again, slowly, before pasting.

A script can catch some leftovers but not all. Run on this invented line, "Contact Mira at mira.test@example.com or 0123 456 7890 about order 5521. Card on file: 0000 0000 0000 0000.", a simple pattern check finds 1 email address and 2 long number runs (the phone number and the card number). It does **not** find the name "Mira", and it would not flag the order number. The check helps, and the human read-through is the control.

Do not ask an AI tool to do the redaction for you on real data: the data has to reach the tool first. If you want to test a redaction prompt, test it only on invented text.

## Step 4: recording calls and keeping transcripts

Some sales and service teams record calls, or use tools that transcribe them. The rules on notice, consent and storage differ widely, and some places require everyone on the call to agree. This book does not state any rule. Before recording or transcribing:

- Find out the rules that apply where you and the customer are, and ask a qualified adviser.
- Decide whether you need recordings at all. Written notes in the record may be enough.
- If you record, tell the person at the start, in plain words, and offer another way to continue.
- Decide who may listen, how long you keep recordings, and how they are deleted.
- Treat a transcript as the same class of data as the call.

## Step 5: retention and deletion

Keep records for a reason and for a time, then review them. The periods are set by your adviser, from the rules that apply; the examples below are invented, to show the date arithmetic only:

| Record type | Example retention period | Record created | Review for deletion on |
|------------------------------|--------------------|------------------|---------------------|
| Enquiry that did not go ahead | 12 months (invented) | 10 Feb 2026 | 10 Feb 2027 |
| Quote and order records | 36 months (invented) | 31 May 2024 | 31 May 2027 |
| Call recordings or transcripts | 6 months (invented) | 30 Jun 2026 | 30 Dec 2026 |
| Complaint records | 24 months (invented) | 31 Jan 2025 | 31 Jan 2027 |

Compute each review date from the date the record was created, and run a quarterly job that lists records past their date. Check what must be kept for tax or legal reasons before deleting anything.

## Step 6: customer requests about their data

Customers may ask to see, correct or delete data you hold about them, or to stop being contacted. The rules and periods differ by place. Put in writing who receives such requests, how identity is confirmed, who decides and how it is logged. The log needs: date received, type, who asked, how identity was confirmed, the decision, and the dates the reply was due and sent. An example schedule for a request received on Mon 12 Oct 2026, using invented periods:

| Step | Rule (example) | Date for a request received Mon 12 Oct 2026 |
|------------------------|--------------------------------------|----------------------------|
| Log and acknowledge | Same working day | Mon 12 Oct 2026 |
| Confirm who is asking | Within 3 working days | Thu 15 Oct 2026 |
| Draft the response, internal deadline | Day 20, moved earlier if it falls on a weekend | Fri 30 Oct 2026 |
| Reply sent, outer limit | 30 calendar days (placeholder: use the period your adviser gives) | Wed 11 Nov 2026 |

The internal deadline on day 20 falls on Sun 01 Nov 2026, a Sunday, so it moves to Fri 30 Oct 2026. A request to stop marketing contact is handled at once, and the contact is added to a suppression list so it is not re-added from an old list.

## Step 7: when something goes wrong

If personal data is sent to the wrong person or pasted where it should not have been:

1. Stop. Do not delete evidence.
2. Tell the owner the same day.
3. Write down what, when, who and how many people.
4. Contact the tool vendor or recipient as appropriate, and ask your adviser whether you have a duty to report to customers or an authority.
5. Record the cause and the change (Chapter 18's cause method).

## Questions to ask an AI tool vendor

- Is what we paste stored, and for how long? Can we delete it?
- Is it used to train or improve the product on our plan?
- Who at the vendor can read it?
- Where is it stored?
- Can we export or delete our data when we leave?

Record the answers with the date and the document they came from. If a vendor will not answer in writing, treat the tool as amber at best.

**Prompt (untested in this environment):**

```
Input safety: use synthetic (invented) text only. Never paste a real customer message into it.
Below is an invented customer message. List every item in it that I would need to remove or replace before sharing it outside the business, and name the class (Green, Amber, Red) of each. Do not rewrite the message. Message: [paste invented text]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as a table with columns Item, Class, Action.
```

Use it to train staff on invented messages and to check your own judgement. It is not a substitute for redacting real data yourself.

## Hypothetical example

*A fictional accessories seller found that a team member had pasted a customer's full email thread, including a phone number, into a drafting tool. The owner did not blame the person. She added the three-class table to the team's wiki, put an input-safety line at the top of every saved prompt, and asked the tool vendor in writing what happened to pasted text. She recorded the date and the answer. The example is hypothetical.*

## Checklist

- [ ] A data inventory lists where customer data is held and who can see it.
- [ ] Every prompt carries an input-safety line, and staff know the three classes.
- [ ] Call recording rules have been checked with a qualified adviser before any recording.
- [ ] Retention reviews and a request log exist, with dates calculated from the calendar.

## Common mistakes

- **Pasting real customer text into a tool "just once".**
- **Recording calls without checking the rules.**
- **Keeping everything forever.**
