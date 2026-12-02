# AI page and claim review — EB003 (100 Practical AI Workflows for Business)

- Date: 2 Dec 2026
- Method: `pdftoppm -r 75` on `ebooks/EB003/v2/final/EB003_V2_Premium_Ebook.pdf`; pages combined two at a time side by side (PIL), every combined image read at full size. Pages viewed: **113 of 113** (no sampling). After the fixes, every page whose pixels changed in the rebuilt PDF (26 pages) was viewed again.
- EPUB check: the only PDF table (chain card, Chapter 11) was checked in the existing EPUB XHTML (`EPUB/text/ch003.xhtml`): 8 rows, 2 columns, all cells in order. No change needed.

## Page findings

Page numbers are the printed footer numbers (the front cover has no number; the PDF page is the printed number + 1).

| Page | Issue | Fix applied (file: description) |
|---|---|---|
| Front cover | Subtitle "Tested Recipes ..." contradicts p2 "Prompts in this edition have **not** been run against live AI services" and every "UNTESTED" label | `book.json`: subtitle changed to "Step-by-Step Recipes for Admin, Sales, ..." (owner to approve the wording); covers regenerated |
| Back cover | "Eleven chapters: ten business functions plus ten end-to-end workflow chains" reads as 20 items | `book.json` cover_bullets: "ten business functions, plus a chapter of ten end-to-end workflow chains" |
| 3–4 | "administrative errors often reach a client ..." is an unsupported frequency claim (register row 7) | `ch01-admin-and-office.md`: "an administrative error can reach ... before anyone notices it" |
| 39 | Ch 5 intro: professional judgement "marked for review" without saying by whom (style rule: finance/tax to a qualified professional) | `ch05-finance.md`: "... marked for review by a qualified accountant or adviser" |
| 47 | Ch 5 practical assignment says "three-way match", but workflow 41 is a two-way invoice-to-purchase-order match | `chapter_extras.json`: "Run the invoice-to-purchase-order match (workflow 41) on ten synthetic invoice lines ..." |
| 62 | Workflow 66 prompt hard-codes "count Monday to Friday only"; working weeks differ by business | `ch07-team-and-hr.md`: "count only these working days: [list your working days]" |
| 69 | Workflow 75 check: "percentages sum to the total" (they sum to 100%) | `ch08-data-and-reporting.md`: "percentages sum to 100%, allowing for rounding" |
| 82 | Ch 10 intro "This chapter ends the workflow set", yet Chapter 11 follows | `ch10-strategy-and-planning.md`: "This chapter completes the hundred workflows; Chapter 11 then joins them into chains." |
| 89 | Workflow 99 sends legal and tax questions to "a researcher" only | `ch10-strategy-and-planning.md`: "... send every legal and tax question to a qualified professional." |
| 97 | Chain 6 hand-off "(restock, repair, write off)" disagrees with workflow 59 categories RESALE / REPAIR / DISPOSE | `ch11-workflow-chains.md`: "(resale, repair, dispose)" |
| 107 | Tutorial calls the no-show enquiry "the escalation test", but step 6 and the expected output say it must NOT escalate (contradiction) | `ap-A-tutorial.md`: "Second synthetic enquiry for the policy-answered test" |
| 107 | Vendor quote date | `ap-A-tutorial.md`: page re-read today; "read 2 Dec 2026" |
| 108 | Production language: "NOT RUN. No model was accessed in this environment and no credential was requested ... static specification" | `ap-A-tutorial.md`: "Not run for this edition. This prompt has not been run against a live AI service, so no actual output is shown. The expected results above are the checks to perform when you run it yourself." |
| 109 | Production language: "Specialist review of client-facing policy wording has not been done." | `ap-A-tutorial.md`: "The policy wording in this tutorial is invented; have your own client-facing policy wording reviewed by a qualified professional before you use it." |
| 110 | References: internal file path "research/COMPETITOR_SCAN.md" and a dangling "Accessed 28 November 2026" with no source named | `references-glossary.md`: path sentence removed; now names the one source quoted (OpenAI ChatGPT Business overview, read 2 Dec 2026, Appendix A) |

Checked with no issue: all 100 workflow numbers in sequence; cross-references to EB001 Ch 8 (customer service), Ch 9 (finance), Ch 10 (operations), Ch 12 (automation), EB004 (marketing), EB006 (bookkeeping); Chapter 9 workflow 87/89/90 and workflow 94 references in Chapter 11; chain step numbers vs workflow titles; Part labels I–IV; labelled hypothetical example and case studies; prompt label "Copy-ready prompt — untested in this environment" (kept as intended).

## Claim summary

File: `ebooks/EB003/qa/claim_verification.json` (25 entries: all 13 VENDOR-PARTLY and 10 UNVERIFIED register rows, plus row 14 and the tutorial vendor quote).

| Status | Count |
|---|---|
| VERIFIED | 1 |
| QUALIFIED | 1 |
| METHOD | 20 |
| HYPOTHETICAL | 3 |

Source used: https://help.openai.com/en/articles/8792828-chatgpt-business-overview, accessed 2 Dec 2026 — the sentence "OpenAI won't train on your workspace's data." is present verbatim; the page names no data setting (matches the book). No price, statistic or model name was added.

Arithmetic: no figure was changed; EB003 has no WORKED_ARITHMETIC_CHECK file, and none was needed.

## Rebuilt page count

`python3 tools/build_business_book.py ebooks/EB003 covers` (to carry the new subtitle/bullet onto the covers inside the PDF), then `... pdf`. Rendered PDF: **113 pages** (unchanged from before; covers, contents, references and glossary included). No substantive content was removed.

## Open items (not fixable inside EB003's own files)

1. **Contents list omits Chapters 1–11** (p1 shows only About, Copyright, appendices, References, Glossary). The same happens in EB002 and EB005. Cause: chapter headings are wrapped in fenced divs by `tools/build_business_book.py`, and pandoc `--toc` skips them. Shared-tool fix for the coordinator.
2. **Copyright page "Publishing imprint: pending owner decision."** is production language, hard-coded in `tools/build_business_book.py` `front_md()`. Needs the owner's imprint or removal in the shared tool.
3. **p2 "Record your own results on the test-tracking sheet supplied with the book"** (shared front matter): the EB003 package lists no test-tracking sheet (the workbook holds the budget-variance sheet only). Coordinator to add the sheet or change the shared sentence.
4. **Prompt Library companion file** (`EB003_V2_Prompt_Library.md`) carries "in this environment" and source file names (e.g. "source: ch01-admin-and-office.md"); it is generated by the shared tools.
5. Layout (shared CSS, low priority): prompt boxes that do not fit move whole to the next page, leaving part-empty pages (e.g. pp 6–10, 41–42); workflow 58 heading plus one line sits at the foot of p53. Not changed, to avoid editing shared tools.
6. EPUB, DOCX and the package zip were not rebuilt (brief: PDF only). The PDF step also rewrote `EB003_V2_Manuscript.md` and `EB003_V2_Sample_Preview.pdf`, and the covers step regenerated the two cover PNGs in `v2/final/`. Coordinator to rebuild the rest.
7. Owner decision: approve the new subtitle wording ("Step-by-Step Recipes ...").
