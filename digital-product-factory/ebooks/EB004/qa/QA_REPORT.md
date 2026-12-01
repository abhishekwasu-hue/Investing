# EB004 QA report — AI Marketing Playbook (Edition 1.0, pending human editorial review)
Date: 2026-11-28. Status: build complete; NOT approved for sale.

| Test | Method | Result |
|---|---|---|
| Measurement worksheet formulas | openpyxl build; LibreOffice recalculation (qa/recalc) | PASS. Hand-checked: weeks 1–4 average visits 402.5, enquiries 20.25, accepted quotes 3; weeks 5–8 visits 445; total average visits 423.75. |
| Statistics | Source check | PASS by design. No market statistics in the book. Competitor prices are snippet observations in research/COMPETITOR_SCAN.md. |
| Examples | Read-through | Every example labelled hypothetical; names marked fictional. |
| PDF build, orphans, text scan | Rendered PDF checks | Built; orphan and text checks run (see build output). |
| Prompts on live tools | Not possible here | NOT TESTED. All prompts marked untested. |
| Platform rules and advertising policy | Not checked against live platform documentation | Book states to check current platform documentation before any campaign. Not verified in this checkpoint. |
| EPUB | Built by pandoc | Not validated with epubcheck. |

## Open items
1. Human editorial review (owner decision: after all ten books).
2. Selling price pending India and Global pricing research.
3. Platform and advertising rules: general guidance only; needs verification before any campaign.
4. Live tests of prompts.
