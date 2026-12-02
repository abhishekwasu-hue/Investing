# EB007 fact-check register (claim-level), 29 Nov 2026

**Status: COMPLETE. Every claim-bearing sentence is labelled, sourced (VERIFIED), qualified, the book's own method, or a labelled example. Sources are in each row and in qa/claim_verification.json.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 25
- Hypothetical (labelled): 11
- Calculation-tested (tutorial figures): 3
- Vendor or legal statements, partly checked: 0
- Unverified: 0
- Verified against a source: 3
- Qualified (rewritten): 1
- Book's own method (not a factual claim): 7

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, with the worksheet supplied in this package (EB007_replenishment_worksheet.xlsx, in the worksheets folder), sheets Replenishme... | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | Each appears on Google's published Google Sheets function list and on Microsoft's alphabetical list of Excel functions. | VERIFIED (Register row 8. https://support.google.com/docs/table/25273 (accessed 2 Dec 2026); https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188 (accessed 2 Dec 20 |
| 3 | ap-A-tutorial.md | Synthetic input preparation.** Invented item HM-101 (row 2): weekly sales B2:I2 = 10, 12, 9, 11, 12, 15, 9, 14; lead time K2 = 2 weeks; safety stock M2 = 6; ord... | CALC-TESTED (see fixture report) |
| 4 | ap-A-tutorial.md | Count variance: in sheet Count variance, D3 = counted minus system; F3 = D3 times unit cost; G3 `=IF(ABS(F3)>$F$2,"YES","NO")`. | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | The worksheet has not been recalculated in Excel or Google Sheets themselves, so repeat the normal case in your own spreadsheet before relying on it. | QUALIFIED (Register row 7. Honest statement of the test limit; the reader is told to repeat the normal case in their own spreadsheet. No external fact asserted.) |
| 6 | ch03-demand-and-replenishment-basics.md | With a supplier lead time of 2 weeks, lead time demand is 12.5 × 2 = 25 units. | HYPOTHETICAL (Register row 9. Labelled 'An example calculation (hypothetical)'; arithmetic recomputed in the arithmetic record.) |
| 7 | ch06-pricing-guardrails-and-clearance.md | If the owner sets a minimum gross margin of 35% on an item that costs 12.50: | HYPOTHETICAL (Register row 10. Example margin floor; the text states 35% is only an example and the owner's decision.) |
| 8 | ch06-pricing-guardrails-and-clearance.md | Round up, never to the nearest: 19.23 would give a margin of 34.997%, just below the 35% floor, while 19.24 gives 35.03%. | METHOD (Register row 11. Arithmetic of the book's own example, recomputed: (19.23-12.50)/19.23 = 34.997%; (19.24-12.50)/19.24 = 35.03%.) |
| 9 | ch06-pricing-guardrails-and-clearance.md | The formula only works when the minimum margin is below 100% and the cost is above zero; a margin of 100% or more has no valid price. | METHOD (Register row 12. Mathematical property of cost/(1-margin); no external source needed.) |
| 10 | ch06-pricing-guardrails-and-clearance.md | The margin floor is the owner's decision; 35% here is only an example. | HYPOTHETICAL |
| 11 | ch06-pricing-guardrails-and-clearance.md | The 20% markdown still clears the 35% floor. | HYPOTHETICAL (Register row 14. Labelled 'Hypothetical figures'; 47.9% recomputed.) |
| 12 | ch08-returns-and-exchanges.md | Customers' rights to return and refund are set by law in many countries and may differ for online and in-store purchases. | VERIFIED (https://europa.eu/youreurope/citizens/consumers/shopping/returns/index_en.htm and https://www.gov.uk/accepting-returns-and-giving-refunds (accessed 2 Dec 2026): 14-day distance-sale rights; in-store change-of-m |
| 13 | ch08-returns-and-exchanges.md | In the European Union and the United Kingdom, for example, a customer who buys online generally has 14 days to cancel, while a customer who simply changes their... | VERIFIED (Register row 15. https://europa.eu/youreurope/citizens/consumers/shopping/returns/index_en.htm (accessed 2 Dec 2026): online/phone/doorstep purchases can be cancelled within 14 days; https://www.gov.uk/acceptin |
| 14 | ch10-governance-and-the-90-day-rollout.md | From this log of the first 60 days (automation name, runs, failures, errors reaching customers, approvals returned), produce a summary table with each measure, ... | METHOD (Register row 16. Text of a copy-ready prompt; not a factual claim.) |
| 15 | ch11-suppliers-and-lead-times.md | *Worked example (hypothetical):* a typical actual lead time of 16 days is 16 ÷ 7 = 2.29 weeks; enter 2.3, or round up to the next half week if you prefer a caut... | HYPOTHETICAL |
| 16 | ch14-abc-analysis-and-slow-movers.md | Group the items: A for the items that together make up roughly the first 60–70% of sales value; B for the next group up to roughly 90%; C for the rest. | METHOD (Register row 18. The book's own grouping convention; the next sentence states the boundaries are a choice, not a rule.) |
| 17 | ch14-abc-analysis-and-slow-movers.md | Two items produce 61.5% of sales; five C items together produce under 10%. | HYPOTHETICAL (Register row 19. Labelled hypothetical worked example; shares recomputed (16,000/26,000 = 61.5%; 2,500/26,000 = 9.6%).) |
| 18 | ch14-abc-analysis-and-slow-movers.md | Before acting on the grouping, check margin (see *AI for Accounting & Business Finance*, Chapter 12, on margin) and whether the item supports other sales. | METHOD (Register row 20. Cross-reference; target checked: 'AI for Accounting & Business Finance', Chapter 12 is 'Margin and Break-Even'. Code reference replaced with the full title.) |
| 19 | ch15-retail-measures.md | - **Sell-through.** Using units available (not only units received) keeps the figure between 0% and 100% even when opening stock was sold. | METHOD (Register row 21. Definition chosen by the book; follows arithmetically because units sold cannot exceed units available.) |
| 20 | ch16-selling-on-marketplaces.md | Suppose the marketplace charges 15% of the price plus a fixed 0.30 per sale. | HYPOTHETICAL (Register row 22. Labelled 'hypothetical fee structure'; the text says real fees vary and must be read on each platform's pages.) |
| 21 | ch16-selling-on-marketplaces.md | If the owner's minimum contribution is 35% of price after fees, the lowest acceptable price under this example structure is (12.50 + 0.30) ÷ (0.85 − 0.35) = 25.... | HYPOTHETICAL |
| 22 | ch16-selling-on-marketplaces.md | At 25.60 the contribution is 25.60 × 0.85 − 0.30 − 12.50 = 8.96, exactly 35%. | HYPOTHETICAL (Register row 24. Arithmetic of the labelled hypothetical fee example, recomputed (8.96/25.60 = 35%).) |
| 23 | ch16-selling-on-marketplaces.md | The formula fails when the percentage fee plus the target share is 100% or more (1 − fee rate − target ≤ 0): no price can then reach the target, and the item sh... | METHOD (Register row 25. Mathematical property of the book's own formula; no external source needed.) |
| 24 | ch20-range-reviews-and-new-products.md | **Set the review date and the decision rule before the product arrives.** For example: after eight weeks, keep it if sell-through is at least 75% (Chapter 15) a... | HYPOTHETICAL |
| 25 | ch20-range-reviews-and-new-products.md | With no opening stock, 24 units were available, so sell-through is 18 ÷ 24 = 75% (Chapter 15), and its margin is above the floor, so it meets the rule and moves... | HYPOTHETICAL (Register row 27. Labelled 'Worked example (hypothetical)'; 18/24 = 75% recomputed.) |
