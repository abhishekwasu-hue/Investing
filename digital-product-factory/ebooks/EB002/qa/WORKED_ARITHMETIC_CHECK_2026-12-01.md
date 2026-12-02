# EB002 worked-arithmetic check (1 Dec 2026)

Each figure stated in the new EB002 worked examples was recomputed independently in Python. Tolerance: ±0.005 after the stated rounding. Notes: Ch 7 buffer is stated as 26.6 and 'about 27 months'; Ch 9 load is stated as 104% (103.9 rounded).

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 2 sensitivity table | 40000 / (46 × 22) | 39.5257 | 39.53 | PASS |
| Ch 2 sensitivity table | 40000 / (46 × 22 × 0.7) | 56.4653 | 56.47 | PASS |
| Ch 2 sensitivity table | 40000 / (44 × 22) | 41.3223 | 41.32 | PASS |
| Ch 2 sensitivity table | 40000 / (44 × 22 × 0.7) | 59.0319 | 59.03 | PASS |
| Ch 2 sensitivity table | 40000 / (46 × 18) | 48.3092 | 48.31 | PASS |
| Ch 2 sensitivity table | 40000 / (46 × 18 × 0.7) | 69.0131 | 69.01 | PASS |
| Ch 2 sensitivity table | 40000 / (44 × 18) | 50.5051 | 50.51 | PASS |
| Ch 2 sensitivity table | 40000 / (44 × 18 × 0.7) | 72.1501 | 72.15 | PASS |
| Ch 2 worked example | (1,200 − 60) / 18 | 63.3333 | 63.33 | PASS |
| Ch 2 worked example | (1,200 − 60) / 22 | 51.8182 | 51.82 | PASS |
| Ch 7 cost-based | 18 × 56.47 + 60 | 1076.4600 | 1076.46 | PASS |
| Ch 7 cost-based | 1,076.46 × 1.15 | 1237.9290 | 1237.93 | PASS |
| Ch 7 allocation | 2,400 × 0.25 | 600.0000 | 600 | PASS |
| Ch 7 allocation | 2,400 × 0.10 | 240.0000 | 240 | PASS |
| Ch 7 allocation | 2,400 − 600 − 240 | 1560.0000 | 1560 | PASS |
| Ch 7 buffer | 9,300 / 350 | 26.5714 | 26.57 | PASS |
| Ch 9 workload | 22 × 0.7 | 15.4000 | 15.4 | PASS |
| Ch 9 workload | 16 / 15.4 × 100 | 103.8961 | 103.90 | PASS |
| Ch 11 contractor | 4 × 56.47 | 225.8800 | 225.88 | PASS |
| Ch 11 contractor | 225.88 − 120 | 105.8800 | 105.88 | PASS |
| Ch 11 weighted | 0.35×4+0.25×3+0.20×3+0.20×2 | 3.1500 | 3.15 | PASS |
| Ch 11 weighted | 0.35×3+0.25×4+0.20×3+0.20×4 | 3.4500 | 3.45 | PASS |
| Ch 11 weighted | 0.35×2+0.25×5+0.20×5+0.20×5 | 3.9500 | 3.95 | PASS |
| Ch 12 annual review | 36,400 / (19.5 × 46) | 40.5797 | 40.58 | PASS |
| Ch 12 annual review | 41,200 / (21 × 46) | 42.6501 | 42.65 | PASS |
| Ch 6 error log | (4 + 3) / 10 × 100 | 70.0000 | 70 | PASS |
| Ch 4 sample week (updated 2 Dec 2026) | 22 × 0.7 | 15.4000 | 15.4 | PASS |
| Ch 4 sample week (updated 2 Dec 2026) | Deliver blocks 2.5 + 2 + 3 + 3 + 3 + 1.5 | 15.0000 | 15 | PASS |
| Ch 4 sample week (updated 2 Dec 2026) | 22 − 15 | 7.0000 | 7 | PASS |
| Ch 4 sample week (updated 2 Dec 2026) | Reserve blocks 1.5 + 1.5 + 2 + 2 | 7.0000 | 7 | PASS |

Result: 30/30 PASS.

Update, 2 Dec 2026: the Chapter 4 sample week previously showed only 3 reserve hours against a stated 22 sellable hours with 15 planned; two reserve blocks (Thursday 2 h, Friday 2 h) were added so the table shows 15 delivery hours plus 7 reserve hours = 22. Four rows above were added and recomputed.
