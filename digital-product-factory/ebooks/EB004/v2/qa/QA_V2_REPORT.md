# EB004 V2 QA report (expanded edition, 8 Dec 2026)

Status: build complete. NOT approved for sale or publication. Owner approval pending. This edition was written with AI assistance and has not been reviewed by a lawyer, marketer or other licensed professional.

## Measured results
| Check | Result |
|---|---|
| PDF pages (A5) | 139 (was 50) |
| Substantive pages (chapters 1-21, pp. 6-125) | 120 (was 39); with appendices pp. 6-135: 130 (was 44) |
| Words (manuscript source) | about 25,000 (was 6,754) |
| Calculation script `qa/expansion_src/calcs.py` (python3 -I) | all assertions pass; `gen.py --check` confirms every computed table and figure in the 11 new chapters is generated from the script |
| Workbook tests (`tools/business_workbook_tests.py`) | 113 of 113 pass (workbook unchanged) |
| Static prompt check (rule-based, NOT live model tests) | 18 prompts; 18 pass |
| Release manifest hashes | all files OK |
| ZIP integrity | OK (13 entries) |
| EPUB | zip valid, 36 XML parts well-formed. EPUBCheck was not run in this pass |
| Forbidden-leftover grep (MD, PDF text, DOCX text, prompt library) | no repo paths, internal status notes or placeholders |

## Not done for this book
- Live prompt tests: no model endpoint available; all prompts are labelled untested.
- Review by a lawyer or marketing professional: not performed. Platform and legal statements are limited to quotations from six pages read on 8 Dec 2026 (see References); everything else is process guidance.
- Excel and Google Sheets were not tested directly (LibreOffice only).
- Physical device review: not performed.
- DOCX has no diagrams (SVG conversion unavailable in this environment); the PDF, EPUB and ZIP contain them.
