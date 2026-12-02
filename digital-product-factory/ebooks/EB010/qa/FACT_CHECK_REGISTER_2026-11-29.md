# EB010 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 141
- Hypothetical (labelled): 29
- Calculation-tested (tutorial figures): 5
- Vendor or legal statements, partly checked: 80
- Unverified: 27

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB010_rupee_cost_worksheet.xlsx (sheet Rupee cost); a chat assistant for the reply step, with the data setting ... | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** Multiplication, MAX, IF, COUNT (IF confirmed on Google's function list; MAX and COUNT not confirmed there in this rev... | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Business objective.** Estimate the monthly cost of a vendor plan in rupees with tax and extra units, and draft a rate-card reply that uses only the approved car... | VENDOR-PARTLY (see note) |
| 4 | ap-A-tutorial.md | Synthetic input preparation.** EXAMPLE values only, not prices: plan price B2 = 1000 INR before tax; tax B3 = 18 (enter the number 18, not 18%; the formula divi... | HYPOTHETICAL |
| 5 | ap-A-tutorial.md | Confirm the tax rate with your accountant. | VENDOR-PARTLY (see note) |
| 6 | ap-A-tutorial.md | Subscription with tax B8: `=B2*(1+B3/100)`. | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Extra units with tax B9: `=B7*B6*(1+B3/100)`. | CALC-TESTED (see fixture report) |
| 8 | ap-A-tutorial.md | Do not add tax unless the card states it. | VENDOR-PARTLY (see note) |
| 9 | ap-A-tutorial.md | Actual tested output.** Actual local test (worksheet only): LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 10 | ap-A-tutorial.md | Common errors and edge cases.** Tax applied twice (once in the plan price and again in the formula) is a common error: B2 must be before tax. | CALC-TESTED (see fixture report) |
| 11 | ap-A-tutorial.md | Limitations and unverified points.** No vendor price, tax rate or plan limit was verified in this review; all rupee values are examples. | HYPOTHETICAL |
| 12 | ap-B-case-studies.md | **Original problem and existing process.** A hypothetical garment-finishing unit took orders by phone and WhatsApp, with rates in the owner's notebook. | HYPOTHETICAL |
| 13 | ap-B-case-studies.md | **Original problem and existing process.** A hypothetical sweet shop took UPI payments into one account and cash into another, and found an unexplained gap of ₹... | HYPOTHETICAL |
| 14 | ap-B-case-studies.md | Counter staff were trained to confirm UPI receipts only in the shop's own app (Chapter 17). | VENDOR-PARTLY (see note) |
| 15 | ap-B-case-studies.md | **Figures (hypothetical).** The next month's reconciliation balanced: adjusted bank balance and adjusted ledger balance both ₹96,340, after recording ₹180 of ba... | HYPOTHETICAL |
| 16 | ap-B-case-studies.md | The overdue share of receivables fell from 65 percent to 38.9 percent over three months (Chapter 20's example). | HYPOTHETICAL |
| 17 | ap-B-case-studies.md | **Original problem and existing process.** A hypothetical electronics shop lost ₹18,500 when counter staff accepted a payment screenshot during a busy evening. | HYPOTHETICAL |
| 18 | ap-B-case-studies.md | **What it did.** The owner listed personal data and set data rules (Chapter 7), chose one approved tool on a business account, and wrote a one-page policy in En... | UNVERIFIED |
| 19 | ch01-readiness-in-an-indian-msme.md | Teams may be small, shifts may vary, and much of the work happens by phone, WhatsApp and in person. | VENDOR-PARTLY (see note) |
| 20 | ch01-readiness-in-an-indian-msme.md | **Channels:** which channels bring customers and orders (shop visits, phone, WhatsApp, marketplaces, your own website)? | VENDOR-PARTLY (see note) |
| 21 | ch01-readiness-in-an-indian-msme.md | *Hypothetical example:* the owner of a hardware shop records 85 quote requests in two weeks, taking about 8 minutes each, which is 680 minutes, or a little over... | HYPOTHETICAL |
| 22 | ch01-readiness-in-an-indian-msme.md | *A hypothetical garment-finishing unit ("Thread & Press", a fictional name) in a mid-sized town scored 7 out of 15 at first: orders came by phone and WhatsApp, ... | HYPOTHETICAL |
| 23 | ch02-language-and-channels.md | WhatsApp is a working channel for many businesses, but conversations are not a record. | VENDOR-PARTLY (see note) |
| 24 | ch03-gst-ready-document-routines.md | GST, the goods and services tax in India, requires specific information on invoices, returns and records. | VENDOR-PARTLY (see note) |
| 25 | ch03-gst-ready-document-routines.md | This chapter does not explain GST rates, thresholds, return filing or e-invoicing applicability, because those must come from your accountant or tax adviser and... | VENDOR-PARTLY (see note) |
| 26 | ch03-gst-ready-document-routines.md | It shows how to build a document routine that makes your professional's work easier and reduces errors, with AI used for drafting and checking, never for tax de... | VENDOR-PARTLY (see note) |
| 27 | ch03-gst-ready-document-routines.md | The fields are: supplier or customer name and identifiers as they appear on the document, invoice number and date, description, quantities, values, and any tax ... | VENDOR-PARTLY (see note) |
| 28 | ch03-gst-ready-document-routines.md | Where net, tax and total do not add up, the document is queried. | VENDOR-PARTLY (see note) |
| 29 | ch03-gst-ready-document-routines.md | Tax law requires invoices, bills and records to be kept for a period it sets, and longer in some cases. | VENDOR-PARTLY (see note) |
| 30 | ch03-gst-ready-document-routines.md | Ask your accountant for your retention period and do not delete any tax document before it ends. | VENDOR-PARTLY (see note) |
| 31 | ch03-gst-ready-document-routines.md | - Tax lines: rate, amount and total, checked by recalculation. | VENDOR-PARTLY (see note) |
| 32 | ch03-gst-ready-document-routines.md | - Whether tax is payable on reverse charge, where your accountant says this applies. | VENDOR-PARTLY (see note) |
| 33 | ch03-gst-ready-document-routines.md | The arithmetic check is simple: net amount plus tax amount should equal the total, apart from any rounding or other lines printed on the document. | VENDOR-PARTLY (see note) |
| 34 | ch03-gst-ready-document-routines.md | The tax rate must be confirmed by your accountant for each product or service, not taken from a tool. | VENDOR-PARTLY (see note) |
| 35 | ch03-gst-ready-document-routines.md | From the document text below, extract these fields exactly as printed: seller name, seller identifier, buyer name, buyer identifier, invoice number, invoice dat... | VENDOR-PARTLY (see note) |
| 36 | ch03-gst-ready-document-routines.md | Check that taxable value plus tax equals total and write YES or NO. | VENDOR-PARTLY (see note) |
| 37 | ch03-gst-ready-document-routines.md | Do not decide any tax rate or treatment. | VENDOR-PARTLY (see note) |
| 38 | ch03-gst-ready-document-routines.md | Each invoice number must be used only once, and the law sets rules on how numbers run and when a new series starts; ask your accountant for yours. | VENDOR-PARTLY (see note) |
| 39 | ch03-gst-ready-document-routines.md | *Hypothetical example:* a purchase bill shows taxable value ₹24,500, tax lines of ₹2,205 and ₹2,205, and a total of ₹28,910. | HYPOTHETICAL |
| 40 | ch03-gst-ready-document-routines.md | It does not say whether the rate or the type of tax is correct for the supply; that is for your accountant. | VENDOR-PARTLY (see note) |
| 41 | ch03-gst-ready-document-routines.md | Keep queries short and specific: "Bill 4471 from the packaging supplier: total ₹11,800 does not equal the printed taxable value plus tax (₹11,600). | VENDOR-PARTLY (see note) |
| 42 | ch03-gst-ready-document-routines.md | - [ ] Net plus tax equals total for every document, checked by a person. | VENDOR-PARTLY (see note) |
| 43 | ch03-gst-ready-document-routines.md | - [ ] Tax rates and invoice requirements are confirmed by my accountant. | VENDOR-PARTLY (see note) |
| 44 | ch03-gst-ready-document-routines.md | - **Taking tax rates from an AI tool or a blog.** | VENDOR-PARTLY (see note) |
| 45 | ch04-upi-and-bank-reconciliation.md | Many Indian small businesses receive payments through UPI, bank transfers, cards and cash, often into more than one account. | VENDOR-PARTLY (see note) |
| 46 | ch04-upi-and-bank-reconciliation.md | For every payment received, record: date, amount, payer name as shown, payment method (UPI, bank transfer, card, cash, cheque), the reference or transaction ide... | VENDOR-PARTLY (see note) |
| 47 | ch04-upi-and-bank-reconciliation.md | Income-tax law restricts some large cash receipts and some cash payments. | VENDOR-PARTLY (see note) |
| 48 | ch04-upi-and-bank-reconciliation.md | A refund sent back by UPI or transfer is a payment out, recorded against the original invoice. | VENDOR-PARTLY (see note) |
| 49 | ch04-upi-and-bank-reconciliation.md | *Hypothetical example.* Six payments received in a week, matched against open invoices with a window of 10 days: | HYPOTHETICAL |
| 50 | ch04-upi-and-bank-reconciliation.md | A short payment from a business customer, such as P2, may be tax deducted at source by the customer. | VENDOR-PARTLY (see note) |
| 51 | ch04-upi-and-bank-reconciliation.md | Ask the customer for the deduction details, record it separately from the unpaid balance, and give it to your accountant, who checks it against your tax credit ... | VENDOR-PARTLY (see note) |
| 52 | ch04-upi-and-bank-reconciliation.md | *A hypothetical sweet shop ("Mithai Corner", a fictional name) took UPI payments to one account and cash to another, banked daily. | HYPOTHETICAL |
| 53 | ch04-upi-and-bank-reconciliation.md | The owner's month-end reconciliation found a gap of ₹2,400. | UNVERIFIED |
| 54 | ch05-sales-by-phone-and-whatsapp.md | Phone calls and WhatsApp conversations are how many Indian MSMEs win and keep customers. | VENDOR-PARTLY (see note) |
| 55 | ch05-sales-by-phone-and-whatsapp.md | This chapter sets out a simple sales routine for phone and WhatsApp that fits a small team. | VENDOR-PARTLY (see note) |
| 56 | ch05-sales-by-phone-and-whatsapp.md | Using only the rate card below, draft a WhatsApp reply in [language] for this enquiry: [paste enquiry]. | VENDOR-PARTLY (see note) |
| 57 | ch05-sales-by-phone-and-whatsapp.md | *Hypothetical example:* in one month a furniture workshop logged 40 enquiries by phone and WhatsApp. | HYPOTHETICAL |
| 58 | ch05-sales-by-phone-and-whatsapp.md | *A hypothetical tiffin-service operator ("Dabba Route", a fictional name) took subscription enquiries by WhatsApp. | HYPOTHETICAL |
| 59 | ch06-choosing-tools-in-rupees.md | You need to know the price in rupees, whether it includes tax, what it costs in use, where your data is stored, how support is provided, and whether the tool fi... | VENDOR-PARTLY (see note) |
| 60 | ch06-choosing-tools-in-rupees.md | - **Tax:** whether the displayed price includes tax, and what your invoice will show. | VENDOR-PARTLY (see note) |
| 61 | ch06-choosing-tools-in-rupees.md | If the vendor bills from outside India, your business may have to pay the GST itself even though the invoice shows no Indian tax. | VENDOR-PARTLY (see note) |
| 62 | ch06-choosing-tools-in-rupees.md | Here are the vendor's plan details I have read on [date]: plan price in rupees, tax shown (yes/no) and rate, included usage, charge per extra unit. | VENDOR-PARTLY (see note) |
| 63 | ch06-choosing-tools-in-rupees.md | Calculate the monthly cost before and after tax, and the cost with extra units. | VENDOR-PARTLY (see note) |
| 64 | ch06-choosing-tools-in-rupees.md | The worksheet uses example values only, not any vendor's prices: plan price ₹1,000 before tax, a tax figure of 18 entered for the example (confirm the real trea... | HYPOTHETICAL |
| 65 | ch06-choosing-tools-in-rupees.md | Plan B costs ₹1,400 before tax and includes 1,000 units. | VENDOR-PARTLY (see note) |
| 66 | ch06-choosing-tools-in-rupees.md | With the same example tax figure: | HYPOTHETICAL |
| 67 | ch06-choosing-tools-in-rupees.md | The plans cost the same before tax when 1,000 + 1.50 × (units − 500) = 1,400, that is, at about 767 units. | VENDOR-PARTLY (see note) |
| 68 | ch06-choosing-tools-in-rupees.md | If your business can claim the tax as input tax credit, your accountant may tell you to compare and budget on the price before tax. | VENDOR-PARTLY (see note) |
| 69 | ch06-choosing-tools-in-rupees.md | - [ ] Tax treatment is confirmed with my accountant. | VENDOR-PARTLY (see note) |
| 70 | ch07-data-protection-under-dpdp.md | India's Digital Personal Data Protection Act, 2023 (the DPDP Act) sets duties for businesses that process digital personal data, including customer and employee... | VENDOR-PARTLY (see note) |
| 71 | ch07-data-protection-under-dpdp.md | The Rules were published in the Official Gazette in November 2025 and start in phases. | UNVERIFIED |
| 72 | ch07-data-protection-under-dpdp.md | Confirm the commencement of the Act's own sections, any later amendment and any exemption from the Gazette and with a qualified lawyer before you rely on them. | UNVERIFIED |
| 73 | ch07-data-protection-under-dpdp.md | When the relevant part of the DPDP Act commences, it removes section 43A of the Information Technology Act, 2000, under which earlier rules on protecting sensit... | VENDOR-PARTLY (see note) |
| 74 | ch07-data-protection-under-dpdp.md | Ask your lawyer which of these rules applies to your business on the day you act. | UNVERIFIED |
| 75 | ch07-data-protection-under-dpdp.md | Practically, a small business processes personal data when it keeps a customer list, takes orders with names and addresses, records staff details, or runs a Wha... | VENDOR-PARTLY (see note) |
| 76 | ch07-data-protection-under-dpdp.md | - **Consent or other lawful basis:** the Act sets out the grounds on which personal data may be processed. | UNVERIFIED |
| 77 | ch07-data-protection-under-dpdp.md | Under the Rules, once in force, the Board is told without delay, a detailed report follows within 72 hours of the business becoming aware of the breach (unless ... | UNVERIFIED |
| 78 | ch07-data-protection-under-dpdp.md | **List your personal data:** every place names, phone numbers, addresses or identity details are kept (order sheet, WhatsApp groups, payroll, CCTV, the website)... | VENDOR-PARTLY (see note) |
| 79 | ch07-data-protection-under-dpdp.md | Delete what is not needed for that purpose, after checking with your accountant and lawyer how long each record must be kept: tax, accounting and data-protectio... | VENDOR-PARTLY (see note) |
| 80 | ch07-data-protection-under-dpdp.md | Before processing a child's personal data, a business must obtain verifiable consent from a parent or lawful guardian, and it must not track or monitor children... | UNVERIFIED |
| 81 | ch07-data-protection-under-dpdp.md | A coaching institute, or any business whose customers include children, should confirm with its lawyer how these duties apply. | UNVERIFIED |
| 82 | ch07-data-protection-under-dpdp.md | Confirm the time limits and the exact duties that apply to you with your lawyer against the Act and the Rules in force. | UNVERIFIED |
| 83 | ch07-data-protection-under-dpdp.md | The owner asked a lawyer to confirm the notice wording before it was published.* | UNVERIFIED |
| 84 | ch07-data-protection-under-dpdp.md | - [ ] A request channel and a breach response exist, with the wording checked by a lawyer. | UNVERIFIED |
| 85 | ch07-data-protection-under-dpdp.md | - **Treating a WhatsApp group as outside the rules.** Check with your adviser. | VENDOR-PARTLY (see note) |
| 86 | ch08-people-and-shift-teams.md | Changes to duties, hours, pay or jobs can be governed by employment law and by each person's terms of employment; take advice from a qualified adviser before ma... | VENDOR-PARTLY (see note) |
| 87 | ch08-people-and-shift-teams.md | *Hypothetical example:* in week 1, supervisors corrected 14 of 60 drafted messages (23.3 percent); by week 3, 5 of 62 (8.1 percent). | HYPOTHETICAL |
| 88 | ch09-schemes-finance-and-advice.md | **Ask your accountant** whether the scheme affects your tax or accounts. | VENDOR-PARTLY (see note) |
| 89 | ch09-schemes-finance-and-advice.md | List: eligibility conditions, documents required, all costs and fees, deadlines, and any statement that needs a lawyer's or accountant's check. | UNVERIFIED |
| 90 | ch09-schemes-finance-and-advice.md | *Hypothetical example:* a quote for ₹2,40,000 over 36 months states an instalment of ₹7,800 a month. | HYPOTHETICAL |
| 91 | ch09-schemes-finance-and-advice.md | The total repaid is 36 × 7,800 = ₹2,80,800, so the cost of borrowing is 2,80,800 − 2,40,000 = ₹40,800, before any fees stated separately. | UNVERIFIED |
| 92 | ch10-the-90-day-rollout.md | - Confirm with your accountant the document routine, GST-related fields and reconciliation approach (Chapters 3 and 4). | VENDOR-PARTLY (see note) |
| 93 | ch10-the-90-day-rollout.md | *Hypothetical example.* The hardware shop from Chapter 1 reviews its quote pilot after 90 days: | HYPOTHETICAL |
| 94 | ch10-the-90-day-rollout.md | The owner records this and decides to keep the pilot, and to extend it to WhatsApp enquiries. | VENDOR-PARTLY (see note) |
| 95 | ch10-the-90-day-rollout.md | After 90 days, its own records showed fewer price disputes and a shorter time per quote. | UNVERIFIED |
| 96 | ch10-the-90-day-rollout.md | The owner kept the pilot, extended it to WhatsApp enquiries, and chose the next process, reconciling UPI payments, with a named owner and a monthly check.* | VENDOR-PARTLY (see note) |
| 97 | ch11-customer-records.md | Many Indian MSMEs know their customers well but keep the knowledge in many places: a notebook at the counter, contacts on two phones, WhatsApp chats, and the bi... | VENDOR-PARTLY (see note) |
| 98 | ch11-customer-records.md | Remove customers on request, following the request log and your lawyer's advice on what must be retained. | UNVERIFIED |
| 99 | ch11-customer-records.md | Review the master monthly: new duplicates, missing languages, customers with no order in a year (contact them or mark inactive, and decide with your lawyer whet... | UNVERIFIED |
| 100 | ch12-suppliers-and-purchases.md | Ask your accountant how this affects when you must pay it, because late payment to such suppliers can have legal and income-tax effects for your business. | VENDOR-PARTLY (see note) |
| 101 | ch12-suppliers-and-purchases.md | *Hypothetical example.* Supplier C is lowest on cost before tax (2,000 × 41.00 + 1,000 = ₹83,000), but only by ₹1,000 against A, which delivers faster and gives... | HYPOTHETICAL |
| 102 | ch12-suppliers-and-purchases.md | Tax treatment of each quote is confirmed with the accountant, not assumed equal. | VENDOR-PARTLY (see note) |
| 103 | ch12-suppliers-and-purchases.md | Two points for your accountant: input tax credit on a purchase depends on the supplier having reported the bill and paid the tax, which your accountant checks o... | VENDOR-PARTLY (see note) |
| 104 | ch12-suppliers-and-purchases.md | Never change a supplier's bank details because of an email or WhatsApp message alone. | VENDOR-PARTLY (see note) |
| 105 | ch12-suppliers-and-purchases.md | They should not choose suppliers, approve payments or decide tax treatment. | VENDOR-PARTLY (see note) |
| 106 | ch12-suppliers-and-purchases.md | Put the three quotes below into one comparison table with: price per unit, delivery charge, total cost for [quantity] units before tax (show arithmetic), delive... | VENDOR-PARTLY (see note) |
| 107 | ch13-stock-orders-and-dispatch.md | This chapter sets out a lighter routine suited to a small Indian MSME taking orders by phone, WhatsApp and in person. | VENDOR-PARTLY (see note) |
| 108 | ch13-stock-orders-and-dispatch.md | Tell your accountant about stock that is lost, damaged, written off or given as samples, because it can change your tax records. | VENDOR-PARTLY (see note) |
| 109 | ch13-stock-orders-and-dispatch.md | *Hypothetical example:* you sell about 40 units a day, the supplier takes 5 days to deliver, and you keep 2 extra days as a margin: 40 × (5 + 2) = 280 units. | HYPOTHETICAL |
| 110 | ch14-collections-and-credit-control.md | Of ₹70,000 owed, ₹45,500 is overdue, and ₹14,000 of that is over 60 days. | UNVERIFIED |
| 111 | ch14-collections-and-credit-control.md | If your business is a micro or small enterprise registered with the government (currently through Udyam registration; confirm with your adviser), the Micro, Sma... | UNVERIFIED |
| 112 | ch14-collections-and-credit-control.md | Under the Act, a buyer must pay by the date agreed in writing, and that period cannot be more than 45 days from the day the buyer accepts, or is treated as acce... | UNVERIFIED |
| 113 | ch14-collections-and-credit-control.md | Whether they apply to a particular sale depends on facts such as your registration and its date, and the buyer, and on the current text of the law. | VENDOR-PARTLY (see note) |
| 114 | ch14-collections-and-credit-control.md | Read the provisions on an official source and take advice from your accountant or lawyer before relying on them or mentioning them to a customer. | UNVERIFIED |
| 115 | ch14-collections-and-credit-control.md | Before you agree a reduced settlement or a discount after the sale, or write off a debt, ask your accountant how to record it, because a credit note or another ... | VENDOR-PARTLY (see note) |
| 116 | ch14-collections-and-credit-control.md | Over the next two quarters, the share of her receivables over 60 days fell, by her own records, and she paused credit for two customers who repeatedly paid late... | UNVERIFIED |
| 117 | ch15-complaints-and-customer-service.md | In a small business, complaints arrive by phone, WhatsApp, at the counter and in online reviews, and are often handled by whoever happens to be there. | VENDOR-PARTLY (see note) |
| 118 | ch15-complaints-and-customer-service.md | Reply to public reviews politely and briefly, without customer details, and move the conversation to a private channel. | UNVERIFIED |
| 119 | ch15-complaints-and-customer-service.md | Consumer-protection law covers this: for example, the Consumer Protection (E-Commerce) Rules, 2020 forbid a seller on a marketplace from posing as a consumer to... | HYPOTHETICAL |
| 120 | ch15-complaints-and-customer-service.md | *Hypothetical example:* 18 complaints on 640 orders is 18 ÷ 640 × 100 = 2.8 complaints per 100 orders; 16 of 18 were acknowledged the same day (88.9 percent). | HYPOTHETICAL |
| 121 | ch16-responsible-marketing.md | WhatsApp, social media and marketplaces let a small Indian business reach customers cheaply and in their own language. | VENDOR-PARTLY (see note) |
| 122 | ch16-responsible-marketing.md | For example, WhatsApp's Business Messaging Policy requires a business to get a person's opt-in before messaging them, and to respect every request to stop or op... | HYPOTHETICAL |
| 123 | ch16-responsible-marketing.md | Promotional SMS and voice calls are covered by separate regulations of the Telecom Regulatory Authority of India (TRAI) on commercial communications. | VENDOR-PARTLY (see note) |
| 124 | ch16-responsible-marketing.md | If you send them, use a provider that follows these regulations, and check the current text on trai.gov.in. | VENDOR-PARTLY (see note) |
| 125 | ch17-payment-safety-and-fraud.md | **Your UPI PIN is never needed to receive money.** NPCI, which operates UPI, states that the PIN is entered only to make a payment. | VENDOR-PARTLY (see note) |
| 126 | ch17-payment-safety-and-fraud.md | *A hypothetical electronics shop's counter staff accepted a screenshot as proof of a ₹18,500 UPI payment during a busy evening. | HYPOTHETICAL |
| 127 | ch18-cyber-security-for-small-teams.md | CERT-In, the national cyber security agency, has issued directions (dated 28 April 2022) that require service providers, intermediaries, data centres, body corp... | UNVERIFIED |
| 128 | ch18-cyber-security-for-small-teams.md | An incident may also create duties under data-protection law (Chapter 7). | VENDOR-PARTLY (see note) |
| 129 | ch19-working-with-your-accountant.md | For most Indian MSMEs, the accountant or chartered accountant is the most important outside adviser: for GST, income tax, payroll and the accounts themselves. | VENDOR-PARTLY (see note) |
| 130 | ch19-working-with-your-accountant.md | They cannot replace the professional's judgement on tax and law, and they should not be used to second-guess it. | VENDOR-PARTLY (see note) |
| 131 | ch19-working-with-your-accountant.md | The business remains responsible for the returns filed in its name and for the tax shown in them, even when the accountant prepares and files them. | VENDOR-PARTLY (see note) |
| 132 | ch19-working-with-your-accountant.md | *Hypothetical example:* "Bill 2291 from the transport contractor, ₹6,200: the bill shows no tax line. | HYPOTHETICAL |
| 133 | ch19-working-with-your-accountant.md | Do not answer the questions or state any tax rule. | VENDOR-PARTLY (see note) |
| 134 | ch19-working-with-your-accountant.md | With the monthly pack and the decisions file, the dealer's staff stopped asking the same tax questions every quarter, and the accountant spent less time chasing... | VENDOR-PARTLY (see note) |
| 135 | ch19-working-with-your-accountant.md | - **Taking filing dates or tax rules from AI tools.** | VENDOR-PARTLY (see note) |
| 136 | ch20-measuring-results-in-rupees.md | *Hypothetical example.* A quote pilot saves 312 minutes a fortnight (Chapter 10), about 624 minutes, or 10.4 hours, a month. | HYPOTHETICAL |
| 137 | ch20-measuring-results-in-rupees.md | The staff member's cost to the business is about ₹150 an hour, so the time is valued at 10.4 × 150 = ₹1,560 a month. | UNVERIFIED |
| 138 | ch20-measuring-results-in-rupees.md | The tool costs ₹1,445.50 a month. | UNVERIFIED |
| 139 | ch20-measuring-results-in-rupees.md | On time alone, the gain is ₹1,560 − ₹1,445.50 = ₹114.50 a month, which is small. | UNVERIFIED |
| 140 | ch20-measuring-results-in-rupees.md | *Hypothetical example:* the overdue share falls from ₹45,500 of ₹70,000 (65 percent) to ₹28,000 of ₹72,000 (38.9 percent) after three months of the reminder seq... | HYPOTHETICAL |
| 141 | ch22-a-one-page-ai-use-policy.md | *Hypothetical example.* A spice trader's policy, section 3, reads: "You may use the approved assistant, with the shop's business login, to: draft replies from t... | HYPOTHETICAL |
