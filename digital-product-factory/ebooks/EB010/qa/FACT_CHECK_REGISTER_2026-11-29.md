# EB010 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 57
- Hypothetical (labelled): 6
- Calculation-tested (tutorial figures): 6
- Vendor or legal statements, partly checked: 44
- Unverified: 1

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
| 11 | ap-A-tutorial.md | The data setting of the assistant: the page read for this review (Anthropic's Model Improvement help page) returned HTTP 404, so this review has NOT verified an... | CALC-TESTED (see fixture report) |
| 12 | ap-A-tutorial.md | Limitations and unverified points.** No vendor price, tax rate or plan limit was verified in this review; all rupee values are examples. | HYPOTHETICAL |
| 13 | ap-B-case-studies.md | **Original problem and existing process.** A hypothetical sweet shop matched UPI payments to invoices and banked cash daily. | HYPOTHETICAL |
| 14 | ch01-readiness-in-an-indian-msme.md | Teams may be small, shifts may vary, and much of the work happens by phone, WhatsApp and in person. | VENDOR-PARTLY (see note) |
| 15 | ch01-readiness-in-an-indian-msme.md | **Channels:** which channels bring customers and orders (shop visits, phone, WhatsApp, marketplaces, your own website)? | VENDOR-PARTLY (see note) |
| 16 | ch01-readiness-in-an-indian-msme.md | *A hypothetical garment-finishing unit ("Thread & Press", a fictional name) in a mid-sized town scored 7 out of 15 at first: orders came by phone and WhatsApp, ... | HYPOTHETICAL |
| 17 | ch02-language-and-channels.md | WhatsApp is a working channel for many businesses, but conversations are not a record. | VENDOR-PARTLY (see note) |
| 18 | ch03-gst-ready-document-routines.md | GST, the goods and services tax in India, requires specific information on invoices, returns and records. | VENDOR-PARTLY (see note) |
| 19 | ch03-gst-ready-document-routines.md | This chapter does not explain GST rates, thresholds, return filing or e-invoicing applicability, because those must come from your accountant or tax adviser and... | VENDOR-PARTLY (see note) |
| 20 | ch03-gst-ready-document-routines.md | It shows how to build a document routine that makes your professional's work easier and reduces errors, with AI used for drafting and checking, never for tax de... | VENDOR-PARTLY (see note) |
| 21 | ch03-gst-ready-document-routines.md | The fields are: supplier or customer name and identifiers as they appear on the document, invoice number and date, description, quantities, values, and any tax ... | VENDOR-PARTLY (see note) |
| 22 | ch03-gst-ready-document-routines.md | Where net, tax and total do not add up, the document is queried. | VENDOR-PARTLY (see note) |
| 23 | ch03-gst-ready-document-routines.md | - Tax lines: rate, amount and total, checked by recalculation. | VENDOR-PARTLY (see note) |
| 24 | ch03-gst-ready-document-routines.md | The arithmetic check is simple: net amount plus tax amount must equal the total. | VENDOR-PARTLY (see note) |
| 25 | ch03-gst-ready-document-routines.md | The tax rate must be confirmed by your accountant for each product or service, not taken from a tool. | VENDOR-PARTLY (see note) |
| 26 | ch03-gst-ready-document-routines.md | From the document text below, extract these fields exactly as printed: seller name, seller identifier, buyer name, buyer identifier, invoice number, invoice dat... | VENDOR-PARTLY (see note) |
| 27 | ch03-gst-ready-document-routines.md | Check that taxable value plus tax equals total and write YES or NO. | VENDOR-PARTLY (see note) |
| 28 | ch03-gst-ready-document-routines.md | Do not decide any tax rate or treatment. | VENDOR-PARTLY (see note) |
| 29 | ch03-gst-ready-document-routines.md | - [ ] Net plus tax equals total for every document, checked by a person. | VENDOR-PARTLY (see note) |
| 30 | ch03-gst-ready-document-routines.md | - [ ] Tax rates and invoice requirements are confirmed by my accountant. | VENDOR-PARTLY (see note) |
| 31 | ch03-gst-ready-document-routines.md | - **Taking tax rates from an AI tool or a blog.** | VENDOR-PARTLY (see note) |
| 32 | ch04-upi-and-bank-reconciliation.md | Many Indian small businesses receive payments through UPI, bank transfers, cards and cash, often into more than one account. | VENDOR-PARTLY (see note) |
| 33 | ch04-upi-and-bank-reconciliation.md | For every payment received, record: date, amount, payer name as shown, payment method (UPI, bank transfer, card, cash, cheque), the reference or transaction ide... | VENDOR-PARTLY (see note) |
| 34 | ch04-upi-and-bank-reconciliation.md | A refund sent back by UPI or transfer is a payment out, recorded against the original invoice. | VENDOR-PARTLY (see note) |
| 35 | ch04-upi-and-bank-reconciliation.md | *A hypothetical sweet shop ("Mithai Corner", a fictional name) took UPI payments to one account and cash to another, banked daily. | HYPOTHETICAL |
| 36 | ch05-sales-by-phone-and-whatsapp.md | Phone calls and WhatsApp conversations are how many Indian MSMEs win and keep customers. | VENDOR-PARTLY (see note) |
| 37 | ch05-sales-by-phone-and-whatsapp.md | This chapter sets out a simple sales routine for phone and WhatsApp that fits a small team. | VENDOR-PARTLY (see note) |
| 38 | ch05-sales-by-phone-and-whatsapp.md | Using only the rate card below, draft a WhatsApp reply in [language] for this enquiry: [paste enquiry]. | VENDOR-PARTLY (see note) |
| 39 | ch05-sales-by-phone-and-whatsapp.md | *A hypothetical tiffin-service operator ("Dabba Route", a fictional name) took subscription enquiries by WhatsApp. | HYPOTHETICAL |
| 40 | ch06-choosing-tools-in-rupees.md | You need to know the price in rupees, whether it includes tax, what it costs in use, where your data is stored, how support is provided, and whether the tool fi... | VENDOR-PARTLY (see note) |
| 41 | ch06-choosing-tools-in-rupees.md | - **Tax:** whether the displayed price includes tax, and what your invoice will show. | VENDOR-PARTLY (see note) |
| 42 | ch06-choosing-tools-in-rupees.md | Here are the vendor's plan details I have read on [date]: plan price in rupees, tax shown (yes/no) and rate, included usage, charge per extra unit. | VENDOR-PARTLY (see note) |
| 43 | ch06-choosing-tools-in-rupees.md | Calculate the monthly cost before and after tax, and the cost with extra units. | VENDOR-PARTLY (see note) |
| 44 | ch06-choosing-tools-in-rupees.md | - [ ] Tax treatment is confirmed with my accountant. | VENDOR-PARTLY (see note) |
| 45 | ch07-data-protection-under-dpdp.md | India's Digital Personal Data Protection Act, 2023 (the DPDP Act) sets duties for businesses that process digital personal data, including customer and employee... | VENDOR-PARTLY (see note) |
| 46 | ch07-data-protection-under-dpdp.md | Commencement dates, the scope of obligations for your business, and any exemption that applies must be confirmed from the official Gazette notifications and wit... | VENDOR-PARTLY (see note) |
| 47 | ch07-data-protection-under-dpdp.md | Practically, a small business processes personal data when it keeps a customer list, takes orders with names and addresses, records staff details, or runs a Wha... | VENDOR-PARTLY (see note) |
| 48 | ch07-data-protection-under-dpdp.md | - **Consent or other lawful basis:** the Act sets out the grounds on which personal data may be processed. | VENDOR-PARTLY (see note) |
| 49 | ch07-data-protection-under-dpdp.md | **List your personal data:** every place names, phone numbers, addresses or identity details are kept (order sheet, WhatsApp groups, payroll, CCTV, the website)... | VENDOR-PARTLY (see note) |
| 50 | ch07-data-protection-under-dpdp.md | The owner asked a lawyer to confirm the notice wording before it was published.* | VENDOR-PARTLY (see note) |
| 51 | ch07-data-protection-under-dpdp.md | - [ ] A request channel and a breach response exist, with the wording checked by a lawyer. | VENDOR-PARTLY (see note) |
| 52 | ch07-data-protection-under-dpdp.md | - **Treating a WhatsApp group as outside the rules.** Check with your adviser. | VENDOR-PARTLY (see note) |
| 53 | ch09-schemes-finance-and-advice.md | **Ask your accountant** whether the scheme affects your tax or accounts. | VENDOR-PARTLY (see note) |
| 54 | ch09-schemes-finance-and-advice.md | List: eligibility conditions, documents required, all costs and fees, deadlines, and any statement that needs a lawyer's or accountant's check. | VENDOR-PARTLY (see note) |
| 55 | ch10-the-90-day-rollout.md | - Confirm with your accountant the document routine, GST-related fields and reconciliation approach (Chapters 3 and 4). | VENDOR-PARTLY (see note) |
| 56 | ch10-the-90-day-rollout.md | After 90 days, its own records showed fewer price disputes and a shorter time per quote. | UNVERIFIED |
| 57 | ch10-the-90-day-rollout.md | The owner kept the pilot, extended it to WhatsApp enquiries, and chose the next process, reconciling UPI payments, with a named owner and a monthly check.* | VENDOR-PARTLY (see note) |
