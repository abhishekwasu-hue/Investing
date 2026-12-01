# EB010 QA report — AI Implementation Guide for Indian MSMEs (Edition 1.0, pending human editorial review and legal/tax review)
Date: 2026-11-28. Status: build complete; NOT approved for sale. Requires review by a qualified lawyer (DPDP wording) and accountant (GST wording) before publication.

| Test | Method | Result |
|---|---|---|
| Rupee cost worksheet | openpyxl; LibreOffice recalculation (qa/recalc) | PASS. Extra units 150; subscription with tax 1,180; extra cost with tax 265.50; total 1,445.50 (hand-checked). Inputs are labelled EXAMPLE VALUE, not prices. |
| CII–ISB and OECD statistics | Primary pages returned HTTP 403 | EXCLUDED. No India MSME adoption statistic is used. |
| DPDP commencement dates and small-business exemption | PIB PDF: text extraction of the locally saved copy did not contain commencement dates or any exemption wording (short text, ~13k characters) | NOT VERIFIED. Dates and exemption statements are NOT in the book; the book directs the owner to the Gazette and to a lawyer. |
| GST rates, thresholds, e-invoicing | Not verified | No rates or thresholds stated. Routine described; accountant confirmation required. |
| Schemes and credit offers | Not verified | No scheme named or recommended. Method only. |
| Competitor pricing (India INR) | Search snippets only | Recorded in research/COMPETITOR_SCAN.md. Selling price PENDING per owner decision. Kindle INR price not found. |
| Build | Pipeline run | PASS: book, bonus, sample built; text scan run (see build). |
| Prompts on live tools | Not possible here | NOT TESTED. Translation prompts in particular require native-language review. |
| Language quality of translated text | Not checked | The book asks for qualified review; no translated text is published in the book. |
| EPUB | Built by pandoc | Not validated with epubcheck. |

## Open items
1. Lawyer review of the DPDP chapter (Chapter 7) against the Gazette before publication.
2. Accountant review of the GST-related chapter (Chapter 3) and UPI/reconciliation chapter (Chapter 4).
3. Verification of any scheme named in a later edition, from official sources.
4. Selling price pending independent India research (owner decision). Kindle INR price not found.
5. Human editorial review (owner decision: after all ten books).
