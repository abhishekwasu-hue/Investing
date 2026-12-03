# EB006 QA report — AI for Accounting & Business Finance (Edition 1.0, pending qualified accountant review and human editorial review)
Date: 2026-11-28. Status: build complete; NOT approved for sale. Requires review by a qualified accountant before publication.

| Test | Method | Result |
|---|---|---|
| Reconciliation worksheet | openpyxl; LibreOffice recalculation (qa/recalc) | PASS. Adjusted bank balance 12,050 = ledger 12,050; difference 0. |
| Receivables aging | Recalculated by hand from the 30 Nov 2026 as-of date | PASS. Days overdue 15, 41, 86, 0, 121 (hand-checked). Buckets: current 450; 1–30 days 500; 31–60 days 1,200; over 60 days 1,100; total 3,250; check cell YES. |
| Cash movement | Recalculated | PASS. Closing 10,500; 8,300; 10,600 (hand-checked). |
| Statistics | Source check | PASS by exclusion. The "29% of small businesses use AI for bookkeeping" figure (secondary blog) was NOT used. Vendor price claims were NOT used. |
| Tax and legal content | Read-through | No tax advice; tax, filing and standards questions are referred to a professional. NOT yet reviewed by a qualified accountant. |
| Build | Rebuilt after adding the missing references file | PASS: book 40 pp (5,970 words); bonus prompt pack 5 pp; sample 10 pp; no "undefined" text. An earlier build attempt failed (missing references file) and was corrected. |
| EPUB | Built by pandoc | Not validated with epubcheck. |
| Prompts on live tools | Not possible here | NOT TESTED. All prompts marked untested. |
| Vendor feature claims | Not verified | None stated as fact beyond general descriptions. |

## Open items
1. Qualified accountant review of all chapters (required before publication).
2. Human editorial review (owner decision: after all ten books).
3. Selling price pending India and Global pricing research.
4. Live tests of any AI bookkeeping feature the owner intends to use (method in Chapter 2).

## Update 2026-12-02 (history above is kept unchanged)
An AI editorial and finance-accuracy review was carried out (docs/ai-review/EB006_AI_REVIEW.md in the marketplace repo) and its text fixes F1-F14 were applied in the V2 manuscript and release files (see docs/ai-review/EB006_FIXES_APPLIED.md). This AI review is NOT a qualified accountant review and does not make the book "accountant reviewed". The statement above that a qualified accountant review is required before publication stands as history; whether to sell with the AI review in its place is the owner's separate decision. The book must not be described as professionally reviewed.

## Update 2026-12-03 (expansion; history above is kept unchanged)
The book was expanded from 49 to 160 PDF pages (152 substantive pages including appendices, 137 in the chapters alone; method in docs/ai-review/EB006_EXPANSION_REPORT.md in the marketplace repo). New chapters 3, 8, 9, 10, 13, 16, 17 and Appendices C and D were added and chapters 1, 2, 4, 5, 6, 7, 11, 12, 14 and 15 were extended; the old chapters 3-10 are now chapters 4-7, 11, 12, 14 and 15. Every number in the new worked examples is computed in ebooks/EB006/qa/eb006_expansion_calcs.py, which also checks that each generated table appears unchanged in the manuscript. Not reviewed by an accountant; no tax rates, statistics or software feature claims were added. EPUBCheck was not run.
