# EB005 — AI page and claim review

**Date:** 2 December 2026
**Book:** EB005, *AI-Powered Sales & Customer Service*
**Method:** every page of `ebooks/EB005/v2/final/EB005_V2_Premium_Ebook.pdf` rendered with pdftoppm at 75 dpi, combined two pages side by side with PIL (no further shrinking), and each combined image read. Pages viewed: **105 of 105** (original build). After the fixes, the rebuilt PDF (107 pages) was rendered again the same way. Every page that changed, or moved because of reflow, was viewed again (all 107 of 107 rebuilt pages checked: unchanged pages matched the reviewed render pixel for pixel, footer excluded). Manuscript text was read alongside for wording, cross-references and figures.

## 1. Page findings and fixes

Page numbers refer to the original 105-page PDF (file page / printed footer = file − 1).

| Page (file) | Issue | Fix applied (file: change) |
|---|---|---|
| 2 | About text used internal catalogue codes "EB001" and "EB003", which mean nothing to a reader | `book.json`: replaced with the companion titles *AI for Small Business Owners* and *100 Practical AI Workflows for Business* |
| 2 | Contents listed only front and back matter, no chapters | Not in EB005 files (shared build tool). Fixed in the shared tool by someone else between my builds; the final PDF lists Chapters 1–17 |
| 3 | "Publishing imprint: pending owner decision." printed in the copyright block (production language) | Not in EB005 files (shared build tool). Gone in the final build (the tool now prints "Author: Sharayu Gaigole.") |
| 6 | Table cell broke the word "acknowledgeme / nts" | `ch01`: "Sends acknowledgements" → "Sends receipt replies" |
| 15–16 | Repeated sentence: "Once a quarter, compare…" appeared in two neighbouring sections | `ch03`: second section reworded to introduce the worked example |
| 23 | The thirty-minute call agenda used section names that did not match the five-part discovery guide | `ch04`: agenda renamed Opening (context), Need, Constraints and timing, Decision, Fit (added), Next step; the intro now explains the added fit check |
| 23–24 | The "Objection answers, written once" section repeated the earlier objection-library section; the filled proposal outline did not follow the six-part structure the chapter teaches | `ch04`: heading changed to "An objection library, filled in", with the intro linking it to the three-column method; proposal outline rewritten in the six parts (situation, what we will do, timeline, price, terms, next step), with the same content |
| 28–29 | Contradiction: "Hold a fifteen-minute review" against a 30-minute agenda (5+10+5+5+5) | `ch05`: changed to thirty minutes, with a pointer to the agenda |
| 31–34 | Tiers are set in working days, but the tracker uses 24 h and 72 h, with no explanation | `ch06`: added an explanation that the tracker uses elapsed hours as a simplification, and that standards should be entered in the same unit as the clock rule |
| 44–45 | The dental and online-shop examples printed as run-on text with " - " separators (a list missing its blank line) | `ch08`: blank line added; the examples now render as bullet lists |
| 44 | "Hand-over quality" overlapped the later hand-over note section | `ch08`: cross-reference to that section added |
| 55 | Phase 3 exit check asked for "twenty real questions", against the book's own synthetic-data rule (Ch 8) and "ten boundary cases" in the plan table | `ch10`: twenty test questions (synthetic or with names removed), ten of them boundary cases; added a rule for teams with no assistant |
| 56–57 | The plan table ran in weeks 1–8 (56 days), with phase boundaries that did not match the stated day ranges (1–15, 16–30, 31–45, 46–60); it also said "first twenty approved answers" where Phase 2 says ten; the word "acknowledgements" broke in a cell | `ch10`: table regrouped by the four phase day ranges, with the same tasks and the same 38-hour total (14+10+10+4); ten approved answers; "receipt-reply templates"; column widths set so that headers do not break; arithmetic record updated |
| 61 | "EB004 Chapter 12" (internal code) | `ch11`: changed to the companion book *AI Marketing Playbook*, Chapter 12, with the arithmetic shown (40 ÷ 30 ≈ 1.33) |
| 70 | First check-in timing: "two weeks after setup" (checklist) against "two to four weeks after the start" | `ch13`: "About two weeks after setup … and no later than four weeks after the start" |
| 70 | Data-access entitlement with no professional-advice pointer | `ch13`: added a line to check the data-protection rules and take professional advice |
| 71 | "EB004 Chapter 15" | `ch13`: companion title |
| 73 | "Each chapter … introduces one or two measures" (not true of every chapter) | `ch14`: "Most chapters" |
| 74 | "EB004 Chapter 7" | `ch14`: companion title |
| 86 | Unsupported ranking: phone promises are "the most common cause" of promise-not-kept complaints | `ch16`: "exactly the kind of gap behind…" |
| 87 | "Many customers prefer messaging apps" (unsupported) | `ch16`: "Some customers…" |
| 90 | "often the people most likely to buy again" (unsupported) | `ch17`: reworded to "already know you and your work, so a recommendation that fits is easy for them to judge" |
| 92 | Legal point on selling practices with no professional-advice pointer | `ch17`: "take professional advice if you are unsure" added |
| 94 | "They cost more trust than they win in sales" (unsupported comparison) | `ch17`: "They damage the trust that account care builds." |
| 96 | Wrong path for the workbook: "templates/…" (the package holds it under worksheets/) | `ap-A`: "file EB005_service_response_tracker.xlsx (in the package's worksheets folder)" |
| 96–98 | Production language: "in this review", "Actual local test: LibreOffice headless recalculation", the internal file path "ebooks/business_workbook_fixture_results_…md", "Before this correction" | `ap-A`: rewritten as reader notes: function names checked on Google's list; the publisher recalculated the workbook in LibreOffice Calc on 29 November 2026 (not in Excel or Google Sheets); "Without a blank guard…"; the limitation is kept and made clearer |
| 97 | Array-formula entry instruction did not match current Excel | `ap-A`: Microsoft 365 uses Enter, older Excel uses Ctrl+Shift+Enter, and in Google Sheets Ctrl+Shift+Enter adds ARRAYFORMULA (all from vendor pages); still marked untested |
| 104 | References: the internal file path "research/COMPETITOR_SCAN.md" and an undefined "Accessed 28 November 2026" | `references-glossary.md`: replaced with the three vendor pages actually checked (accessed 2 December 2026); the advice to check local rules is kept |

Checked with no change needed: all 25 tables render as tables in the HTML and in the existing EPUB (25 `<table>` elements in each); scored-enquiry totals, pipeline percentages, tracker medians and the dashboard "three lines outside target" all agree with their tables; the standard prompt label is kept as intended.

Layout points seen and accepted (pre-existing break behaviour of the shared stylesheet; no text fix available without padding or cutting):
- Some tables split across pages with the header repeated: the Ch 3 score-band table, the Ch 5 pipeline table (header and one row at a page foot) and the Ch 8 test table.
- Some pages end early because the following prompt box or chapter opening is kept whole (for example printed pp. 21, 37, 50–51).

## 2. Claim verification (`ebooks/EB005/qa/claim_verification.json`)

All 16 register rows marked UNVERIFIED (10) or VENDOR-PARTLY (6) are covered, plus the 4 register rows already marked HYPOTHETICAL, and 4 unsupported claims found during the page review (24 entries in all).

| Status | Count |
|---|---|
| VERIFIED | 3 |
| QUALIFIED | 5 |
| METHOD | 8 |
| HYPOTHETICAL | 8 |

Sources used (all accessed 2 December 2026):
- Google Sheets function list: https://support.google.com/docs/table/25273 (IF, OR, COUNT, COUNTIF, MEDIAN, SUMPRODUCT and ARRAYFORMULA are listed)
- Google ARRAYFORMULA help: https://support.google.com/docs/answer/3093275 (Ctrl+Shift+Enter adds ARRAYFORMULA)
- Microsoft, Guidelines and examples of array formulas: https://support.microsoft.com/en-us/office/guidelines-and-examples-of-array-formulas-7d94a64e-3ff3-4686-9372-ecfd5caa57c7 (legacy Ctrl+Shift+Enter; dynamic arrays confirmed with Enter)

No prices, statistics or model names were added.

## 3. Arithmetic

`ebooks/EB005/qa/WORKED_ARITHMETIC_CHECK_2026-12-01.md` updated:
- the Ch 10 plan, regrouped by phase, still totals 38 hours (14+10+10+4), an average of 4.43 a week over 60 days;
- the Ch 11 margin arithmetic: 0.40 ÷ 0.30 = 1.333.

All current rows pass.

## 4. Rebuilt page count

`python3 tools/build_business_book.py ebooks/EB005 pdf` was run after the fixes. Two further pdf-only rebuilds followed, to fix a front-matter orphan line and the ch10 table column widths found during the visual check.

**Rendered PDF: 107 pages** (was 105).

Substantive-page check (my own reading, not the ledger tool):
- Printed pp. 4–103 (file pp. 5–104) are chapter and appendix pages, which is 100 pages.
- File p. 105 holds the end of case B5 and the References. File p. 106 is the Glossary and p. 107 the back cover.
- The front matter grew from 2 to 3 pages because the contents now list the chapters.
- No substantive content was removed. Every change was a rewording or an addition.

## 5. Open items

1. **Ledger risk (for the coordinator).** The contents page now carries lines beginning "Chapter 1: …". An independent run of the ledger's rule (logic copied, tool not run) sets the chapter anchor on the contents page and counts 103 pages, including contents pages 3–4. The owner definition excludes contents, so the true figure is 100–101. Please check the ledger output by eye.
2. **Short pages for adjudication** under the ledger's rule (45–119 words): file pp. 28, 39, 79 and 93. I viewed all four: chapter openings or chapter-end boxes (mistakes, takeaways, assignment), all substantive.
3. **Other outputs are out of date.** The EPUB, DOCX, sample, prompt library and package zip were not rebuilt (the brief asked for a pdf-only rebuild). The coordinator's package tools need to regenerate them.
4. **Fixed by the shared tool, outside this review.** The contents-without-chapters problem and the "Publishing imprint: pending owner decision" line came from `tools/build_business_book.py`. Both are absent from the final build because the shared tool changed during this session. I did not edit the tool.
5. **Diagram wording.** The Visual Guides diagram says "Logged in the shared record within the hour", which is narrower than the Ch 2 routing time limits. The SVG sits outside the files this brief allows me to edit (`v2/diagrams`, `diagram_specs.json`). Left for a decision.
6. **Excel and Google Sheets untested.** The tracker formulas are tested only in LibreOffice Calc, and the book now says so plainly.
7. **Git.** Nothing committed, as instructed.
