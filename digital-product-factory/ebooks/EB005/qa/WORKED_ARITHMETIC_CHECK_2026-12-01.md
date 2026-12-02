# EB005 worked-arithmetic check (1 Dec 2026)

Each figure in the new EB005 worked examples was recomputed in Python. Ch 5 states 68% (68.18 rounded). Ch 6 tracker values match the fixture tests for the packaged workbook.

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 3 scored enquiry A | 2+2+1+2 | 7.0000 | 7 | PASS |
| Ch 3 scored enquiry B | 2+1+0+1 | 4.0000 | 4 | PASS |
| Ch 3 scored enquiry C | 1+0+0+1 | 2.0000 | 2 | PASS |
| Ch 3 review | 5/12×100 | 41.6667 | 41.67 | PASS |
| Ch 3 review | 1/6×100 | 16.6667 | 16.67 | PASS |
| Ch 3 review | 6/20×100 | 30.0000 | 30.0 | PASS |
| Ch 5 pipeline | 22/40×100 | 55.0000 | 55 | PASS |
| Ch 5 pipeline | 15/22×100 | 68.1818 | 68.18 | PASS |
| Ch 5 pipeline | 6/15×100 | 40.0000 | 40 | PASS |
| Ch 5 pipeline | 6/40×100 | 15.0000 | 15 | PASS |
| Ch 6 tracker | median of all eight | 21.0000 | 21 | PASS |
| Ch 6 tracker | median Priority (6,10,22,30) | 16.0000 | 16 | PASS |
| Ch 6 tracker | median Standard (15,20,30,60) | 25.0000 | 25 | PASS |
| Ch 6 tracker | 7/8×100 | 87.5000 | 87.5 | PASS |
| Ch 9 sampling | max(10, 0.05×160) | 10.0000 | 10 | PASS |
| Ch 9 sampling | max(10, 0.05×400) | 20.0000 | 20 | PASS |
| Ch 10 plan hours (superseded 2 Dec 2026) | 5×2+4+5×2+5×2+4 | 38.0000 | 38 | replaced by the row below |
| Ch 10 plan hours (rebuilt by phase, 2 Dec 2026) | 14+10+10+4 | 38.0000 | 38 | PASS |
| Ch 10 average hours per week | 38÷(60÷7) | 4.4333 | about four to five | PASS |
| Ch 11 discount volume (added 2 Dec 2026) | 0.40÷(0.40−0.10) | 1.3333 | about a third more (≈1.33) | PASS |

Result: 17/17 PASS (1 Dec 2026). Update 2 Dec 2026: the Ch 10 plan table was regrouped by phase day ranges; the total is unchanged at 38 hours. Two rows added, both PASS: 19/19 current rows PASS.
