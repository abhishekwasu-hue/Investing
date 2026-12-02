# EB006 - AI-review fixes applied (2026-12-02)

Source review: docs/ai-review/EB006_AI_REVIEW.md. This is still an AI review only; nothing here claims accountant, CA or lawyer review. No git write command was run.

## F1-F14 status

| Fix | Status | Notes |
|---|---|---|
| F1 Appendix A (path, functions line, tested output, limitations) | Applied | Wording as in the report. Also removed "(not measured output)" internal phrase in step 6 and fixed "worksheets folder of your download package". No repo paths, "blocked" or "this review" text remain. |
| F2 Ch5 late fees (text, takeaway, warning) | Applied | MSMED Act 2006 named only generally (statutory interest for micro/small suppliers may apply; ask your accountant). No section numbers or rates stated. Ch5 takeaway in chapter_extras.json changed to match. |
| F3 India pointers (Ch6, Ch10) | Applied | Ch6 paragraph after the three-way check; Ch10 DPDP bullet. No rates, thresholds or dates. |
| F4 Ledger-side adjustments (Ch4) | Applied | Added after the method list. |
| F5 Extra invoice fields (Ch3) | Applied | Added after the review rule; prompt unchanged. |
| F6 Aging convention and suggested schedule (Ch5) | Applied | "Current means not yet due" added. |
| F7 Tolerance | Applied via F1 section 10 | |
| F8 Ch7 objective "two to three working days" | Applied | In chapter_extras.json. |
| F9 Disclaimer on back cover / sample | Applied (book side) | Back-cover fine print and Copyright and disclaimer now say: "Not accounting, tax, legal or financial advice. Not reviewed or endorsed by any accountancy body or tax authority." The store listing is outside this repo and still needs the same line. |
| F10 Appendix B B1 result | Applied | |
| F11 Prompt status wording | Applied, adapted | Per instruction no reader-facing "test-tracking sheet" reference: "...Test each on synthetic data and record your own results before relying on it." Per-prompt "untested in this environment" labels kept (honest, as the report advises). |
| F12 Ch10 redaction prompt | Applied | Prompt removed; manual-redaction text and checklist added. Prompt Library regenerated: 8 prompts (old Prompt 9 gone). |
| F13 Imprint | Applied | "Publishing imprint: pending owner decision" deleted; line now reads "Author: Sharayu Gaigole." No imprint invented. |
| F14 Internal QA reports | Applied | Dated update appended to ebooks/EB006/qa/QA_REPORT.md and v2/qa/QA_V2_REPORT.md; history kept; states AI review is not an accountant review. |
| Extra: references-glossary | Applied | Removed internal path "research/COMPETITOR_SCAN.md" from the reader-facing References. |
| Optional (Ch10 connector/read-only access line; workbook data validation) | Not applied | Marked optional/suggestion in the report; not stated by owner. Workbook not changed. |

## Files changed (all under digital-product-factory/ebooks/EB006/)
- book.json (disclaimer, cover_fine), chapter_extras.json (2 string edits, formatting untouched)
- manuscript/: ap-A-tutorial.md, ap-B-case-studies.md, ch03, ch04, ch05, ch06, ch10, references-glossary.md
- qa/QA_REPORT.md, v2/qa/QA_V2_REPORT.md (update notes appended)
- NEW build helpers (EB006-only copies, shared tools untouched): build_eb006.py (copy of tools/build_business_book.py; front matter testing-status text and imprint line edited; REPO path adjusted) and build_extras_eb006.py (copy of tools/business_extras.py limited to EB006)
- Rebuilt in v2/final/: Manuscript.md, Premium_Ebook.pdf, Ebook.epub, Editable_Manuscript.docx, Front_Cover.png (re-rendered, same bytes size), Back_Cover.png, Sample_Preview.pdf, Prompt_Library.md, Workbook_Print.pdf, Complete_Product_Package.zip, RELEASE_MANIFEST.sha256
- Not touched: the V1 copies in ebooks/EB006/final/ (the pipeline does not write there; V1 must not be sold), templates/ workbook (unchanged, same hash).

## Rebuild commands (run in /home/user/Investing/digital-product-factory)
```
python3 ebooks/EB006/build_extras_eb006.py            # workbook print PDF + prompt library
python3 ebooks/EB006/build_eb006.py ebooks/EB006 all  # md, covers, pdf, sample, docx, epub, zip, RELEASE_MANIFEST.sha256
```
(The manifest is written by the build's package step, same as the original build.)

## Verification
- Workbook tests: tools/business_workbook_tests.py before 113/113, after 113/113.
- RELEASE_MANIFEST: 10 files listed, `sha256sum -c` 0 failures. Manifests of all other books also still verify.
- PDF: opens, 49 pages (was 49), A5. Sample PDF 10 pages. Pages 4, 22, 40, 45, 49 rendered to PNG and inspected: layout intact (disclaimer, late-fee paragraph, redaction text, Appendix A, back cover with new fine print).
- ZIP: testzip OK, 13 entries (same as before). DOCX: converts and opens in LibreOffice (7,777 words text export). EPUB: valid zip, mimetype correct, all xhtml/opf/ncx parse with xmllint.
- Grep of final MD, prompt library, PDF text and EPUB text for repo paths, "blocked", "pending", "accountant has reviewed", "test-tracking", COUNTIF, [REDACTED] prompt: no hits (only the ordinary word "redacted").
- Marketplace tests: `FACTORY_EBOOKS_DIR=... pytest tests/test_real_books.py tests/test_factory_adapter.py` -> 10 passed (3 runs). One earlier run failed 3 tests with a PostgreSQL deadlock on DROP TABLE, caused by another process using the same amw_test database at the same time (the parallel EB010 work); not related to the files. No hardcoded old EB006 hashes caused failure.

## Page count
49 pages in the PDF (including covers). STATUS/QUESTIONS record 49 for EB006 and the 100-page owner minimum is NOT met; not padded. (Only EB001 at 116 pages meets it per STATUS.md; EB003 is listed at 99 and 96/77 in older lines.)

## Could not do
- EPUBCheck: no EPUBCheck jar exists in the repo or on the machine. I downloaded the official release but the sandbox policy blocked running the downloaded jar, so I did not run it (not worked around). The previous 0-errors result in the QA report was for the earlier file. Run EPUBCheck 5.x on v2/final/EB006_V2_Ebook.epub before sale.
- Excel behaviour of the six functions was not checked (only Google Sheets was verified in the review); the book states they are standard in Excel and Google Sheets as the report specified.
- Store listing text (F9) is outside the repo.
- Pandoc could not embed SVG images in the DOCX (rsvg-convert missing), same as the original build; DOCX size is almost unchanged (35 KB vs 34.5 KB).
- Release authorisation, imprint and legal/licence wording remain owner decisions. The older tools/write_business_qa.py and the factory-wide STATUS/QUESTIONS still carry the "blocked/external review" status; not changed (shared files).
