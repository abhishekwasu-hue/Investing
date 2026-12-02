# EB008 worked-arithmetic check (2 Dec 2026)

Each figure in the EB008 worked examples, including the expansion (Chapters 1–22 and Appendix B), was recomputed in Python. Ch 2 audit figures come from the synthetic time-audit workbook. Ch 5 was corrected before commit: 20 planned blocks at four a week span five weeks, not one month.

| Location | Calculation | Recomputed | Stated | Result |
|---|---|---|---|---|
| Ch 2 audit | sum of minutes | 2670.0000 | 2670 | PASS |
| Ch 2 audit | 2670/60 | 44.5000 | 44.5 | PASS |
| Ch 2 share Client work | 1230/2670×100 | 46.0674 | 46.07 | PASS |
| Ch 2 share Admin | 360/2670×100 | 13.4831 | 13.48 | PASS |
| Ch 2 share Sales | 420/2670×100 | 15.7303 | 15.73 | PASS |
| Ch 2 share Learning | 90/2670×100 | 3.3708 | 3.37 | PASS |
| Ch 2 share Messages | 510/2670×100 | 19.1011 | 19.1 | PASS |
| Ch 2 share Personal | 60/2670×100 | 2.2472 | 2.25 | PASS |
| Ch 2 comparison Client | 44−41 | 3.0000 | 3 | PASS |
| Ch 2 comparison Admin | 10−12 | -2.0000 | -2 | PASS |
| Ch 2 comparison Sales | 13−14 | -1.0000 | -1 | PASS |
| Ch 2 comparison Learning | 5−3 | 2.0000 | 2 | PASS |
| Ch 2 comparison Messages | 12−21 | -9.0000 | -9 | PASS |
| Ch 2 comparison Personal | 3−2 | 1.0000 | 1 | PASS |
| Ch 2 comparison Interruptions | 13−7 | 6.0000 | 6 | PASS |
| Ch 1 triage | 9+14+6+11 | 40.0000 | 40 | PASS |
| Ch 5 focus | 4×90/60 | 6.0000 | 6 | PASS |
| Ch 5 focus | 5 weeks×4 blocks | 20.0000 | 20 | PASS |
| Ch 5 focus | 14/20×100 | 70.0000 | 70 | PASS |
| Ch 5 focus | 20−14 missed | 6.0000 | 6 | PASS |
| Ch 6 delegation | 15+10 | 25.0000 | 25 | PASS |
| Ch 6 delegation | 45−25 | 20.0000 | 20 | PASS |
| Ch 6 delegation | 20×4 | 80.0000 | 80 | PASS |
| Ch 13 capacity | 8×12 | 96.0000 | 96 | PASS |
| Ch 13 capacity | 50+40+30 (corrected 2 Dec) | 120.0000 | 120 | PASS |
| Ch 13 capacity | 50+40 planned after deferring 30 | 90.0000 | 90 | PASS |
| Ch 13 capacity | 96−90 margin | 6.0000 | 6 | PASS |
| Ch 1 example | 58−22−19 done or delegated (corrected 2 Dec) | 17.0000 | (not stated) | PASS |
| Ch 18 money view | 4200+3100−2600 | 4700.0000 | 4700 | PASS |
| Ch 18 money view | 4700−1800 | 2900.0000 | 2900 | PASS |
| Ch 19 milestones | 4+12+6+5+3 | 30.0000 | 30 | PASS |
| Ch 19 margin | 30×0.20 | 6.0000 | 6 | PASS |
| Ch 19 plan | (30+6)/6 weeks | 6.0000 | 6 | PASS |
| Ch 21 record | 17/20×100 | 85.0000 | 85 | PASS |
| Ch 22 change | 2×3 h | 6.0000 | 6 | PASS |
| Ch 22 change | 6×50 | 300.0000 | 300 | PASS |
| App B1 | 12+25+4+26 | 67.0000 | 67 | PASS |
| App B2 | 16+2 | 18.0000 | 18 | PASS |
| App B3 | 6/15×100 | 40.0000 | 40 | PASS |
| App B3 | 12/15×100 | 80.0000 | 80 | PASS |
| App B4 | 7×12 | 84.0000 | 84 | PASS |
| App B4 | 40+30+25+20+15+10 | 140.0000 | 140 | PASS |
| App B4 | 40+25 | 65.0000 | 65 | PASS |
| App B4 | 84−65 | 19.0000 | 19 | PASS |

Result: 44/44 PASS.

**2 December 2026 page review correction.** The previous Ch 13 figures (60, 40 and 30 hours) summed correctly, but the two projects kept (60 + 40 = 100 hours) exceeded the stated 96-hour capacity, which contradicted "leaving a small margin". The first estimate is now 50 hours, so the kept projects total 90 hours with a 6-hour margin. The Ch 1 example now counts 58 items (was 67) so that it no longer duplicates the Appendix B1 translator case with different figures; no arithmetic depended on it. The Ch 4 priority example swapped orders 1 and 2 so that the nearest deadline (Thursday) comes first, as rule 1 states.
