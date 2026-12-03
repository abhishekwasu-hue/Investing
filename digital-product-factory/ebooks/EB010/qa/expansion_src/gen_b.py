from h import *

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def below100(n): return ONES[n] if n < 20 else TENS[n//10] + ("-" + ONES[n%10] if n%10 else "")
def below1000(n):
    h, r = divmod(n, 100)
    return (ONES[h] + " hundred" + (" and " + below100(r) if r else "")) if h else below100(r)
def words_in(n):
    """Indian system: crore, lakh, thousand."""
    assert 0 < n < 10**9
    out = []
    for unit, name in ((10**7,"crore"),(10**5,"lakh"),(1000,"thousand")):
        k, n = divmod(n, unit)
        if k: out.append(below100(k) + " " + name)
    if n: out.append(below1000(n))
    return " ".join(out)

def ch13():
    amts = [7500, 12300, 26038, 100000, 125000, 1250000, 10000000, 12345678]
    rows = [(f"{a:,}", inr(a,0), words_in(a)) for a in amts]
    assert inr(100000,0)=="1,00,000" and inr(12345678,0)=="1,23,45,678" and words_in(125000)=="one lakh twenty-five thousand"
    assert words_in(26038)=="twenty-six thousand thirty-eight"
    numtab = tbl(["Western grouping","Indian grouping","In words (Indian system)"], rows)
    # test set results
    msgs = [("1 Quote, repeat customer","Y","Y","Y"),("2 Quote, new customer","Y","Y","Y"),("3 Quote with discount","N","Y","Y"),
            ("4 Delivery date question","Y","Y","Y"),("5 Payment reminder","Y","Y","Y"),("6 Out-of-stock reply","Y","Y","Y"),
            ("7 Rate not on card","Y","N","Y"),("8 Complaint acknowledgement","Y","Y","Y"),("9 Thank-you after delivery","Y","Y","N"),("10 Order confirmation","Y","Y","Y")]
    allpass = sum(1 for m in msgs if m[1:]==("Y","Y","Y")); crit = sum(1 for m in msgs if m[1]=="N" or m[2]=="N")
    assert (allpass, crit) == (7, 2)
    res = tbl(["Test message","Numbers match the card","No invented promise","Tone fits"],[m for m in msgs],["l","c","c","c"])
    return f"""# Chapter 13: Customer Replies in English, Hindi and Marathi

Chapter 2 set a language plan: which language for which customer, and a named reviewer for each text. This chapter is the working procedure behind that plan: how to build a small bank of approved phrases, how to use an AI tool to draft within it, how to review, and how to test a language before you trust it. The examples use English and Hindi and Marathi written in Roman script. The Roman-script samples are short first drafts from an AI-assisted process and have not been checked by a native reader. They show the method; they are not approved text. Every sentence you send to a customer in Hindi, Marathi or any other language must be approved by a person who reads that language well.

## Why Roman script in this book

The book's design fonts are Latin. Many people also type Hindi and Marathi in Roman script in chats, so the method applies. If your customers read Devanagari, your reviewer approves and stores the Devanagari text, and the same steps apply. Do not paste a tool's Devanagari output into a quote without a reader checking spelling, number format and respect level.

## Step 1: Build a phrase bank

A phrase bank is a table of the sentences you use most often, each approved once and reused. It is more reliable than asking a tool to translate from scratch every time, because the words that carry money and promises never change between messages.

{tbl(["Purpose","English","Hindi (Roman, draft)","Marathi (Roman, draft)"],[
 ("Greeting","Hello, thank you for contacting us.","Namaste, sampark karne ke liye dhanyavaad.","Namaskar, sampark kelyabaddal dhanyavad."),
 ("Quote valid till","This quote is valid till [date].","Yeh quote [date] tak valid hai.","Hi kimmat [date] paryant lagu ahe."),
 ("Total","Total before tax: [amount].","Kul rakam (tax se pehle): [amount].","Ekun rakkam (kar vagalun): [amount]."),
 ("Advance request","Please send the advance of [amount].","Kripya [amount] advance bhejiye.","Krupaya [amount] advance pathava."),
 ("Payment received","We have received your payment. Thank you.","Aapka bhugtaan mil gaya hai. Dhanyavaad.","Tumchi rakkam milali. Dhanyavad."),
 ("Please confirm","Please confirm by replying YES.","Kripya YES likh kar confirm kijiye.","Krupaya YES lihun confirm kara.")],["l","l","l","l"])}
Keep the table in one shared file, with the reviewer's name and the date next to each row. When a row changes, change the date.

## Step 2: Draft inside the bank

**When:** you need a reply that is not a straight copy of one phrase.

**Steps:**

1. Collect the facts for the reply: product, quantity, rate, total, validity, reference. Take them from the order sheet, not from the customer's chat.
2. Give the tool the phrase bank and the facts, and tell it to use only the bank's wording and the given facts.
3. Read the result against the facts, number by number, then against the bank, phrase by phrase.
4. Have the language reviewer approve any new sentence before it is sent, and add it to the bank.

**Check:** no number, date, name or promise appears that is not in your facts.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a customer reply in [language, script]. Use only the phrases in the phrase bank below, joined with the facts given. Do not paraphrase the phrases that contain money, dates or promises. If a needed phrase is not in the bank, write NEW PHRASE NEEDED: and the purpose, in English. Write numbers exactly as given. Phrase bank: [paste] Facts: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Step 3: Check the numbers and the words

Numbers cause more trouble than grammar. Three checks catch most of it.

1. **Digits match.** Compare every figure in the reply with the quote, digit by digit.
2. **Grouping is Indian where your customers expect it.** In the Indian system the first group from the right has three digits and every later group two. Rs 1,00,000 is one lakh, the same amount as 100,000. A tool trained on mixed text may write 100,000 in one message and 1,00,000 in the next. Pick a style and keep to it.
3. **Amount in words agrees.** For large or formal documents, write the amount in words and check it against the digits.

{numtab}
The words column is generated by a checked script for this table; use it as a model for your own checks. If your quotes show amounts in words, make the person who checks the quote read the words aloud against the digits.

## Step 4: Test a language before you trust it

Before any language goes to customers, run a test set. Write ten realistic messages that cover your common situations (quote, delay, complaint, payment, a rate not on the card). Have the tool draft each, and have the language reviewer score each on three yes-or-no questions: do the numbers match, is there any invented promise, is the tone suitable. Use invented data in the test.

The table below shows an invented result for a ten-message test.

{res}
Seven of the ten messages passed all three questions. That is a pass rate of 70%. But two messages, 3 and 7, failed on a critical question: a number that does not match, and an invented promise. A good rule, which you can change but must write down first: any critical failure in the test means the language is not ready for Level 1 spot checks (Chapter 11). Stay at Level 2, in which a person checks every reply, change the prompt or the phrase bank, and test again with a new set.

## Respect and register

Indian languages mark respect in the verb and the pronoun. A reply that is correct but too casual for an older customer, or too formal for a regular, can offend or sound cold. Ask the reviewer to note, for each phrase, who it suits. Keep two registers in the bank if needed, and record which customers get which.

## Voice notes and mixed-language chat

Customers often send voice notes, or mix English and a local language in one sentence. An AI tool may transcribe or summarise a voice note, and the transcript can contain mistakes in names, quantities and prices. Never act on a transcript number without listening to that part of the voice note again, and confirm quantities and prices back to the customer in writing before a quote is based on them.

## Worked example: a fictional tailoring shop tests Marathi

*A fictional tailoring shop ("Sample Tailors", an invented name) wanted to reply to Marathi-speaking customers in Marathi. The owner wrote a phrase bank of twelve sentences with the help of a relative who reads Marathi well, who signed and dated each row. The first ten-message test failed on two critical points: one reply changed a quantity, and one added a free-alteration promise that was not in the data. The owner tightened the prompt ("do not paraphrase phrases with money or promises") and moved the quantity into a fixed phrase. The second test of ten new messages had no critical failure, and the shop kept Level 2 checking for a further month before reviewing again.*

The example is fictional and describes a method, not a measured result.

## Checklist

- [ ] A phrase bank exists for each language, with reviewer name and date.
- [ ] Drafts are checked against the facts digit by digit, and against the bank phrase by phrase.
- [ ] One number style is chosen and used consistently.
- [ ] Each language passed a ten-message test with no critical failure before Level 1 is considered.
- [ ] Voice-note transcripts are checked against the audio for names, quantities and prices.

## Common mistakes

- **Letting the tool translate money or promise sentences afresh each time.**
- **Judging a language by one good sample.**
- **Skipping the reviewer because the Roman script "looks fine".**
"""

def ch14():
    inv = [("INV-101","Ravi Traders",4200,1),("INV-102","Meena Stores",1850,2),("INV-103","Joshi and Sons",12600,3),
           ("INV-104","Anita Boutique",3300,5),("INV-105","Kiran Agency",7450,6),("INV-106","Patil Mess",2150,8),
           ("INV-107","Shah Hardware",9800,9),("INV-108","Deepa Tailors",5600,12),("INV-109","Sunrise Clinic",15000,14),("INV-110","Mohan Garage",2750,15)]
    pays = [("P1",2,"RAVI T",4200,"INV-101","Exact match","Matched"),
            ("P2",3,"Meena S",1850,"INV-102","Exact match","Matched"),
            ("P3",5,"Suresh Joshi",12600,"INV-103","Amount matches; payer name differs from customer","Query: ask who paid and why"),
            ("P4",7,"Anita B",3000,"INV-104","300.00 short of invoice","Part payment; balance open"),
            ("P5",7,"Kiran Agency",7450,"INV-105","Exact match","Matched"),
            ("P6",9,"Patil M",2150,"INV-106","Exact match","Matched"),
            ("P7",10,"Shah Hardware",9800,"INV-107","Exact match","Matched"),
            ("P8",10,"Shah Hardware",9800,"(none)","Same amount, different reference, INV-107 already settled","Duplicate; refund after approval"),
            ("P9",13,"Unknown payer",5000,"(none)","No open invoice of 5,000.00","Suspense; ask the payer"),
            ("P10",16,"Mohan G",2750,"INV-110","Exact match","Matched"),
            ("P11",17,"Anita B",300,"INV-104","Settles the balance of INV-104","Matched")]
    invtab = tbl(["Invoice","Customer (invented)","Amount (Rs)","Day"],[(a,b,inr(c),d) for a,b,c,d in inv],["l","l","r","r"])
    paytab = tbl(["Credit (day)","Payer as shown","Amount (Rs)","Invoice","Finding and action"],[(f"{a} (day {b})",c,inr(d),e,f"{f}. {g}.") for a,b,c,d,e,f,g in pays],["l","l","r","l","l"])
    open_after = [i for i in inv if i[0] in ("INV-108","INV-109")]
    open_total = sum(i[2] for i in open_after)
    # reconciliation
    opening = D(50000)
    credits = sum(D(p[3]) for p in pays)
    card_gross = D(8000); fee_rate = D("0.02"); fee = q2(card_gross*fee_rate); card_net = card_gross - fee
    refund = D(9800); bank_charge = D(118)
    bank_close = opening + credits + card_net - refund - bank_charge
    matched_receipts = sum(D(p[3]) for p in pays if p[4] != "(none)")
    books_before = opening + matched_receipts + card_gross
    diff = bank_close - books_before
    items = [("Unmatched credit P9 (to suspense)", D(5000)),("Duplicate credit P8", D(9800)),("Refund of P8 (bank debit)", -D(9800)),
             ("Card gateway fee (2.00% of 8,000.00, invented rate)", -fee),("Bank charge (invented amount)", -bank_charge)]
    assert sum(v for _,v in items) == diff
    assert fee == D("160.00") and card_net == D("7840.00") and credits == D("58900") and matched_receipts==D("44100") and diff == D("4722") 
    rec = tbl(["Line","Amount (Rs)"],[
       ("Bank statement: opening balance",inr(opening)),
       ("Add: UPI and transfer credits P1 to P11",inr(credits)),
       ("Add: card settlement credited, net of fee (8,000.00 less 160.00)",inr(card_net)),
       ("Less: refund of duplicate payment P8",f"-{inr(refund)}"),
       ("Less: bank charge",f"-{inr(bank_charge)}"),
       ("**Bank statement: closing balance**",f"**{inr(bank_close)}**"),
       (f"Books before reconciliation: opening 50,000.00 plus receipts booked against invoices {inr(matched_receipts)} plus card sales booked at gross 8,000.00",inr(books_before)),
       ("**Difference to explain**",f"**{inr(diff)}**")],["l","r"])
    itab = tbl(["Reconciling item","Amount (Rs)"],[(a,inr(b)) for a,b in items]+[("**Total of items**",f"**{inr(diff)}**")],["l","r"])
    assert books_before + diff == bank_close
    return f"""# Chapter 14: UPI Collection and Reconciliation, Worked Through

Chapter 4 set the rules: record each payment with its reference, match on amount, date window and reference together, query payer names that differ, and reconcile every account monthly. This chapter works through one invented month so that you can follow each step and repeat it on your own records. All names, amounts and the fee rate are invented. The fee rate is not any provider's rate. Use your own statements, and ask your accountant how to record each adjustment.

## The month in outline

A fictional small supplier issued ten invoices in the month. The ledger and the bank statement both began the month at Rs 50,000.00.

{invtab}
The bank statement showed these receipts. Each is a UPI or transfer credit, in the order received, with the day of the month in brackets. The references are left out to save space; in your own record, the reference is mandatory.

{paytab}
## Step by step

**When:** at the end of each month, or weekly if payments are frequent.

**Steps:**

1. List the credits from the statement for each account, with the payer name as shown and the reference.
2. List the open invoices, with the amount and date.
3. Match each credit to an invoice only when the amount agrees, the date falls in your agreed window after the invoice date, and the reference is consistent. An AI tool may suggest a match; a person decides.
4. For every credit that does not match cleanly, write the finding and the action: query, part payment, duplicate, or unknown.
5. List the debits: refunds, fees and charges. Match each to the document that supports it.
6. Prepare the reconciliation (below), explain the whole difference, and only then post the adjustments.

**Check:** the sum of the explained items equals the difference between bank and books, to the paisa. A remaining unexplained amount means the work is not finished.

## The findings

Of eleven credits, seven were matched without a query (P1, P2, P5, P6, P7, P10 and P11). P3 matched on amount but not on the payer: the invoice was in the name of the company, and the payer was a person. Do not assume; ask the customer who paid and why, and keep the reply. P4 was Rs 300.00 short; the later credit P11 completed it, so INV-104 is settled in two payments, each recorded against the invoice. P8 was a second payment for INV-107, already settled by P7. It cannot be kept as income; the customer is told, and a refund is made after approval and recorded against the original invoice. P9 matches nothing; it is held in a suspense line, not booked as sales, until the payer says what it was for.

Two invoices remain open: INV-108 and INV-109, together Rs {inr(open_total)}. They go to the credit routine in Chapter 15.

## The reconciliation

The statement also shows a card settlement for Rs 8,000.00 of card sales, credited net of a gateway fee. At the invented rate of 2.00% the fee is Rs 160.00 and the credit is Rs 7,840.00. The books booked those card sales at the gross figure. Fees and bank charges are not income, and each needs its supporting document: the gateway statement and the bank's charge advice.

{rec}
The explanation of the difference of Rs {inr(diff)}:

{itab}
The items add to the difference exactly. The adjustments to post are: move P9 to suspense; record the fee and the bank charge as expenses; record P8 and its refund as a pair that nets to zero in the books. After posting, the books agree with the bank. If the sum of items had not equalled the difference, you would keep looking: a wrong digit, a missed credit, or a timing item such as a deposit in transit.

## Using AI in this routine

AI is useful for listing and for the first-pass matching in step 3, and for drafting the query message to a customer. It is not the place to settle a doubt. If a tool says two items match and the reference does not support it, the reference wins.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short message in [language] asking a customer to confirm a payment we received. Facts: amount [amount], date [day], payer name as shown [name], invoice [number]. Say what we found, ask one question, and do not accuse the customer of anything. Do not mention any refund unless the facts include one. Keep it under 60 words.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Worked example: the weekly five-minute check

*A fictional two-person wholesaler ("Sample Wholesale", an invented name) found at month end that reconciliation took half a day because credits had piled up. The owner introduced a Friday five-minute pass: list the week's credits, tick matched ones, mark each query. At month end only the queries and the fee lines remained. The owner kept a simple log of how long the month-end took, to judge whether the Friday habit was worth the time, rather than assuming it was.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] Every credit has a payer name as shown, a reference and a finding.
- [ ] Name mismatches, part payments and duplicates have a written action.
- [ ] Unknown credits are held in suspense, not booked as sales.
- [ ] Fees and charges are supported by the gateway statement or bank advice.
- [ ] The explained items equal the difference to the paisa before any adjustment is posted.

## Common mistakes

- **Booking card sales at gross and ignoring the fee.**
- **Treating an unknown credit as sales to make the books agree.**
- **Refunding a duplicate without a record against the original invoice.**
"""

def ch15():
    terms = 30
    ar = [("A",18500,12),("B",6200,28),("C",22000,35),("D",4750,41),("E",9900,47),("F",31000,52),("G",2600,63),("H",14400,75),("I",7300,20),("J",11250,33),("K",3900,90),("L",8800,58)]
    def bucket(age):
        od = age - terms
        if od <= 0: return "Not yet due"
        if od <= 15: return "1 to 15 days overdue"
        if od <= 30: return "16 to 30 days overdue"
        return "More than 30 days overdue"
    order = ["Not yet due","1 to 15 days overdue","16 to 30 days overdue","More than 30 days overdue"]
    tot = {b: sum(a for _,a,g in ar if bucket(g)==b) for b in order}
    cnt = {b: sum(1 for _,a,g in ar if bucket(g)==b) for b in order}
    total = sum(tot.values()); overdue = total - tot["Not yet due"]
    assert total == sum(a for _,a,_ in ar)
    pct = lambda x: f"{(D(x)*100/D(total)):.1f}%"
    ageing = tbl(["Bucket","Invoices","Amount (Rs)","Share of total"],[(b,cnt[b],inr(tot[b]),pct(tot[b])) for b in order]+[("**Total outstanding**",len(ar),f"**{inr(total)}**","100.0%")],["l","r","r","r"])
    detail = tbl(["Customer (invented)","Amount (Rs)","Age (days)","Days overdue","Bucket"],[(c,inr(a),g,max(0,g-terms),bucket(g)) for c,a,g in ar],["l","r","r","r","l"])
    top = sorted(ar,key=lambda x:-x[1])[:3]; topsum = sum(a for _,a,_ in top)
    pay = [("Raw material supplier 1",28000,6),("Raw material supplier 2",15500,12),("Transport",4200,9),("Packaging supplier",9750,20),("Electricity bill",6400,25),("Rent",18000,28)]
    wk = {1:0,2:0,3:0,4:0}
    for _,a,d in pay: wk[(d-1)//7+1 if d<=28 else 4] += a
    assert sum(wk.values()) == sum(a for _,a,_ in pay)
    paytab = tbl(["Week","Payables falling due (Rs)"],[(f"Week {k}",inr(v)) for k,v in wk.items()]+[("**Four weeks**",f"**{inr(sum(wk.values()))}**")],["l","r"])
    return f"""# Chapter 15: Credit Control and Vendor Follow-Up

Late payment is one of the most common cash problems in a small business, on both sides: customers pay you late, and you may pay suppliers late. A routine for chasing receivables, and for planning payables, protects cash and relationships. AI tools can draft the messages and sort a list; a person decides whom to chase and how firmly, because the right tone depends on the customer, the history and the amount. This chapter gives a weekly routine with a computed ageing example. It does not state any law on interest, payment periods or recovery. Ask your accountant or lawyer which rules apply to your dealings before you rely on any of them in a message.

## The weekly credit routine

**When:** once a week, on a fixed day, by the person who keeps the order sheet.

**Steps:**

1. List every unpaid invoice with customer, amount, invoice date and agreed payment terms.
2. Compute the age of each invoice in days and its days overdue (age less terms).
3. Sort into buckets and total each bucket.
4. For each overdue invoice, decide the action from the ladder below, and write it next to the invoice.
5. Record every contact: date, channel, what was said, what was promised and by when.
6. Send the owner a one-page summary: totals by bucket, the three largest overdue items, disputes.

**Check:** the bucket totals add up to the total outstanding, and the total agrees with the ledger's receivables balance.

## An ageing table, computed

The example uses twelve invented invoices with payment terms of {terms} days. The terms and amounts are invented.

{detail}
{ageing}
Rs {inr(overdue)} of Rs {inr(total)} is overdue, which is {pct(overdue)}. The three largest invoices (F, C and A) add to Rs {inr(topsum)}, which is {pct(topsum)} of everything outstanding. Look for concentration. Chasing five small overdue invoices of a few thousand each may take as long as one large one, but the large one matters more to cash. Also check that the largest items are not the ones with a dispute behind them, because the next step differs.

## The reminder ladder

Write the ladder down, so that every customer is treated the same way and nobody on the team improvises a threat. The days are examples; use your own terms.

{tbl(["Stage","Trigger","Action","Tone"],[
 ("1","Due date reached","Friendly reminder with the invoice number, amount and how to pay","Neutral, helpful"),
 ("2","1 to 15 days overdue","Message that asks for a payment date; offer to resend the invoice","Polite, specific"),
 ("3","16 to 30 days overdue","Phone call by the owner or a senior person; record the promise","Firm, respectful"),
 ("4","More than 30 days overdue","Written notice of the position; pause new credit orders; take advice before any further step","Formal; take professional advice")],["l","l","l","l"])}
Never send messages outside the hours your team has agreed, never contact someone who has asked you to stop, and never threaten action you have not been advised you may take. A tool must not be allowed to invent a deadline, a charge or a legal consequence. A reminder states the facts: invoice, amount, date due, and how to pay.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a payment reminder in [language] for ladder stage [1, 2 or 3]. Facts: invoice number [n], amount [a], due date [d], how to pay [method]. Stage 1 is a friendly reminder, stage 2 asks for a payment date, stage 3 is a short firm call script for a person to read. State only the facts given. Do not mention interest, fees, legal action or deadlines unless they appear in the facts. Under 70 words. 
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## Disputes are not delays

If a customer says the goods were short, late or wrong, the invoice is in dispute and a reminder is the wrong message. Move it to a dispute log with the claim, the evidence and the owner of the resolution. Ask the customer which part of the invoice is disputed, and invite payment of the undisputed part. Keep the dispute separate from the ageing total so that it does not distort your picture of ordinary late payers.

## Payables: planning what you owe

The same discipline applies to what you owe suppliers. List each bill with its due day, total each week, and compare with the cash you expect. The example below has six invented bills for the next four weeks (due on days 6, 9, 12, 20, 25 and 28).

{paytab}
If the week-1 and week-2 payables are larger than the cash you can expect, talk to the supplier before the due date, not after. Suppliers who hear early are more likely to agree a revised date. Record any agreed new date in writing. Ask your accountant whether any rule on payment periods applies to your supplier relationships, and do not quote one from a book or a chat tool.

## Worked example: a fictional supplier of school uniforms

*A fictional uniform supplier ("Sample Uniforms", an invented name) built the ageing table every Monday. In the third week the owner saw that two of the three largest overdue items were from schools whose payment cycles were slow but regular, while the third was a shop that had stopped answering. Instead of treating all three alike, the owner called the two schools to confirm payment dates and sent the shop a formal letter after taking advice. The owner added "customer type" to the list so that the pattern would be visible next season.*

The example is fictional and describes a method, not a result.

## Checklist

- [ ] The ageing list is built on a fixed weekday, with bucket totals agreeing to the ledger.
- [ ] Every overdue invoice has a written next action and a record of each contact.
- [ ] The ladder is written; no message states interest, charges or legal steps without advice.
- [ ] Disputes are logged separately from late payment.
- [ ] Payables are listed by week and compared with expected cash.

## Common mistakes

- **Sending the same message to every customer, whatever the history.**
- **Letting a tool invent a deadline or a consequence.**
- **Chasing a disputed invoice as if it were merely late.**
"""
