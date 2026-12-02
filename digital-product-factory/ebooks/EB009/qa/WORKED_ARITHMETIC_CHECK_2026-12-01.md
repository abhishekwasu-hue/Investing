# EB009 worked-arithmetic check (2 Dec 2026)

Each figure in the EB009 worked examples, including the expansion (Chapters 1–22 and Appendix B), was recomputed in Python. Ch 7 and Ch 8 figures use the synthetic values in the supplied workbook and tutorial; plan figures are examples, not platform prices. Ch 3 and Ch 8 were aligned before commit (440 runs a month in both). Percentages are rounded as stated in the text.

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 1 score | 3+2+3+3+3 | 14.0000 | 14 | PASS |
| Ch 1 score | 2+2+2+1+2 | 9.0000 | 9 | PASS |
| Ch 1 score | 2+3+1+1+1 | 8.0000 | 8 | PASS |
| Ch 1 baseline | 110×3 | 330.0000 | 330 | PASS |
| Ch 1 baseline | 330/60 | 5.5000 | 5.5 | PASS |
| Ch 2 sample | 7+1 passes | 8.0000 | 8 | PASS |
| Ch 3 card | 440×3 | 1320.0000 | 1320 | PASS |
| Ch 5 table | 8+7+6+5+4 | 30.0000 | 30 | PASS |
| Ch 5 table | 8+6+5+5+2 | 26.0000 | 26 | PASS |
| Ch 5 table | 0+1+0+0+1 | 2.0000 | 2 | PASS |
| Ch 5 table | 0+0+1+0+1 | 2.0000 | 2 | PASS |
| Ch 5 rate | 26/30×100 | 86.6667 | 86.7 | PASS |
| Ch 7 Intake | outcomes sum | 180.0000 | 180 | PASS |
| Ch 7 Intake | 166/180×100 | 92.2222 | 92.22 | PASS |
| Ch 7 Intake | 9/180×100 | 5.0000 | 5.0 | PASS |
| Ch 7 Intake | 3/180×100 | 1.6667 | 1.67 | PASS |
| Ch 7 Intake | 2/180×100 | 1.1111 | 1.11 | PASS |
| Ch 7 Availability | outcomes sum | 120.0000 | 120 | PASS |
| Ch 7 Availability | 101/120×100 | 84.1667 | 84.17 | PASS |
| Ch 7 Availability | 14/120×100 | 11.6667 | 11.67 | PASS |
| Ch 7 Availability | 2/120×100 | 1.6667 | 1.67 | PASS |
| Ch 7 Availability | 3/120×100 | 2.5000 | 2.5 | PASS |
| Ch 7 both | 267/300×100 | 89.0000 | 89.0 | PASS |
| Ch 7 both | 23/300×100 | 7.6667 | 7.67 | PASS |
| Ch 7 both | 5/300×100 | 1.6667 | 1.67 | PASS |
| Ch 8 cost | 20×22×4 | 1760.0000 | 1760 | PASS |
| Ch 8 cost | 120×22×4 | 10560.0000 | 10560 | PASS |
| Ch 8 cost | 10560−2000 | 8560.0000 | 8560 | PASS |
| Ch 8 cost | 8560×0.01 | 85.6000 | 85.6 | PASS |
| Ch 8 cost | 20+85.60 | 105.6000 | 105.6 | PASS |
| Ch 8 value | 440×3 | 1320.0000 | 1320 | PASS |
| Ch 8 value | 1320/60 | 22.0000 | 22 | PASS |
| Ch 8 value | 22×5 | 110.0000 | 110 | PASS |
| Ch 8 value | 4×15 | 60.0000 | 60 | PASS |
| Ch 8 value | 110+60 | 170.0000 | 170 | PASS |
| Ch 8 value | 1320−170 | 1150.0000 | 1150 | PASS |
| Ch 8 value | 1150/60 | 19.1667 | 19.2 | PASS |
| Ch 8 value | 22/440×100 (5% exceptions) | 5.0000 | 5.0 | PASS |
| Ch 15 extraction | 43+7 | 50.0000 | 50 | PASS |
| Ch 15 extraction | 4+2+1 | 7.0000 | 7 | PASS |
| Ch 17 approvals | 96+18+6 | 120.0000 | 120 | PASS |
| Ch 17 approvals | 96/120×100 | 80.0000 | 80 | PASS |
| Ch 19 reconciliation | 59+4+1 | 64.0000 | 64 | PASS |
| Ch 21 value | 60×6 | 360.0000 | 360 | PASS |
| Ch 21 value | 60×1.5+30 | 120.0000 | 120 | PASS |
| Ch 21 value | 360−120 | 240.0000 | 240 | PASS |
| Ch 21 value | 240/60 | 4.0000 | 4 | PASS |
| Ch 21 value | 18/60×100 | 30.0000 | 30 | PASS |
| Ch 21 value | 2/60×100 | 3.3333 | 3.0 | PASS |
| App B1 | 70×3 | 210.0000 | 210 | PASS |
| App B3 | 26/30×100 | 86.6667 | 86.7 | PASS |
| App B3 | 28/30×100 | 93.3333 | 93.3 | PASS |
| App B4 | 38+2+1 | 41.0000 | 41 | PASS |
| Ch 8 formula (corrected 2 Dec page review) | 20 + max(0, 1760−2000)×0.01 | 20.0000 | 20.00 | PASS |
| Ch 8 formula (corrected 2 Dec page review) | 20 + max(0, 10560−2000)×0.01 | 105.6000 | 105.60 | PASS |

Result: 55/55 PASS. (2 Dec page review: the Chapter 8 monthly-cost formula text was corrected to plan price + overage on units above the included amount, which is what the worksheet and the worked table already used; no stated figure changed.)
