# About this edition

This guide is for owners and managers of micro, small and medium enterprises in India. It shows how to introduce AI tools in a way that fits Indian business practice: multilingual customers, WhatsApp and phone-led sales, UPI and bank payments, GST-ready document routines prepared with your professional, shift-based teams, and practical steps for the data-protection duties of the Digital Personal Data Protection Act, 2023.

It is not a general AI guide (see EB001) and does not repeat the functional tasks in EB003 or EB005. It is about implementation in an Indian setting, and it treats every legal, tax and scheme question as one for a qualified professional. Parts V and VI add working playbooks with computed examples, scenarios and exercises with answer keys; every figure in them is an invented example.

**Important.** This book gives no GST rates, thresholds, due dates or scheme terms, because they change. Check the GST portal, the official Gazette and the relevant ministry or bank pages on the day you act, and confirm everything with your accountant or lawyer.

## How to read the colour system

::: {.objectives}
::: {.box-title}
Learning objectives
:::

Gold: what you will be able to do by the end of the chapter.
:::

::: {.takeaway}
::: {.box-title}
Key takeaways
:::

Green: the points to keep, and practical examples.
:::

::: {.prompt}
::: {.box-title}
Prompt
:::

Purple: copy-ready AI prompts. Each is marked untested unless a test record is given.
:::

::: {.warning}
::: {.box-title}
Warning
:::

Red: risks, warnings and common mistakes.
:::

## Testing status of this edition

Prompts in this edition have **not** been run against live AI services. Each is marked untested. Record your own results in a simple table: prompt, tool, date, result, corrections made.

# Copyright and disclaimer

Copyright © 2026. All rights reserved. No part of this publication may be reproduced for resale. Personal use of the templates in this book is permitted. Author: Sharayu Gaigole.

General educational guidance. This book is not legal, tax, accounting, insurance, financial or investment advice. Statutory dates, GST invoicing requirements, e-invoicing applicability, data-protection obligations and government scheme terms change; verify them on official sources and with a qualified professional before acting. This book was written with the help of AI tools and edited by the publisher. It has not been reviewed by a lawyer, accountant or other licensed professional. Nothing in it creates a professional relationship. Laws, rules and tax treatments change; check the official source and take professional advice before you act.


::: {.part-royal}
# Chapter 1: Readiness in an Indian MSME

::: {.chapter-tag}
PART I · CHAPTER 1
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Answer the five readiness questions.
- Score readiness and choose one process.
- Identify records to settle with an accountant first.
:::


An Indian micro, small or medium business is often run by an owner who also handles customers, suppliers, money and staff. Teams may be small, shifts may vary, and much of the work happens by phone, WhatsApp and in person. AI can help with that work, but only if the implementation fits how the business actually runs. This chapter sets out a readiness check suited to that context, before any tool is bought.

## What readiness means here

Readiness is not a survey of how many businesses use AI. It is your own answer to five questions:

1. **Work:** which processes take the most time each week, and which of them repeat?
2. **Language:** in which languages do customers and staff communicate, and what is written down in English?
3. **Channels:** which channels bring customers and orders (shop visits, phone, WhatsApp, marketplaces, your own website)?
4. **Records:** which documents are kept, where, and who checks them before filing or payment?
5. **People:** who will own each process, and who can learn to check its output?

Write the answers on one page. Any question you cannot answer is the first task.

## The readiness score

Score each of the five questions from 1 (not in place) to 3 (in place and written down). A total of 12 or more suggests you can start with one process. A total of 8 to 11 suggests starting with one process, but first fix the questions you scored 1. A total below 8 suggests starting with records and written procedures first, which AI can help you draft, but which must be settled by you and your accountant.

## Start with one process

Choose one process that is weekly or more often, has one owner, uses information you already hold, and where a mistake can be corrected without major loss. Common first choices are replies to routine enquiries in the customer's language, the monthly reconciliation of payments, or a standard quote format. Chapter 10 sets out the 90-day rollout.

## A hypothetical example

*A hypothetical garment-finishing unit ("Thread & Press", a fictional name) in a mid-sized town scored 7 out of 15 at first: orders came by phone and WhatsApp, the owner wrote rates in a notebook, and no one held the rate list in one place. The first project was not AI-generated replies. It was a single written rate card and an order sheet, which the owner checked each evening for a month. After that, AI was used only to draft replies from the rate card, with the owner approving each reply.*

The score and the sequence are illustrative.


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The five readiness questions are answered on one page.
- [ ] I have scored each question.
- [ ] I have chosen one process and its owner.
- [ ] I know which records must be settled with my accountant first.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Choosing a tool before a process.**
- **Assuming a national trend applies to my business.** Measure your own work.
- **Skipping the written rate card or price list.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Start with one real process, not a tool.
- Use your own data, not a national average.
- Written rate cards and records come before automation.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Answer the five readiness questions on one page and choose the first process with its owner.
:::
:::
:::


::: {.part-royal}
# Chapter 2: Language and Channels

::: {.chapter-tag}
PART I · CHAPTER 2
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Set a language plan with a named reviewer for each text.
- Build a channel plan with owners and records.
- Keep chat commitments in the order record.
:::


Indian customers and staff move between languages: a customer may ask in Hindi and type in English, a supplier may send a quote in a regional language, and a staff member may read best in a language other than the one on the price list. AI tools can translate and draft in many languages, but translation accuracy varies, and a mistranslated price or delivery term causes disputes. This chapter sets a language plan and a channel plan that keep the owner in control.

## A language plan

For each customer-facing text (price list, delivery terms, returns, standard replies), decide:

- the **source language**, in which the approved text is written;
- the **customer languages**, the ones in which you will send the text;
- the **reviewer**, a person who reads each translated version and confirms that prices, dates and terms match the source;
- the **review record**, the date and the reviewer's name.

Translation without a reviewer is not a finished text. Where a regional language is needed and no reviewer is available in your team, use a qualified translator for the approved text, and let the AI tool draft only the routine replies in that language, with checks.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Translate the approved text below into [target language] for a customer. Keep every number, date, price, unit and name exactly as written. Do not add or remove any term. Mark any term you are unsure how to translate as UNSURE with the English word. Approved text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Return the answer as short labelled sections, in plain text.
```
:::


## A channel plan

List every channel through which customers reach you, and for each write its purpose, its owner, its response standard and its record:

| Channel | Purpose | Owner | Response standard | Where it is recorded |
|---|---|---|---|---|
| Phone | Enquiries, orders | Named person | Same working day | Order sheet |
| WhatsApp Business | Enquiries, order updates, catalogue | Named person | Same working day | Order sheet with message reference |
| Shop visit | Walk-in sales | Shop staff | At the counter | Till and order sheet |
| Marketplace or website | Orders | Named person | Per platform rule | Order sheet |

Use the channel's own business features only after reading the platform's current documentation, and check any message template with the platform's rules before sending.

## WhatsApp and records

WhatsApp is a working channel for many businesses, but conversations are not a record. Any order, price or promise made in a chat must be copied to the order sheet, with the date, the message reference and the name of the person who agreed. Do not use a personal phone as the only record of a business commitment.

## Data in chats

Customers share personal information in chats: addresses, phone numbers and sometimes identity details. Do not paste whole chat histories into a general AI tool. Remove personal details first, as in Chapter 7.

## A hypothetical example

*A hypothetical handloom seller ("Loom Lane", a fictional name) sold to customers in three languages. The owner wrote the delivery and returns terms in English, then had a qualified translator produce approved versions in the two regional languages. The AI tool drafted routine replies in each language, and a staff member who reads the language checked every reply for prices and dates before sending. The first month's replies were logged with the reviewer's initials.*


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The source language and customer languages are decided.
- [ ] Each translated text has a named reviewer and a record.
- [ ] Each channel has an owner, a response standard and a record.
- [ ] Commitments made in chats are copied to the order record.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Sending machine translations of prices and terms unchecked.**
- **Keeping orders only in a personal chat.**
- **Pasting full customer chats into an AI tool.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Translation without review is not a finished text.
- Each channel has an owner, a standard and a record.
- A personal chat is not a record of a business promise.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the language plan for two customer languages and the channel plan for your business, with reviewers and records named.
:::
:::
:::


::: {.part-royal}
# Chapter 3: GST-Ready Document Routines

::: {.chapter-tag}
PART I · CHAPTER 3
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run a document routine with status for each document.
- Check drafted fields against originals by hand.
- Confirm tax rates and invoice requirements with your accountant.
:::


GST, the goods and services tax in India, requires specific information on invoices, returns and records. The exact requirements depend on your business, your turnover, your registration and your supply, and they change. This chapter does not explain GST rates, thresholds, return filing or e-invoicing applicability, because those must come from your accountant or tax adviser and from the official GST portal on the day you act. It shows how to build a document routine that makes your professional's work easier and reduces errors, with AI used for drafting and checking, never for tax decisions.

## The routine

1. **Capture:** every sales invoice, purchase bill and expense receipt is captured within a set time (for example, weekly) with a file name and a status (Captured, Drafted, Checked, Filed).
2. **Draft:** an AI tool may extract fields from a bill or draft an invoice from the order record. The fields are: supplier or customer name and identifiers as they appear on the document, invoice number and date, description, quantities, values, and any tax amounts shown.
3. **Check:** a person compares each drafted field to the original document. Where net, tax and total do not add up, the document is queried.
4. **Hand over:** the checked documents go to your accountant in the monthly pack (EB006, Chapter 9), with the query list.

## Fields to check by hand

- Your business name, address and identifiers exactly as registered.
- The customer's identifiers, where the invoice type requires them.
- The invoice number: consecutive, unique for the financial year, no duplicates; explain any gap.
- Place of supply and any state details as your accountant advises.
- Tax lines: rate, amount and total, checked by recalculation.

The arithmetic check is simple: net amount plus tax amount must equal the total. The tax rate must be confirmed by your accountant for each product or service, not taken from a tool.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
From the document text below, extract these fields exactly as printed: seller name, seller identifier, buyer name, buyer identifier, invoice number, invoice date, description lines, quantity, unit price, taxable value, tax lines (name, rate, amount), total. If a field is not printed, write "NOT PRINTED". Check that taxable value plus tax equals total and write YES or NO. Do not decide any tax rate or treatment. Document: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## Invoice sequence

Give every invoice a number that is consecutive and unique within the financial year, with no reuse. The rules allow one or more series; ask your accountant which series your business should use. A cancelled invoice is recorded as cancelled, not deleted. Changes to an issued invoice follow the procedure your accountant gives you, such as a credit note.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical packaging supplier ("Carton Works", a fictional name) found two invoices in one month with the same number, issued from two different billing tools. The owner moved all invoicing to one tool with a locked sequence, and recorded the duplicate with the accountant's instructions. The checked document pack went to the accountant on time for the first time that quarter, in the owner's own record.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Documents are captured on a fixed schedule with a status.
- [ ] Every drafted field is checked against the original.
- [ ] Net plus tax equals total for every document, checked by a person.
- [ ] Tax rates and invoice requirements are confirmed by my accountant.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Taking tax rates from an AI tool or a blog.**
- **The same invoice number issued from two different tools.**
- **Deleting cancelled invoices.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Net plus tax must equal the total for every document.
- Never take a tax rate from an AI tool or a blog.
- Never reuse an invoice number within a financial year.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Check five synthetic documents against their drafted fields and confirm with your accountant the fields your invoices must show.
:::
:::
:::


::: {.part-emerald}
# Chapter 4: UPI and Bank Reconciliation

::: {.chapter-tag}
PART II · CHAPTER 4
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Record each payment with method, reference and invoice.
- Query payer names that differ from customers.
- Reconcile each bank account monthly.
:::


Many Indian small businesses receive payments through UPI, bank transfers, cards and cash, often into more than one account. Each payment must match an invoice or sale, or be explained. Without that matching, cash appears to be missing, and disputes with customers take longer to resolve. This chapter applies the reconciliation method from EB006 to the payment mix common in Indian businesses, with checks that keep a person in control.

## The payment record

For every payment received, record: date, amount, payer name as shown, payment method (UPI, bank transfer, card, cash, cheque), the reference or transaction identifier, the invoice or order it settles, and the account it reached. Payment screens and transfer confirmations are the evidence; keep a copy with the record.

Cash must be recorded at the time it is received, and banked on a fixed schedule. Keep the cash book separate from the bank reconciliation, and reconcile the cash book to the amount banked.

## Matching payments to invoices

Matching is the first step, and AI can suggest matches, but the rule is the same as in EB006: the amount must agree, the date must fall within a set window, and the reference should be checked. A payer name that differs from the customer name is a query, not an automatic match, because a family member or an employer may pay on someone else's behalf.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Match these received payments to open invoices. A match needs the same amount and a payment date within the window [number] days after the invoice date. Payer name may differ; flag it. For each payment, return the invoice number or "NO MATCH", the amounts (show difference), and any reason for a query. Do not change any record. Payments: [paste] Open invoices: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Reconciliation

Reconcile each bank account monthly as in EB006, Chapter 4: bank statement balance, adjusted for deposits in transit and outstanding payments, equals the ledger balance. Differences caused by payment gateway deductions, refunds and bank charges must each be recorded with the document that supports them. The gateway's statement is a document; ask your payment provider for it on your own account.

## Refunds and reversals

A refund sent back by UPI or transfer is a payment out, recorded against the original invoice. Do not net a refund against a new sale without a record. Failed or reversed payments must be recorded, not left unexplained.

## A hypothetical example

*A hypothetical sweet shop ("Mithai Corner", a fictional name) took UPI payments to one account and cash to another, banked daily. The owner's month-end reconciliation found a gap of 2,400 units of currency. The gap was traced to a day when cash was banked the next day and recorded twice in the cash book. The correction was recorded with the bank deposit slip, and the cash book routine was changed to bank on the same day.*

The figures are hypothetical.


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each payment is recorded with method, reference and invoice.
- [ ] Payer names that differ from customers are queried, not matched automatically.
- [ ] Each bank account is reconciled monthly, with differences explained.
- [ ] Refunds and reversals are recorded against their original invoices.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Matching only on amount.**
- **Netting refunds against new sales.**
- **Cash banked later than recorded.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Match on amount, date window and reference together.
- Refunds are recorded against the original invoice.
- Gateway statements are documents too.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Reconcile one synthetic month of UPI and bank receipts, query every name mismatch, and record each refund against its invoice.
:::
:::
:::


::: {.part-emerald}
# Chapter 5: Sales by Phone and WhatsApp

::: {.chapter-tag}
PART II · CHAPTER 5
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Log each enquiry within the hour.
- Quote only from the approved rate card.
- Summarise chats into the order record each day.
:::


Phone calls and WhatsApp conversations are how many Indian MSMEs win and keep customers. They are fast and personal, and they are hard to measure. AI can help prepare replies, quotes and follow-ups, and summarise conversations, but the owner must keep the promises, the prices and the relationship. This chapter sets out a simple sales routine for phone and WhatsApp that fits a small team.

## The enquiry routine

1. Record the enquiry in the order sheet within the same hour: name, product, quantity, delivery place, deadline, and the channel.
2. Qualify with the three questions your standard gives (need, quantity, timing).
3. Send the quote from the approved rate card, not from memory.
4. Confirm the order in writing, in the customer's language, with the reference.
5. Log every follow-up with its date.

## The approved rate card

A rate card is the single list of prices, minimum orders, delivery terms and validity period. Every reply, quote and follow-up uses it. Changes are dated and approved by the owner. A staff member who quotes a price not on the card must record it as an exception for the owner to review.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the rate card below, draft a WhatsApp reply in [language] for this enquiry: [paste enquiry]. The reply must include: product, quantity, the rate from the card, the minimum order, delivery terms, validity date and the reference line [REF]. If the enquiry asks for a product or rate not on the card, reply with "NOT ON CARD: [item]" instead. Keep it under 120 words. Rate card: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Follow-ups without pressure

A follow-up is a short message that refers to the quote and offers one clear next step. Record each follow-up. If a customer has not replied after the agreed number of follow-ups, close the enquiry with a reason. Do not send messages outside agreed hours or to people who have asked you to stop.

## Records of WhatsApp conversations

Summarise a long conversation into the order record at the end of each working day: what was agreed, what is pending, and any price or promise. The summary is written by a person; an AI tool may draft it, and the person checks it against the chat.

## A hypothetical example

*A hypothetical tiffin-service operator ("Dabba Route", a fictional name) took subscription enquiries by WhatsApp. Earlier, prices were quoted from memory and differed by staff member. After a single rate card and a rule that any other price is an exception, the owner's log showed fewer price disputes in the next month. The card was reviewed at the end of the month, and one price was changed with a dated note.*


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each enquiry is logged within the hour.
- [ ] Every quote uses the approved rate card.
- [ ] Exceptions to the card are recorded for the owner.
- [ ] Chat agreements are summarised into the order record daily.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Quoting from memory.**
- **Promises made in chats and not recorded.**
- **Follow-ups at any hour with no limit.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- One rate card, one set of prices.
- Any price outside the card is an exception for the owner.
- Stop follow-ups after the agreed limit.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a rate card for three products and draft a WhatsApp reply from it for a synthetic enquiry.
:::
:::
:::


::: {.part-emerald}
# Chapter 6: Choosing Tools in Rupees

::: {.chapter-tag}
PART II · CHAPTER 6
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Compare tools in rupees, with tax and usage charges.
- Read data terms on the vendor site and date them.
- Run a five-task trial.
:::


Choosing an AI or business tool for an Indian MSME involves more than the headline price. You need to know the price in rupees, whether it includes tax, what it costs in use, where your data is stored, how support is provided, and whether the tool fits your language and records. This chapter gives a comparison method. It does not name tools or prices, because prices are changing and must be read on the vendor's page on the day you decide.

## The comparison sheet

For each candidate tool, record:

- **Price in rupees** from the vendor's page, with the date and the plan name.
- **Tax:** whether the displayed price includes tax, and what your invoice will show. Confirm with your accountant.
- **Usage charges:** any charge per message, per document, per user or per transaction.
- **Currency of billing:** whether you pay in rupees or in another currency, and any conversion charge on your card.
- **Data:** where data is stored, whether it is used for model training by default, and how to opt out, from the vendor's own terms.
- **Language:** the languages the tool supports for your work, tested on your own examples.
- **Support:** the support hours and languages, and how a problem is escalated.
- **Exit:** how you export your records if you stop using the tool.

## Cost in use

The monthly cost of a tool is the subscription plus all usage charges, plus the time spent checking its output. Calculate it with the worksheet in this package (EB010_rupee_cost_worksheet.xlsx), entering each figure from the vendor's page with the date.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Here are the vendor's plan details I have read on [date]: plan price in rupees, tax shown (yes/no) and rate, included usage, charge per extra unit. My expected monthly usage: [number of units]. Calculate the monthly cost before and after tax, and the cost with extra units. Show arithmetic. Do not assume any figure I have not entered.
Return the answer as short labelled sections, in plain text.
```
:::


## Trial

Test each shortlisted tool on five real tasks, in the language your team uses, and record the time and the number of corrections. The trial, not the brochure, decides.

## A hypothetical example

*A hypothetical stationery distributor ("Paper Route", a fictional name) compared two tools for drafting customer replies. The plan with the lower headline rupee price required a separate charge for each reply above a monthly allowance; the owner's trial showed the expected volume would exceed the allowance. The choice was made on the calculated monthly cost, not the headline price.*


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each price is recorded in rupees, with the date and plan.
- [ ] Tax treatment is confirmed with my accountant.
- [ ] Usage charges are included in the cost.
- [ ] Data terms are read on the vendor site, with the date.
- [ ] A trial on my own tasks is recorded.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Comparing headline prices only.**
- **Ignoring usage charges.**
- **Choosing a tool whose data terms I have not read.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Headline prices hide usage charges.
- Calculate the monthly cost with tax and extra units.
- The trial decides, not the brochure.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Calculate the monthly rupee cost of two tools for your expected usage, with every input labelled and dated.
:::
:::
:::


::: {.part-orange}
# Chapter 7: Data Protection under the DPDP Act

::: {.chapter-tag}
PART III · CHAPTER 7
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- List personal data by place and purpose.
- Set a request channel and a breach routine.
- Limit access and remove leavers.
:::


India's Digital Personal Data Protection Act, 2023 (the DPDP Act) sets duties for businesses that process digital personal data, including customer and employee information held by a small business. Rules made under the Act set out how those duties are carried out. This chapter explains the practical duties in plain terms, so that you can prepare. It is not legal advice. Commencement dates, the scope of obligations for your business, and any exemption that applies must be confirmed from the official Gazette notifications and with a qualified lawyer before you rely on them.

## What the Act is about, in practice

The Act concerns digital personal data: information about an identifiable person that was collected in digital form, or collected on paper and then digitised. Practically, a small business processes personal data when it keeps a customer list, takes orders with names and addresses, records staff details, or runs a WhatsApp list of customers.

Core ideas you should understand and confirm with your adviser:

- **Notice:** telling people what data is collected and why.
- **Consent or a legitimate use:** the Act allows personal data to be processed with the person's consent, or for certain uses it lists (for example, some uses connected with employment). Confirm which applies with your adviser.
- **Purpose limitation and minimisation:** collect only what the stated purpose requires.
- **Security safeguards:** reasonable steps to protect data.
- **Rights of the individual:** to access, correction, erasure and grievance redress, and to nominate another person to exercise these rights, through a channel the business provides.
- **Breach response:** the duty to inform the Data Protection Board and each affected person when a personal data breach occurs; the Rules set what the notice must contain and the time limits.

## Practical steps for a small business

1. **List your personal data:** every place names, phone numbers, addresses or identity details are kept (order sheet, WhatsApp groups, payroll, CCTV, the website).
2. **Write the purpose** for each list. Delete copies you do not need, but do not delete records that the DPDP Rules or another law (for example, tax and accounts laws) require you to keep. Ask your accountant and lawyer how long each record must be kept, and write that period beside the list.
3. **Limit access:** staff see only the data their job needs. Remove access when staff leave.
4. **Secure the records:** strong passwords, two-factor authentication where offered, device locks, and no sharing of logins.
5. **Set a channel for requests:** a published way for customers to ask for access, correction or deletion, with a response record.
6. **Plan a breach response:** who is told, in what order, and how the facts are recorded.
7. **Check your vendors:** for each tool that holds personal data, read its data terms and its security commitments on its own site, and record the date. Where a tool processes personal data for you, the Act requires a valid contract with that processor, so keep the vendor's terms and any data-processing terms with the date.

## AI tools and personal data

Do not paste customer lists, identity numbers, bank details or payroll data into a general AI tool. Remove personal details before any AI use, and where a task needs personal data, use a tool whose data terms you have read and whose use you have approved in writing.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Scan the text below for personal data: names, phone numbers, email addresses, postal addresses, identity numbers, bank details, dates of birth. Return each item with its line number and a placeholder such as [NAME_1]. Do not return any full value. Text: [paste]
Use synthetic or redacted data only: remove names, contact details and account numbers first.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical coaching institute ("Learn Bright", a fictional name) kept student details in three places. It listed the personal data, wrote the purpose for each list, checked with its adviser which records it had to keep, deleted two duplicate copies, and set a single email address for access and correction requests. The owner asked a lawyer to confirm the notice wording before it was published.*

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Personal data is listed by place and purpose.
- [ ] Duplicate copies are deleted; required records are kept for the period my adviser gives.
- [ ] Staff access is limited and removed when staff leave.
- [ ] A request channel and a breach response exist, with the wording checked by a lawyer.
- [ ] Vendor data terms are recorded with the date.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Treating a WhatsApp group as outside the rules.** Check with your adviser.
- **Pasting personal lists into AI tools.**
- **No channel for customer requests.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Delete duplicate copies you do not need; keep records the law requires.
- Have a lawyer check notices and wording before publication.
- Redact before any AI use.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

List the personal data your business holds, delete one duplicate copy (not a required record), and write the request channel with a lawyer's review noted.
:::
:::
:::


::: {.part-orange}
# Chapter 8: People and Shift Teams

::: {.chapter-tag}
PART III · CHAPTER 8
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run a training routine task by task in the trainee's language.
- Name owner, user and checker for each process.
- Write shift handover notes that say what is pending.
:::


Many Indian MSMEs run on shifts, in shops, workshops and kitchens, where staff have different levels of formal schooling and use phones in several languages. An AI tool introduced over the top of such a team fails if the people who must use it were not involved in choosing it, and were not trained in the language they read best. This chapter sets out how to introduce AI with the team, how to train in practical steps, and how to keep the owner in charge of decisions.

## Involve the people who do the work

Ask the people who do each process what slows them down. Record their words. Choose the first process from their answers, not from the owner's list alone. People who helped shape a change are more likely to check its output carefully.

## Training in practical steps

- Show one task, end to end, in the language the trainee reads best.
- Let the trainee do the task with the tool while you watch, and correct the steps aloud.
- Give a one-page card with the steps, the check and the escalation contact, written with pictures or short phrases where that helps.
- Review after one week: what went wrong, and what the trainee now does alone.

## Roles and checks

Each AI-assisted process has an owner (the person accountable), a user (who operates the tool), and a checker (who reviews the output before it leaves the business). For small teams, the owner can also be the checker, but the review step must still happen.

## Shift handover

When an AI-assisted process spans shifts, the handover note must say what was done with the tool, what is pending, and which outputs need checking. The next shift does not assume a draft was approved.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Write a one-page training card for this task, in [language] with short sentences: task name, steps (numbered), the check before sending, what to do if the tool output looks wrong, and who to call. Use only these steps: [paste]. Do not add steps not listed.
Use synthetic or redacted data only: remove names, contact details and account numbers first.
```
:::


## Protecting trust

Staff who worry that AI will replace them need honest information. State what the tool is for and what decisions remain with people. Record any change in roles in writing, and discuss it with the people affected before it happens.

## A hypothetical example

*A hypothetical cold-storage contractor ("Frost Line", a fictional name) introduced an AI-drafted delivery-confirmation message across three shifts. The first version was written in English only, and the night-shift staff did not read it well. The owner asked the staff what they read most easily, rewrote the card in the language they chose, and added a check step that a shift supervisor signed at handover. The following week, the number of messages returned for correction fell in the owner's log.*


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Staff who do the work were asked what slows them down.
- [ ] Training is done task by task, in the trainee's language.
- [ ] Each process has an owner, a user and a checker.
- [ ] Shift handover notes say what is pending and what needs checking.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Training in one language only.**
- **Assuming the first person trained will train everyone.**
- **Changing roles without telling the people concerned.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Ask the people who do the work what slows them down.
- Train in the language the trainee reads best.
- Tell staff about any change in their roles beforehand.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a one-page training card in two languages for one task, and name the owner, user and checker.
:::
:::
:::


::: {.part-orange}
# Chapter 9: Schemes, Finance and Advice

::: {.chapter-tag}
PART III · CHAPTER 9
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Check a scheme on an official source with its date.
- List eligibility, costs and deadlines in writing.
- Refuse upfront fees and login sharing.
:::


Many Indian MSMEs look for government schemes, subsidies, credit lines and training programmes to support digital adoption. Terms, eligibility and amounts change, and many offers are made through intermediaries. This chapter explains how to find, check and record such offers. It does not list any scheme, because scheme terms change and must be read on the official portal on the day you apply, and it does not advise on borrowing or investment.

## How to check a scheme

1. **Find it on an official source:** a government department, a public-sector bank, or the scheme's official portal. Record the address and the date you read it.
2. **Read the eligibility rules yourself,** in full, and note the documents required.
3. **Check the cost:** any fee, insurance, interest or commitment, in writing.
4. **Confirm the deadline and the validity** of the offer.
5. **Ask your accountant** whether the scheme affects your tax or accounts.
6. **Beware of intermediaries** who ask for an upfront fee or access to your bank login. Do not share login details, passwords or one-time codes with anyone.

## Finance decisions

A loan or credit line is a commitment that outlasts the project it funds. Before borrowing for AI or digital tools, write the purpose, the amount, the repayment source, the monthly cost, and what happens if the project does not deliver. Discuss the decision with your banker or accountant. This book does not recommend a financial product.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Here is a scheme or credit offer as written (below). List: eligibility conditions, documents required, all costs and fees, deadlines, and any statement that needs a lawyer's or accountant's check. Mark any term not stated as NOT STATED. Do not recommend whether to apply. Offer: [paste]
```
:::


## Records for schemes

Keep the scheme's documents, the application, the approval letter, and the conditions in one folder, linked to the project. Schemes often require reports and proof of expenditure; the records in Chapter 4 and Chapter 3 are the source for them.

## A hypothetical example

*A hypothetical packaging-design studio ("Box Atelier", a fictional name) was contacted by an intermediary offering a fee-based service to arrange a subsidy. The owner checked the offer against the official portal of the relevant ministry, found that the scheme's application was free, and declined the fee-based service. The check and the decision were recorded in the folder.*

The example is hypothetical; the process is the point.


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Each scheme is checked on an official source, with the date.
- [ ] Eligibility, costs and deadlines are written down.
- [ ] No login, password or one-time code is shared with anyone.
- [ ] Borrowing decisions are discussed with my banker or accountant.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Paying upfront fees to an intermediary for a free scheme.**
- **Sharing bank logins or one-time codes.**
- **Borrowing without a repayment source written down.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Official portals first, intermediaries second.
- Never share bank logins or one-time codes.
- Discuss borrowing with your banker or accountant.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Check one scheme or credit offer on its official source and write its eligibility, costs and deadline.
:::
:::
:::


::: {.part-navy}
# Chapter 10: The 90-Day Rollout

::: {.chapter-tag}
PART IV · CHAPTER 10
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run the four-phase rollout for a pilot process.
- Measure the pilot against a baseline.
- Choose the next process.
:::


This final chapter brings the earlier chapters into one plan for an Indian MSME. It is designed for an owner with a small team, and it introduces one process at a time, with a check at the end of each phase. Adjust the dates to your business; keep the order.

## Phase 1: Days 1–20, Readiness and records

- Complete the readiness check and score (Chapter 1).
- Write the approved rate card and the order sheet (Chapter 5).
- Set the language plan and the channel plan (Chapter 2).
- Confirm with your accountant the document routine, GST-related fields and reconciliation approach (Chapters 3 and 4).
- List personal data and set the request channel (Chapter 7).

**Exit check:** the rate card, order sheet and document routine are in use, and the accountant has reviewed them.

## Phase 2: Days 21–45, One pilot process

- Choose the pilot process from the readiness check.
- Choose tools using the rupee comparison sheet (Chapter 6), and run a five-task trial.
- Train the users task by task (Chapter 8), and name the owner, user and checker.
- Run the pilot alongside the current method for two weeks.

**Exit check:** the pilot's correction rate and time are recorded against the baseline, and the checker has reviewed every output.

## Phase 3: Days 46–70, Extend carefully

- Extend the pilot to all relevant channels and shifts.
- Reconcile payments for one full month (Chapter 4).
- Check each scheme or credit offer under consideration (Chapter 9).

**Exit check:** one month of reconciliation is complete with differences explained, and any scheme or credit decision is written with its reasons.

## Phase 4: Days 71–90, Review and decide

- Compare the pilot's measures with the baseline.
- Decide, for the pilot, to keep, change or stop.
- Choose the next process from the readiness list, and update the rate card, the language plan and the data list with what you learned.

**Exit check:** a written decision for the pilot and a chosen next process with an owner.

## The rollout summary

| Phase | Output | Exit check | Done (date) |
|---|---|---|---|
| 1 Readiness and records | Score, rate card, order sheet, document routine, data list | In use; accountant reviewed | |
| 2 Pilot | One process, trained users, trial record | Correction rate and time vs baseline | |
| 3 Extend | Reconciliation, scheme checks | One month reconciled | |
| 4 Review | Keep/change/stop; next process | Written decision | |

## The measures

Track for the pilot: time per cycle before and after, corrections per 100 outputs, the number of disputes about price or delivery, and the monthly cost in rupees with all charges (Chapter 6).



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the baseline and pilot figures below (time per cycle, corrections per 100 outputs, disputes, monthly cost in rupees), produce a table with each measure, baseline, pilot, change (arithmetic shown) and direction. Do not state causes or recommend a decision. Figures: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A hypothetical electrical-goods shop in a mid-sized city ("Circuit Bazaar", a fictional name) ran the first pilot on quotes from the rate card. After 90 days, its own records showed fewer price disputes and a shorter time per quote. The owner kept the pilot, extended it to WhatsApp enquiries, and chose the next process, reconciling UPI payments, with a named owner and a monthly check.*

:::

## Where to go next

Parts V and VI turn this plan into working routines: Chapter 11 helps you choose and check tasks, Chapters 12 to 21 are step-by-step playbooks with worked numbers, Chapters 22 and 23 are fictional scenarios, and Chapter 24 has exercises with answer keys.

## Closing note

AI implementation in an Indian MSME works when the owner starts with a real process, keeps records that an accountant can check, uses the languages and channels the team already uses, respects personal data, and decides with the people who do the work. The tools will change; this sequence will still apply.

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Start with one process and check it before extending.
- Measure time, corrections and disputes against a baseline.
- Decide keep, change or stop in writing.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the 90-day plan for your pilot with an exit check for each phase, and the measures you will track.
:::
:::
:::


::: {.part-emerald}
# Chapter 11: Where AI Helps and Where It Should Not

::: {.chapter-tag}
PART V · CHAPTER 11
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Score tasks on volume, repetition, error cost and sensitivity.
- Apply a written verdict rule before seeing the scores.
- Assign a check level to each pilot task.
:::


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

| Task | Volume | Repeat | Error cost | Sensitivity | Verdict (rule below) |
|------------------------|:---------:|:---------:|:--------:|:--------------:|------------|
| Draft a routine WhatsApp reply from the rate card | 5 | 5 | 2 | 2 | Pilot with a check |
| Summarise the day's chats into the order record | 4 | 4 | 2 | 3 | Pilot with a check |
| Pull fields from supplier bills for entry | 4 | 4 | 3 | 3 | Pilot with a check |
| Suggest matches between UPI credits and invoices | 4 | 4 | 3 | 3 | Pilot with a check |
| Draft payment reminder messages | 3 | 4 | 2 | 2 | Pilot with a check |
| Translate a product description | 3 | 3 | 3 | 1 | Pilot with a check |
| Write a one-page staff training card | 2 | 3 | 2 | 1 | Occasional help only |
| Set a price that is not on the rate card | 2 | 1 | 4 | 3 | Keep with a person |
| Decide a credit limit for a new customer | 2 | 2 | 5 | 4 | Keep with a person |
| Calculate staff salaries | 3 | 5 | 5 | 5 | Keep with a person |
| Answer a customer's request about their personal data | 1 | 1 | 4 | 5 | Keep with a person |
| Reply to a legal notice | 1 | 1 | 5 | 5 | Keep with a person |

By the rule, 6 tasks are pilot candidates, 1 are occasional help only and 5 stay with a person. Notice what the rule does. It does not reward the most exciting task. It rewards the dull, frequent, low-damage ones, which is where a first pilot usually belongs. Notice too that salary calculation scores high on volume and repetition and still stays with a person, because an error is costly and the data is sensitive.

## Three levels of checking

Once a task is a pilot candidate, decide how it will be checked. Write the level next to the task.

| Level | What the person does | Suits | Never suits |
|-----------------|--------------------|--------------------|--------------------|
| 1 Spot check | Reads a sample of outputs each week and logs errors | Internal drafts, summaries, training cards | Anything that reaches a customer with a price or a promise |
| 2 Check every output | Reads each output against its source before it is used or sent | Customer replies, quotes, field extraction, match suggestions | High-volume tasks where the check takes longer than the task |
| 3 Person decides | The tool may suggest wording; a person makes the decision and the record | Credit limits, exceptions, staff pay, legal and data-rights matters | Nothing: this is the safe default when in doubt |

Start every pilot at Level 2. Move a task down to Level 1 only after your own log shows a stable low error count over several weeks, and only for tasks where a rare error is cheap. Move it up to Level 3 at once if a serious error appears.

## Tasks that never leave a person

Whatever the scores, some duties stay with a named person: signing or approving a payment, setting a price outside the rate card, deciding whether a customer is creditworthy, replying to a legal or tax notice, answering a request that concerns someone's personal data (Chapter 7), and anything involving a complaint that could become a dispute. The tool may draft; the person owns the words and the consequence.

## A question for every task: what if the tool is wrong, quietly?

AI tools can produce fluent text that is wrong, and the fluency hides the error. Ask for each pilot task: if the tool were wrong in the most believable way, who would notice, how soon, and what would it cost? If the honest answer is "nobody, for weeks", the task needs a check built into the process (Chapter 16) or should not be a pilot.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
I will give you a list of tasks with four scores each (volume, repetition, error cost, sensitivity, each 1 to 5). Apply exactly this rule and nothing else: if error cost is 4 or 5, or sensitivity is 4 or 5, the verdict is "Keep with a person"; otherwise if volume and repetition are both 3 or more and error cost and sensitivity are both 3 or less, the verdict is "Pilot with a check"; otherwise "Occasional help only". Return a table with the task, the four scores and the verdict. Do not change my scores or add tasks. Tasks: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional furniture workshop ("Sample Woodworks", an invented name) listed its eight weekly tasks and scored them with the foreman and the accounts clerk. The owner had expected the first pilot to be quotation drafting for large orders. The scores put it at error cost 5, because a mistaken quote on a large order commits real money, so the rule placed it with a person. The shortlist instead held two tasks: drafting the weekly status message to customers whose orders were in progress, and tidying the foreman's voice notes into a job-card summary. Both were Level 2: the foreman read every output against the job card before it was used. The owner wrote the quotation task into the file as "revisit after the pilot", with the reason.*

The example is fictional and shows the method, not a result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every candidate task is scored on volume, repetition, error cost and sensitivity, with the person who does it.
- [ ] The verdict rule is written down before the scores are seen.
- [ ] Each pilot task has a check level, starting at Level 2.
- [ ] The list of tasks that never leave a person is written and shared.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Choosing the exciting task rather than the frequent, low-damage one.**
- **Scoring alone, without the person who does the task.**
- **Moving to a lighter check because the tool sounds confident.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Choose the frequent, low-damage task first.
- Start every pilot at Level 2 checking.
- Some duties never leave a named person.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Score ten tasks in your business with the person who does each, apply the rule, and write the list of tasks that stay with a person.
:::
:::
:::


::: {.part-emerald}
# Chapter 12: The WhatsApp Quotation-to-Payment Workflow

::: {.chapter-tag}
PART V · CHAPTER 12
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run an order through nine status codes from enquiry to delivery.
- Compute and recompute a quote, advance and balance.
- Mark payment received only on a bank-record match.
:::


Chapter 5 gave a routine for enquiries. This chapter extends it into a complete, written workflow from the first message to the money in the bank. It is a procedure for people, with AI tools used only for the drafting steps. It describes ordinary chat use and assumes nothing about any paid feature of WhatsApp or any other messaging product; check what your own account offers on the day you decide, and read the data terms before using any such feature.

## The nine stages

Give every order a status code. A status code is a short label in the order sheet that says where the order stands, so that anyone on the team can pick up a conversation without scrolling through chat.

| Code | Stage | Who | Record kept | Move on when |
|---------|-------------------|-----------------|------------------------|-------------------|
| E1 | Enquiry received | Front desk | Order sheet row, channel, time | Row exists |
| E2 | Qualified | Front desk | Need, quantity, timing, delivery place | Three answers recorded |
| Q1 | Quote sent | Quote writer | Quote message and rate-card version | Checker has compared with the card |
| Q2 | Quote accepted | Front desk | Customer's written yes, in chat | Words copied into the row |
| P1 | Payment requested | Accounts | Amount, due date, payment method | Request sent |
| P2 | Payment received | Accounts | Reference, amount, account (Chapter 4) | Matched to the order |
| D1 | Dispatched | Dispatcher | Date, mode, tracking if any | Handover recorded |
| D2 | Delivered | Dispatcher | Delivery confirmation from customer | Confirmation copied into the row |
| X | Closed or lost | Owner | Reason for closing | Reason recorded |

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

| Line | Qty | Rate (Rs) | Amount (Rs) |
|-----------------------------------|--------:|------------:|--------------:|
| Printed carton | 800 | 14.50 | 11,600.00 |
| Plain carton | 1500 | 9.75 | 14,625.00 |
| **Goods total** |  |  | **26,225.00** |
| Volume discount 3% (goods above Rs 20,000 on this card) |  |  | -786.75 |
| Goods after discount |  |  | 25,438.25 |
| Delivery within the city (flat, per card) |  |  | 600.00 |
| **Quote total before tax** |  |  | **26,038.25** |
| Advance requested, 40% of the total |  |  | 10,415.30 |
| Balance on delivery |  |  | 15,622.95 |

The advance is computed as 40% of 26,038.25, which is 10,415.30; the balance of 15,622.95 is the remainder, so the two add back to the total. Check yourself with this simple test: advance plus balance must equal the total to the paisa. If a tool gives a different advance, the tool, not the card, is wrong.

## Message templates

Keep short templates for each stage in the languages your customers use (Chapter 2 and the next chapter). Keep each template under 80 words, with one clear next step.

| Stage | English template | Roman-script Hindi |
|----------------|-----------------------------|-----------------------------|
| Q1 quote | Thank you for your enquiry. Quote [REF]: [item], [qty], total [amount] before tax, valid till [date]. Reply YES to confirm. | Aapki enquiry ke liye dhanyavaad. Quote [REF]: [item], [qty], kul [amount] (tax se pehle), [date] tak valid. Confirm karne ke liye YES likhiye. |
| P1 payment | Order [REF] is confirmed. Advance of [amount] is due by [date]. Please send the payment reference after paying. | Order [REF] confirm hai. Advance [amount] [date] tak dena hai. Bhugtaan ke baad kripya reference bhejiye. |
| D1 dispatch | Your order [REF] was dispatched on [date] by [mode]. Please confirm when it arrives. | Aapka order [REF] [date] ko [mode] se bheja gaya hai. Pahunchne par kripya bataiye. |

The Roman-script Hindi in this book is a first draft by an AI-assisted process, not checked by a native reader. Have your own Hindi or Marathi reader approve every template before use, and keep the approved text, with the reviewer's name and date, in the template file.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a WhatsApp message for stage [stage code] in [language] from the template below. Fill the fields only from the data given. If a field is missing, write MISSING: and the field name instead of inventing a value. Keep it under 80 words, with one next step. Do not add discounts, delivery promises or tax statements that are not in the data. Template: [paste] Data: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Payment request and confirmation

At P1, ask for the payment by the method your business has agreed, and give the customer a reference to quote. When the customer says they have paid, do not move to P2 on their word. Move to P2 only when the amount appears in your bank or gateway record (Chapter 4 and Chapter 14) and you have matched it to the order. A screenshot is a prompt to look at the bank record, not proof of receipt; screenshots can be edited. Never ask a customer for card details, PINs or one-time codes in a chat, and never give yours.

## The daily summary

At the end of each working day, the person who handled the chats writes or checks a summary: new enquiries, quotes sent, quotes accepted, payments requested, payments received, orders dispatched, anything promised outside the card. A summary drafted by an AI tool is checked against the order sheet, not against memory.

## Follow-up ladder

Agree the ladder in writing: for example one reminder after the quote's validity is half gone, one on the last day, and then close the enquiry with a reason. The numbers are your choice. The ladder protects customers from pressure and your team from endless chasing. If a customer asks you to stop messaging, stop, record it, and do not message them again about that matter.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional print shop ("Sample Print Works", an invented name) mapped its own chats to the nine stages. In the first week the owner found two orders stuck at Q2 because the customer's "ok" was in a personal phone chat and had not been copied into the sheet; one order shipped without a P2 match because a payment screenshot had been accepted. The fix was two written rules: copy the customer's words into the row, and move to P2 only on a bank-record match. In the next month's review the owner counted the orders per stage and found where orders waited longest, which became the target for the next improvement.*

The example is fictional; it describes a method, not a result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every order has a status code and an owner for the next step.
- [ ] Quotes are computed from the current rate card and recomputed by a second person.
- [ ] Advance plus balance equals the quote total for every quote.
- [ ] Payment is marked received only when matched to a bank or gateway record.
- [ ] Templates are approved by a reader of each language, with name and date.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Moving to P2 on a payment screenshot.**
- **Letting a tool compute discounts or advances without a recomputation.**
- **Keeping the customer's acceptance only in a personal chat.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- A status changes only when its condition is met and written down.
- Advance plus balance must equal the quote total.
- A screenshot is not proof of payment.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Map your last five orders to the nine stages, find where each waited longest, and write the one rule that would have helped most.
:::
:::
:::


::: {.part-emerald}
# Chapter 13: Customer Replies in English, Hindi and Marathi

::: {.chapter-tag}
PART V · CHAPTER 13
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Build an approved phrase bank for each customer language.
- Check numbers, Indian digit grouping and amounts in words.
- Test a language with ten messages before trusting it.
:::


Chapter 2 set a language plan: which language for which customer, and a named reviewer for each text. This chapter is the working procedure behind that plan: how to build a small bank of approved phrases, how to use an AI tool to draft within it, how to review, and how to test a language before you trust it. The examples use English and Hindi and Marathi written in Roman script. The Roman-script samples are short first drafts from an AI-assisted process and have not been checked by a native reader. They show the method; they are not approved text. Every sentence you send to a customer in Hindi, Marathi or any other language must be approved by a person who reads that language well.

## Why Roman script in this book

The book's design fonts are Latin. Many people also type Hindi and Marathi in Roman script in chats, so the method applies. If your customers read Devanagari, your reviewer approves and stores the Devanagari text, and the same steps apply. Do not paste a tool's Devanagari output into a quote without a reader checking spelling, number format and respect level.

## Step 1: Build a phrase bank

A phrase bank is a table of the sentences you use most often, each approved once and reused. It is more reliable than asking a tool to translate from scratch every time, because the words that carry money and promises never change between messages.

| Purpose | English | Hindi (Roman, draft) | Marathi (Roman, draft) |
|-------------------|--------------------|---------------------|---------------------|
| Greeting | Hello, thank you for contacting us. | Namaste, sampark karne ke liye dhanyavaad. | Namaskar, sampark kelyabaddal dhanyavad. |
| Quote valid till | This quote is valid till [date]. | Yeh quote [date] tak valid hai. | Hi kimmat [date] paryant lagu ahe. |
| Total | Total before tax: [amount]. | Kul rakam (tax se pehle): [amount]. | Ekun rakkam (kar vagalun): [amount]. |
| Advance request | Please send the advance of [amount]. | Kripya [amount] advance bhejiye. | Krupaya [amount] advance pathava. |
| Payment received | We have received your payment. Thank you. | Aapka bhugtaan mil gaya hai. Dhanyavaad. | Tumchi rakkam milali. Dhanyavad. |
| Please confirm | Please confirm by replying YES. | Kripya YES likh kar confirm kijiye. | Krupaya YES lihun confirm kara. |

Keep the table in one shared file, with the reviewer's name and the date next to each row. When a row changes, change the date.

## Step 2: Draft inside the bank


**When:** you need a reply that is not a straight copy of one phrase.


**Steps:**

1. Collect the facts for the reply: product, quantity, rate, total, validity, reference. Take them from the order sheet, not from the customer's chat.
2. Give the tool the phrase bank and the facts, and tell it to use only the bank's wording and the given facts.
3. Read the result against the facts, number by number, then against the bank, phrase by phrase.
4. Have the language reviewer approve any new sentence before it is sent, and add it to the bank.


**Check:** no number, date, name or promise appears that is not in your facts.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Write a customer reply in [language, script]. Use only the phrases in the phrase bank below, joined with the facts given. Do not paraphrase the phrases that contain money, dates or promises. If a needed phrase is not in the bank, write NEW PHRASE NEEDED: and the purpose, in English. Write numbers exactly as given. Phrase bank: [paste] Facts: [paste] Return the reply as plain text of no more than 80 words, followed by a list of any NEW PHRASE NEEDED items (or the words NONE).
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Step 3: Check the numbers and the words

Numbers cause more trouble than grammar. Three checks catch most of it.

1. **Digits match.** Compare every figure in the reply with the quote, digit by digit.
2. **Grouping is Indian where your customers expect it.** In the Indian system the first group from the right has three digits and every later group two. Rs 1,00,000 is one lakh, the same amount as 100,000. A tool trained on mixed text may write 100,000 in one message and 1,00,000 in the next. Pick a style and keep to it.
3. **Amount in words agrees.** For large or formal documents, write the amount in words and check it against the digits.

| Western grouping | Indian grouping | In words (Indian system) |
|---------------|----------------|-----------------------------------------|
| 7,500 | 7,500 | seven thousand five hundred |
| 12,300 | 12,300 | twelve thousand three hundred |
| 26,038 | 26,038 | twenty-six thousand thirty-eight |
| 100,000 | 1,00,000 | one lakh |
| 125,000 | 1,25,000 | one lakh twenty-five thousand |
| 1,250,000 | 12,50,000 | twelve lakh fifty thousand |
| 10,000,000 | 1,00,00,000 | one crore |
| 12,345,678 | 1,23,45,678 | one crore twenty-three lakh forty-five thousand six hundred and seventy-eight |

The words column is generated by a checked script for this table; use it as a model for your own checks. If your quotes show amounts in words, make the person who checks the quote read the words aloud against the digits.

## Step 4: Test a language before you trust it

Before any language goes to customers, run a test set. Write ten realistic messages that cover your common situations (quote, delay, complaint, payment, a rate not on the card). Have the tool draft each, and have the language reviewer score each on three yes-or-no questions: do the numbers match, is there any invented promise, is the tone suitable. Use invented data in the test.

The table below shows an invented result for a ten-message test.

| Test message | Numbers match the card | No invented promise | Tone fits |
|--------------------------|:------------:|:-------------:|:-------------:|
| 1 Quote, repeat customer | Y | Y | Y |
| 2 Quote, new customer | Y | Y | Y |
| 3 Quote with discount | N | Y | Y |
| 4 Delivery date question | Y | Y | Y |
| 5 Payment reminder | Y | Y | Y |
| 6 Out-of-stock reply | Y | Y | Y |
| 7 Rate not on card | Y | N | Y |
| 8 Complaint acknowledgement | Y | Y | Y |
| 9 Thank-you after delivery | Y | Y | N |
| 10 Order confirmation | Y | Y | Y |

Seven of the ten messages passed all three questions. That is a pass rate of 70%. But two messages, 3 and 7, failed on a critical question: a number that does not match, and an invented promise. A good rule, which you can change but must write down first: any critical failure in the test means the language is not ready for Level 1 spot checks (Chapter 11). Stay at Level 2, in which a person checks every reply, change the prompt or the phrase bank, and test again with a new set.

## Respect and register

Indian languages mark respect in the verb and the pronoun. A reply that is correct but too casual for an older customer, or too formal for a regular, can offend or sound cold. Ask the reviewer to note, for each phrase, who it suits. Keep two registers in the bank if needed, and record which customers get which.

## Voice notes and mixed-language chat

Customers often send voice notes, or mix English and a local language in one sentence. An AI tool may transcribe or summarise a voice note, and the transcript can contain mistakes in names, quantities and prices. Never act on a transcript number without listening to that part of the voice note again, and confirm quantities and prices back to the customer in writing before a quote is based on them.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional tailoring shop ("Sample Tailors", an invented name) wanted to reply to Marathi-speaking customers in Marathi. The owner wrote a phrase bank of twelve sentences with the help of a relative who reads Marathi well, who signed and dated each row. The first ten-message test failed on two critical points: one reply changed a quantity, and one added a free-alteration promise that was not in the data. The owner tightened the prompt ("do not paraphrase phrases with money or promises") and moved the quantity into a fixed phrase. The second test of ten new messages had no critical failure, and the shop kept Level 2 checking for a further month before reviewing again.*

The example is fictional and describes a method, not a measured result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] A phrase bank exists for each language, with reviewer name and date.
- [ ] Drafts are checked against the facts digit by digit, and against the bank phrase by phrase.
- [ ] One number style is chosen and used consistently.
- [ ] Each language passed a ten-message test with no critical failure before Level 1 is considered.
- [ ] Voice-note transcripts are checked against the audio for names, quantities and prices.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Letting the tool translate money or promise sentences afresh each time.**
- **Judging a language by one good sample.**
- **Skipping the reviewer because the Roman script "looks fine".**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Money and promise sentences are fixed phrases, not fresh translations.
- Any critical failure keeps a language at Level 2.
- A reader of the language approves every new sentence.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write a ten-sentence phrase bank for one language with a named reviewer, and run a ten-message test with invented data.
:::
:::
:::


::: {.part-emerald}
# Chapter 14: UPI Collection and Reconciliation, Worked Through

::: {.chapter-tag}
PART V · CHAPTER 14
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Match credits to invoices and classify each finding.
- Prepare a reconciliation and explain the difference item by item.
- Hold unknown credits in suspense.
:::


Chapter 4 set the rules: record each payment with its reference, match on amount, date window and reference together, query payer names that differ, and reconcile every account monthly. This chapter works through one invented month so that you can follow each step and repeat it on your own records. All names, amounts and the fee rate are invented. The fee rate is not any provider's rate. Use your own statements, and ask your accountant how to record each adjustment.

## The month in outline

A fictional small supplier issued ten invoices in the month. The ledger and the bank statement both began the month at Rs 50,000.00.

| Invoice | Customer (invented) | Amount (Rs) | Day |
|-----------------|-----------------------|---------------------:|-------:|
| INV-101 | Ravi Traders | 4,200.00 | 1 |
| INV-102 | Meena Stores | 1,850.00 | 2 |
| INV-103 | Joshi and Sons | 12,600.00 | 3 |
| INV-104 | Anita Boutique | 3,300.00 | 5 |
| INV-105 | Kiran Agency | 7,450.00 | 6 |
| INV-106 | Patil Mess | 2,150.00 | 8 |
| INV-107 | Shah Hardware | 9,800.00 | 9 |
| INV-108 | Deepa Tailors | 5,600.00 | 12 |
| INV-109 | Sunrise Clinic | 15,000.00 | 14 |
| INV-110 | Mohan Garage | 2,750.00 | 15 |

The bank statement showed these receipts. Each is a UPI or transfer credit, in the order received, with the day of the month in brackets. The references are left out to save space; in your own record, the reference is mandatory.

| Credit (day) | Payer as shown | Amount (Rs) | Invoice | Finding and action |
|-----------------|------------------|-------------:|------------|--------------------------|
| P1 (day 2) | RAVI T | 4,200.00 | INV-101 | Exact match. Matched. |
| P2 (day 3) | Meena S | 1,850.00 | INV-102 | Exact match. Matched. |
| P3 (day 5) | Suresh Joshi | 12,600.00 | INV-103 | Amount matches; payer name differs from customer. Query: ask who paid and why. |
| P4 (day 7) | Anita B | 3,000.00 | INV-104 | 300.00 short of invoice. Part payment; balance open. |
| P5 (day 7) | Kiran Agency | 7,450.00 | INV-105 | Exact match. Matched. |
| P6 (day 9) | Patil M | 2,150.00 | INV-106 | Exact match. Matched. |
| P7 (day 10) | Shah Hardware | 9,800.00 | INV-107 | Exact match. Matched. |
| P8 (day 10) | Shah Hardware | 9,800.00 | (none) | Same amount, different reference, INV-107 already settled. Duplicate; refund after approval. |
| P9 (day 13) | Unknown payer | 5,000.00 | (none) | No open invoice of 5,000.00. Suspense; ask the payer. |
| P10 (day 16) | Mohan G | 2,750.00 | INV-110 | Exact match. Matched. |
| P11 (day 17) | Anita B | 300.00 | INV-104 | Settles the balance of INV-104. Matched. |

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

Two invoices remain open: INV-108 and INV-109, together Rs 20,600.00. They go to the credit routine in Chapter 15.

## The reconciliation

The statement also shows a card settlement for Rs 8,000.00 of card sales, credited net of a gateway fee. At the invented rate of 2.00% the fee is Rs 160.00 and the credit is Rs 7,840.00. The books booked those card sales at the gross figure. Fees and bank charges are not income, and each needs its supporting document: the gateway statement and the bank's charge advice.

| Line | Amount (Rs) |
|-------------------------------------------------|--------------------:|
| Bank statement: opening balance | 50,000.00 |
| Add: UPI and transfer credits P1 to P11 | 58,900.00 |
| Add: card settlement credited, net of fee (8,000.00 less 160.00) | 7,840.00 |
| Less: refund of duplicate payment P8 | -9,800.00 |
| Less: bank charge | -118.00 |
| **Bank statement: closing balance** | **1,06,822.00** |
| Books before reconciliation: opening 50,000.00 plus receipts booked against invoices 44,100.00 plus card sales booked at gross 8,000.00 | 1,02,100.00 |
| **Difference to explain** | **4,722.00** |

The explanation of the difference of Rs 4,722.00:

| Reconciling item | Amount (Rs) |
|-------------------------------------------------|--------------------:|
| Unmatched credit P9 (to suspense) | 5,000.00 |
| Duplicate credit P8 | 9,800.00 |
| Refund of P8 (bank debit) | -9,800.00 |
| Card gateway fee (2.00% of 8,000.00, invented rate) | -160.00 |
| Bank charge (invented amount) | -118.00 |
| **Total of items** | **4,722.00** |

The items add to the difference exactly. The adjustments to post are: move P9 to suspense; record the fee and the bank charge as expenses; record P8 and its refund as a pair that nets to zero in the books. After posting, the books agree with the bank. If the sum of items had not equalled the difference, you would keep looking: a wrong digit, a missed credit, or a timing item such as a deposit in transit.

## Using AI in this routine

AI is useful for listing and for the first-pass matching in step 3, and for drafting the query message to a customer. It is not the place to settle a doubt. If a tool says two items match and the reference does not support it, the reference wins.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short message in [language] asking a customer to confirm a payment we received. Facts: amount [amount], date [day], payer name as shown [name], invoice [number]. Say what we found, ask one question, and do not accuse the customer of anything. Do not mention any refund unless the facts include one. Keep it under 60 words.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional two-person wholesaler ("Sample Wholesale", an invented name) found at month end that reconciliation took half a day because credits had piled up. The owner introduced a Friday five-minute pass: list the week's credits, tick matched ones, mark each query. At month end only the queries and the fee lines remained. The owner kept a simple log of how long the month-end took, to judge whether the Friday habit was worth the time, rather than assuming it was.*

The example is fictional and describes a method, not a result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Every credit has a payer name as shown, a reference and a finding.
- [ ] Name mismatches, part payments and duplicates have a written action.
- [ ] Unknown credits are held in suspense, not booked as sales.
- [ ] Fees and charges are supported by the gateway statement or bank advice.
- [ ] The explained items equal the difference to the paisa before any adjustment is posted.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Booking card sales at gross and ignoring the fee.**
- **Treating an unknown credit as sales to make the books agree.**
- **Refunding a duplicate without a record against the original invoice.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- The explained items must equal the difference to the paisa.
- A duplicate payment is refunded against the original invoice.
- Fees and charges need supporting documents.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Reconcile the invented month in this chapter on paper, then repeat the steps on one week of your own statements.
:::
:::
:::


::: {.part-emerald}
# Chapter 15: Credit Control and Vendor Follow-Up

::: {.chapter-tag}
PART V · CHAPTER 15
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Build an ageing table with bucket totals that agree to the ledger.
- Use a written reminder ladder.
- Keep disputes apart from late payment.
:::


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

The example uses twelve invented invoices with payment terms of 30 days. The terms and amounts are invented.

| Customer (invented) | Amount (Rs) | Age (days) | Days overdue | Bucket |
|---------------|-------------:|-----------:|-------------:|-----------------|
| A | 18,500.00 | 12 | 0 | Not yet due |
| B | 6,200.00 | 28 | 0 | Not yet due |
| C | 22,000.00 | 35 | 5 | 1 to 15 days overdue |
| D | 4,750.00 | 41 | 11 | 1 to 15 days overdue |
| E | 9,900.00 | 47 | 17 | 16 to 30 days overdue |
| F | 31,000.00 | 52 | 22 | 16 to 30 days overdue |
| G | 2,600.00 | 63 | 33 | More than 30 days overdue |
| H | 14,400.00 | 75 | 45 | More than 30 days overdue |
| I | 7,300.00 | 20 | 0 | Not yet due |
| J | 11,250.00 | 33 | 3 | 1 to 15 days overdue |
| K | 3,900.00 | 90 | 60 | More than 30 days overdue |
| L | 8,800.00 | 58 | 28 | 16 to 30 days overdue |

| Bucket | Invoices | Amount (Rs) | Share of total |
|---------------------|-------------:|---------------:|-------------------:|
| Not yet due | 3 | 32,000.00 | 22.8% |
| 1 to 15 days overdue | 3 | 38,000.00 | 27.0% |
| 16 to 30 days overdue | 3 | 49,700.00 | 35.3% |
| More than 30 days overdue | 3 | 20,900.00 | 14.9% |
| **Total outstanding** | 12 | **1,40,600.00** | 100.0% |

Rs 1,08,600.00 of Rs 1,40,600.00 is overdue, which is 77.2%. The three largest invoices (F, C and A) add to Rs 71,500.00, which is 50.9% of everything outstanding. Look for concentration. Chasing five small overdue invoices of a few thousand each may take as long as one large one, but the large one matters more to cash. Also check that the largest items are not the ones with a dispute behind them, because the next step differs.

## The reminder ladder

Write the ladder down, so that every customer is treated the same way and nobody on the team improvises a threat. The days are examples; use your own terms.

| Stage | Trigger | Action | Tone |
|----------|----------------|-----------------------------|------------------|
| 1 | Due date reached | Friendly reminder with the invoice number, amount and how to pay | Neutral, helpful |
| 2 | 1 to 15 days overdue | Message that asks for a payment date; offer to resend the invoice | Polite, specific |
| 3 | 16 to 30 days overdue | Phone call by the owner or a senior person; record the promise | Firm, respectful |
| 4 | More than 30 days overdue | Written notice of the position; pause new credit orders; take advice before any further step | Formal; take professional advice |

Never send messages outside the hours your team has agreed, never contact someone who has asked you to stop, and never threaten action you have not been advised you may take. A tool must not be allowed to invent a deadline, a charge or a legal consequence. A reminder states the facts: invoice, amount, date due, and how to pay.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a payment reminder in [language] for ladder stage [1, 2 or 3]. Facts: invoice number [n], amount [a], due date [d], how to pay [method]. Stage 1 is a friendly reminder, stage 2 asks for a payment date, stage 3 is a short firm call script for a person to read. State only the facts given. Do not mention interest, fees, legal action or deadlines unless they appear in the facts. Under 70 words. 
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Disputes are not delays

If a customer says the goods were short, late or wrong, the invoice is in dispute and a reminder is the wrong message. Move it to a dispute log with the claim, the evidence and the owner of the resolution. Ask the customer which part of the invoice is disputed, and invite payment of the undisputed part. Keep the dispute separate from the ageing total so that it does not distort your picture of ordinary late payers.

## Payables: planning what you owe

The same discipline applies to what you owe suppliers. List each bill with its due day, total each week, and compare with the cash you expect. The example below has six invented bills for the next four weeks (due on days 6, 9, 12, 20, 25 and 28).

| Week | Payables falling due (Rs) |
|--------------------------------|-------------------------------------:|
| Week 1 | 28,000.00 |
| Week 2 | 19,700.00 |
| Week 3 | 9,750.00 |
| Week 4 | 24,400.00 |
| **Four weeks** | **81,850.00** |

If the week-1 and week-2 payables are larger than the cash you can expect, talk to the supplier before the due date, not after. Suppliers who hear early are more likely to agree a revised date. Record any agreed new date in writing. Ask your accountant whether any rule on payment periods applies to your supplier relationships, and do not quote one from a book or a chat tool.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional uniform supplier ("Sample Uniforms", an invented name) built the ageing table every Monday. In the third week the owner saw that two of the three largest overdue items were from schools whose payment cycles were slow but regular, while the third was a shop that had stopped answering. Instead of treating all three alike, the owner called the two schools to confirm payment dates and sent the shop a formal letter after taking advice. The owner added "customer type" to the list so that the pattern would be visible next season.*

The example is fictional and describes a method, not a result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The ageing list is built on a fixed weekday, with bucket totals agreeing to the ledger.
- [ ] Every overdue invoice has a written next action and a record of each contact.
- [ ] The ladder is written; no message states interest, charges or legal steps without advice.
- [ ] Disputes are logged separately from late payment.
- [ ] Payables are listed by week and compared with expected cash.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Sending the same message to every customer, whatever the history.**
- **Letting a tool invent a deadline or a consequence.**
- **Chasing a disputed invoice as if it were merely late.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Look for concentration among the largest overdue items.
- Reminders state facts, never invented deadlines or consequences.
- Plan payables by week and talk to suppliers early.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build the ageing table for your open invoices, write the reminder ladder, and list your payables for the next four weeks.
:::
:::
:::


::: {.part-emerald}
# Chapter 16: Document Intake and the Invoice-Data Checklist

::: {.chapter-tag}
PART V · CHAPTER 16
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- List the fields your routine extracts and how each is checked.
- Recompute before-tax plus tax against the total.
- Check a fixed sample and widen it by a written rule.
:::


Chapter 3 described a document routine for GST-ready records, prepared with your accountant. This chapter is a quality-control layer for any routine in which an AI tool reads documents, such as supplier bills, invoices, delivery challans and payment screenshots, and turns them into fields. A tool that reads a scanned bill can be fast and still wrong in small ways that surface months later. The method here is not about tax law; it is about catching mistakes in the data you extracted. It states no tax rate, threshold or filing rule. For every question about what your documents must contain, follow your accountant.

## The field checklist

List the fields your routine extracts. The generic set below suits most small businesses. Add or remove fields as your accountant advises.

| Field | Why it matters | How a person checks | Typical extraction error |
|------------------|--------------------|--------------------|---------------|
| Document type | Decides which routine and checks apply | Compare with the page header | Calling a quote an invoice |
| Document number | Lets you find and de-duplicate | Check against your sequence or the supplier's | Confusing 0 and O, 1 and 7 |
| Date | Fixes the period and payment window | Read day, month and year separately | Day and month swapped |
| Party name as printed | Identifies who issued or received it | Compare with the master list | Similar names merged or split |
| Party identifiers printed on it | Needed where the document type requires them (ask your accountant which) | Copy character by character, then recheck | One wrong character |
| Line items and quantities | The basis of the total | Compare each line with the source | A line dropped or doubled |
| Amount before tax, tax amount, total | Must reconcile with each other | Recompute: before tax plus tax equals total | Total correct, parts wrong |
| Payment reference | Needed for matching (Chapter 14) | Compare with the payment record | Reference digits transposed |

Two fields deserve a rule of their own. A **document number** is never reused, and a cancelled document is recorded as cancelled rather than deleted (Chapter 3). A **total** is never copied without recomputing, because a tool can read the total correctly and one of its parts wrongly, or the reverse.

## Check the arithmetic, not just the reading

For every document, recompute before tax plus tax and compare with the total shown. The tax percentage is typed from the document and confirmed with your accountant; the check below is arithmetic only. The percentages in this example are invented values typed from invented documents. They are not statements about any product or service.

| Document (invented) | Amount before tax | Tax % typed from document | Total shown | Recomputed total | Result |
|---------------|-------------:|------------:|-------------:|--------------:|------------|
| Doc 1 | 10,000.00 | 18 | 11,800.00 | 11,800.00 | matches |
| Doc 2 | 4,250.50 | 12 | 4,760.56 | 4,760.56 | matches |
| Doc 3 | 999.99 | 5 | 1,049.99 | 1,049.99 | matches |
| Doc 4 | 7,500.00 | 18 | 8,580.00 | 8,850.00 | differs by 270.00 |
| Doc 5 | 2,000.00 | 12 | 2,420.00 | 2,240.00 | differs by 180.00 |

Documents 1 to 3 agree to the paisa (document 3 shows how one paisa of rounding can arise, so decide with your accountant how rounding is handled and write the rule). Document 4 differs by Rs 270.00: the shown total 8,580.00 looks like a transposition of 8,850.00. Document 5 differs by Rs 180.00: a wrong tax figure, or a wrong total, or a different tax percentage on the page than the one typed. Neither is for the tool to settle. A person returns to the paper original and corrects the field, or queries the supplier.

## Sample, then widen

You cannot check every field of every document forever, and for a pilot you should not skip checks at the start. A practical pattern: check every document at the start (Level 2, Chapter 11). Once your log shows few errors, move to checking a fixed sample, and widen the sample or return to full checking whenever errors rise.

The example below is invented. A month's batch has 120 documents. The checker draws 24 (one in five, by picking every fifth document from the folder, not the ones that look easy) and checks all 8 fields in each, which is 192 fields.

| Field | Errors found in 24 documents |
|--------------------------------|-------------------------------------:|
| Document number | 0 |
| Date | 1 |
| Party name | 0 |
| Line amount | 2 |
| Total | 1 |
| Tax amount | 1 |
| Payment reference | 0 |
| Party identifier | 1 |
| **All fields** | **6 of 192** |

6 errors in 192 fields is a field error rate of 3.1%. Five of the 24 documents had at least one error, which is 20.8%. Say what these numbers are and are not. They describe this sample. A sample of 24 documents is small, and a different draw would give a different figure, so treat the result as a warning light, not a measurement of the whole batch. Say in advance what you will do: for example, if more than one document in ten in the sample has an error, check every document in the next batch and review the prompt. The threshold is the owner's own, written before the check. In this example the document error rate of 20.8% exceeds one in ten, so the rule says check everything next month.

## Fix the cause, not only the field

Each error found should be recorded with its type, the document, the corrected value and the cause: poor scan, handwriting, a crumpled page, a stamp over a number. Photograph documents flat, in daylight, with the whole page in frame. Keep a folder of the worst scans as a training set for your team. If the same error appears three times, change the process, not just the field.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the synthetic document text below, return a table with these fields: document type, document number, date, party name as printed, line items with quantity and amount, amount before tax, tax amount, total, payment reference. If a field is not clearly present, write NOT FOUND. Do not guess or calculate any field. Then, on a new line, write "Recomputed total:" followed by the sum of before-tax plus tax, and "Matches shown total: yes or no". Text: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


## Privacy and retention of the documents

Supplier bills and customer documents contain names, phone numbers and sometimes account details. Follow Chapter 7 and Chapter 20 before uploading real documents to any tool, and keep originals under the retention periods your accountant gives you, not under the tool's defaults.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional hardware dealer ("Sample Hardware", an invented name) started with a full check of every supplier bill. After a month the clerk's error log showed that most corrections were to the date field, usually where the supplier used a different date format. The owner changed the prompt to ask for the date in three separate parts (day, month, year) and added a check step on dates. The following month's log, for the same clerk and the same suppliers, showed fewer date corrections and the checker's time per bill had fallen. The dealer then moved to sampling, with the rule that any month with a high count of errors returns to full checking.*

The example is fictional and describes a method, not a measured result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The field list is agreed with the accountant and written down.
- [ ] Before tax plus tax equals total is recomputed for every document in the check.
- [ ] The sample is drawn by a fixed rule, not by choice, and the widening rule is written first.
- [ ] Each error is logged with type and cause.
- [ ] Documents are photographed flat and complete.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Treating a sample result as a measurement of the whole batch.**
- **Fixing the value and leaving the cause.**
- **Choosing which documents to check by how easy they look.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Recompute totals; do not copy them.
- A sample result is a warning light, not a measurement.
- Fix the cause of an error, not only the field.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the field list for your documents with your accountant, and run the arithmetic check on five invented documents.
:::
:::
:::


::: {.part-emerald}
# Chapter 17: A Tool Scorecard and Vendor Due Diligence

::: {.chapter-tag}
PART V · CHAPTER 17
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Weight criteria before scoring tools.
- Apply a gate on data terms.
- Test whether the ranking survives different weights.
:::


Chapter 6 gave a comparison sheet in rupees. This chapter adds two things an owner needs to choose well: a weighted scorecard that turns a messy comparison into a number you can defend, and a list of questions to put to any vendor before you pay or paste any real data. The tools in the example are invented and unnamed. No claim is made about any real product. Read the vendor's own pages and terms on the day you decide, and note the page and the date.

## Build the scorecard


**When:** after the five-task trial of each shortlisted tool (Chapter 6).


**Steps:**

1. Pick six or fewer criteria that matter for your business. A longer list spreads the weight too thin.
2. Give each criterion a weight so that the weights add to 100. Write the weights down before you score the tools, so the numbers do not follow a favourite.
3. Score each tool 1 to 5 on each criterion, using the trial record and the vendor pages, with a one-line reason for each score.
4. Multiply each score by its weight, add up, and compare. The most any tool can reach is 500, which is a score of 5 on everything.
5. Apply any gating rule you wrote first. A common one: a score below 3 on data terms removes a tool whatever its total.


**Check:** the weights add to 100, every score has a written reason, and the gating rule was written before the scoring.

## A scorecard, computed

The scores below are invented for three invented tools. Weights reflect an invented business that cares most about cost, then data and language.

| Criterion | Weight | Tool A | Tool B | Tool C |
|------------------------------|----------:|:--------:|:--------:|:--------:|
| Total cost in rupees, with tax and usage | 25 | 3 | 5 | 4 |
| Data terms and exit | 20 | 4 | 2 | 4 |
| Language fit on my samples | 20 | 5 | 3 | 4 |
| Ease for my staff | 15 | 4 | 5 | 3 |
| Support | 10 | 3 | 2 | 4 |
| Fit with my records and exports | 10 | 3 | 3 | 4 |

| Result | Tool A | Tool B | Tool C |
|---------------------------------------|---------:|---------:|---------:|
| Weighted total (out of 500) | 375 | 350 | 385 |
| As a percentage | 75.0% | 70.0% | 77.0% |
| Data score below 3? | no | yes | no |
| Weighted total if cost weight is 40 and data weight is 5 | 360 | 395 | 385 |

Tool C leads with 385 against Tool A at 375 and Tool B at 350. Tool B scores 5 on cost and on ease, and yet it ranks last at 350, and its data score of 2 would remove it under the gating rule even if it ranked first. That is the point of a gate: a cheap, easy tool that handles your data badly should not win on the total.

## Test the weights

A scorecard is only as honest as its weights, and weights are a judgement. Test them. In the last row of the table, the owner moves 15 points of weight from data terms to cost, giving cost 40 and data 5. Now Tool B totals 395 and tops the ranking, ahead of Tool C at 385 and Tool A at 360. The ranking changed because a cost-heavy view favours the cheapest tool. If a small change in weights flips the winner, say so in your decision note and decide on the gate and on the criteria you trust most, rather than on a total that is fragile. Here, the gate on data terms keeps Tool B out under either set of weights.

## Vendor due diligence: 18 questions

Put these questions in writing to each vendor you are seriously considering, and keep the answers with the date. Where a vendor answers in sales language, ask again for the page of the terms that says it. Do not accept a verbal assurance about data.

**Price and billing**

- What is the price in rupees, and does it include tax? On which page and date did I read it?
- What charges apply beyond the plan (per message, per document, per user, extra storage)?
- In which currency am I billed, and is there a card conversion charge?
- How do I cancel, and is there any charge or lock-in period?

**Data**

- Where is my data stored, and does the vendor say so in its terms?
- Is my content used to improve the vendor's models by default, and can I switch that off?
- How long is my content kept, and how do I delete it?
- Can I export all my records in a standard file before I leave?
- Who at the vendor can see my content, and under what conditions?

**Security and access**

- Does the tool support a second login step and separate user accounts?
- Can I remove a staff member's access the same day they leave?
- Is there a log of who did what?

**Language and fit**

- Which of my languages does it handle on my own samples (not the vendor's demo)?
- Does it handle Indian number grouping and rupee amounts correctly in my test messages?
- Can it work with my existing files and the formats my accountant uses?

**Support and continuity**

- When is support available, in which languages, and how fast is a reply promised in writing?
- What happens to my records if the vendor changes terms or shuts down?
- Who do I contact about a data problem, and is that person named?

## Red flags

- No named place where the terms and privacy information can be read.
- Reluctance to say in writing whether your content is used to train models, or how to turn that off.
- No way to export your records.
- Price that cannot be stated in rupees, or that changes by usage in a way you cannot estimate.
- Pressure to decide quickly or to enter real customer data before the trial.

## The decision note

Write a half-page note for the file: the tools compared, the scorecard, the gate result, the questions asked and their dates, and the decision with the reason. Review it at each renewal. Prices and terms change, and a note that is a year old describes a different product.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Below are my criteria with weights (summing to 100) and my scores for each tool (1 to 5). Compute each tool's weighted total out of 500 and its percentage, showing the arithmetic. Then apply this gate: any tool with a data-terms score below 3 is marked EXCLUDED. Do not change any score or weight, and do not recommend a tool. Criteria, weights and scores: [paste] Return a table with the columns tool, weighted total, percentage and status (INCLUDED or EXCLUDED), then the arithmetic for each tool as a list.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional small accounting office ("Sample Associates", an invented name) shortlisted three drafting tools. The partner wrote the weights first, with data terms and exit at 25 because the office handles client papers. After the trial, one tool scored highest on the total but its terms did not state whether content was kept for improving the vendor's models, and the vendor's reply was a general statement with no page reference. The partner scored it 2 on data and the gate removed it. The office chose the second-ranked tool, wrote the decision note and set a calendar reminder to re-read the vendor's terms before renewal.*

The example is fictional and describes a method, not a result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] Weights are written before scores and add to 100.
- [ ] Every score has a written reason and a source or trial record.
- [ ] A gating rule on data terms is written and applied.
- [ ] The ranking is retested with different weights.
- [ ] A dated decision note is kept, with a renewal date to review it.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Setting the weights after seeing the totals.**
- **Letting a low price outweigh a weak data answer.**
- **Accepting a verbal assurance about data.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Write weights and the gate before scoring.
- A cheap tool with weak data terms should not win on the total.
- Keep a dated decision note and re-read terms at renewal.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Build a scorecard for two tools you might use, send the due-diligence questions to one vendor, and write the decision note.
:::
:::
:::


::: {.part-emerald}
# Chapter 18: Designing a Pilot: Baseline, Measures and Stop Rules

::: {.chapter-tag}
PART V · CHAPTER 18
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Write a one-page pilot plan before starting.
- Measure a baseline on ordinary cases.
- Write stop rules and a decision.
:::


Chapter 10 told you to measure the pilot against a baseline. This chapter shows how, with a worked set of numbers. A pilot is a small, time-limited trial of one process with a written plan for how you will decide. The purpose is not to prove the tool works. It is to find out, with your own records, whether it works for you, at what cost and with what risk, and to give you a clear point at which to stop.

## Write the pilot plan first

Put these items on one page before the pilot begins.

| Item | What to write |
|--------------------|--------------------------------------------------|
| Process and boundary | One process, the channels and shifts it covers, and what is out of bounds |
| People | Owner, user, checker (Chapter 8), and who may stop the pilot |
| Check level | Level 2 at the start (Chapter 11) |
| Baseline method | How the current time and errors will be measured, and over how many cases |
| Measures | Time per case, corrections per 100 cases, errors that reach a customer, disputes, rupee cost per month |
| Length | Dates or a number of cases; enough to see ordinary and busy days |
| Stop rules | What will stop the pilot at once, and what will end it at review |
| Decision | Keep, change or stop, decided by the owner on the review day, in writing |

## Measure the baseline honestly

You cannot show improvement without knowing where you started. Before the pilot, time the current method on a fixed number of ordinary cases, say 15 to 20, and write the times down. Do not time only easy cases. Note what the person counted as start and finish, for example from opening the enquiry to pressing send on the finished quote. Use the same start and finish during the pilot, or the comparison means nothing.

## Run the pilot and record each case

For each pilot case record the time (including the checker's time, because a draft that must be heavily corrected is not saved time), the number of corrections and whether any error reached the customer. A correction is any change the checker made to the tool's output other than a matter of style; define it before you start.

## Worked numbers

The data below are invented: the minutes taken for 15 quotes by the current method, then for 15 quotes in the pilot, with the checker's time included.

- Baseline minutes per quote: 16, 12, 18, 14, 15, 13, 20, 11, 17, 14, 15, 19, 12, 16, 14
- Pilot minutes per quote: 9, 8, 11, 10, 7, 12, 9, 8, 10, 9, 13, 8, 9, 10, 9
- Corrections per pilot quote: 1, 0, 2, 1, 0, 1, 0, 0, 1, 0, 2, 0, 1, 0, 0

| Measure | Baseline (15 quotes) | Pilot (15 quotes) | Change |
|------------------------|----------------:|------------------:|----------------------|
| Mean minutes per quote | 15.1 | 9.5 | -5.6 minutes (37.2% less) |
| Median minutes per quote | 15 | 9 | -6 minutes |
| Range (fastest to slowest) | 11 to 20 | 7 to 13 | Ranges overlap at 11 to 13 minutes |
| Corrections made by the checker | not recorded | 9 in 15 quotes | 60.0 per 100 quotes |
| Errors that reached the customer | 0 recorded | 0 | none |

The mean time fell from 15.1 to 9.5 minutes, a fall of 5.6 minutes per quote or 37.2%. The means are computed from the totals, 226 minutes over 15 quotes for the baseline and 142 minutes over 15 for the pilot. If the business handles 240 quotes a month, a saving of 5.6 minutes is 22.4 hours a month. The corrections show where the tool needs work: nine corrections across 15 quotes is 60.0 per 100, and one of the nine, a wrong quantity, would have reached the customer if the checker had not caught it. That is a reason to keep Level 2 checking, not a reason to celebrate the time saved.

## What the numbers do not show

Be honest about the limits.

- **Small samples vary.** Fifteen quotes is a small sample. The baseline and pilot ranges overlap, and another fifteen quotes would give different means. Treat a gain as an indication, and repeat the measure in the next four weeks.
- **Cases may not match.** If the pilot quotes were simpler than the baseline ones, the gain may be partly the mix. Tag cases by type and compare like with like.
- **People learn.** The early pilot cases take longer as people learn, and later ones may be faster. Note which week each case came from.
- **People behave differently when measured.** Staff who know they are timed may work faster or more carefully for a while.
- **Time saved is only value if it is used.** An hour saved is worth something only if it is spent on paid work, on follow-ups, or on reducing overtime (Chapter 19).

## Stop rules

Write them before the pilot. The examples below are for you to adapt.

| Rule | Action |
|-----------------------------------|-----------------------------------|
| An error reaches a customer with a wrong price, quantity or promise | Stop the pilot step that produced it, correct with the customer, find the cause, restart only after a fix is tested |
| Personal or confidential data is pasted into a tool that was not approved for it (Chapter 20) | Stop, follow the incident one-pager |
| The checker's time per case is not lower than the old method after the learning period you set | Change the prompt or the process, or stop |
| Corrections per 100 cases are not falling after the weeks you set | Review the prompt and phrase bank; stop if no change |
| Staff report the tool makes the work slower or less safe | Hear them first; change or stop |

## The review and the decision

On the review day, put the baseline and pilot numbers on one page, with the type mix, the weeks and the costs (Chapter 19). Read the stop-rule log. Then write a decision: keep, change or stop, with three reasons. If the numbers are close, extend the pilot by a stated number of cases rather than guess.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From the two lists of minutes below (baseline, pilot) compute for each: count, total, mean (to one decimal), median, minimum and maximum. Then compute the difference in the means and as a percentage of the baseline mean. Show the arithmetic. Do not draw conclusions or recommend a decision. Baseline: [paste] Pilot: [paste] Return a table with one row per list and the columns count, total, mean, median, minimum and maximum, then one line with the difference in the means and the percentage, then the arithmetic.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional packaging shop ("Sample Packaging", an invented name) ran its quote pilot for four weeks. On the review day the owner found that the average time had fallen, but that the quotes for custom sizes took as long as before while standard-size quotes were much quicker. The owner decided to keep the pilot for standard sizes, keep custom quotes with a person, and revisit custom quotes after a better rate card for custom work was written. The decision was written on one page with the baseline sheet attached.*

The example is fictional and describes a method, not a result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The pilot plan is on one page before the pilot starts.
- [ ] The baseline is timed on ordinary cases with the same start and finish as the pilot.
- [ ] Checker time is included in pilot time.
- [ ] Stop rules are written first, and the log is read at review.
- [ ] The decision is written, with reasons, by the owner.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Measuring the baseline from memory.**
- **Counting time saved without counting the checker's time.**
- **Declaring success from a handful of easy cases.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Include the checker's time in pilot time.
- Small samples vary; repeat the measure.
- Time saved is value only if it is used.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the pilot plan for your first process on one page, with measures and stop rules, and time 15 ordinary cases for the baseline.
:::
:::
:::


::: {.part-emerald}
# Chapter 19: The Rupee Cost and Benefit Worksheet

::: {.chapter-tag}
PART V · CHAPTER 19
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Compute the full monthly cost including one-off costs.
- Value hours saved only where they will be used.
- Test the answer at lower volume.
:::


A tool is worth buying when the benefit it brings, in rupees you can see, is more than its full cost. That sounds obvious. The difficulty is that costs are scattered (the subscription, the tax, the usage charges, your own time, training, the checking) and benefits are soft (hours saved, fewer disputes, steadier cash). This chapter gives a worksheet that puts them on one page, with worked numbers, and shows how sensitive the answer is. It does not replace the cost worksheet in your package, which handles the monthly tool cost with tax and extra units; it uses that worksheet's result as one line.

All amounts in this chapter are invented examples, including the hourly values. Use your own. Tax is shown only as the worksheet in Appendix A computes it with an example percentage; confirm the treatment of tax on your invoices with your accountant.

## Step by step


**When:** after a pilot has produced time data (Chapter 18), and again at each renewal.


**Steps:**

1. Take the monthly tool cost from the cost worksheet: subscription plus extra units, with tax as on the vendor's invoice.
2. List one-off costs: your set-up time, staff training time, any paid help (for example a language reader), and any equipment. Value time at a rate you can defend, for instance what the person costs the business per hour. Write the rate down.
3. Spread the one-off costs over twelve months, or over the period you expect to use the tool, and add the result to the monthly cost.
4. Take the benefit from your pilot: hours saved a month. Multiply by the value of an hour. Count it only if you can say what the hour is used for.
5. Subtract the monthly cost from the monthly benefit. Compute the payback: one-off costs divided by the monthly benefit less the monthly tool cost.
6. Test it: halve the volume, double the usage charges, add an hour a week of checking. See where the answer turns negative.


**Check:** every figure has a source, an author and a date, and the test in step 6 is recorded next to the answer.

## The cost side, computed

| Line | Basis (all invented) | Rs |
|------------------------------|-----------------------------|------------:|
| Tool, per month with tax and extra units | Worksheet result in Appendix A | 1,445.50 |
| Owner set-up time | 6 hours at Rs 400 an hour | 2,400.00 |
| Staff training time | 5 people, 3 hours each, at Rs 150 an hour | 2,250.00 |
| Language reader's review of the phrase bank | One-off fee, invented | 1,500.00 |
| **One-off costs** |  | **6,150.00** |
| One-off costs spread over 12 months | 6,150.00 divided by 12 | 512.50 |
| **Monthly cost** | 1,445.50 plus 512.50 | **1,958.00** |

The one-off costs add to Rs 6,150.00; spread over 12 months that is Rs 512.50 a month, so the full monthly cost is Rs 1,958.00.

## The benefit side and the answer

The pilot in Chapter 18 saved 5.6 minutes a quote on 240 quotes a month, which is 22.4 hours a month. At the invented Rs 150 an hour, that is Rs 3,360.00 a month. The net is 3,360.00 less 1,958.00, which is Rs 1,402.00 a month. The one-off costs of Rs 6,150.00 are repaid in 3.21 months out of the benefit after the tool cost, so a little over three months.

## Test the answer

| Case | Hours saved a month | Value at Rs 150 an hour | Monthly cost | Net per month |
|-----------------|----------:|-------------:|-------------:|--------------:|
| Base case (Chapter 18 numbers) | 22.4 | 3,360.00 | 1,958.00 | 1,402.00 |
| Half the volume | 11.2 | 1,680.00 | 1,958.00 | -278.00 |
| Break-even | 13.05 | 1,958.00 | 1,958.00 | 0.00 |

At half the volume the net turns negative: a loss of Rs 278.00 a month, with the tool cost held at the same figure for simplicity. The break-even is 13.05 hours a month, which at 240 quotes a month needs about 3.26 minutes saved on each quote. The pilot saved 5.6, so there is a margin, but not a large one, and the answer depends on volume. A business with a quiet season should work out the answer for the quiet month too.

## Benefits and costs the worksheet cannot count

- Fewer disputes, steadier cash, calmer staff and faster answers to customers are real but hard to put in rupees. List them beside the numbers and do not fold them into the total.
- The cost of an error that is not caught is not in the worksheet. If a wrong quote could cost more than the monthly saving, the check step is the real cost; keep it.
- A tool that is cheap now may become dearer at renewal. Re-run the worksheet then.
- The value of an hour matters. If the person's time saved cannot be used for anything, the benefit in rupees is zero, whatever the arithmetic says. Say so in the file.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using only the figures below, compute: one-off total, one-off cost per month over 12 months, monthly cost, monthly benefit (hours saved times value per hour), net per month, and payback months (one-off total divided by monthly benefit minus monthly tool cost). Show every step of the arithmetic and round money to two decimals. Do not add any figure I have not given. Figures: [paste] Return a table with one row per computed value (label and value in INR), then the arithmetic as a numbered list.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::



::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional small diagnostic lab ("Sample Diagnostics", an invented name) priced a tool for drafting appointment confirmations. The owner's worksheet gave a small positive net in the base case and a negative net when the expected number of appointments fell by a third in the monsoon months. Rather than reject the tool, the owner took a plan that could be cancelled at the end of any month, and wrote a note to re-run the worksheet each quarter with the real counts.*

The example is fictional and describes a method, not a result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The monthly tool cost comes from the worksheet, with tax as invoiced.
- [ ] One-off costs, including my own time, are listed and spread over a stated period.
- [ ] Benefits count only hours that will be used.
- [ ] The answer is tested at lower volume and higher charges.
- [ ] The worksheet is re-run at each renewal.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Counting saved hours that are never used.**
- **Leaving out the checking time and the set-up time.**
- **Quoting a single net figure without testing it.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- One net figure is not an answer until it is tested.
- Counting saved hours that are never used inflates the benefit.
- Re-run the worksheet at each renewal.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Fill the worksheet with your own figures, then test it at half the volume and at higher usage charges.
:::
:::
:::


::: {.part-emerald}
# Chapter 20: Safe-Use Rules and an Incident One-Pager

::: {.chapter-tag}
PART V · CHAPTER 20
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Sort information into green, amber and red.
- Redact before pasting and keep the key offline.
- Follow a one-page incident plan.
:::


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



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Draft a short reply to this message in [language]. Keep every placeholder in square brackets exactly as written; do not invent names, numbers or dates to replace them. Message: [redacted text] Facts available: [redacted facts] Return the reply as plain text of no more than 80 words with every placeholder unchanged.
Mark any statement you cannot match to the input above as NOT IN INPUT.
```
:::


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


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional mobile repair shop ("Sample Repairs", an invented name) used an AI tool to tidy customer messages. One evening an assistant pasted a full chat export, with customers' phone numbers, into a free tool to summarise it. He realised his mistake at once and told the owner. The owner opened the log, noted what had been pasted and into which tool, asked the shop's lawyer what the tool's terms and the law required, and wrote the advice in the log. The shop added a rule that exports are never pasted, a redaction card by the counter, and a monthly ten-minute drill. The log recorded the cause as a rushed shift without a card, and the fix as the card.*

The example is fictional and describes a method, not a legal conclusion.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] The three-light card is displayed where staff work.
- [ ] Staff know the red list and where the redaction key is kept.
- [ ] Tool terms and settings for our plan are read and dated.
- [ ] Each person has their own login; leavers lose access the same day.
- [ ] The incident one-pager is printed, and the owner's phone number is on it.
- [ ] A drill is held each quarter and recorded.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Pasting a whole chat export "just to summarise".**
- **Waiting for the end of the shift to tell the owner.**
- **Guessing the legal deadline from a book or a chat tool.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Red-list data never goes into a chat tool.
- Tell the owner at once; do not wait for the end of the shift.
- Ask your lawyer which notices you owe; do not guess deadlines.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Print the three-light card and the incident one-pager, add the owner's phone number, and hold a ten-minute drill.
:::
:::
:::


::: {.part-emerald}
# Chapter 21: A Staff Training Plan and Shift Handover Notes

::: {.chapter-tag}
PART V · CHAPTER 21
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Run a four-week training plan for one task.
- Score a competency check with a written pass rule.
- Use a signed handover note.
:::


Chapter 8 argued that a tool introduced without the people who use it fails. This chapter gives a plan you can run: a four-week training schedule, a competency check with a worked scoring example, role cards, and a handover note filled in for a made-up shift. It is written for owners of small teams where one person trains the rest, and where people read different languages best.

## A four-week plan

Train for one task, not for "AI". Each person learns the same task end to end before any second task is added.

| Week | Focus | What the trainee does | Who checks |
|---------|----------------|--------------------------------|-------------------|
| 1 | Safety and one task | Learns the three-light card; does one task with the trainer beside them; practises redaction on invented text | Trainer, same day |
| 2 | One task, own pace | Does the task alone on invented cases, then on real low-risk cases; every output is checked | Checker, every output |
| 3 | Check step | Learns to check a draft against the source; finds planted errors in invented drafts | Trainer scores |
| 4 | Handover and escalation | Writes a handover note; practises the escalation call; competency check | Owner signs off |

Hold sessions in the language the trainee reads best (Chapter 13). Use the real forms and the real order sheet, with invented customers until the trainee is ready. Keep each session short, about half an hour, and finish with the trainee doing the step, not watching it.

## The competency check

At the end of week four, ask each trainee to do five tasks on invented cases while the owner watches. Score each task from 0 to 3: 0 not done or unsafe, 1 done with help on every step, 2 done with one prompt, 3 done alone and correctly. Decide the pass mark before the check. The rule here is a total of at least 12 out of 15 and a score above zero on the check step. Write it before you see the results.

The five tasks are T1 redact a message, T2 draft a reply from the card, T3 check a draft against the source, T4 record the order, T5 escalate an exception.

| Trainee (invented) | T1 | T2 | T3 | T4 | T5 | Total (max 15) | Result |
|---------------|:-----:|:-----:|:-----:|:-----:|:-----:|-----------------:|------------|
| Trainee 1 | 3 | 3 | 3 | 3 | 2 | 14 | Pass |
| Trainee 2 | 2 | 2 | 1 | 3 | 3 | 11 | Not yet |
| Trainee 3 | 3 | 3 | 0 | 3 | 3 | 12 | Not yet |

Trainee 1 passes with 14. Trainee 2 scores 11, which is below the pass mark, and needs more practice on the check step and on reading drafts. Trainee 3 reaches 12, which meets the total, but scored 0 on checking a draft against the source, so the rule says not yet: a person who cannot check must not work unsupervised on customer messages, whatever the total. Both trainees repeat the check after more practice, and the owner notes what changed in the training for the next group.

## Role cards

Give each role a half-page card, with pictures or short phrases where that helps.

| Role | Does | Must not |
|---------------|-----------------------------|-----------------------------|
| Owner of the process | Sets the rule and the rate card; decides exceptions; reviews the log weekly | Skip the review, or approve an exception by chat without recording it |
| User | Operates the tool on approved tasks; redacts; records the order | Send anything unchecked to a customer; paste red-list data |
| Checker | Compares every output with the source before it is used; logs corrections | Check from memory; approve a draft they did not read |
| Shift lead | Reads the handover; assigns pending work; tells the owner of incidents | Assume a draft left by the last shift was checked |

## The shift handover note

When work spans shifts, the next person must not guess what happened. A handover note is a short form, filled at the end of each shift and signed by both people. An invented example for a two-shift workshop:

| Handover item | Entry (invented example) |
|----------------------------|------------------------------------------|
| Date and shift | Evening shift to morning shift |
| Tool-assisted work done | 14 customer replies drafted and checked; 3 reminders drafted |
| Pending, with owner | 2 quotes drafted, not yet checked: first thing, checker |
| Outputs needing a check | Reply to order ref 218: price differs from card; held |
| Exceptions raised to owner | One request for a price not on the card, raised, awaiting answer |
| Incidents or near misses | None |
| Signed out by / signed in by | Evening lead / morning lead |

A tool may help to tidy a handover into the form; the person fills facts from the order sheet, not from memory, and the incoming lead reads the note aloud against the pending list before signing.



::: {.prompt}
::: {.box-title}
Copy-ready prompt — untested in this environment
:::

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Turn the shift notes below into a handover form with exactly these headings: tool-assisted work done; pending with owner; outputs needing a check; exceptions raised to owner; incidents or near misses. Use only the notes. If a heading has nothing under it, write NONE. Do not add items. Keep each line under 20 words, in [language].
Mark any statement you cannot match to the input above as NOT IN INPUT.
Notes: [paste]
```
:::


## The cost of training

Training takes time, and the time has a cost, which belongs in the worksheet (Chapter 19). In this plan, five people attending four half-hour sessions is 5 x 2 = 10 hours of attendance; a trainer's time is extra. If each person's time is valued at the invented Rs 150 an hour and each person spends four hours in all, including practice, the training time is 5 x 4 x 150 = Rs 3,000.00. Count it, and do not hide it.

## Keep the training alive

Ask every user, every two weeks, what slowed them down or what the tool got wrong, and change the card. Rotate the checker role among trained people so that one person's absence does not stop the work. When a new person joins, use the same four weeks.


::: {.example}
::: {.box-title}
Practical example (hypothetical)
:::


*A fictional bakery ("Sample Bakes", an invented name) trained its counter staff on order-taking replies in the language each person reads best. The owner found that two of the five staff were more comfortable with a card of short phrases and pictures than with prose. She redrew the cards, kept the check step in the same place on both, and had the shift lead read the handover aloud at the change of shift. At the four-week check, she recorded the scores in the table, repeated the check for the one person who scored zero on the check step, and kept the card changes in a dated list.*

The example is fictional and describes a method, not a result.

:::


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] One task is trained at a time, in the trainee's best language, on invented cases first.
- [ ] The competency pass mark, with a rule on the check step, is written before the check.
- [ ] Each role has a card; checkers rotate.
- [ ] Every shift change has a signed handover note, read aloud against the pending list.
- [ ] Training time is costed in the worksheet.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Training on several tasks at once.**
- **Passing someone on the total although they cannot check.**
- **Assuming the next shift knows what the last shift left.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Train one task at a time in the trainee's best language.
- A person who cannot check must not work unsupervised.
- Never assume the last shift checked a draft.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the four-week plan for your first task and a handover form for your busiest shift change.
:::
:::
:::


::: {.part-orange}
# Chapter 22: Scenarios for a Shop and a Wholesaler

::: {.chapter-tag}
PART VI · CHAPTER 22
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Follow a six-week mini-rollout for a shop and a wholesaler.
- Separate planning inputs from measured results.
- List what stays with a person.
:::


The chapters so far gave methods. This chapter and the next apply them to four fictional businesses, so that you can see how the pieces fit together in a small rollout. Every business, name and number here is invented for illustration. The numbers marked as planning inputs are assumptions to be replaced by measured figures in a real business; none is a result, a benchmark or a promise. Use the scenarios as a pattern, copy the shape, and change the content to your own.

Each scenario follows the same outline: a short profile, what staff say slows them down, the process chosen and why, the records to fix first, a six-week rollout, the measures to track, and what stays with a person. Compare yours to the one that is closest, and borrow the parts that fit.

## Scenario 1: A neighbourhood general store

**Profile (fictional).** A fictional store, Sample General Store, run by an owner and two helpers, takes grocery and household orders by phone and WhatsApp for home delivery, and receives most payments by UPI.

**What the staff say slows them down.** Replies to repeat questions about stock and delivery take the owner's evenings; helpers quote different prices; UPI credits are checked once a week and often do not tally.

**Process chosen, and why.** Drafting replies from a rate card, then a daily UPI tally. Under the Chapter 11 rule, drafting replies scores high on volume and repetition and low on error cost when every reply is checked, so it is a pilot candidate. Quoting prices outside the card, extending credit and handling complaints stay with the owner.

**Records to fix first.** A one-page rate card with a date; an order sheet with status codes (Chapter 12); a rule that screenshots are not proof of payment.

**Six-week mini-rollout.**

| Week | Step | Output |
|---------|---------------------------------------|------------------------|
| 1 | Write the rate card for the 25 fastest-selling items; time 15 ordinary replies | Rate card v1; baseline times |
| 2 | Build the phrase bank in the two main languages; reader approves | Approved phrase bank |
| 3 | Pilot drafting with every reply checked; log corrections | Correction log |
| 4 | Add the daily UPI tally: list credits, match, query (Chapter 14 method) | Daily tally sheet |
| 5 | Review the log; fix the prompt; time 15 more replies | Updated prompt; pilot times |
| 6 | Owner decision: keep, change or stop; choose the next process | Written decision |


**Measures to record against a baseline.** Minutes per reply, corrections per 100 replies, number of price disputes in the month, and the minutes the daily UPI tally takes. Assume, as planning inputs only, 30 enquiries a day over 26 days, which is 780 a month. If the baseline shows 4 minutes a reply and the pilot, checker's time included, shows 2.5, the saving would be 780 x (4 - 2.5) / 60 = 19.5 hours a month. These are assumptions to be replaced by the store's own measured numbers, not results.

**What stays with a person.** Prices outside the card, credit, complaints, refunds, and any message that promises a delivery time the owner has not confirmed.


## Scenario 2: A grocery and provisions wholesaler

**Profile (fictional).** A fictional wholesaler, Sample Provisions Wholesale, sells on credit to about 40 retail customers and buys from several suppliers on varying terms. The owner, two clerks and a driver run the business.

**What the staff say slows them down.** Nobody knows on Monday who owes what; reminders depend on the owner's memory; some customers pay promptly and others never do, but all are treated alike.

**Process chosen, and why.** Weekly credit control with an ageing table and a reminder ladder (Chapter 15). Reminder drafting is repetitive and low risk if every message is checked, but the decision whom to chase and how firmly stays with the owner, because the customer relationship carries the risk. The task scores high on error cost for credit decisions, so credit limits stay with a person.

**Records to fix first.** Ledger of receivables that agrees with the invoice list; agreed payment terms recorded for each customer; a dispute log kept apart from the ageing list.

**Six-week mini-rollout.**

| Week | Step | Output |
|---------|--------------------------------------------|-------------------|
| 1 | List all credit customers, their terms and open invoices; build the ageing table | First ageing table |
| 2 | Write the reminder ladder and the dispute log; owner approves | Ladder and log |
| 3 | Draft stage 1 and 2 reminders with a tool; owner checks each; send | Reminder log |
| 4 | Owner calls stage 3 customers; record promises | Promise list |
| 5 | Prepare the payables week-by-week list; talk to suppliers early where cash is tight | Payables plan |
| 6 | Review: ageing table again, disputes, what the log shows; decide | Written decision |


**Measures to record against a baseline.** The overdue share of total outstanding, the number of customers at each ladder stage, days spent on reminders, and the number of disputes. Planning arithmetic: if 15 of the 40 customers are overdue in a week and each stage 1 or 2 message takes 2 minutes to check and send, the week's reminders take 15 x 2 = 30 minutes. This is an assumption to replace with measured times.

**What stays with a person.** Credit limits, the decision to stop supply, any message about interest or legal steps, and disputes about short or damaged deliveries.


## What the two scenarios share

Both begin with a written record, a rate card in the first, a ledger and a dated list of terms in the second, before any tool. Both choose a task that is frequent and low in risk when checked, and both keep decisions about price, credit and complaint with the owner. Both end with a written decision, not a feeling. The difference is the channel and the owner's attention: the store lives on chat and payments, the wholesaler on a list and a phone.


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] My business is closest to one of the scenarios, or I have written my own in the same outline.
- [ ] Planning inputs are replaced by measured baselines before any decision.
- [ ] The six-week plan has a named person for each step.
- [ ] The list of what stays with a person is written.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Copying a scenario's numbers instead of measuring your own.**
- **Starting the rollout before the records are fixed.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Fix the records before any tool.
- Choose a frequent, low-risk task that is checked.
- End with a written decision.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write your own scenario in the same outline and name a person for each of the six steps.
:::
:::
:::


::: {.part-orange}
# Chapter 23: Scenarios for a Manufacturer and a Service Business

::: {.chapter-tag}
PART VI · CHAPTER 23
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Follow mini-rollouts for a manufacturer and a service business.
- Compare rates, not counts.
- Write your own scenario.
:::


This chapter continues with two more fictional businesses. As before, every name and number is invented, the numbers marked as planning arithmetic are assumptions, and nothing here is a result or a benchmark.

## Scenario 3: A small component manufacturer

**Profile (fictional).** A fictional workshop, Sample Auto Components, with about 15 staff in two shifts, quotes business customers by chat and email, receives around 120 supplier and job-work bills a month and has one clerk for accounts.

**What the staff say slows them down.** Quotes for repeat parts are slow because the owner re-derives them; bills pile up before the month end; shift handovers lose details of jobs in progress.

**Process chosen, and why.** Quote drafting for standard items, and a field check on supplier bills. Standard quotes are repetitive and the sheet makes the numbers checkable. Special tooling and large custom orders stay with the owner, because an error in them is costly. Bills are checked field by field against the paper.

**Records to fix first.** A written quote sheet with dated rates and set-up charges; one folder of bills by month; a shift handover form (Chapter 21).

**Six-week mini-rollout.**

| Week | Step | Output |
|---------|-------------------------------------------|-------------------|
| 1 | Fix the quote sheet: standard items, set-up charges, lead times; owner approves | Approved quote sheet |
| 2 | Time 15 ordinary quotes; list the fields on supplier bills (Chapter 16) | Baseline; field list |
| 3 | Pilot quote drafting for standard items; owner checks every number | Pilot log |
| 4 | Start the supplier-bill field check on a full check of every bill | Error log |
| 5 | Review errors; change the prompt; photograph bills flat | Updated routine |
| 6 | Move bill checking to a one-in-five sample if the log supports it; decide on quotes | Written decision |


**Measures to record against a baseline.** Minutes per quote and corrections per 100 quotes; the field error rate and the share of documents with an error in the bill check. Planning arithmetic: a one-in-five sample of 120 bills is 24 bills a month, and checking all the fields is then 6 fields x 24 = 144 fields; the numbers change if your field list differs.

**What stays with a person.** Special tooling quotes, anything for a customer with a contract that sets terms, price exceptions, and every payment.


## Scenario 4: A home-service business

**Profile (fictional).** A fictional business, Sample Home Services, sends technicians to customers' homes for appliance repair and servicing. It has an office person, six technicians and a part-time accountant, and customers book by phone and chat.

**What the staff say slows them down.** Customers forget visits; technicians arrive to closed doors; the office spends hours phoning to confirm; complaint messages arrive in several places.

**Process chosen, and why.** Confirmation and reminder messages, and a complaint log. Messages from a fixed template with the visit details are repetitive and low risk when checked. Pricing a repair on site, goodwill gestures and refunds stay with the owner.

**Records to fix first.** A single booking sheet with status codes; a phone-number consent note per customer (Chapter 7); an hours-of-contact rule for messages.

**Six-week mini-rollout.**

| Week | Step | Output |
|---------|--------------------------------------------|------------------|
| 1 | List every booking channel; fix the booking sheet and status codes | Booking sheet |
| 2 | Record no-shows and late cancellations for the baseline; count bookings | Baseline rate |
| 3 | Write confirmation and reminder templates; reader approves them | Approved templates |
| 4 | Pilot drafting of confirmations with every message checked | Pilot log |
| 5 | Add the after-visit follow-up message and the complaint log | Follow-up routine |
| 6 | Compare the rate of no-shows with the baseline, same measure; decide | Written decision |


**Measures to record against a baseline.** No-shows as a rate of bookings, not a count, because volumes change. Baseline, invented: 14 no-shows in 200 bookings is 7.0%. A later month with 11 no-shows in 210 bookings is 5.24%. Compare the rates, and note that a single month's change can be chance, the mix of jobs or the season as well as the messages. Also record minutes of phone confirmation per day.

**What stays with a person.** Pricing on site, refunds and goodwill, any message to someone who has asked not to be contacted, and the judgement on safety of a repair.


## Reading rates, not counts

The service scenario shows a common trap. Fourteen no-shows is more than eleven, but the months had different numbers of bookings. Dividing each by its bookings gives 7.0% for the first and 5.24% for the second. Always compare rates against the same base, over enough weeks, and note what else changed. A rate that moves by a little from one month to the next is not evidence of anything on its own.

## Choosing your own scenario

If none of the four scenarios in Chapters 22 and 23 is close to your business, write yours in the same outline. Use the scoring in Chapter 11 to choose the process, Chapter 18 for the pilot plan and Chapter 19 for the worksheet. Share the draft with the person who does the work and ask what is wrong with it before you begin.


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] My scenario names the process, the records to fix first and the six-week steps.
- [ ] Measures are rates against a baseline, over the same period.
- [ ] The list of what stays with a person is written and shared.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Comparing counts when volumes changed.**
- **Giving credit to the tool for a change that came with the season.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Compare rates against the same base over enough weeks.
- Do not credit the tool for a seasonal change.
- Keep price, refund and safety decisions with a person.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Write the six-week plan for the process you chose in Chapter 11 and list what stays with a person.
:::
:::
:::


::: {.part-orange}
# Chapter 24: Exercises with Answer Keys

::: {.chapter-tag}
PART VI · CHAPTER 24
:::

::: {.objectives}
::: {.box-title}
Learning objectives
:::

- Practise the book's calculations on invented data.
- Check answers against computed keys.
- Redo the weakest exercise with your own data.
:::


Use these exercises to practise the methods before you apply them to your own records. The data are invented. Work each one on paper or in a spreadsheet before you read the answer, and compare. The answer keys were computed by script and checked; if your answer differs, find out why, because the difference is where the learning is. Rounding is to the paisa, and percentages are to one decimal.

These are practice problems, not tax, legal or financial examples. Where an exercise uses a tax percentage, the value is invented and is there only to practise the arithmetic.

## The exercises

**Exercise 1: A quote.** An invented card says: notebook A5 Rs 38.00, notebook A4 Rs 52.50, pen box Rs 96.00; a 2% discount when goods exceed Rs 15,000; flat delivery Rs 450; advance 30% of the total before tax. Quote 250 A5 notebooks, 80 A4 notebooks and 40 pen boxes. Find the goods total, the discount, the quote total, the advance and the balance.

**Exercise 2: Grouping and words.** Write each amount in the Indian grouping and in words: 48500; 485000; 10750000.

**Exercise 3: Matching.** Invoices: I1 3,400; I2 6,250; I3 1,980; I4 8,800; I5 12,000. Credits received: C1 3,400 from the customer of I1; C2 6,250, the payer is a relative of the customer of I2; C3 1,980 from the customer of I3; C4 8,500 from the customer of I4; C5 2,000 from an unknown payer; C6 3,400 from the customer of I1, a second time. Classify each credit, say what remains open and what goes to suspense, and show that the credits add up.

**Exercise 4: Ageing.** Terms are 45 days. Invoices (customer, amount, age in days): A 12,000, 30; B 8,400, 52; C 5,500, 60; D 20,000, 75; E 3,300, 98; F 9,100, 44; G 6,700, 120; H 15,000, 46. Bucket them as not yet due, 1 to 15, 16 to 30 and over 30 days overdue, total each bucket and give the overdue share.

**Exercise 5: Scorecard.** Criteria and weights: cost 30, data terms 25, language 20, ease 15, support 10. Tool X scores 4, 3, 5, 3, 4. Tool Y scores 5, 4, 2, 4, 2. Compute each total out of 500. Then apply a gate: a data-terms score below 3 excludes a tool. Then say which tool you would pick and what else you would want to know.

**Exercise 6: Pilot numbers.** Baseline minutes for 10 quotes: 18, 22, 15, 17, 25, 19, 16, 21, 20, 17. Pilot minutes for 10 quotes, checker included: 12, 14, 11, 13, 19, 12, 10, 15, 13, 11. Compute the two means and medians, the saving per quote and as a percentage, and the hours saved a month at 180 quotes a month. Name two reasons to be careful.

**Exercise 7: Cost and benefit.** A tool costs Rs 2,000 a month before tax, and the invented tax percentage on the invoice is 18. One-off costs are Rs 9,000, spread over 12 months. The pilot saved 20 hours a month, valued at Rs 200 an hour. Compute the monthly cost, the net per month and the break-even hours.

**Exercise 8: A sample check.** The checker examined 30 documents with 6 fields each, and found 9 field errors, in 6 documents. Compute the field error rate and the share of documents with an error. The owner's rule says: more than one document in ten with an error means check every document next month. What does the rule say, and what limits what you can conclude?

**Exercise 9: Verdicts.** Apply the Chapter 11 rule to these tasks scored as (volume, repetition, error cost, sensitivity): write product descriptions in Hindi (3, 3, 3, 1); approve a refund above the owner's limit (2, 2, 5, 3); draft a weekly stock summary (3, 2, 2, 2).

**Exercise 10: What would you do first?** (a) A customer sends a payment screenshot and asks you to dispatch today. (b) A tool's reply promises a free delivery that is not on the card. (c) A staff member asks to paste the customer list into a free tool to write reminders. (d) A supplier wants you to enter your account and card details into a chat to receive a payment. (e) Two shifts disagree on whether a quote was checked.

## Answer key

**Answer 1.** Lines: 9,500.00, 4,200.00 and 3,840.00. Goods 17,540.00. Goods exceed 15,000, so the discount is 2% = 350.80. After discount 17,189.20. Add delivery 450.00: total 17,639.20. Advance 30% = 5,291.76. Balance 12,347.44. Check: advance plus balance = 17,639.20.

**Answer 2.** 48500 is 48,500, forty-eight thousand five hundred; 485000 is 4,85,000, four lakh eighty-five thousand; 10750000 is 1,07,50,000, one crore seven lakh fifty thousand.

**Answer 3.** C1 matches I1. C2 matches I2 on amount, but the payer differs, so it is a query to the customer. C3 matches I3. C4 is a part payment of I4: Rs 300.00 stays open. C5 goes to suspense until the payer is known. C6 is a duplicate payment for I1, to be refunded after approval and recorded against I1. I5 of 12,000 is unpaid. Check: 3,400 + 6,250 + 1,980 + 8,500 + 2,000 + 3,400 = 25,530.00, the sum of all six credits.

**Answer 4.** Days overdue are age less 45. Not yet due: 21,100.00; 1 to 15 days overdue: 28,900.00; 16 to 30 days overdue: 20,000.00; Over 30 days overdue: 10,000.00. Total 80,000.00. Overdue is 58,900.00, which is 73.6% of the total. (Not yet due: A and F. 1 to 15: B, C, H. 16 to 30: D. Over 30: E and G.)

**Answer 5.** Tool X: 120 + 75 + 100 + 45 + 40 = 380. Tool Y: 150 + 100 + 40 + 60 + 20 = 370. Neither tool is gated, since data scores are 3 and 4. X leads by 10 points of 500, a small gap that a change in weights could reverse; before choosing, test other weights (Chapter 17) and read the reasons behind Y's low language score of 2, which may matter more for your customers than the total.

**Answer 6.** Baseline total 190, mean 19.0, median 18.5. Pilot total 130, mean 13.0, median 12.5. Saving 6.0 minutes per quote, which is 31.6% of the baseline mean. At 180 quotes a month, 6.0 x 180 / 60 = 18 hours a month. Care: ten cases is a small sample and the ranges overlap (baseline 15 to 25, pilot 10 to 19); and the pilot quotes may not be the same mix or the same learning stage as the baseline ones.

**Answer 7.** Tool with tax: 2,000 x 1.18 = 2,360.00. One-off per month: 9,000 / 12 = 750.00. Monthly cost: 3,110.00. Benefit: 20 x 200 = 4,000.00. Net: 4,000.00 - 3,110.00 = 890.00. Break-even: 3,110.00 / 200 = 15.55 hours a month. The margin is about 4.45 hours, and if the hours saved fall by more than 22.3% (1 - 15.55 / 20 = 0.2225), the net goes below zero.

**Answer 8.** Fields checked: 30 x 6 = 180. Field error rate: 9 / 180 = 5.0%. Documents with an error: 6 / 30 = 20.0%. This is above one in ten, so the rule says check every document next month. Thirty documents is a small sample, so the true rates for the whole batch could differ; the result is a warning, not a measurement.

**Answer 9.** Product descriptions: volume and repetition are 3 and error cost and sensitivity are 3 or less, so Pilot with a check, with a Hindi reader approving the text. Refund above the limit: error cost 5, so Keep with a person. Weekly stock summary: repetition is only 2, so Occasional help only.

**Answer 10.** (a) Check the bank or gateway record; dispatch only when the credit is matched to the order (Chapter 12). (b) Do not send it; correct the draft to the card, and log the tool's invented promise as a correction. (c) No: a customer list is on the red list (Chapter 20); use redacted samples or the tool's approved setting after the owner has read its terms. (d) Share no PIN, security code, one-time code or card number. Treat the request as a warning sign, tell the owner, and ask your bank how a payment of this kind is meant to work before doing anything. (e) Treat it as unchecked and check it now; fix the handover form so that checked status is written and signed (Chapter 21).

## What to do next

Pick the exercise that went worst. Return to the chapter it belongs to, and redo the exercise using your own data from one week of work. Write the answer, and have a colleague check it, the same way you would check an AI tool's output.


::: {.checklist}
::: {.box-title}
Implementation checklist
:::


- [ ] I worked each exercise before I read the answer.
- [ ] Where my answer differed, I found the cause.
- [ ] I redid the weakest exercise with my own data.

:::


::: {.warning}
::: {.box-title}
Warning: common mistakes
:::


- **Reading the answer first.**
- **Rounding at each step and not at the end.**

:::

::: {.endmatter}
::: {.takeaway}
::: {.box-title}
Key takeaways
:::

- Work the exercise before reading the answer.
- Where answers differ, find the cause.
- Check your own work the way you would check a tool's.
:::

::: {.assignment}
::: {.box-title}
Practical assignment
:::

Work all ten exercises and redo the weakest one with one week of your own records.
:::
:::
:::


# Appendix: Visual Guides

Original diagrams for this edition. They show process logic only and contain no data.

![Readiness path for an MSME](/home/user/Investing/digital-product-factory/ebooks/EB010/v2/diagrams/eb010-readiness-path.svg)

![Payment matching and reconciliation](/home/user/Investing/digital-product-factory/ebooks/EB010/v2/diagrams/eb010-payment-reconciliation.svg)

![Four-phase rollout](/home/user/Investing/digital-product-factory/ebooks/EB010/v2/diagrams/eb010-rollout.svg)


# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, the file worksheets/EB010_rupee_cost_worksheet.xlsx in your package (sheet Rupee cost); a chat assistant for the reply step, with the data setting checked first

**Functions used:** multiplication, MAX, IF, COUNT.

**1. Business objective.** Estimate the monthly cost of a vendor plan in rupees with tax and extra units, and draft a rate-card reply that uses only the approved card.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** EXAMPLE values only, not prices: plan price B2 = 1000 INR before tax; tax B3 = 18 (enter the number 18, not 18%; the formula divides by 100); included units B4 = 500; expected units B5 = 650; extra-unit charge B6 = 1.50 INR before tax. Synthetic rate card for the reply step (invented, not a real business's card). Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Enter the five inputs in B2:B6. Replace each example value with the figure from the vendor's page, with the date and the page address. Confirm the tax rate with your accountant.
2. Extra units B7: `=MAX(0,B5-B4)`.
3. Subscription with tax B8: `=B2*(1+B3/100)`.
4. Extra units with tax B9: `=B7*B6*(1+B3/100)`.
5. Estimated monthly cost B10: `=IF(COUNT(B2,B3,B4,B5,B6)<5,"INCOMPLETE INPUT",B8+B9)`.
6. Reply step: paste only the synthetic rate card and a synthetic enquiry. Ask the assistant to quote only prices on the card and to write ESCALATE: for any price not on it. Check every price in the reply against the card. Before you paste a real rate card, confirm you are allowed to share it.

**5. Copy-ready prompt.** 
```
Using only the rate card below, draft a reply to the enquiry.
Rules: quote only prices that appear on the card. If a price is not on the card, write ESCALATE: and name the item. Do not add tax unless the card states it.
Synthetic rate card (invented): Blouse stitching, INR 250 per piece, minimum order 20 pieces; Embroidery, INR 400 per piece, minimum order 10 pieces.
Synthetic enquiry (invented): 'Can you quote 30 blouse stitchings and 12 embroideries?'
Paste both into the prompt.
Output: the reply, then one line per price quoted, with the card line it comes from.
```

**6. Expected output.** B7 = 150; B8 = 1,180; B9 = 265.50; B10 = 1,445.50 (example values). If B2 is blank, B10 shows INCOMPLETE INPUT. If expected units are 400, B7 = 0 and B10 = 1,180. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Tested on the packaged worksheet by recalculating it in LibreOffice (not in Excel or Google Sheets). Normal case: B7, B8, B9 and B10 match (pass). Plan price blank: B10 = INCOMPLETE INPUT (pass). Expected units 400: B7 = 0, B10 = 1,180 (pass). The reply step has not been tested with a live AI tool.

**8. Common errors and edge cases.** Tax applied twice (once in the plan price and again in the formula) is a common error: B2 must be before tax. A blank input must not produce a cost: the COUNT guard blocks this. Data setting of the assistant: this book does not describe any vendor's data settings, which change. Check your own account's privacy settings before pasting anything, and record what you see.

**9. Business implementation guidance.** Keep the vendor page and its date next to the sheet. Re-check prices before each renewal.

**10. Limitations and unverified points.** All rupee values are examples, not vendor prices, tax rates or plan limits. The reply step has not been tested with a live AI tool. Read the data terms of your plan, including business plans, before use.


# Appendix B: Case Studies (Hypothetical)

All case studies are hypothetical. Names, businesses and figures are invented to illustrate the method and do not describe real results.

## B1. A garment unit records orders before buying software

**Original problem and existing process.** A hypothetical garment unit used a written rate card and order sheet for three months before choosing any tool. The example is hypothetical.

**Result (hypothetical, in the example's own record).** Price disputes fell in the unit's own record; the tool decision was made on a trial.

**Risks and limitations.** The unit's staff needed training in two languages.

**Human verification.** A named person checks each output against its source before use.

## B2. A shop reconciles UPI and cash receipts

**Original problem and existing process.** A hypothetical sweet shop matched UPI payments to invoices and banked cash daily. Name mismatches were queried. The example is hypothetical.

**Result (hypothetical, in the example's own record).** The monthly difference was explained to the rupee in the shop's own records.

**Risks and limitations.** Cash banked late created a timing difference; the bank deposit slip resolved it.

**Human verification.** A named person checks each output against its source before use.



# References

This book uses no statistics on Indian MSME AI adoption. Check the sources below, the official Gazette, the GST portal and the relevant ministry or public-sector bank pages on the day you act.

1. Digital Personal Data Protection Act, 2023 (India). Verify the text and its commencement notifications on the official Gazette.
2. Digital Personal Data Protection Rules, 2025 (India), notified 13 November 2025 (G.S.R. 846(E)); see Rule 1 for the commencement schedule and check for later amendments.
3. World Economic Forum with IndiaAI (MeitY), the Office of the Principal Scientific Adviser to the Government of India and BCG X, *Transforming Small Businesses: An AI Playbook for India's SMEs* (Insight Report, August 2025; the WEF web page uses "MSMEs" in the title). Free report; listed as further reading; no figures from it are used in this book.

# Glossary

**DPDP Act.** The Digital Personal Data Protection Act, 2023, which governs digital personal data in India.

**GST.** Goods and services tax. Rates, registration and invoicing rules must be confirmed with your accountant and the official GST portal.

**MSME.** Micro, small and medium enterprise, as defined for the purposes concerned; the classification must be confirmed for your business.

**Rate card.** The approved list of prices, minimum orders, delivery terms and validity used for every quote.

**UPI.** Unified Payments Interface, a payment method common in India. Records must show the transaction reference and the invoice it settles.
