# EB001 QA report — AI for Small Business Owners (Edition 1.0, draft for human QA)
Date: 2026-11-28. Scope: this production run only. Status: **build complete; NOT approved for publication** (human QA, price decision and rights confirmation pending).

## Tests performed and results
| # | Test | Method | Result |
|---|---|---|---|
| T1 | Primary-source verification of statistics | Opened FRBSF brief and Bookipi report; attempted OECD and Business Standard (CII–ISB) | FRBSF: PASS (nearly 40%, qualitative). Bookipi: PASS (function shares, barrier subset, spend). OECD: FAIL — HTTP 403, figures excluded. CII–ISB: FAIL — HTTP 403, figures excluded. |
| T2 | Archived figures corrected | Compared archived numbers with primary text | Archived barrier figures (23.1/18.4/12.3) were wrong; corrected to 22.9/18.2/12.1 (subset n=280). Archived 68.9% spend claim excluded. |
| T3 | Reference URLs reachable | curl, following redirects | 200: FRBSF, Bookipi, OpenAI Help, Claude Team page. 403: Simon & Schuster, OECD (bot blocking; not verified). |
| T4 | Worksheet formulas | Built XLSX with formulas; recalculated in LibreOffice headless (qa/recalc/*.csv) | PASS. Cash-flow closings 3,800 / 3,300 / 2,700 / 3,000 match independent arithmetic. ROI: net hours 1.5, weekly value 30, monthly net 89.90 (30×4.33−40) match. |
| T5 | Arithmetic in chapters | Re-computed the chapter 9 cash-flow and chapter 14 ROI examples | PASS (3,800 / 3,300; 393 net for the 5-hour example). |
| T6 | PDF build | pandoc → HTML → Chromium PDF; merged with cover pages (pypdf) | PASS: 54 pages A5. Cover, footer page numbers, contents with chapter links (29 link annotations, 10 external URIs). |
| T7 | PDF visual inspection | pdftoppm renders of cover, contents, About page, a table page | PASS for 4 pages inspected. The other ~50 pages were NOT visually reviewed; only the text scan (T9) covers them. |
| T8 | DOCX opens | LibreOffice converted DOCX → PDF | PASS: 36 pages rendered. |
| T9 | Text scan of PDFs | pypdf text extraction; search for "undefined", "TODO", "NaN" | PASS on all three PDFs (book 11,300 words; sample 1,220; bonus 1,016). |
| T10 | EPUB structure | Zip inspection: mimetype first, container.xml, nav.xhtml, toc.ncx, OPF title/language/cover | PASS by inspection. epubcheck NOT run (not installed). Internal link check: no broken relative links. |
| T11 | Cover PNG | PIL size/mode check; visual check of back cover | Front and back: 1200×1800 RGB, PASS. Front cover visually checked; back cover checked. |
| T12 | ZIP integrity | zipfile.testzip | PASS (no bad CRC). 9 files. |
| T13 | Prompt tests against live AI tools | NOT POSSIBLE here: no access to ChatGPT, Claude, Gemini or other AI services in this environment. | **NOT TESTED.** All prompts marked "untested in this environment" in the book and bonus pack. |
| T14 | Workflow tests (automation, SOP, ROI log) | Not executed against any real tool | **NOT TESTED.** Examples are labelled hypothetical. |

## Checkpoint 3 (28 Nov 2026, later pass)
- Official pricing pages opened: OpenAI help centre and pricing page; Claude Team and pricing pages. Seat prices confirmed for both. Both state no training on business data by default. Conflicts recorded: ChatGPT minimum seats (1 on help centre vs 2 on pricing page); Claude domain capture (Team page vs pricing table); Claude Team currency not stated. Book text corrected: the "two-seat minimum" claim was removed.
- Not verified: ChatGPT pricing-page promotion (time-limited, not used); Claude pricing table truncated after "Invoicing / net terms".
- Layout fix: headings were stranded at the bottom of pages; page-break-after rule added. Orphan check on the rebuilt 54-page PDF: none found by text heuristic.
- Visual checks added: pages 1–4, 11, 13 (table), 14 (prompt chapter opening), TOC.

## Fact-check summary
- Statistics used: FRBSF "nearly 40%" (PASS, qualitative); Bookipi six function/barrier/spend figures (PASS, self-reported, subset noted); Bookipi "collected October 2025" (PASS).
- Prices used: ChatGPT Business and Claude Team seat prices — official pages read 28 Nov 2026 (see Checkpoint 3). Must still be re-checked on the day of publication.
- Competitor listing prices (Pallen print $17.99 list; Payhip/Stan/Selar figures): from snippets only; not used in the book text except as the competitor scan (research/COMPETITOR_SCAN.md).
- Excluded: OECD (61%, 76%, 16.5%), CII–ISB (65.8%, 21%), JPMorgan Chase Institute, LinkedIn–Zoho, OECD LinkedIn 52%/17.5%.

## Originality and rights
- Text: written for this edition. No quoted passages from other books. Competitor titles are named only in research files, not in the book.
- Cover and back cover: original vector-style design made with HTML/CSS. No third-party images, fonts or icons were used (system fonts only). Asset source record: this file.
- Templates: original worksheets built for this book.
- No photographs, music or stock images are included.

## Unresolved issues (must be closed before publication)
1. **Human editorial review** of all 15 chapters. Only a self-review pass was done.
2. **No diagrams or illustrations.** The brief asked for workflow diagrams; none were produced in this run.
3. **Price not set.** No independent Amazon.in or Kindle INR price was retrieved; global price points need a verified sample. Do not finalise price until research is complete.
4. **Prompt testing** against live AI tools is outstanding (T13).
5. **Vendor pricing and features** must be re-verified on the official pages on the publication date.
6. **EPUB** needs epubcheck and a reader test (Kindle Previewer, Apple Books) before release.
7. **Bookipi original report** was read on its web page (not a PDF). Confirm with the publisher if the book cites it in a formal context.
8. **Front-cover visual review** on phone screens (the brief requires a mobile check). Not done.
9. **Author name and imprint** are not set; no byline is printed.
10. Bonus materials requested in the brief beyond the prompt pack (sample preview: done; separate worksheets PDF; references report as a separate file; fact-checking and QA reports as separate files) — the references and QA content is inside the book and this report, not as separate deliverables.

## Files
See final/EB001/RELEASE_MANIFEST.sha256 for SHA-256 hashes of every deliverable, and final/EB001_final_package.zip for the packaged set.
