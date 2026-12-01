# EB003 QA report — 100 Practical AI Workflows for Business (Edition 1.0, pending human editorial review)
Date: 2026-11-28. Status: build complete; NOT approved for sale.

| Test | Method | Result |
|---|---|---|
| Structure | Count of workflows and prompts in chapter files | PASS: 100 workflows (10 chapters × 10), 100 prompts, each marked untested. |
| Budget worksheet formulas | openpyxl build; LibreOffice recalculation (qa/recalc) | PASS. Variances 40 / 0 / 60 / −60; percentages 13.3%, 0%, 24%, −33.3%; totals 1,930 budget, 1,970 actual, 2.1%. Recomputed by hand. |
| Statistics | Source check | PASS by design. The book contains no market statistics. Competitor prices are in research/COMPETITOR_SCAN.md as snippet observations only. |
| PDF build | Pandoc → HTML → Chromium; covers merged | PASS: 77 pages A5 (incl. covers). |
| Orphans | Heuristic on rendered PDF | 0 found after keep-with-next fix. |
| Text scan | pypdf: "undefined", "TODO" | PASS (12,476 words). |
| Visual inspection | Render of page 8 | PASS for the sampled page. Other pages: text scan only. |
| Bonus prompt pack | Extracted automatically from chapters | PASS: 100 prompts (27 pp), all untested. |
| Sample preview | First two chapters plus about page | PASS: 15 pp. |
| Prompts run on live AI tools | Not possible here | NOT TESTED. |
| Workflow runs | Not executed | NOT TESTED. |
| EPUB | Built by pandoc | Not validated with epubcheck. |

## Open items
1. Human editorial review (owner decision: after all ten books).
2. Selling price pending India and Global pricing research.
3. Live tests of workflows and prompts.
4. EPUB validation; phone-width review of cover.
