from h import *

def ch11():
    tasks = [
     ("Draft a routine WhatsApp reply from the rate card",5,5,2,2),
     ("Summarise the day's chats into the order record",4,4,2,3),
     ("Pull fields from supplier bills for entry",4,4,3,3),
     ("Suggest matches between UPI credits and invoices",4,4,3,3),
     ("Draft payment reminder messages",3,4,2,2),
     ("Translate a product description",3,3,3,1),
     ("Write a one-page staff training card",2,3,2,1),
     ("Set a price that is not on the rate card",2,1,4,3),
     ("Decide a credit limit for a new customer",2,2,5,4),
     ("Calculate staff salaries",3,5,5,5),
     ("Answer a customer's request about their personal data",1,1,4,5),
     ("Reply to a legal notice",1,1,5,5),
    ]
    def verdict(v,r,e,s):
        if e >= 4 or s >= 4: return "Keep with a person"
        if v >= 3 and r >= 3 and e <= 3 and s <= 3: return "Pilot with a check"
        return "Occasional help only"
    rows = [(t,v,r,e,s,verdict(v,r,e,s)) for t,v,r,e,s in tasks]
    counts = {k: sum(1 for x in rows if x[5]==k) for k in ("Pilot with a check","Occasional help only","Keep with a person")}
    assert sum(counts.values()) == 12
    grid = tbl(["Task","Volume","Repeat","Error cost","Sensitivity","Verdict (rule below)"], rows, ["l","c","c","c","c","l"])
    return f"""# Chapter 11: Where AI Helps and Where It Should Not

The first ten chapters took you from readiness to a 90-day rollout. The rest of this book is a working toolkit for Part V, a set of playbooks you can use once the rollout has started: step-by-step routines, worked examples with checked arithmetic, scorecards and exercises. Chapters 11 to 21 are the playbooks. Chapters 22 and 23 are scenarios, and Chapter 24 is practice with answer keys. Every rupee figure in them is an invented example. Every name is fictional. None of them is a price list, a tax statement or a promise of a result.

This first playbook answers a question that comes before any tool: which tasks in your business are suitable for AI help at all, and how closely must a person check the result? The aim is a short written list, not a slide.

## Score each task on four questions

Take every task you are thinking of handing to an AI tool. Score it from 1 (low) to 5 (high) on four questions. Do the scoring with the person who does the task today.

- **Volume.** How many times a week does the task happen?
- **Repetition.** How similar is each round to the last?
- **Error cost.** If the output is wrong and nobody notices, how much damage follows in rupees, in goodwill or in records?
- **Sensitivity.** How much personal, financial or confidential information does the task touch?

Then apply a rule, written down before you see the scores so you do not bend it to fit a favourite idea. The rule used in this book is only an example; change the thresholds to suit your business and keep the changed rule in writing.

- If error cost is 4 or 5, or sensitivity is 4 or 5: **Keep with a person.** An AI tool may help with wording, but a person decides and does the work.
- Otherwise, if volume and repetition are both 3 or more and error cost and sensitivity are both 3 or less: **Pilot with a check.**
- Everything else: **Occasional help only.** Not worth a pilot yet.

## A scored example

The table scores twelve typical tasks for an invented small business. The scores are the publisher's illustration, not measurements. Your own scores will differ, and the differences are the point.

{grid}
By the rule, {counts['Pilot with a check']} tasks are pilot candidates, {counts['Occasional help only']} are occasional help only and {counts['Keep with a person']} stay with a person. Notice what the rule does. It does not reward the most exciting task. It rewards the dull, frequent, low-damage ones, which is where a first pilot usually belongs. Notice too that salary calculation scores high on volume and repetition and still stays with a person, because an error is costly and the data is sensitive.

## Three levels of checking

Once a task is a pilot candidate, decide how it will be checked. Write the level next to the task.

{tbl(["Level","What the person does","Suits","Never suits"],[
("1 Spot check","Reads a sample of outputs each week and logs errors","Internal drafts, summaries, training cards","Anything that reaches a customer with a price or a promise"),
("2 Check every output","Reads each output against its source before it is used or sent","Customer replies, quotes, field extraction, match suggestions","High-volume tasks where the check takes longer than the task"),
("3 Person decides","The tool may suggest wording; a person makes the decision and the record","Credit limits, exceptions, staff pay, legal and data-rights matters","Nothing: this is the safe default when in doubt")],["l","l","l","l"])}
Start every pilot at Level 2. Move a task down to Level 1 only after your own log shows a stable low error count over several weeks, and only for tasks where a rare error is cheap. Move it up to Level 3 at once if a serious error appears.

## Tasks that never leave a person

Whatever the scores, some duties stay with a named person: signing or approving a payment, setting a price outside the rate card, deciding whether a customer is creditworthy, replying to a legal or tax notice, answering a request that concerns someone's personal data (Chapter 7), and anything involving a complaint that could become a dispute. The tool may draft; the person owns the words and the consequence.

## A question for every task: what if the tool is wrong, quietly?

AI tools can produce fluent text that is wrong, and the fluency hides the error. Ask for each pilot task: if the tool were wrong in the most believable way, who would notice, how soon, and what would it cost? If the honest answer is "nobody, for weeks", the task needs a check built into the process (Chapter 16) or should not be a pilot.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I will give you a list of tasks with four scores each (volume, repetition, error cost, sensitivity, each 1 to 5). Apply exactly this rule and nothing else: if error cost is 4 or 5, or sensitivity is 4 or 5, the verdict is "Keep with a person"; otherwise if volume and repetition are both 3 or more and error cost and sensitivity are both 3 or less, the verdict is "Pilot with a check"; otherwise "Occasional help only". Return a table with the task, the four scores and the verdict. Do not change my scores or add tasks. Tasks: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: scoring in a fictional workshop

*A fictional furniture workshop ("Sample Woodworks", an invented name) listed its eight weekly tasks and scored them with the foreman and the accounts clerk. The owner had expected the first pilot to be quotation drafting for large orders. The scores put it at error cost 5, because a mistaken quote on a large order commits real money, so the rule placed it with a person. The shortlist instead held two tasks: drafting the weekly status message to customers whose orders were in progress, and tidying the foreman's voice notes into a job-card summary. Both were Level 2: the foreman read every output against the job card before it was used. The owner wrote the quotation task into the file as "revisit after the pilot", with the reason.*

The example is fictional and shows the method, not a result.

## Checklist

- [ ] Every candidate task is scored on volume, repetition, error cost and sensitivity, with the person who does it.
- [ ] The verdict rule is written down before the scores are seen.
- [ ] Each pilot task has a check level, starting at Level 2.
- [ ] The list of tasks that never leave a person is written and shared.

## Common mistakes

- **Choosing the exciting task rather than the frequent, low-damage one.**
- **Scoring alone, without the person who does the task.**
- **Moving to a lighter check because the tool sounds confident.**
"""

def ch12():
    rate = {"Printed carton":(D("14.50"),500),"Plain carton":(D("9.75"),1000)}
    q1, q2_ = 800, 1500
    l1 = q2(q1*rate["Printed carton"][0]); l2 = q2(q2_*rate["Plain carton"][0])
    goods = l1 + l2
    disc = q2(goods*D("0.03")) if goods > 20000 else D(0)
    net = goods - disc; deliv = D("600"); pre_tax = net + deliv
    adv = q2(pre_tax*D("0.40")); bal = pre_tax - adv
    assert (l1,l2,goods,disc,net,pre_tax,adv,bal) == (D("11600.00"),D("14625.00"),D("26225.00"),D("786.75"),D("25438.25"),D("26038.25"),D("10415.30"),D("15622.95"))
    quote = tbl(["Line","Qty","Rate (Rs)","Amount (Rs)"],[
        ("Printed carton",q1,"14.50",inr(l1)),("Plain carton",q2_,"9.75",inr(l2)),
        ("**Goods total**","","",f"**{inr(goods)}**"),("Volume discount 3% (goods above Rs 20,000 on this card)","","",f"-{inr(disc)}"),
        ("Goods after discount","","",inr(net)),("Delivery within the city (flat, per card)","","",inr(deliv)),
        ("**Quote total before tax**","","",f"**{inr(pre_tax)}**"),("Advance requested, 40% of the total","","",inr(adv)),("Balance on delivery","","",inr(bal))],["l","r","r","r"])
    stages = tbl(["Code","Stage","Who","Record kept","Move on when"],[
     ("E1","Enquiry received","Front desk","Order sheet row, channel, time","Row exists"),
     ("E2","Qualified","Front desk","Need, quantity, timing, delivery place","Three answers recorded"),
     ("Q1","Quote sent","Quote writer","Quote message and rate-card version","Checker has compared with the card"),
     ("Q2","Quote accepted","Front desk","Customer's written yes, in chat","Words copied into the row"),
     ("P1","Payment requested","Accounts","Amount, due date, payment method","Request sent"),
     ("P2","Payment received","Accounts","Reference, amount, account (Chapter 4)","Matched to the order"),
     ("D1","Dispatched","Dispatcher","Date, mode, tracking if any","Handover recorded"),
     ("D2","Delivered","Dispatcher","Delivery confirmation from customer","Confirmation copied into the row"),
     ("X","Closed or lost","Owner","Reason for closing","Reason recorded")],["l","l","l","l","l"])
    return f"""# Chapter 12: The WhatsApp Quotation-to-Payment Workflow

Chapter 5 gave a routine for enquiries. This chapter extends it into a complete, written workflow from the first message to the money in the bank. It is a procedure for people, with AI tools used only for the drafting steps. It describes ordinary chat use and assumes nothing about any paid feature of WhatsApp or any other messaging product; check what your own account offers on the day you decide, and read the data terms before using any such feature.

## The nine stages

Give every order a status code. A status code is a short label in the order sheet that says where the order stands, so that anyone on the team can pick up a conversation without scrolling through chat.

{stages}
Two rules keep the workflow honest. First, a stage changes only when its "move on when" condition is met and the person has written the new code in the order sheet. Second, a chat is never the only record: what was agreed is copied into the order sheet in the same hour (Chapter 5, Chapter 2).

## Step by step: from enquiry to quote

**When:** a new enquiry arrives on any channel.

**Steps:**

1. Create the order-sheet row and set the status to E1. Note the channel and the time received.
2. Ask the three qualifying questions from your standard. Record the answers. Set the status to E2.
3. Prepare the quote only from the current rate card. An AI tool may draft the wording; the numbers come from the card.
4. A second person, or the owner when the team is small, compares every number in the draft with the card, and recomputes the arithmetic by hand or on a calculator.
5. Send the quote, set the status to Q1 and record the version of the rate card used.

**Check:** the quote shows product, quantity, rate, total, validity date and reference line, and every figure matches the card.

## A quote, computed

The example below uses an invented rate card for a fictional carton maker. The card says: printed carton Rs 14.50 each, minimum order 500; plain carton Rs 9.75 each, minimum order 1,000; a 3% volume discount applies when goods exceed Rs 20,000; delivery within the city is a flat Rs 600; the advance is 40% of the quote total. All of these are the card's invented terms, not market norms; your own card decides. Tax is left out on purpose: show it only as your accountant instructs (Chapter 3).

{quote}
The advance is computed as 40% of 26,038.25, which is 10,415.30; the balance of 15,622.95 is the remainder, so the two add back to the total. Check yourself with this simple test: advance plus balance must equal the total to the paisa. If a tool gives a different advance, the tool, not the card, is wrong.

## Message templates

Keep short templates for each stage in the languages your customers use (Chapter 2 and the next chapter). Keep each template under 80 words, with one clear next step.

{tbl(["Stage","English template","Roman-script Hindi"],[
 ("Q1 quote","Thank you for your enquiry. Quote [REF]: [item], [qty], total [amount] before tax, valid till [date]. Reply YES to confirm.","Aapki enquiry ke liye dhanyavaad. Quote [REF]: [item], [qty], kul [amount] (tax se pehle), [date] tak valid. Confirm karne ke liye YES likhiye."),
 ("P1 payment","Order [REF] is confirmed. Advance of [amount] is due by [date]. Please send the payment reference after paying.","Order [REF] confirm hai. Advance [amount] [date] tak dena hai. Bhugtaan ke baad kripya reference bhejiye."),
 ("D1 dispatch","Your order [REF] was dispatched on [date] by [mode]. Please confirm when it arrives.","Aapka order [REF] [date] ko [mode] se bheja gaya hai. Pahunchne par kripya bataiye.")],["l","l","l"])}
The Roman-script Hindi in this book is a first draft by an AI-assisted process, not checked by a native reader. Have your own Hindi or Marathi reader approve every template before use, and keep the approved text, with the reviewer's name and date, in the template file.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a WhatsApp message for stage [stage code] in [language] from the template below. Fill the fields only from the data given. If a field is missing, write MISSING: and the field name instead of inventing a value. Keep it under 80 words, with one next step. Do not add discounts, delivery promises or tax statements that are not in the data. Template: [paste] Data: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Payment request and confirmation

At P1, ask for the payment by the method your business has agreed, and give the customer a reference to quote. When the customer says they have paid, do not move to P2 on their word. Move to P2 only when the amount appears in your bank or gateway record (Chapter 4 and Chapter 14) and you have matched it to the order. A screenshot is a prompt to look at the bank record, not proof of receipt; screenshots can be edited. Never ask a customer for card details, PINs or one-time codes in a chat, and never give yours.

## The daily summary

At the end of each working day, the person who handled the chats writes or checks a summary: new enquiries, quotes sent, quotes accepted, payments requested, payments received, orders dispatched, anything promised outside the card. A summary drafted by an AI tool is checked against the order sheet, not against memory.

## Follow-up ladder

Agree the ladder in writing: for example one reminder after the quote's validity is half gone, one on the last day, and then close the enquiry with a reason. The numbers are your choice. The ladder protects customers from pressure and your team from endless chasing. If a customer asks you to stop messaging, stop, record it, and do not message them again about that matter.

## Worked example: a week in a fictional print shop

*A fictional print shop ("Sample Print Works", an invented name) mapped its own chats to the nine stages. In the first week the owner found two orders stuck at Q2 because the customer's "ok" was in a personal phone chat and had not been copied into the sheet; one order shipped without a P2 match because a payment screenshot had been accepted. The fix was two written rules: copy the customer's words into the row, and move to P2 only on a bank-record match. In the next month's review the owner counted the orders per stage and found where orders waited longest, which became the target for the next improvement.*

The example is fictional; it describes a method, not a result.

## Checklist

- [ ] Every order has a status code and an owner for the next step.
- [ ] Quotes are computed from the current rate card and recomputed by a second person.
- [ ] Advance plus balance equals the quote total for every quote.
- [ ] Payment is marked received only when matched to a bank or gateway record.
- [ ] Templates are approved by a reader of each language, with name and date.

## Common mistakes

- **Moving to P2 on a payment screenshot.**
- **Letting a tool compute discounts or advances without a recomputation.**
- **Keeping the customer's acceptance only in a personal chat.**
"""
