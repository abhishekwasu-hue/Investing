# EB007 worked-arithmetic check (1 Dec 2026)

Each figure in the EB007 worked examples was recomputed in Python. Ch 3 now uses the order-up-to policy, matching the workbook and Appendix A (worksheet fixture tests also pass). Shares in Ch 14 are stated to one decimal.

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 3 example | (12+15+9+14)/4 | 12.5000 | 12.5 | PASS |
| Ch 3 example | 12.5×2+6 | 31.0000 | 31 | PASS |
| Ch 3 example | 31+12.5×1 | 43.5000 | 43.5 | PASS |
| Ch 3 example | ROUNDUP(43.5−28) | 16.0000 | 16 | PASS |
| Ch 3 check | mean(13,11,14,12) | 12.5000 | 12.5 | PASS |
| Ch 3 check | mean abs miss | 1.0000 | 1.0 | PASS |
| Ch 4 draft | 24×12.50 | 300.0000 | 300 | PASS |
| Ch 4 draft | 14×4.00 | 56.0000 | 56 | PASS |
| Ch 4 draft | 300+56 | 356.0000 | 356 | PASS |
| Ch 5 variance | −1×12.50 + 0 + −4×6 | -36.5000 | -36.5 | PASS |
| Ch 6 floor | ROUNDUP(12.50/0.65, 2 decimals) | 19.2400 | 19.24 | PASS (corrected 2 Dec 2026: 19.23 rounded down and broke the 35% floor, margin 34.997%) |
| Ch 6 markdown | 30×0.8 | 24.0000 | 24 | PASS |
| Ch 6 margin | (24−12.5)/24×100 | 47.9167 | 47.92 | PASS |
| Ch 6 margin | (30−12.5)/30×100 | 58.3333 | 58.33 | PASS |
| Ch 6 record | 9.00×0.8 | 7.2000 | 7.2 | PASS |
| Ch 11 lead time | 16/7 | 2.2857 | 2.29 | PASS |
| Ch 12 seasonal | 12.5×1.4 | 17.5000 | 17.5 | PASS |
| Ch 12 promotion | 25×2+6 | 56.0000 | 56 | PASS |
| Ch 14 ABC A1 | 9000/26,000×100 | 34.6154 | 34.62 | PASS |
| Ch 14 ABC A2 | 7000/26,000×100 | 26.9231 | 26.92 | PASS |
| Ch 14 ABC running A | 16,000/26,000×100 | 61.5385 | 61.54 | PASS |
| Ch 14 ABC running B | 23,500/26,000×100 | 90.3846 | 90.38 | PASS |
| Ch 15 cover | 40/12.5 | 3.2000 | 3.2 | PASS |
| Ch 15 sell-through | 60/80×100 | 75.0000 | 75 | PASS |
| Ch 15 stock-out | 3/120×100 | 2.5000 | 2.5 | PASS |
| Ch 16 marketplace | 30×0.15+0.30 | 4.8000 | 4.8 | PASS |
| Ch 16 marketplace | 30−4.80 | 25.2000 | 25.2 | PASS |
| Ch 16 marketplace | (25.20−12.50)/30×100 | 42.3333 | 42.33 | PASS |
| Ch 16 floor | (12.50+0.30)/(0.85−0.35) | 25.6000 | 25.6 | PASS |
| Ch 19 budget to buy | 6,000+9,000−8,500−1,500 | 5000.0000 | 5000 | PASS |
| Ch 20 trial | 18/24×100 | 75.0000 | 75 | PASS |

| Ch 6 floor margin check | (19.24−12.50)/19.24×100 | 35.0312 | ≥35 | PASS |
| Ch 15 sell-through | 60/(20+80)×100 | 60.0000 | 60 | PASS |
| Ch 15 sell-through (new item) | 18/(0+24)×100 | 75.0000 | 75 | PASS |
| Ch 15 count variance numerator | |−12.50|+0+|−24.00| | 36.5000 | 36.50 | PASS |
| Ch 16 contribution at floor | 25.60×0.85−0.30−12.50 | 8.9600 | 8.96 | PASS |
| Ch 16 contribution share | 8.96/25.60×100 | 35.0000 | 35 | PASS |
| Ch 5 fixture | (15−20)×12.50 | −62.5000 | −62.50 | PASS (workbook fixture) |

Result: 38/38 PASS (31 original rows, 1 corrected, 7 added on 2 Dec 2026).

## Page and claim review, 2 Dec 2026

One figure changed (Ch 2 example). Further figures recomputed in Python during the page review:

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 2 example (Paper Lantern) | 36 corrected + 5 queries | 41.0000 | 41 | PASS (corrected 2 Dec 2026: the text said four queries, and 36+4=40 did not equal the 41 products found) |
| Ch 14 ABC B1 running | 19,000/26,000×100 | 73.0769 | 73.1 | PASS |
| Ch 14 ABC C items total | (900+700+500+300+100)/26,000×100 | 9.6154 | under 10 | PASS |
| Ch 14 ABC running C2 | 25,100/26,000×100 | 96.5385 | 96.5 | PASS |
| App. A HM-205 | avg(6,5,4,4)×3+3 ; +4.75 ; ROUNDUP(22−8) | 17.2500 | 17.25 ; T 22.0 ; S 14 | PASS |
| App. A HM-310 | avg(21,19,23,22)×1+10 ; +21.25 | 31.2500 | 31.25 ; T 52.5 | PASS |
| App. A boundary | ROUNDUP(43.5−31) | 13.0000 | 13 | PASS |

Result of this addition: 7/7 PASS (1 corrected).
