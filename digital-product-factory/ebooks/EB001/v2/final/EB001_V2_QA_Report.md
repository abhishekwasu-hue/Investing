# EB001 V2.0 — QA Report (28 November 2026)

Status: **build complete; NOT approved for publication or sale.** Human editorial review, live AI prompt tests and a mobile device review remain open.

## Automated and direct tests
| # | Test | Method | Result |
|---|---|---|---|
| Q1 | EPUB validation | EPUBCheck 5.4.0 (jar from the official wheel), run with Java | PASS: 0 fatals, 0 errors, 0 warnings (EPUB 3.4 rules) |
| Q2 | EPUB V1 baseline | Same tool, V1 file | PASS: 0 errors (for comparison) |
| Q3 | DOCX opens | LibreOffice converted DOCX to PDF | PASS: 56 pages rendered |
| Q4 | PDF text check | pypdf: "undefined" in extracted text | PASS: not found |
| Q5 | Orphaned headings / labels | Heuristic on the last text lines of each page | PASS: 0 found after fixes |
| Q6 | Full-page visual review | All 90 pages rendered; viewed as ten contact sheets (nine pages each) at thumbnail resolution | PASS at thumbnail level. Not every page was viewed at full size. |
| Q7 | Layout defects found and fixed | Chapter tag was printed on the copyright page | FIXED: tag moved below the chapter heading |
| Q8 | Figure anchors | Checked each chapter's anchor heading | FIXED: chapter 15 anchor corrected |
| Q9 | Diagrams well-formed | XML parse of all 12 SVG files | PASS |
| Q10 | Diagram readability | Rendered three diagrams at full size | PASS for those three; the other nine were inspected only within the contact sheets |
| Q11 | Workbook formulas | LibreOffice recalculation; values checked by hand | PASS after FIX: planner progress cell referred to itself and showed an error; corrected |
| Q12 | Workbook: ROI, cash flow, sales, tool comparison, scorecard, calendar | Recalculated and checked by hand | PASS |
| Q13 | Companion PDFs | Built, text-checked | PASS: prompt library 11 pp, workbook 8 pp, planner 4 pp, sample 15 pp; no "undefined" |
| Q14 | ZIP integrity | zipfile.testzip | PASS: no bad entries; 26 entries |
| Q15 | Prompt tests against an AI model | No working model endpoint: the Hugging Face router returned a credential error (401, "Invalid username or password"); no ChatGPT, Claude or Gemini access here | NOT RUN. All prompts are labelled untested. |
| Q16 | Tool features verified | Official help/privacy pages read (see Research Report) | PARTIAL, as stated in the report |
| Q17 | Phone and tablet readability | No device available | NOT RUN. The PDF is A5 with reflowable text in the EPUB. |
| Q18 | Cover review on a phone | No device | NOT RUN |
| Q19 | Commercial-use rights for images | All images are original SVG diagrams and charts made here; cover made from shapes and text; no third-party photos, icons or fonts | PASS by inspection (source record: this report) |
| Q20 | Genuine screenshots | None included. No software was accessible to capture screenshots. No simulated screenshots are presented. | NOT APPLICABLE; stated in Appendix A |
| Q21 | Author and imprint | Not printed; recorded as an owner decision | PASS |

## Open defects and limitations (recorded, not hidden)
1. **Live prompt tests** — not possible in this environment (see Q15).
2. **Human editorial review** — required before any sale.
3. **Layout cosmetics** — some "Practical assignment" boxes sit alone at the top of a page, and some chapter 5 table columns are narrow. Not fixed in this pass.
4. **Content depth** — chapters received objectives, takeaways, assignments, colour boxes and figures. The core text was not rewritten chapter by chapter, so depth improvements are structural rather than a full rewrite.
5. **Vendor pages** — Claude Team/Enterprise and Gemini workspace defaults are not stated; the book says to check them.
6. **Price** — not set. Kindle INR price not found.
7. **Google Sheets ROUNDUP and SUMIF** — not verified verbatim on Google's page.
