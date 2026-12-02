# EB010 AI Implementation Guide for Indian MSMEs: AI page and claim review

- Date: 2 December 2026
- Method: the PDF was first rebuilt with today's shared builder (119 → 120 pages) so that the review covers the current output. Then `pdftoppm -r 75` was run on `ebooks/EB010/v2/final/EB010_V2_Premium_Ebook.pdf`, pages were joined two per image side by side, and every image was read at full size. **Pages viewed: 120 of 120** (both covers included). Text checks were cross-checked against `manuscript/*.md`, `book.json` and `chapter_extras.json`. After the fixes, every changed page was viewed again after each rebuild: 34 pages after the second build, and the 10 pages that a pixel comparison flagged after the final build.
- EPUB table check: `v2/final/EB010_V2_Ebook.epub` holds 27 `<table>` elements, which matches the 27 pipe tables in the manuscript. No raw `|---` text appears. No change was needed.
- Scope of edits: `ebooks/EB010/manuscript/*.md`, `ebooks/EB010/book.json`, `ebooks/EB010/qa/claim_verification.json`. No shared tool and no other book was edited. The AI tax and legal review changes were kept. The contents page is not reported because the shared builder was fixed today. Nothing was committed by this review.

## 1. Page findings and fixes

Page numbers are the printed page numbers from the first render (PDF page = printed page + 1).

| Page | Issue | Fix applied (file: change) |
|---|---|---|
| 2 | About text named other books by internal code ("see EB001", "EB003 or EB005"), which a reader cannot resolve | book.json: now uses the full titles *AI for Small Business Owners*, *100 Practical AI Workflows for Business* and *AI-Powered Sales & Customer Service* |
| 2–3 | Contradiction: About said "Part IV (Chapters 11–22)", but Chapter 10 also carries the Part IV tag (chapter_extras.json) | book.json: "Part IV starts with the 90-day rollout (Chapter 10); Chapters 11–22 then extend the plan to …" |
| 7 | The garment unit's scores were used ("The garment-finishing unit's first scores…") before the unit was introduced in "A hypothetical example" below them | ch01: "The garment-finishing unit described at the end of this chapter first scored: …" |
| 11 | Heading "A language plan, filled in" and its lead-in line were stranded at the page bottom, with the table on p.12 | ch02: the label now follows the table ("*Hypothetical example.* The table above is a spice trader's plan …"), so the heading now opens the table on the same page |
| 20, 21 | Internal code "EB006" used three times ("method from EB006", "same as in EB006", "as in EB006, Chapter 4") | ch04: replaced with *AI for Accounting & Business Finance* (Chapter 4). Checked that its Chapter 4 is "Bank Reconciliation" and covers matching by amount and date window |
| 31 | Product file name in the text: "the worksheet in this package (EB010_rupee_cost_worksheet.xlsx)" | ch06: "the rupee cost worksheet supplied with this book (Appendix A shows how it works)" |
| 38 | Heading "A personal data list, filled in" stranded at the page bottom; table on p.39 | ch07: label moved after the table, as for ch02 |
| 44 | Heading "A training plan across shifts" stranded at the page bottom; table on p.45 | ch08: label moved after the table, as for ch02 |
| 47 | Production language: "no scheme was verified in this production run" | ch09: "because scheme terms change often and none could be confirmed on an official source when this edition was prepared" |
| 51 | "This final chapter…", but twelve chapters follow Chapter 10 | ch10: "This chapter…" |
| 65 | Internal code "EB007 covers stock control for retail in depth" | ch13: *AI Automation for Retail Businesses*. Checked that it has a stock-control chapter (Chapter 5, Stock Counts and Shrinkage) |
| 84 | Heading "If fraud happens" and the line "Act quickly:" stranded at the page bottom; list on p.85 | ch17: heading is now "If fraud happens, act quickly" and the list follows directly. It now starts on the same page |
| 110 | File path and production language: "file templates/EB010_rupee_cost_worksheet.xlsx"; "(IF confirmed on Google's function list; MAX and COUNT not confirmed there in this review)" | ap-A: the tool line names the worksheet supplied with the book. Functions line: MAX, IF and COUNT appear on both Google's and Microsoft's function lists (checked today; reference 9 added) |
| 110 | "the package's worksheets folder" | ap-A step 2: "the rupee cost worksheet supplied with this book (in the worksheets folder of the download)" |
| 112 | Production language: "LibreOffice headless", "no model was accessed in this environment", "no vendor's data or training setting was verified for this book, because the vendor help page checked could not be read", "verified in this review", "static specification", "Team and Enterprise data terms … were not verified" | ap-A steps 7, 8 and 10 rewritten as reader notes. The limits stay honest: recalculated in LibreOffice only, not run in Excel or Google Sheets; the reply prompt is untested; the book states no vendor price, tax rate, plan limit or data setting |
| 116 | Production language: "could not be read in this production run (HTTP 403)". The note "Accessed 28 November 2026 unless stated" is wrong for references 4–8, which were read on 2 December | references: "Sources were accessed between 28 November and 2 December 2026. Published survey figures on AI adoption by Indian MSMEs are not used in this book, because their primary sources could not be opened and checked." |
| 5, 20, 25, 56, 74, 78, 92 | Unsourced generalisations or rankings in chapter openings: "much of the work happens by …", "Many Indian small businesses receive payments …", "are how many Indian MSMEs win and keep customers", "Many Indian MSMEs know their customers well …", "loses that customer and others", "let a small Indian business reach customers cheaply", "For most Indian MSMEs … the most important outside adviser". Also "WhatsApp is a working channel for many businesses" (p.11) | ch01, ch02, ch04, ch05, ch11, ch15, ch16, ch19: reworded as hedged or conditional statements ("may", "can", "If your business …"). "Cheaply" and the ranking were removed. The meaning and length are unchanged (see the QUALIFIED rows) |
| 43, 44 (after the fix) | Part of p.44 is blank because the prompt box cannot split | No change: the box is kept whole by the shared theme. This is not a stranded heading |
| 22, 92 | One table row carried to the next page with a repeated header | No change: the tables are too tall to keep together |
| 3 | Copyright line without a rights holder | Not changed: this is the owner's open imprint decision (LEG-23) |

All other pages were checked and showed no typo, broken character, cut-off text, overflow or contrast problem. All cross-references between chapters were checked against the chapter contents and are correct. The prompt label "COPY-READY PROMPT — UNTESTED IN THIS ENVIRONMENT" is the intentional standard label and was kept.

Worked figures were rechecked and are unchanged: ch01 scores 7 and 9; baseline 85 × 8 = 680; ch02 46/5 corrections; ch03 tracker 251 and 24,500 + 2,205 + 2,205 = 28,910; ch04 matching (P2 short by 500) and reconciliation 1,20,200 = 1,20,200; ch05 80% / 37.5% / 30%; ch06 1,445.50, 1,652.00, 1,888.00, break-even about 767 units, trial 32 / 17 / 4; ch08 23.3% and 8.1%; ch09 2,80,800 and 40,800; ch10 680 − 368 = 312, 4.7% and 1.1%; ch11 612 − 47 + 2 = 567; ch12 84,000 / 83,500 / 83,000; ch13 130 vs 124 and 280; ch14 ageing totals 70,000 and 45,500; ch15 2.8 and 88.9%; ch20 10.4 × 150 = 1,560, 114.50, 65% and 38.9%. No figure was changed, so `qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md` was not updated.

## 2. Claim summary (`ebooks/EB010/qa/claim_verification.json`)

The register has 107 rows marked UNVERIFIED (27) or VENDOR-PARTLY (80). All 107 are covered, and every "match" was checked by script as a 25–80 character substring of the current manuscript.

| Status | Rows |
|---|---|
| VERIFIED | 22 |
| QUALIFIED | 16 (10 of them rewritten in this review) |
| METHOD | 53 |
| HYPOTHETICAL | 16 |

Sources:
- Read today by this review (2 December 2026):
  - https://support.google.com/docs/table/25273 (MAX, COUNT, IF listed)
  - https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188 (MAX, COUNT, IF listed)
  - https://www.trai.gov.in/release-publication/regulations/amendments-page/7617 (Telecom Commercial Communications Customer Preference Regulations, 2018, with amendments to 4 Nov 2026)
  - https://trai.gov.in/telecom/consumer-initiatives/unsolicited-commercial-communication (SMS-header and voice items under those Regulations)
- Reused from `ebooks/EB010/research/SOURCE_REGISTER.md` (I5–I21) and the 2 December 2026 tax and legal specialist reviews, all read on 2 December 2026:
  - DPDP Act 2023 (MeitY copy of the Gazette text) and DPDP Rules 2025, G.S.R. 846(E), with the PIB explainer
  - MSMED Act 2006 (Gazette copy)
  - CERT-In Directions of 28 April 2022 and the CERT-In FAQs
  - NPCI BHIM-UPI Guidelines
  - CGST Act and Rules (CBIC consolidated copies)
  - Notification 10/2017-Integrated Tax (Rate)
  - Income-tax e-filing FAQ on Form 26AS
- Points still resting on secondary sources (income-tax cash limits, the income-tax effect of paying MSE suppliers late, the Udyam route, employment law) are QUALIFIED. They state no figure and send the reader to the accountant, lawyer or adviser.

## 3. Rebuilt page count

`python3 tools/build_business_book.py ebooks/EB010 pdf` was run after the fixes. The PDF has **121 rendered pages**: 120 with today's builder before the fixes, and 119 in the last recorded ledger. No substantive content was removed. The extra page comes from the longer About text and the moved table labels. Page ledger, page audit and the manifest/zip tools were not run, as instructed.

## 4. Open items

- **EPUB, DOCX and ZIP:** only the PDF (and with it the sample preview) was rebuilt. The coordinator's full build has to regenerate the EPUB, DOCX and package so that they carry today's manuscript changes.
- **Copyright rights holder:** owner decision (LEG-23), unchanged.
- **References:** the book also relies on several sources that are verified in the source register but do not appear in the printed reference list: the E-Commerce Rules 2020, the CCPA guidelines, the ASCI Code, the WhatsApp Business Messaging Policy and the RBI Key Facts Statement circular. Adding them is suggested only; it was not done, because it was not requested.
- **TRAI regulations:** the regulation text itself was not read. Only their existence and their coverage of SMS and voice were confirmed from official TRAI pages. The book states no rule from them.
- **DPDP:** the commencement notification for the Act's own sections was not read at primary level. The book already sends the reader to the Gazette.
