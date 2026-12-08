# EB005 QA report — AI-Powered Sales & Customer Service (Edition 1.0, pending human editorial review)
Date: 2026-11-28. Status: build complete; NOT approved for sale.

| Test | Method | Result |
|---|---|---|
| Service tracker formulas | openpyxl build; LibreOffice recalculation | Found a defect: priority median returned #VALUE! (array formula not entered as array). FIXED with an array formula. Re-checked: median all 21 h (hand-checked), share within standard 87.5% (7 of 8), priority median 16 h (hand-checked: 6, 10, 22, 30). |
| Statistics | Source check | PASS by design. No market statistics in the book. |
| Examples | Read-through | Labelled hypothetical; names marked fictional. |
| PDF build and text scan | Rendered checks | Built; text scan: no "undefined" (output counts in build log). |
| Prompts on live tools | Not possible here | NOT TESTED. All prompts marked untested. |
| Disclosure and data-protection rules | Not checked against any jurisdiction | Book says to check local rules. Not verified. |
| EPUB | Built by pandoc | Not validated with epubcheck. |

## Open items
1. Human editorial review (owner decision: after all ten books).
2. Selling price pending India and Global pricing research.
3. Assistant disclosure and data-protection wording needs local legal check before any deployment.
4. Live tests of prompts.

## 2026-12-08 expansion note
Book expanded from 48 to 165 PDF pages (chapters 11-23, Appendix C, expanded chapters 1-4, 8, 10). Internal QA, not reader-facing. Static prompt check 21/21; workbook tests 113/113 (workbook unchanged); no live-tool prompt test; EPUBCheck not run. Still no human or professional review: the book states it was written with AI and not reviewed by a lawyer or other licensed professional.
