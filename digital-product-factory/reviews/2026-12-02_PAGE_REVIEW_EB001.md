# EB001 — AI page and claim review (Q37)

- **Date:** 2 December 2026
- **Book:** EB001 *AI for Small Business Owners* (Version 2.1); pipeline `ebooks/EB001/v2` + `tools/build_v2.py`
- **Method:** each page of `EB001_V2_Premium_Multicolour_Ebook.pdf` rendered with pdftoppm at 75 dpi and joined two pages side by side with PIL, with no further shrinking. **Pages viewed: 125 of 125** (the PDF before fixes). After the rebuild, all 127 pages were rendered again. Every changed page was viewed again: diagrams, Ch 3, 7, 8, 9, 13, 15, Appendix A, Appendix C, References and Glossary.
- Claim check: every UNVERIFIED and VENDOR-PARTLY row in `ebooks/EB001/v2/qa/FACT_CHECK_REGISTER_2026-11-29.md` was checked against the vendor's or publisher's own page on 2 Dec 2026.

## 1. Page findings and fixes

Page numbers are printed page numbers in the PDF before fixes.

| Page | Issue | Fix applied (file — change) |
|---|---|---|
| 7, 37 | Fig 1.1 / 6.1: the "Decide" box ran past the right edge of the diagram (box at x 580 + 230 in an 800-wide view) | `design/make_diagrams.py` → `diagrams/04-draft-check-decide.svg`: boxes resized and repositioned inside the canvas |
| 17 | Fig 3.1: question and category labels overflowed and overlapped their boxes | `make_diagrams.py` → `02-tool-selection.svg`: `box()` now supports two-line titles; labels wrapped; "4. What must it connect to?" shortened to "4. Connects to?" |
| 49 | Fig 8.1: lane descriptions spilled outside the boxes | `06-support-lanes.svg`: lines wrapped |
| 83 | Fig 13.1: text from neighbouring boxes overlapped | `09-data-classes.svg`: lines wrapped |
| 93 | Fig 15.1: "Exit: …" lines spilled outside the boxes | `10-roadmap-90-days.svg`: lines wrapped |
| 19 | Claude Team prices were given as "USD" while the same bullet said the page shows no currency (a contradiction) | `ch03`: shown as "$25 / $20 / $125 / $100", as on the page |
| 19 | "(it often does not)" about tax being included was an unsupported generalisation | `ch03`: "check the checkout page, not only the price page" |
| 19–20 | Price snapshot and data-use statement dated 28 Nov; rechecked | `ch03`: rechecked 2 Dec 2026; data-use quotes now verbatim from both pricing pages |
| 20 | "were not run in this production process" (production language) | `ch03`: "because the author has not run this trial on them" |
| 23 | "drafted for this production run … in this environment" | `ch04`: "written as templates and have not been run against live AI tools by the author" |
| 36, 42, 49, 56, 71, 77 | Internal catalogue codes EB004/EB005/EB006/EB008/EB009 shown to readers | `ch06, ch07, ch08, ch09, ch11, ch12`: replaced with the companion titles from each book's `book.json` |
| 44 | Heading "Prompt: Qualifying questions" had no prompt under it | `ch07`: heading renamed "Qualifying questions" |
| 54 | "(see the table above)": the table is four pages earlier | `ch08`: "(see the lane table earlier in this chapter)" |
| 56 | "Finance is the least common AI use … (16.4%)" was **wrong**: in the same survey inventory (10.9%) and HR (6.4%) are lower. "which suggests many owners are cautious" was an unsupported inference | `ch09`: "a less common AI use … (16.4%, against 36.2% for marketing and 36.1% for customer service). Caution is right here." |
| 66–67 | "Step" / "2." split across a page break, leaving "2." alone on its own line | `ch10`: "using the Step 2 exception table" |
| 77–78 | Objective said "trigger, check, action and log", but the chapter list, prompt and checklist use Trigger, Action, Check, Log | `chapter_extras.json`: objective aligned to "trigger, action, check and log" |
| 89 | "Six to eight weeks is a common minimum" was an unsourced claim | `ch14`: "this book recommends a test of at least six to eight weeks" (method) |
| 97 | "in this production environment", "not run against any AI service here" | `ap-A`: reader-facing wording (interfaces change; the author has not run these prompts) |
| 97–99 | Step 4 bullet lists in A1 and A2 rendered inline as " - ChatGPT … - Claude …" because a blank line was missing | `ap-A`: blank line added; now real lists |
| 98 | Claude setting: "name taken from … material read for this review; … HTTP 404" (production language); setting name not confirmed | `ap-A`: rewritten from Anthropic privacy article 12109829 (read 2 Dec 2026): Settings → Privacy, toggle "Help Improve our AI models", consumer plans only |
| 97 vs 103 | Intro said 28 Nov; ChatGPT bullet said 29 Nov; A6 cited a different OpenAI page | `ap-A`: all vendor statements rechecked and dated 2 Dec 2026; A6 matches the text |
| 98, 101, 103 | "Not run in this environment" / "None in Excel in this environment" / "No platform was built in this environment" | `ap-A`: "The author has not run / tested / built …" (the standard prompt label is kept) |
| 99 | ROUNDUP syntax "not verified" | `ap-A`: verified on Google's function list: `ROUNDUP(value, [places])` |
| 100 | "Results are in the QA report" (internal document) | `ap-A`: "Recalculate one month by hand in your own copy before you rely on it (step 7)" |
| 103–104 | A6 "Verification log" used internal terms ("date stamp relative only", "partly summarised", "Stated as not verified") | `ap-A`: A6 rewritten as "Sources checked for this appendix", with what each source confirmed; Excel shown honestly as not checked |
| 117 | Bold prompt label stranded at the bottom of the page, with its prompt on the next page | `ap-C`: label made a level-3 heading (keep-with-next) |
| 120–121 | References: "this production run", "HTTP 403", "Snippet only", "Competitor reference" (a competitor book listed in a sold book), "Excluded sources", "disagree on domain capture" | `16-references-glossary.md`: entries 5–6 and "Excluded sources" removed (non-substantive, not cited); entries 1–4 reworded; entries 5–8 added for the Anthropic, Google Gemini, Microsoft and Google Sheets pages now cited in Appendix A |
| — | Companion prompt pack: "Prompt Pack for EB001", "during production" | `bonus-prompts.md`: "Prompt Pack"; "Not tested against live AI tools by the author" |
| 19, 121 | `$` amounts in Markdown were read as TeX math by pandoc after the edit | `\$` escaped in ch03 and References; the EPUB shows "$25" correctly |

Checked with no change needed: all worked arithmetic (p 15 score rules; p 57 cash table 3,800 / 3,300 and diagram 7,100; p 60 café 170 + 42 = 212; p 61 reconciliation 12,050 and difference 20; p 68 6 ÷ 40 = 15%, 3 ÷ 42 = 7.1%; p 75 net 15 min, 75 min/week; p 90 433 and 393; p 91 210 − 130 − 35 = 45). All hypothetical examples are labelled. EPUB: 22 tables in the manuscript and 22 `<table>` elements in the EPUB, so tables carry through.

## 2. Claim summary (`ebooks/EB001/v2/qa/claim_verification.json`, 43 entries)

| Status | Count |
|---|---|
| VERIFIED | 17 (1 corrected: finance "least common") |
| QUALIFIED | 1 (tax-included generalisation removed) |
| METHOD | 22 |
| HYPOTHETICAL | 3 |

All 16 UNVERIFIED and 26 VENDOR-PARTLY register rows are covered. Rows 2, 3 and 7, whose sentences were rewritten, are also included. Every "match" is 25–80 characters and is found in the current manuscript (script-checked).

Sources (all accessed 2 Dec 2026):
- FRBSF Community Development Research Brief 2026-01 — frbsf.org/…/2026/07/ai-adoption-in-small-businesses-2024-sbcs/ ("Nearly 40% of small business respondents…")
- Bookipi 2026 AI Adoption Report — bookipi.com/ai-adoption/ (2,121 businesses, 17 industries, Oct 2025; 36.2 / 36.1 / 16.4 / 10.9 / 6.4%; barriers 22.9 / 18.2 / 12.1% of 280)
- OpenAI — openai.com/business/chatgpt-pricing/ and help.openai.com/en/articles/8792828
- Anthropic — claude.com/pricing; privacy.claude.com/en/articles/12109829
- Google — support.google.com/gemini/answer/13594961; support.google.com/docs/table/25273
- Microsoft Learn — learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy

No vendor price was added. The existing prices were rechecked; they are unchanged in amount, and only the currency presentation for Claude Team was changed to match the page.

## 3. Arithmetic
No figure was changed, so no recomputation was needed. EB001 has no `WORKED_ARITHMETIC_CHECK` file. The checks above were done during the page review.

## 4. Rebuilt page count
`python3 tools/build_v2.py all` → **127 pages** (was 125). No substantive content was removed. The removed reference entries are outside the substantive count.

## 5. Left open (with reason)
1. **Front matter p 3 (in `tools/build_v2.py`, line ~135):** "Prompts in this edition have **not** been run against live AI services in this production environment." This is production language. The brief does not allow tool edits. Suggested text: "…have **not** been run against live AI services by the author."
2. **Copyright p 4 (in `tools/build_v2.py`, line ~147):** "Publishing imprint: pending owner decision." This is internal status shown to readers. It needs the owner's imprint decision, or the clause removed, in the tool.
3. **Back cover p 125 (`tools/build_v2.py` cover HTML):** the bullet list shows both a bullet dot and a coloured square (double marker). This is cosmetic and sits in the tool.
4. **Layout, minor:** a few lead-in lines end a page with their block on the next page: p 45 "Then:" before the pipeline prompt; p 63 "Do this first:"; p 83 "Replace identifiers with placeholders…". The prompt and list blocks are set to avoid page breaks inside them, which causes this. Fixing it needs a builder or CSS change, not a text change.
5. **Near-empty pages at chapter ends** (e.g. p 110, p 123 glossary last entry): caused by the forced page break before each chapter; this is expected.
6. Bookipi wording: the book says "2,121 small business owners"; the page says "2,121 small businesses". The chart heading uses "owners". Left as is; the owner can align it to "businesses" if preferred.
7. Coordinator checkpoint commits (6ed3f5c, 13ed1fb) already contain most of these EB001 edits. The A6 table edit is uncommitted. No commit was made by this review.
