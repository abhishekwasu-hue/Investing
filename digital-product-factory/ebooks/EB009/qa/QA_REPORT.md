# EB009 QA report — AI Business Automation Without Coding (Edition 1.0, pending human editorial review)
Date: 2026-11-28. Status: build complete; NOT approved for sale.

| Test | Method | Result |
|---|---|---|
| Cost calculator | openpyxl; LibreOffice recalculation (qa/recalc) | PASS. Monthly units 1,760 = 20 × 22 × 4 (hand-checked). Example plan inputs are labelled EXAMPLE VALUE, not prices. |
| Test-log summary | Recalculated | PASS. Enquiry intake: 166+9+3+2 = 180 runs; failure 1.1%; exception 5.0%. Availability: 101+14+2+3 = 120; failure 2.5%; exception 11.7%. Outcome check YES. |
| Platform prices and features | NOT verified against vendor pages | EXCLUDED from the book. Blog-sourced prices and the "$10,000 a year" claim were not used. The book is platform-neutral and tells the owner to read vendor pages. |
| Statistics | Source check | PASS by exclusion. No market statistics. |
| Build | Pipeline run | PASS: book 29 pp (5,813 words); bonus pack 5 pp; sample 7 pp; no "undefined" text. |
| Live automations and AI steps | Not possible here | NOT TESTED. No automation was built or run in this environment. |
| Prompts on live tools | Not possible here | NOT TESTED. |
| Security and data protection | General guidance only | Not verified for any platform or jurisdiction. |
| EPUB | Built by pandoc | Not validated with epubcheck. |

## Open items
1. Build and run at least one real automation with the matrix (Chapter 6) before the book claims any tested workflow.
2. Human editorial review (owner decision: after all ten books).
3. Selling price pending India and Global pricing research.
4. Security and data-protection review of the credentials and data guidance.
