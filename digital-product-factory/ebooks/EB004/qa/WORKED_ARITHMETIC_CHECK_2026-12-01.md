# EB004 worked-arithmetic check (1 Dec 2026)

Each figure in the new EB004 worked examples was recomputed in Python. Ch 7 overall rate: the text first said 0.89%; corrected to 0.88% (30 ÷ 3,390 = 0.885%) after this check.

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 5 channel scoring | 0.40×5+0.25×4+0.20×3+0.15×5 | 4.3500 | 4.35 | PASS |
| Ch 5 channel scoring | 0.40×4+0.25×5+0.20×4+0.15×5 | 4.4000 | 4.40 | PASS |
| Ch 5 channel scoring | 0.40×2+0.25×2+0.20×1+0.15×4 | 2.1000 | 2.10 | PASS |
| Ch 7 funnel | 179 / 3,390 × 100 | 5.2802 | 5.28 | PASS |
| Ch 7 funnel | 72 / 179 × 100 | 40.2235 | 40.22 | PASS |
| Ch 7 funnel | 30 / 72 × 100 | 41.6667 | 41.67 | PASS |
| Ch 7 funnel | 30 / 3,390 × 100 | 0.8850 | 0.88 | PASS |
| Ch 10 plan hours | 2×4+4+3×4+4×3+4+2×4 | 48.0000 | 48 | PASS |
| Ch 12 discount | 0.10/(0.40−0.10)×100 | 33.3333 | 33.33 | PASS |
| Ch 12 discount | 0.20/(0.40−0.20)×100 | 100.0000 | 100 | PASS |
| Ch 12 discount | 0.10/(0.25−0.10)×100 | 66.6667 | 66.67 | PASS |
| Ch 12 profit fall | (40−30)/40×100 | 25.0000 | 25 | PASS |
| Ch 13 customer value | 60×4×3×0.40 | 288.0000 | 288 | PASS |
| Ch 13 ceiling | 288 / 3 | 96.0000 | 96 | PASS |
| Ch 15 repeat rate | 84 / 240 × 100 | 35.0000 | 35 | PASS |
| Ch 15 uplift | 0.05 × 240 | 12.0000 | 12 | PASS |
| Ch 15 uplift | 12 × 60 | 720.0000 | 720 | PASS |

Result: 17/17 PASS.
