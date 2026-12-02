# EB010 worked-arithmetic check (2 Dec 2026)

Each figure in the EB010 worked examples, including the expansion (Chapters 1–22 and Appendix B), was recomputed in Python. Ch 6 uses the example values in the supplied rupee worksheet; the tax figure of 18 is an example input, not a statement of any rate. Ch 3 checks only the arithmetic of figures printed on a document, never the tax treatment. Percentages are rounded as stated.

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 1 score | 2+1+2+1+1 | 7.0000 | 7 | PASS |
| Ch 1 score | 2+1+2+2+2 | 9.0000 | 9 | PASS |
| Ch 1 baseline | 85×8 | 680.0000 | 680 | PASS |
| Ch 1 baseline | 680/60 | 11.3333 | 11.33 | PASS |
| Ch 2 review | 3+2 corrections | 5.0000 | 5 | PASS |
| Ch 3 tracker | 0+3+5 | 8.0000 | 8 | PASS |
| Ch 3 tracker | 0+2+0 | 2.0000 | 2 | PASS |
| Ch 3 tracker | 142+61+38 | 241.0000 | 241 | PASS |
| Ch 3 tracker | 3+2+61 | 66.0000 | 66 | PASS |
| Ch 3 tracker | 5+0+38 | 43.0000 | 43 | PASS |
| Ch 3 tracker | 8+2+241 | 251.0000 | 251 | PASS |
| Ch 3 tracker | 142+66+43 | 251.0000 | 251 | PASS |
| Ch 3 bill | 24500+2205+2205 | 28910.0000 | 28910 | PASS |
| Ch 3 sequence | 1343−1201+1 | 143.0000 | 143 | PASS |
| Ch 3 query | 11800 vs 11600 | 200.0000 | 200 | PASS |
| Ch 4 matching | 12500−12000 | 500.0000 | 500 | PASS |
| Ch 4 reconciliation | 124500+8000−12300 | 120200.0000 | 120200 | PASS |
| Ch 4 reconciliation | 120450−250 | 120200.0000 | 120200 | PASS |
| Ch 5 log | 32/40×100 | 80.0000 | 80 | PASS |
| Ch 5 log | 12/32×100 | 37.5000 | 37.5 | PASS |
| Ch 5 log | 12/40×100 | 30.0000 | 30 | PASS |
| Ch 5 log | 40−32 | 8.0000 | 8 | PASS |
| Ch 6 worksheet | 650−500 | 150.0000 | 150 | PASS |
| Ch 6 worksheet | 1000×1.18 | 1180.0000 | 1180 | PASS |
| Ch 6 worksheet | 150×1.50×1.18 | 265.5000 | 265.5 | PASS |
| Ch 6 worksheet | 1180+265.50 | 1445.5000 | 1445.5 | PASS |
| Ch 6 plans | (1000+400×1.5)×1.18 | 1888.0000 | 1888.0 | PASS |
| Ch 6 plans | 1400×1.18 | 1652.0000 | 1652.0 | PASS |
| Ch 6 plans | 500+400/1.5 | 766.6667 | 767 | PASS |
| Ch 6 trial | 6+4+5+10+7 | 32.0000 | 32 | PASS |
| Ch 6 trial | 3+2+4+5+3 | 17.0000 | 17 | PASS |
| Ch 6 trial | 1+0+2+1+0 | 4.0000 | 4 | PASS |
| Ch 6 trial | 32−17 | 15.0000 | 15 | PASS |
| Ch 8 corrections | 14/60×100 | 23.3333 | 23.3 | PASS |
| Ch 8 corrections | 5/62×100 | 8.0645 | 8.1 | PASS |
| Ch 9 loan | 36×7800 | 280800.0000 | 280800 | PASS |
| Ch 9 loan | 280800−240000 | 40800.0000 | 40800 | PASS |
| Ch 10 review | 92×4 | 368.0000 | 368 | PASS |
| Ch 10 review | 680−368 | 312.0000 | 312 | PASS |
| Ch 10 review | 4/85×100 | 4.7059 | 4.7 | PASS |
| Ch 10 review | 1/92×100 | 1.0870 | 1.1 | PASS |
| Ch 10 review | 4.71−1.09 | 3.6189 | 3.6 | PASS |
| Ch 11 master | 612−47+2 | 567.0000 | 567 | PASS |
| Ch 12 quotes | 2000×42 | 84000.0000 | 84000 | PASS |
| Ch 12 quotes | 2000×40.50+2500 | 83500.0000 | 83500 | PASS |
| Ch 12 quotes | 2000×41+1000 | 83000.0000 | 83000 | PASS |
| Ch 13 stock | 240+500−610 | 130.0000 | 130 | PASS |
| Ch 13 stock | 130−124 | 6.0000 | 6 | PASS |
| Ch 13 reorder | 40×(5+2) | 280.0000 | 280 | PASS |
| Ch 14 ageing | 18000+0+6500 | 24500.0000 | 24500 | PASS |
| Ch 14 ageing | 22500+9000 | 31500.0000 | 31500 | PASS |
| Ch 14 ageing | 6500+14000 | 20500.0000 | 20500 | PASS |
| Ch 14 ageing | 18000+31500+20500 | 70000.0000 | 70000 | PASS |
| Ch 14 ageing | 22500+9000+14000 | 45500.0000 | 45500 | PASS |
| Ch 15 service | 18/640×100 | 2.8125 | 2.8 | PASS |
| Ch 15 service | 16/18×100 | 88.8889 | 88.9 | PASS |
| Ch 16 calendar | 6+3+3 | 12.0000 | 12 | PASS |
| Ch 20 value | 312×2/60 | 10.4000 | 10.4 | PASS |
| Ch 20 value | 10.4×150 | 1560.0000 | 1560 | PASS |
| Ch 20 value | 1560−1445.50 | 114.5000 | 114.5 | PASS |
| Ch 20 overdue | 45500/70000×100 | 65.0000 | 65 | PASS |
| Ch 20 overdue | 28000/72000×100 | 38.8889 | 38.9 | PASS |

Result: 62/62 PASS.
