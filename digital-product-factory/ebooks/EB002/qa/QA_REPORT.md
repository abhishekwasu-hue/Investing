# EB002 QA report — The One-Person AI Company (Edition 1.0, pending human editorial review)
Date: 2026-11-28. Status: build complete; NOT approved for sale (owner approval required).

| Test | Method | Result |
|---|---|---|
| Worksheet formulas | XLSX built with openpyxl; recalculated in LibreOffice (qa/recalc) | PASS. Billable capacity 1,012 h (46×22); required rate 39.53/h (40,000/1,012); plannable 15.4 h/week (22×0.7); cash closings 7,100 / 6,600 / 7,200 match. |
| Statistics | Source register (research/SOURCE_REGISTER.md) | PASS by exclusion. No adoption statistic is used. FreshBooks 86% (vendor survey, base unstated) and Census BTOS (page unreadable) excluded. |
| Arithmetic in chapters | Recomputed chapter 2 and chapter 7 examples | PASS (1,012 h; 40,000/1,012; 6,600 and 7,100 reconcile). |
| Hypothetical examples | Manual read of each chapter | All examples labelled hypothetical; names are marked as fictional. |
| PDF build | Pandoc → HTML → Chromium; cover pages merged | PASS: 49 pages A5 including covers. |
| Orphaned headings / prompt labels | Text heuristic on rendered PDF | Found 4 orphaned prompt labels; fixed by keep-with-next; re-checked: 0 orphans. |
| Visual inspection | pdftoppm render of body page 3 | PASS for the sampled page. Other pages: text scan only. |
| Text scan | pypdf: "undefined", "TODO" | PASS (7,037 words; none found). |
| Bonus prompt pack | Extracted from chapter files | 8 prompts, all marked untested. |
| Prompts tested on live AI | Not possible in this environment | NOT TESTED. |
| EPUB | Not re-validated in this checkpoint | Built by pandoc; epubcheck not run. |
| Cover | Generated PNG 1200×1800 | Built with the shared template; not reviewed on a phone. |

## Open items
1. Human editorial review (owner decision: after all ten books).
2. Selling price pending India and Global pricing research (none set).
3. Live testing of prompts. Marked untested.
4. EPUB validation (epubcheck) and phone-width review of cover.
5. Competitor scan for EB002 is snippet-level only (research/SOURCE_REGISTER.md).
