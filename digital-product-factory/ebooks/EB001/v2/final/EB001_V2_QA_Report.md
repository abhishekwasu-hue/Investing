# EB001 V2.1 — QA Report (first issued 29 Nov 2026; updated 2 Dec 2026)

PDF checked: EB001_V2_Premium_Multicolour_Ebook.pdf · SHA-256 bc65b1a20a698bf39be5ec6e7786f5c3c1f23208cae0f4d0510e7c72a8e4b789
Test dates: EPUBCheck 2 Dec 2026 (0 errors, 0 warnings); ZIP testzip 2 Dec 2026; page gate 2 Dec 2026 (114 confirmed pages, ebooks/PAGE_AUDIT_2026-12-01.md). Earlier sections keep their original dates.

Status: **build complete; NOT approved for publication or sale.** Human editorial review, live AI prompt tests and physical device tests remain open.

## Measured results (rerun after the V2.1 changes)
| Check | Result |
|---|---|
| Premium PDF pages | 125 (V2.1 with Appendix C; contents spacing fixed, 1 Dec 2026) |
| Premium PDF contains 'undefined' | False |
| Premium PDF orphaned labels | 0 |
| Assignment boxes isolated at page top | none |
| Sample_Preview pages | 16 |
| AI_Prompt_Library pages | 12 |
| Business_Workbook pages | 8 |
| 90_Day_Implementation_Planner pages | 4 |
| DOCX pages (LibreOffice render) | 60 |
| ZIP testzip | OK |
| ZIP entries | 41 |
| Manifest hash mismatches | none |
| EPUBCheck 5.4.0 | 0 fatals, 0 errors, 0 warnings (EPUB 3.4 rules) |
| Static prompt check (rule-based, NOT a live model test) | 42 of 42 prompts pass the wording rules |
| Simulated viewport test (Chromium, HTML rendering) | 375 px and 768 px: no horizontal overflow. This is simulated, not a physical device. |
| Toolkit formulas | Recalculated in LibreOffice. Readiness results match the ordered rules; tool scores 4.05 / 3.60 / 3.95; overdue leads 2; net benefit 89.90; ROI ratio 2.2475; prompts NOT RUN 18; planner progress 0% |
| Exported Markdown and ZIP | Diagram paths are package-relative. After extraction in a separate folder, all 12 referenced diagrams are present. |
| Release manifest | Covers every file in final/, including the ZIP. All hashes match. |

## Defects fixed since V2.0
- Chapter 2 scoring: the four factors have opposite directions, and the earlier table left some combinations undefined. Replaced with four rules applied in order, covering every combination. The toolkit scorecard now applies the same rules and no longer adds scores.
- Chapter 2 timing: a one-week preliminary estimate is now distinct from the two-week baseline.
- Chapter 1: a conditional risk statement replaces an unsupported claim about how businesses discover errors; survey findings are scoped to the respondents.
- Figure paths: the exported Markdown no longer contains absolute paths.
- Assignment boxes: takeaways and assignments travel together; no isolated boxes were found in the rendered PDF.
- Chapter 5 table: narrowed to five columns.
- Toolkit planner progress cell: a self-reference was corrected in V2.0 and re-checked.
- Front matter: states three appendices (A tutorials, B case studies, C team adoption and AI error handling); the prompt library, workbook, planner and toolkit are companion files.

## Not tested or not done (kept explicit)
1. **Live AI prompt tests:** not run. No model endpoint is available; a credential was not requested. The static check is not a test of model output.
2. **Physical phone and tablet devices:** not available. Viewport results are simulated.
3. **Full-resolution review of every page:** V2.0 covered all pages at thumbnail size. V2.1 checked the changed pages at readable size (chapter 5 table, chapter 10 opener, exception table, chapter 2 and the rule table).
4. **Core prose of every chapter:** V2.1 targeted chapters 2, 8, 9, 10, 11 and 12, and fixed two unsupported statements in chapters 1 and 7. Other chapters were reviewed and kept.
5. **Independent review of the binary outputs:** the independent review of 29 Nov noted that binary renderings were not independently checked by the reviewer. This report's rendering checks are the producer's.
6. **Commercial-use rights:** all figures and diagrams were made in this production run, from data read from named sources. No third-party images or fonts are included.
7. **Author name and publishing imprint:** author printed as Sharayu Gaigole (owner decision, 1 Dec 2026); imprint not printed (owner decision pending).
8. **Publication approval:** pending the owner.

## Update, 29 Nov 2026 (checkpoint 4)
- Layout: chapters now flow under their headings (no forced page break), removing the stranded boxes and near-empty chapter-end pages found in the business books. EB001 V2.1 was not re-laid out in this checkpoint; its page-level review remains open (see QUESTIONS Q21).
- Prompts: input-safety line added to every placeholder prompt (privacy finding applied to EB001 as well).
- Fact-check: claim register generated (INCOMPLETE). The V2.0 fact-check file is superseded for this purpose.
- Acceptance: see ebooks/FINAL_ACCEPTANCE_MATRIX_2026-11-29.md. EB001 is NOT READY.
