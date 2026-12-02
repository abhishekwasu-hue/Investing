# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, with the cost and test log workbook supplied with this book (EB009_cost_and_test_log.xlsx). The expected-versus-actual test matrix is a text template in this tutorial, not a live automation.

**Functions used:** division, IF, MAX, MIN, SUM, COUNT, COUNTIF, OR and INT. All eight named functions appear on Google's Sheets function list and on Microsoft's list of Excel functions (see References).

**1. Business objective.** Check run-log arithmetic and cost estimates, and record each automation test as expected result, actual result and evidence before go-live.

**2. Required tools.** The tool above, and the cost and test log workbook supplied with this book (sheets Running cost and Test and run log summary).

**3. Synthetic input preparation.** Synthetic running cost: runs per day B2 = 20; days per month B3 = 22; billable steps per run B4 = 4; included units B6 = 2000; plan price B8 = 20; overage rate B9 = 0.01. Example values only, not prices. Synthetic log: Enquiry intake 180 runs, 166 success, 9 exception, 3 retried, 2 failed; Availability confirmation 120 runs, 101 success, 14 exception, 2 retried, 3 failed. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Running cost: B5 `=B2*B3*B4`; B7 `=MAX(0,B5-B6)`; B10 `=B7*B9`; B11 `=B8+B10`.
2. Log: G2 `=IF(B2=0,"",F2/B2)` (failure rate); H2 `=IF(B2=0,"",D2/B2)` (exception rate); same for row 3.
3. Row check: column I `=IF(COUNT(B2:F2)<5,"INCOMPLETE",IF(OR(MIN(B2:F2)<0,B2<>INT(B2),C2<>INT(C2),D2<>INT(D2),E2<>INT(E2),F2<>INT(F2)),"INVALID",IF(SUM(C2:F2)=B2,"YES","NO")))` (same for row 3). Enter every count, including genuine zeros: a blank cell gives INCOMPLETE, never YES. Aggregate check H4: `=IF(COUNTIF(I2:I3,"YES")=2,"YES","NO")`. The aggregate alone can hide offsetting errors across rows; the row check cannot.
4. Test matrix (copy into a new sheet): columns Case, Input, Expected, Actual, PASS/FAIL, Evidence. Write Expected before running the case. Mark PASS only if the whole expected result matches.
5. After any change, re-run every case in the matrix, not only the changed one (regression).

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B5 = 1,760; B7 = 0; B11 = 20 (example values). Enquiry intake failure rate = 1.11%; availability exception rate = 11.67%; H4 = YES. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** The workbook was recalculated in LibreOffice Calc when this edition was prepared. Normal case: B5, B11, G2, H3 and H4 match (pass). 120 runs per day: B7 = 8,560, B10 = 85.60, B11 = 105.60 (pass). Zero runs for Enquiry intake: G2 blank and H4 = NO, which correctly flags that the outcomes no longer add up to the runs (pass). A row left blank showed INCOMPLETE and H4 = NO; a row with every count entered as zero showed YES; two rows with errors that cancel out in the totals each showed NO, and H4 = NO (pass). The automation test matrix in step 4 was not run, because it is a template for your own automation; no live automation was built for this book.

**8. Common errors and edge cases.** A test marked PASS without its evidence (a screenshot, a log line, or a row export) is not a test record. Testing only the case that was changed misses breaks elsewhere: always re-run the full matrix. The plan price and overage rate are example values and must be replaced from the vendor's page with its date.

**9. Business implementation guidance.** Keep the matrix with the design card. Attach evidence for each FAIL and re-run it after the fix. Record the date and the tester.

**10. Limitations.** No live automation was tested. The formulas were recalculated in LibreOffice only; they were not run in Excel or Google Sheets, so check the results against step 6 the first time you open the workbook in your own tool. Platform billing rules and prices are not stated in this book; the cost sheet holds example values only.
