# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, file templates/EB007_replenishment_worksheet.xlsx, sheets Replenishment and Count variance

**Functions used and their verification:** AVERAGE, IF, ABS, ROUNDUP, MAX. Only IF and ABS are confirmed on Google's function list in this review; AVERAGE, ROUNDUP and MAX are unverified there.

**1. Business objective.** Set a reorder point for one item from its last eight weeks of sales and decide whether to order now; flag count variances above a value threshold.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** Synthetic HM-101 (row 2): weekly sales B2:I2 = 10, 12, 9, 11, 12, 15, 9, 14; lead time K2 = 2 weeks; safety stock M2 = 6; on hand O2 = 20; on order P2 = 0. Count variance: system 20, counted 19 at unit cost 12.50; threshold F2 = 50. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Enter the eight weeks in B2:I2 and the synthetic values in K2, M2, O2 and P2.
2. Four-week average J2: `=AVERAGE(F2:I2)` (weeks 5-8).
3. Lead-time demand L2: `=J2*K2`. Reorder point N2: `=L2+M2`.
4. Position Q2: `=O2+P2`. Order flag R2: `=IF(Q2<=N2,"YES","NO")`.
5. Order quantity S2: `=IF(R2="YES",MAX(1,ROUNDUP(N2-Q2,0)),0)`. At or below the point, the quantity is at least one unit.
6. Count variance: D3 = counted minus system; F3 = D3 times unit cost; G3 `=IF(ABS(F3)>$F$2,"YES","NO")`.

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** J2 = 12.5; L2 = 25; N2 = 31; Q2 = 20; R2 = YES; S2 = 11 (ROUNDUP of 31 - 20). Count variance: F3 = -12.50; G3 = NO against threshold 50. HM-205 (row 3): J3 = 4.75, N3 = 17.25, S3 = 10. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: J2, N2, R2, S2, S3 match (pass). Position exactly at reorder point (O2 = 31): R2 = YES and S2 = 1 (pass; this was a defect before this review: S2 was 0). Threshold 5: G3 = YES, G4 = NO, G5 = YES (pass). Results: ebooks/business_workbook_fixture_results_2026-11-29.md.

**8. Common errors and edge cases.** A count variance can be negative: the threshold uses the absolute value. Mixing units (for example lead time in days with weekly sales) gives a wrong reorder point: keep both in weeks. The minimum-one-unit rule at equality is a choice made in this workbook; the owner has not yet approved it as the business rule.

**9. Business implementation guidance.** Recalculate the reorder point after each lead-time change. Review the safety stock each quarter. Keep the count sheet with a date and the name of the counter.

**10. Limitations and unverified points.** The rule 'order when position is at or below the point' and the minimum of one unit are workbook choices, not a verified rule of any supplier or business. ROUNDUP and AVERAGE are not confirmed on Google's function list in this review. Excel and Google Sheets not tested directly.
