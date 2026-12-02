# EB010 fixes applied (AI review F1-F13), 2 Dec 2026

Source: docs/ai-review/EB010_AI_REVIEW.md. This is an AI review, not legal or tax advice, and the book is NOT lawyer- or accountant-reviewed. Nothing was committed or pushed.

## F1-F13 status
| Fix | Status | Notes |
|---|---|---|
| F1 overclaims | Applied | About text: "GST-ready document routines prepared with your professional" and "practical steps for the data-protection duties of the DPDP Act, 2023"; cover bullet 4 now "Practical data-handling steps for the DPDP Act, 2023" (back cover rebuilt). No "GST-compliant"/"DPDP-aligned" left in any V2 file. |
| F2 dates | Applied as Option A (no dates) | Used the review's safe "Important" wording (no GST rates, thresholds, due dates or scheme terms; check portals on the day; confirm with accountant or lawyer). No Chapter 7 status box added. References item 2 now says notified 13 Nov 2025 (G.S.R. 846(E)), see Rule 1 for commencement, check for amendments. Primary-verified DPDP dates (rule 4 about mid-Nov 2026; substantive rules about mid-May 2027) and the s.17(3) exemption paragraph are in review F2 Option B if the owner prefers them. |
| F3 | Applied | Digital personal data scope, "Consent or a legitimate use", breach to the Data Protection Board and each affected person; optional "nominate another person" also added. |
| F4 | Applied | Step 2, takeaway (chapter_extras), Learn Bright example, checklist, assignment all changed to "duplicate copies; keep required records". Example sentence reordered for grammar. |
| F5 | Partly | Step 7 processor-contract sentence applied. The OPTIONAL promotional-message consent line was NOT added (marked optional; adds a rule the owner did not state, A.5). |
| F6 | Applied | Ch3 sequence paragraph, field list, warning title, takeaway (chapter_extras) per the review. |
| F7 | Not applied | Explicitly optional ("only if the owner wants"). |
| F8 | Applied | Score 8 to 11 sentence added in Ch1. |
| F9 | Applied | All production/internal text removed from Appendix A, References intro, Ch9 intro; template path now `worksheets/EB010_rupee_cost_worksheet.xlsx in your package`. |
| F10 | Applied | "Record your own results in a simple table: prompt, tool, date, result, corrections made." (needed a per-book builder, see below). No tracking sheet exists, so none claimed. |
| F11 | Applied | WEF reference corrected (title "...AI Playbook for India's SMEs", Insight Report August 2025, publishers). |
| F12 | Applied | AI-assistance / not-reviewed disclosure added to the disclaimer (book.json, printed on copyright page, in PDF, sample, EPUB, DOCX, MD). "Publishing imprint: pending owner decision" removed; "Author: Sharayu Gaigole." kept. No "reviewed/compliant/certified" claim anywhere. Cover fine print unchanged (already has not-advice line). |
| F13 | Confirmed, no change needed | `EB010_V2_Complete_Product_Package.zip` contains only `worksheets/EB010_rupee_cost_worksheet.xlsx` from `templates/`, which has the COUNT guard (B10 =IF(COUNT(B2,B3,B4,B5,B6)<5,"INCOMPLETE INPUT",B8+B9)). The unguarded V1 workbook exists only in `final/EB010/` (not in the zip, not touched). `templates/build_templates.py` still generated the unguarded formula; its B10 now carries the guard (script not re-run; xlsx unchanged). |

## Files changed (all under ebooks/EB010/ plus this report)
- Sources: book.json, chapter_extras.json, manuscript/{ap-A-tutorial, ch01, ch03, ch07, ch09, references-glossary}.md, templates/build_templates.py
- New: build_eb010.py (per-book copy of tools/build_business_book.py; differences: REPO path, F10 sentence, imprint placeholder removed, author line moved up to the copyright paragraph so it does not strand on its own page). tools/ untouched.
- Rebuilt: v2/final/{Premium_Ebook.pdf, Sample_Preview.pdf, Ebook.epub, Editable_Manuscript.docx, Manuscript.md, Front/Back_Cover.png, Complete_Product_Package.zip, RELEASE_MANIFEST.sha256}; v2/_build/*; v2/qa/QA_V2_REPORT.md updated.
- Regenerated identical / unchanged: Prompt_Library.md (re-extracted, byte-identical, prompts unchanged), Workbook_Print.pdf (workbook unchanged).
- NOT changed: V1 files in final/EB010/ and design/_build/ (old, not sold; still contain "GST-compliant"/"DPDP-aligned"), qa/ research notes (internal), the shared tools.

## Rebuild commands
```
cd /home/user/Investing/digital-product-factory
python3 ebooks/EB010/build_eb010.py ebooks/EB010 all     # md, covers, pdf+sample, docx+epub, zip, manifest
python3 tools/business_workbook_tests.py /tmp/eb010_wbt.md
```
(Prompt library / workbook PDF come from the logic in tools/business_extras.py; re-extracted for EB010 only, no change.)

## Verification
- Workbook tests: 113/113 before and after.
- Manifest: `sha256sum -c RELEASE_MANIFEST.sha256` all 10 OK; zip testzip OK (13 entries; zip has worksheets/ V2 file only).
- PDF: 49 pages A5 (2 covers, 1 TOC, 2 references/glossary pages; about 44 substantive); sample 10 pages; ~8,634 words by pdftotext.
- DOCX: testzip OK, opens in LibreOffice (converts to PDF). EPUB: zip OK and all 30 XML/XHTML/SVG parts well-formed.
- Leftover grep (final MD, prompt library, PDF text, sample, DOCX, EPUB, covers): none of "GST-compliant", "DPDP-aligned", repo paths, "this review", "HTTP 404", "production run", "imprint", "tracking sheet", "blocked", "pending owner". Only hits: the required disclaimer "has not been reviewed by a lawyer, accountant..." and the mild "untested in this environment" prompt labels (see below).
- Visual: pages 1, 4, 5, 12, 27, 44, 47 rendered to PNG at 50 dpi and checked (cover, front matter, chapter heads, Appendix A, references). The orphaned author line seen after the first build was fixed. A full page-by-page review was not done.
- Importer tests: `tests/test_real_books.py tests/test_factory_adapter.py` 10 passed (PostgreSQL up). No hardcoded old hashes failed.

## 100-page owner minimum
prompts/OWNER_100_PAGE_OPUS_REVIEW.md requires at least 100 substantive A5 pages per main ebook. EB010 has 49 PDF pages (about 44 substantive). It is far below the minimum (deficit about 56 pages) and was NOT padded; reaching 100 needs genuinely new researched content, which is outside these fixes.

## What I could not do
- EPUBCheck: no jar in the environment. I downloaded EPUBCheck 5.1.0 but the environment refused to run it, so EPUBCheck was NOT run after the fixes (earlier build: 0/0 with 5.4.0). Run it before release.
- No live prompt tests; no Excel/Google Sheets test; no lawyer/accountant review (unchanged gates). Gazette amendment status for the DPDP Rules still unverified (review section 5); re-check before first sale.
- Left as is, owner may want to change: reader-facing label "untested in this environment" on prompts (shared template; static check depends on that source marker), and the "Version 2.0" tag on covers/footers.
- Optional items F5 (promo consent line) and F7 not applied.
