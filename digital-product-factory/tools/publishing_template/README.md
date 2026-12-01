# Gold-standard publishing template (from EB001 V2.0)

Reusable infrastructure for every EB book. Each book keeps its own manuscript, diagrams, covers and worksheets. Do not copy one book's text into another.

## Contents
| File | Role |
|---|---|
| `theme.css` | Multicolour design system: navy headings, royal blue AI concepts, emerald practical examples, purple prompts, orange tips, gold objectives and highlights, red warnings, light grey worksheets. Box classes: `.objectives .takeaway .example .prompt .tip .warning .checklist .assignment`. Part colours: `.part-royal .part-emerald .part-orange .part-navy`. |
| `build_book_template.py` | Pipeline: enriches each chapter from `chapter_extras.json` (objectives, figure, takeaways, assignment), converts known sections into coloured boxes, builds PDF (with covers), sample, companion PDFs, DOCX, EPUB, ZIP and SHA-256 manifest. Change the paths and names at the top for a new book. |
| `make_diagrams_example.py` | Generator for editable SVG diagrams and charts. Charts must use figures read from a primary source, and must state n, date and limits on the image. |
| `build_toolkit_example.py` | Worksheet workbook with formulas. Every formula is checked by LibreOffice recalculation and by hand before release. |

## Per-book inputs (new book)
1. `chapter_extras.json` — objectives, takeaways, assignment and figure anchors per chapter. Check every anchor heading exists (the build stops if one does not).
2. `manuscript/ch01-…ch15-….md`, `ap-*.md` appendices, `16-references-glossary.md`.
3. `diagrams/*.svg` (from the generator), `templates/` workbook builder, `companion/` printable Markdown.
4. Cover text in the builder (title, subtitle, three to five bullets). **No author name or imprint** until the owner decides.

## Quality gates (run before any milestone)
- EPUBCheck (`java -jar epubcheck.jar file.epub`) — 0 errors.
- DOCX opens (LibreOffice convert to PDF).
- PDF: no "undefined" text; orphaned headings 0; visual contact-sheet review of all pages.
- Worksheets: LibreOffice recalculation; hand check of every key value.
- Prompts: each marked untested unless a test record exists with model, date, input and output.
- Sources: every statistic traced to a page read on a stated date; excluded figures listed.
- ZIP: testzip passes; manifest hashes match.

## Known limits
Model prompt testing needs a working model endpoint. Screenshots need software access and permission. Vendor settings must be re-checked on the publication day.
