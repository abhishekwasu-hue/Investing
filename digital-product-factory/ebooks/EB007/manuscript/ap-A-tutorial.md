# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB007_replenishment_worksheet.xlsx, sheets Replenishment and Count variance

**Functions used and their verification:** AVERAGE, IF, AND, ABS, ROUNDUP. Google's function list (verified verbatim in this review): IF, ABS. AVERAGE, AND and ROUNDUP are NOT confirmed on that list in this review; check them there before use in Google Sheets.

**1. Business objective.** Set a reorder trigger for one item from its last eight weeks of sales, then calculate how much to order to bring stock up to a target. Flag count variances above a value threshold.

**2. Required tools.** The spreadsheet above. No AI step.

**3. Synthetic input preparation.** Invented item HM-101 (row 2): weekly sales B2:I2 = 10, 12, 9, 11, 12, 15, 9, 14; lead time K2 = 2 weeks; safety stock M2 = 6; order cycle U2 = 1 week (input); on hand O2 = 20; on order P2 = 0. Invented item HM-205 (row 3): sales B3:I3 = 4, 5, 3, 4, 6, 5, 4, 4; K3 = 3; M3 = 3; U3 = 1; O3 = 8; P3 = 0. Invented item HM-310 (row 4): sales B4:I4 = 20, 22, 25, 18, 21, 19, 23, 22; K4 = 1; M4 = 10; U4 = 1; O4 = 25; P4 = 15. Count variance (sheet 2): system 20, counted 19, unit cost 12.50; threshold F2 = 50. All values are examples.

**4. Step-by-step instructions.**

1. Enter the synthetic values above. Use weeks for every time value (sales, lead time, order cycle).
2. Four-week average demand J: `=AVERAGE(F2:I2)` (weeks 5 to 8).
3. Lead-time demand L: `=J2*K2`. Reorder point N (the trigger): `=L2+M2`.
4. Position Q (stock on hand plus on order): `=O2+P2`.
5. Order-up-to level T (the target): `=N2+J2*U2`. This adds one order cycle of average demand to the trigger.
6. Trigger flag R: `=IF(AND(Q2<=N2,T2>Q2),"YES","NO")`. An order is raised only when the position is at or below the trigger and the target is above the position.
7. Order quantity S: `=IF(R2="YES",ROUNDUP(T2-Q2,0),0)`. The quantity brings the position up to the target. No minimum order quantity is applied.
8. Count variance: in sheet Count variance, D3 = counted minus system; F3 = D3 times unit cost; G3 `=IF(ABS(F3)>$F$2,"YES","NO")`.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output (calculated by hand from the synthetic values).**
- HM-101: J2 = 12.5; L2 = 25; N2 = 31; T2 = 43.5; Q2 = 20; R2 = YES; S2 = 24 (ROUNDUP of 43.5 - 20).
- HM-205: J3 = 4.75; N3 = 17.25; T3 = 22.0; Q3 = 8; R3 = YES; S3 = 14.
- HM-310: J4 = 21.25; N4 = 31.25; T4 = 52.5; Q4 = 40; R4 = NO; S4 = 0 (position above the trigger).
- Boundary, position at the trigger (O2 = 31): R2 = YES; S2 = 13 (ROUNDUP of 43.5 - 31).
- Position at target (O2 = 43.5): R2 = NO; S2 = 0. The order is not raised again.
- Zero demand (B2:I2 = 0, O2 = 6): J2 = 0; T2 = N2 = 6; R2 = NO; S2 = 0. Equal values give no order.
- Count variance: F3 = -12.50; G3 = NO against threshold 50.

**7. Actual tested output.** LibreOffice headless recalculation of the packaged template, 29 Nov 2026. Normal case: J2, N2, R2, S2 = 24 and S3 = 14 match the expected values (pass). Boundary at the trigger: S2 = 13 (pass). Position at target: R2 = NO (pass). Zero demand: S2 = 0 (pass). HM-310: T4 = 52.5, R4 = NO (pass). Count threshold 5: G3 = YES, G4 = NO, G5 = YES (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md. Excel and Google Sheets were not tested directly.

**8. Common errors and edge cases.** Before this correction the quantity was ROUNDUP(N - Q) with a minimum of one unit. That brought the position only to the trigger, so the next check raised another order. The order-up-to rule fixes this. Mixing units (lead time in days with weekly sales) gives a wrong trigger: keep every time value in weeks. A count variance can be negative; the threshold uses the absolute value.

**9. Business implementation guidance.** Recalculate the trigger after each lead-time change. Review the safety stock and the order cycle with the supplier's actual delivery pattern. Keep the count sheet with a date and the name of the counter.

**10. Limitations and unverified points.** The policy is a standard order-up-to rule (see ebooks/EB007/qa/REORDER_POLICY_RESEARCH_2026-11-29.md for the sources). The choice of order cycle, safety stock and service level is the owner's decision; the workbook shows them as inputs. Demand is treated as stable over the four-week window; seasonal or promotional demand is not modelled. ROUNDUP, AND and AVERAGE are not confirmed on Google's function list in this review.
