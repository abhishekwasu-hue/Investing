# EB004 AI Marketing Playbook: AI page and claim review

- Date: 2 December 2026
- Method: `pdftoppm -r 75` on `ebooks/EB004/v2/final/EB004_V2_Premium_Ebook.pdf`, two pages per image side by side, every image read at full size. **Pages viewed: 106 of 106** (both covers included). Text checks were cross-checked against `manuscript/*.md`. After the fixes, each changed page was found by a pixel comparison and viewed again (29 pages after the first rebuild, 5 after the second).
- EPUB table check: `v2/final/EB004_V2_Ebook.epub` holds 23 `<table>` elements, which matches the 23 pipe tables in the manuscript. No raw `|---` text appears in the EPUB. No change was needed.
- Scope of edits: `ebooks/EB004/manuscript/*.md`, `ebooks/EB004/book.json`, `ebooks/EB004/qa/claim_verification.json`. No shared tool and no other book was edited. Nothing was committed.

## 1. Page findings and fixes

Page numbers are the printed page numbers. PDF page = printed page + 1.

| Page | Issue | Fix applied (file: change) |
|---|---|---|
| 1 | About text named the other books by internal product code ("EB001 (Chapter 6)", "EB003"), which a reader cannot resolve | book.json: replaced the codes with the book titles *AI for Small Business Owners* (Chapter 6) and *100 Practical AI Workflows for Business* |
| 2 | Wrong cross-reference: "keep, change or stop decision with the measures set up in Chapter 8". The measures are set up in Chapter 7; Chapter 8 covers tests | book.json: changed to Chapter 7 |
| 20 | Wrong cross-reference: "The log is what makes measurement possible in Chapter 8" | ch04: changed to Chapter 7 |
| 21 | Chapter 4 referred to itself as "(Chapter 4's production cycle)" | ch04: changed to "(the production cycle above)" |
| 24 vs 26 | Contradiction: the selection rules said "score 1 to 3 on four rules", but the worked scoring used 1 to 5 and different criterion names | ch05: rules now score 1 to 5. The worked-scoring intro now explains that the example is a weighted version of the four rules (presence; sustainability as time to produce; measurability as evidence of enquiries; cost added; ownership kept as the tie-breaker) |
| 26 | Wrong cross-reference: paid promotion "is covered in Chapter 7"; spend-capped tests are in Chapter 8 | ch05: changed to Chapter 8 |
| 40 | "(use the prompt above)", but the prompt comes after this sentence | ch07: changed to "(use the prompt below)" |
| 40 | Production wording: "the worksheet in this package" | ch07: changed to "the measurement workbook supplied with this book" |
| 50 vs 52 | Apparent contradiction: the drift review was monthly with five pieces on p.50 and quarterly with ten pieces on p.52 | ch09: p.52 now reads "Once a quarter, as a deeper version of the monthly drift review, take ten…" |
| 54 | "This final chapter…", but Chapter 10 is followed by six more chapters | ch10: changed to "This chapter…" |
| 58–59 | The weeks in the hypothetical bakery plan (Foundation in weeks 1–3, Test in week 11) do not line up with the phase day ranges (1–14, 46–75) | ch10: added one sentence explaining that the bakery fitted the phases to its own weeks, and that each exit check must be met before the next phase begins |
| 61 | Unsupported generalisation: "win most of their customers close to home" | ch11: changed to "find their customers close to home" |
| 62 | Claim was incomplete and unchecked: "Never offer a reward for a positive review … rules in many countries prohibit these practices". Google's policy bans any incentive for a review, not only one for a positive review | ch11: changed to "Never offer a reward for a review". Rewrote the rule sentence against verified sources (platform ban on any reward; the US FTC rule on fake reviews and sentiment-conditioned rewards; other countries have their own rules; check them). Matching checklist line updated |
| 79, 83 | Absolute unsourced claims: "Every extra field reduces the number of people who finish it" and "Every extra field loses people" | ch14: reworded as "one more reason for a visitor to stop before sending" and "another reason to give up" |
| 80 | Internal book code: "Chapter 13 of EB002" | ch14: changed to "*The One-Person AI Company*". Checked that its Chapter 13 covers qualifying |
| 80 | Unsourced claim: "data-protection rules apply to enquiry forms in most countries" | ch14: now tells the reader to check the rules that apply where they and their customers are, and to take advice if unsure |
| 80, 87 | Internal book code: "(EB003, workflow 27)" and "(EB003, workflow 36)" | ch14 and ch15: changed to the book title. Checked that workflow 27 is "Image alt text" and workflow 36 is "Survey comment coding" |
| 84 | Unsourced superlatives: repeat customers are "the most reliable source of income, and the cheapest to earn" | ch15: changed to "a dependable source of income that takes less effort to win" |
| 87 | Unsourced claim: "Retention improves fastest when…" | ch15: changed to "The most direct retention work is acting on what customers tell you" |
| 97 | Production language and a file path: "file templates/EB004_measurement.xlsx", plus a garbled verification note ("IF and COUNT verified … only for IF; AVERAGE is unverified") | ap-A: the reader-facing tool line names the supplied workbook. The functions line now states that all four functions appear on the Google and Microsoft function lists (see References) |
| 98 | Production language: "package's worksheets folder", "LibreOffice headless", "Python-computed", a repository file path, "in this review", "unverified points" | ap-A: rewrote steps 2, 7 and 10 as plain reader notes. The limitation stays honest: the formulas were recalculated in LibreOffice only and were not run in Excel or Google Sheets. Step 7 adds the blank, zero and negative edge-case results that the local test record supports |
| 103 | Production language: the file path "research/COMPETITOR_SCAN.md" and an access date with no sources | references: replaced with a plain statement and the four sources checked on 2 December 2026 |
| 3 | "Publishing imprint: pending owner decision." on the copyright page (shared tool) | Not edited by this review. The second rebuild shows that the line is already gone, so it was fixed in the shared tool |
| 11, 57, 59, 94 | Minor layout: one table row carried to p.11; part of p.57 left blank before a table; one row carried to p.59; the Closing note in Chapter 16 sits before the Key takeaways box, which the build tool inserts | No change. The tables are too tall to keep together, and the box order is set by the build tool |

All other pages were checked and showed no typo, broken character, cut-off text, overflow or contrast problem. The prompt label "COPY-READY PROMPT — UNTESTED IN THIS ENVIRONMENT" is the intentional standard label and was kept.

Worked figures were rechecked and are unchanged: the Ch 7 funnel totals match the workbook (visits 3,390, enquiries 179, quotes 72, accepted 30). The tutorial's expected outputs were recomputed: F12 5.024%, F13 5.503%, F14 0.479 pp. Because no figure changed, the arithmetic record was not updated.

## 2. Claim summary (`ebooks/EB004/qa/claim_verification.json`)

There are 19 register rows marked UNVERIFIED or VENDOR-PARTLY, and all of them are covered. Two corrected claims that were not in the register were added.

| Status | Register rows | Added | Total |
|---|---|---|---|
| VERIFIED | 2 (rows 2, 6) | 2 (ch11 review rules) | 4 |
| QUALIFIED | 2 (rows 5, 11) | 0 | 2 |
| METHOD | 8 (rows 9, 10, 14, 16, 17, 18, 19, 23) | 0 | 8 |
| HYPOTHETICAL | 7 (rows 8, 12, 15, 21, 24, 25, 27) | 0 | 7 |

Sources read on 2 December 2026:
- https://support.google.com/docs/table/25273 (IF, COUNT, AVERAGE, OR listed with syntax)
- https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188 (AVERAGE, COUNT, IF, OR listed)
- https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers (Sections 465.2 and 465.4: fake reviews; rewards conditioned on a review's sentiment)
- https://support.google.com/contributionpolicy/answer/7400114 ("Prohibited & restricted content", Fake engagement: no incentives "in exchange for posting any review")
- Local test record: ebooks/business_workbook_fixture_results_2026-11-29.md (EB004 rows, all PASS)

## 3. Rebuilt page count

`python3 tools/build_business_book.py ebooks/EB004 pdf` was run once after the fixes and once more after two last rewordings. The rendered PDF has **106 pages**, the same as before: the cover, 104 numbered pages and the back cover. No substantive content was removed; only rewording and additions were made, so the substantive-page count cannot fall below the earlier 101.

## 4. Open items

1. **Contents page lists no chapters** (shared build tool). The pandoc table of contents shows only the front matter, appendices, references and glossary, because chapter headings are wrapped in fenced divs. In the latest build, "Appendix: Visual Guides" has also dropped out of the list. This needs a fix in `tools/build_business_book.py`, which this review must not edit.
2. Other books in the series still use product codes for cross-references (for example "EB001 Chapters 6 and 7" in EB002). EB004 now uses titles. The series should choose one convention. That is the coordinator's or owner's decision.
3. The EPUB and DOCX were not rebuilt (the brief allows a PDF-only rebuild). They will pick up the text fixes on the coordinator's next full build.
