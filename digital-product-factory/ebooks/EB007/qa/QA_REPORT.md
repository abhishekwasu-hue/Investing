# EB007 QA report — AI Automation for Retail Businesses (Edition 1.0, pending human editorial review)
Date: 2026-11-28. Status: build complete; NOT approved for sale.

| Test | Method | Result |
|---|---|---|
| Replenishment worksheet | openpyxl; LibreOffice recalculation (qa/recalc) | Defect found: order quantity returned a fraction (9.25 units). FIXED: rounded up to whole units. Re-checked by hand: HM-101 average 12.5, lead-time demand 25, reorder point 31, position 20, order 11 (YES); HM-205 average 4.75, reorder point 17.25, position 8, order 10 (YES); HM-310 average 21.25, reorder point 31.25, position 40 (NO). |
| Count variance sheet | Recalculated and hand-checked | PASS. Variances −1, 0, −4; values −12.5, 0, −24; total −36.5; no item above the 50 threshold. |
| Statistics | Source check | PASS by exclusion. Vendor-blog figures (5–15% of revenue; two-thirds of shoppers; Zoho and Katana prices) were NOT used. |
| Competing book | Search only | Chaubard's "AI for Retail" noted in the competitor scan; no content taken from it. |
| Build | Pipeline run; outputs present | PASS: book, bonus pack, sample, EPUB, DOCX, Markdown, worksheet and manifest present. Page and text checks: see build log. |
| Platform, pricing and consumer-law statements | Not verified against vendor or official documents | General guidance only; the book asks the owner to check local rules. |
| Prompts on live tools | Not possible here | NOT TESTED. |
| EPUB | Built by pandoc | Not validated with epubcheck. |

## Open items
1. Human editorial review (owner decision: after all ten books).
2. Selling price pending India and Global pricing research.
3. Consumer-protection, marketing-consent and pricing rules need checking for each market before any automation is switched on.
4. Live tests of prompts and automations.
