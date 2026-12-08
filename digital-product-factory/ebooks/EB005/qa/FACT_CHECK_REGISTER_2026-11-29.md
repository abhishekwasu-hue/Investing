# EB005 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 13
- Hypothetical (labelled): 2
- Calculation-tested (tutorial figures): 6
- Vendor or legal statements, partly checked: 3
- Unverified: 2

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB005_service_response_tracker.xlsx, sheet Response log | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | **Functions used and their verification:** IF, COUNTIF (both confirmed on Google's function list), MEDIAN (not confirmed on the Google page in this review), MED... | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | Check its value by hand before using it in Google Sheets, because the array behaviour was not tested there. | VENDOR-PARTLY (see note) |
| 4 | ap-A-tutorial.md | Expected output.** D12 = 0.875 (7 YES of 8 cases; C06 at 30 hours misses its 24-hour standard). | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | D11 = 21 hours. | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | D13 = 16 hours (Priority cases 6, 10, 30, 22). | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 8 | ap-A-tutorial.md | Limitations and unverified points.** The array formula in D13 was not tested in Google Sheets. | CALC-TESTED (see fixture report) |
| 9 | ap-A-tutorial.md | Google's MEDIAN and COUNT behaviour is not confirmed on the function list in this review. | VENDOR-PARTLY (see note) |
| 10 | ap-B-case-studies.md | **Original problem and existing process.** A hypothetical firm measured response times for two weeks, then set a standard it met 80% of the time. | HYPOTHETICAL |
| 11 | ch01-the-sales-and-service-operating-system.md | *A hypothetical two-person home-renovation firm ("Brick & Lintel", a fictional name) found that three customers had been told different completion dates. | HYPOTHETICAL |
| 12 | ch06-service-tiers-and-standards.md | Set a target you have achieved at least 80% of the time in that baseline. | UNVERIFIED |
| 13 | ch06-service-tiers-and-standards.md | The owner introduced a Priority tier for students with a lesson within 48 hours. | UNVERIFIED |

## Addendum, 8 Dec 2026 (expansion to chapters 11-23)

Sources opened and read on 8 Dec 2026: Google Sheets function list (support.google.com/docs/table/25273): IF, COUNT, COUNTIF, MEDIAN, SUMPRODUCT, ARRAYFORMULA, SUMIF, ROUND listed with their descriptions. Microsoft Support, "Guidelines and examples of array formulas": legacy array formulas are confirmed with Ctrl+Shift+Enter, dynamic-array Excel with Enter. EU AI Act Article 50(1) as reproduced at artificialintelligenceact.eu/article/50 (unofficial reproduction; the official EUR-Lex fetch returned no content): providers must design AI systems that interact directly with people so that the people are informed, unless obvious from the circumstances. California Business and Professions Code 17941 could not be opened (HTTP 403) and is NOT cited in the book. All other new content is method, arithmetic (computed in qa/expansion_src, with asserts) or labelled fictional; no statistics, vendor features, prices or statute numbers are claimed. Existing unsupported generalisations in chapters 2-8 were softened (see EB005_EXPANSION_REPORT.md). Rows 12 and 13 above remain hypothetical/design values, not facts.
