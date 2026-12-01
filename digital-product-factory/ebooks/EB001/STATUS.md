# EB001 status — AI for Small Business Owners
Last updated: 2026-11-28 (session ccr-0b0b0dcc-uue4vt)

| Area | State |
|---|---|
| Primary-source verification | Partly done: FRBSF and Bookipi read; OECD and CII–ISB unreadable (403) and excluded. |
| Competitor research (Global, India) | Snippet-level scan done (research/COMPETITOR_SCAN.md). Kindle/INR prices NOT found. |
| Manuscript | 15 chapters + front matter + references + glossary written (manuscript/). Self-edited only. |
| Prompts | 16 drafted (bonus-prompts.md, PDF). NOT tested against live AI tools. |
| Templates | XLSX worksheets with formulas (templates/EB001_worksheets.xlsx); recalculation checked. |
| Covers | Front and back PNG built (original design). Not reviewed on a phone. |
| Deliverables | PDF (54 pp), sample PDF (8 pp), bonus prompts PDF (8 pp), EPUB, DOCX (36 pp when rendered), Markdown, worksheets XLSX, ZIP, SHA-256 manifest. |
| QA | qa/QA_REPORT.md: tests T1–T14, with 2 not possible here (AI prompt tests, workflow tests). |
| Publication | NOT approved. Blocked by human editorial QA, price decision, live prompt tests and vendor re-verification. |

Rebuild: `python3 design/build.py all` (from ebooks/EB001). Source of truth: manuscript/*.md.
Next: human QA; close the 10 items in qa/QA_REPORT.md; then start EB002 using the same pipeline (design/build.py) with its own manuscript folder.

- 28 Nov 2026 later pass: ChatGPT Business and Claude Team pricing and training-default statements verified on official pages; conflicts recorded; layout fix applied; all deliverables rebuilt.
