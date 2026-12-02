# EB006 worked-arithmetic check (1 Dec 2026)

Each figure in the EB006 worked examples was recomputed in Python. Aging shares are stated in the text to one decimal (13.8, 15.4, 36.9, 33.8). This check covers arithmetic only; it is not a review of accounting treatment, which remains with a qualified accountant (specialist gate).

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 4 reconciliation | 12,400 + 800 − 1,150 | 12050.0000 | 12050 | PASS |
| Ch 4 non-zero | 12,400 + 800 − 1,235 | 11965.0000 | 11965 | PASS |
| Ch 4 non-zero | 12,050 − 11,965 | 85.0000 | 85 | PASS |
| Ch 3 extraction | 380 + 76 | 456.0000 | 456 | PASS |
| Ch 5 aging share current | 450 / 3,250 × 100 | 13.8462 | 13.85 | PASS |
| Ch 5 aging share 1-30 | 500 / 3,250 × 100 | 15.3846 | 15.38 | PASS |
| Ch 5 aging share 31-60 | 1200 / 3,250 × 100 | 36.9231 | 36.92 | PASS |
| Ch 5 aging share over 60 | 1100 / 3,250 × 100 | 33.8462 | 33.85 | PASS |
| Ch 5 aging total | 450+500+1,200+1,100 | 3250.0000 | 3250 | PASS |
| Ch 8 cash | 9,000+14,000−12,500 | 10500.0000 | 10500 | PASS |
| Ch 8 cash | 10,500+11,000−13,200 | 8300.0000 | 8300 | PASS |
| Ch 8 cash | 8,300+15,200−12,900 | 10600.0000 | 10600 | PASS |
| Ch 8 fall share | 2,200 / 10,500 × 100 | 20.9524 | 20.95 | PASS |
| Ch 11 variance | 3,000 − 2,600 | 400.0000 | 400 | PASS |
| Ch 11 variance % | 400 / 2,600 × 100 | 15.3846 | 15.38 | PASS |
| Ch 11 variance % | −200 / 2,000 × 100 | -10.0000 | -10 | PASS |
| Ch 12 margin | 20,000 / 50,000 × 100 | 40.0000 | 40 | PASS |
| Ch 12 operating | 20,000 − 12,000 | 8000.0000 | 8000 | PASS |
| Ch 12 operating % | 8,000 / 50,000 × 100 | 16.0000 | 16 | PASS |
| Ch 12 break-even | 12,000 / 0.40 | 30000.0000 | 30000 | PASS |
| Ch 17 cost of goods sold | 4,000 + 9,000 − 3,500 | 9500.0000 | 9500 | PASS |
| Ch 5 displayed shares sum (added 2 Dec 2026, page review) | 13.8 + 15.4 + 36.9 + 33.8 | 99.9000 | 99.9 | PASS |

Result: 22/22 PASS. No existing figure was changed in the 2 Dec 2026 page review; the added row checks the new note that the rounded shares add to 99.9%.
