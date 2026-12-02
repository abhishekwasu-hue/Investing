# EB007 fact-check register (claim-level), 29 Nov 2026

**Status: INCOMPLETE. This register lists every claim-bearing sentence. Only the calculations in tutorials are tested (fixture report). No general claim has been checked against a source in this pass. Each UNVERIFIED row needs a source, or qualifying words, before publication.**

Vendor notes (sources actually read on 29 Nov 2026): OpenAI ChatGPT Business overview says only 'OpenAI won't train on your workspace's data' (help.openai.com/en/articles/8792828-chatgpt-business-overview). Anthropic 'Model Improvement' help page: HTTP 404, not verified. Google Sheets function list (support.google.com/docs/table/25273): IF, COUNTIF, ARRAYFORMULA, ABS verified verbatim; others not confirmed. Wikipedia: reorder point and safety stock definitions (en.wikipedia.org/wiki/Reorder_point, /wiki/Safety_stock); EOQ formula (/wiki/Economic_order_quantity); base-stock page 404.

## Counts

- Claim-bearing sentences: 27
- Hypothetical (labelled): 4
- Calculation-tested (tutorial figures): 4
- Vendor or legal statements, partly checked: 5
- Unverified: 14

## Register

| # | File | Sentence (excerpt) | Status |
|---|---|---|---|
| 1 | ap-A-tutorial.md | **Tool:** Excel or Google Sheets, file templates/EB007_replenishment_worksheet.xlsx, sheets Replenishment and Count variance | CALC-TESTED (see fixture report) |
| 2 | ap-A-tutorial.md | Google's function list (verified verbatim in this review): IF, ABS. | VENDOR-PARTLY (see note) |
| 3 | ap-A-tutorial.md | AVERAGE, AND and ROUNDUP are NOT confirmed on that list in this review; check them there before use in Google Sheets. | VENDOR-PARTLY (see note) |
| 4 | ap-A-tutorial.md | Synthetic input preparation.** Invented item HM-101 (row 2): weekly sales B2:I2 = 10, 12, 9, 11, 12, 15, 9, 14; lead time K2 = 2 weeks; safety stock M2 = 6; ord... | CALC-TESTED (see fixture report) |
| 5 | ap-A-tutorial.md | Count variance: in sheet Count variance, D3 = counted minus system; F3 = D3 times unit cost; G3 `=IF(ABS(F3)>$F$2,"YES","NO")`. | CALC-TESTED (see fixture report) |
| 6 | ap-A-tutorial.md | Actual tested output.** LibreOffice headless recalculation of the packaged template, 29 Nov 2026. | CALC-TESTED (see fixture report) |
| 7 | ap-A-tutorial.md | Excel and Google Sheets were not tested directly. | VENDOR-PARTLY (see note) |
| 8 | ap-A-tutorial.md | ROUNDUP, AND and AVERAGE are not confirmed on Google's function list in this review. | VENDOR-PARTLY (see note) |
| 9 | ch03-demand-and-replenishment-basics.md | With a supplier lead time of 2 weeks, lead time demand is 12.5 × 2 = 25 units. | UNVERIFIED |
| 10 | ch06-pricing-guardrails-and-clearance.md | If the owner sets a minimum gross margin of 35% on an item that costs 12.50: | UNVERIFIED |
| 11 | ch06-pricing-guardrails-and-clearance.md | Round up, never to the nearest: 19.23 would give a margin of 34.997%, just below the 35% floor, while 19.24 gives 35.03%. | UNVERIFIED |
| 12 | ch06-pricing-guardrails-and-clearance.md | The formula only works when the minimum margin is below 100% and the cost is above zero; a margin of 100% or more has no valid price. | UNVERIFIED |
| 13 | ch06-pricing-guardrails-and-clearance.md | The margin floor is the owner's decision; 35% here is only an example. | HYPOTHETICAL |
| 14 | ch06-pricing-guardrails-and-clearance.md | The 20% markdown still clears the 35% floor. | UNVERIFIED |
| 15 | ch08-returns-and-exchanges.md | Customers' rights to return and refund are set by law in many countries and may differ for online and in-store purchases. | VENDOR-PARTLY (see note) |
| 16 | ch10-governance-and-the-90-day-rollout.md | From this log of the first 60 days (automation name, runs, failures, errors reaching customers, approvals returned), produce a summary table with each measure, ... | UNVERIFIED |
| 17 | ch11-suppliers-and-lead-times.md | *Worked example (hypothetical):* a typical actual lead time of 16 days is 16 ÷ 7 = 2.29 weeks; enter 2.3, or round up to the next half week if you prefer a caut... | HYPOTHETICAL |
| 18 | ch14-abc-analysis-and-slow-movers.md | Group the items: A for the items that together make up roughly the first 60–70% of sales value; B for the next group up to roughly 90%; C for the rest. | UNVERIFIED |
| 19 | ch14-abc-analysis-and-slow-movers.md | Two items produce 61.5% of sales; five C items together produce under 10%. | UNVERIFIED |
| 20 | ch14-abc-analysis-and-slow-movers.md | Before acting on the grouping, check margin (EB006 Chapter 12) and whether the item supports other sales. | UNVERIFIED |
| 21 | ch15-retail-measures.md | - **Sell-through.** Using units available (not only units received) keeps the figure between 0% and 100% even when opening stock was sold. | UNVERIFIED |
| 22 | ch16-selling-on-marketplaces.md | Suppose the marketplace charges 15% of the price plus a fixed 0.30 per sale. | UNVERIFIED |
| 23 | ch16-selling-on-marketplaces.md | If the owner's minimum contribution is 35% of price after fees, the lowest acceptable price under this example structure is (12.50 + 0.30) ÷ (0.85 − 0.35) = 25.... | HYPOTHETICAL |
| 24 | ch16-selling-on-marketplaces.md | At 25.60 the contribution is 25.60 × 0.85 − 0.30 − 12.50 = 8.96, exactly 35%. | UNVERIFIED |
| 25 | ch16-selling-on-marketplaces.md | The formula fails when the percentage fee plus the target share is 100% or more (1 − fee rate − target ≤ 0): no price can then reach the target, and the item sh... | UNVERIFIED |
| 26 | ch20-range-reviews-and-new-products.md | **Set the review date and the decision rule before the product arrives.** For example: after eight weeks, keep it if sell-through is at least 75% (Chapter 15) a... | HYPOTHETICAL |
| 27 | ch20-range-reviews-and-new-products.md | With no opening stock, 24 units were available, so sell-through is 18 ÷ 24 = 75% (Chapter 15), and its margin is above the floor, so it meets the rule and moves... | UNVERIFIED |
