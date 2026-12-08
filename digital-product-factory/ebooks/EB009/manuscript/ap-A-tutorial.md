# Appendix A: Practical Tutorial

**Tool:** Excel or Google Sheets, with the cost-and-test-log worksheet supplied in the package's worksheets folder. The expected-versus-actual test matrix is a text template in this tutorial, not a live automation.

**Functions used and their verification:** Division, IF, MAX, SUM, COUNT, MIN, INT, OR, COUNTIF. Each of IF, MAX, SUM, COUNT, MIN, INT, OR and COUNTIF was found with a one-line description on Google's published function list when checked on 8 December 2026.

**1. Business objective.** Check run-log arithmetic and cost estimates, and record each automation test as expected result, actual result and evidence before go-live.

**2. Required tools.** The tool above, and the worksheet in the package's worksheets folder.

**3. Synthetic input preparation.** Synthetic running cost: runs per day B2 = 20; days per month B3 = 22; billable steps per run B4 = 4; included units B6 = 2000; plan price B8 = 20; overage rate B9 = 0.01. Example values only, not prices. Synthetic log: Enquiry intake 180 runs, 166 success, 9 exception, 3 retried, 2 failed; Availability confirmation 120 runs, 101 success, 14 exception, 2 retried, 3 failed. Use synthetic values first. Do not enter real personal, client or confidential data until you have checked your tool's data settings.

**4. Step-by-step instructions.**

1. Running cost: B5 `=B2*B3*B4`; B7 `=MAX(0,B5-B6)`; B10 `=B7*B9`; B11 `=B8+B10`.
2. Log: G2 `=IF(B2=0,"",F2/B2)` (failure rate); H2 `=IF(B2=0,"",D2/B2)` (exception rate); same for row 3.
3. Row check: column I `=IF(COUNT(B2:F2)<5,"INCOMPLETE",IF(OR(MIN(B2:F2)<0,B2<>INT(B2),C2<>INT(C2),D2<>INT(D2),E2<>INT(E2),F2<>INT(F2)),"INVALID",IF(SUM(C2:F2)=B2,"YES","NO")))` (same for row 3). Enter every count, including genuine zeros: a blank cell gives INCOMPLETE, never YES. Aggregate check H4: `=IF(COUNTIF(I2:I3,"YES")=2,"YES","NO")`. The aggregate alone can hide offsetting errors across rows; the row check cannot.
4. Test matrix (copy into a new sheet): columns Case, Input, Expected, Actual, PASS/FAIL, Evidence. Write Expected before running the case. Mark PASS only if the whole expected result matches.
5. After any change, re-run every case in the matrix, not only the changed one (regression).

**5. Copy-ready prompt.** Not applicable. This tutorial uses no AI step.

**6. Expected output.** B5 = 1,760; B7 = 0; B11 = 20 (example values). Enquiry intake failure rate = 1.11%; availability exception rate = 11.67%; H4 = YES. (Expected values are calculated by hand or independently; they are not measured output.)

**7. Actual tested output.** Actual local test: LibreOffice headless recalculation, 29 Nov 2026. Normal case: B5, B11, G2, H3 and H4 match (pass). 120 runs per day: B7 = 8,560, B10 = 85.60, B11 = 105.60 (pass). Zero runs for Enquiry intake: G2 blank and H4 = NO, which correctly flags that the outcomes no longer add up to the runs (pass). The automation test matrix was NOT run on a live automation: none was built for this book.

**8. Common errors and edge cases.** A test marked PASS without its evidence (a screenshot, a log line, or a row export) is not a test record. Testing only the case that was changed misses breaks elsewhere: always re-run the full matrix. The plan price and overage rate are example values and must be replaced from the vendor's page with its date.

**9. Business implementation guidance.** Keep the matrix with the design card. Attach evidence for each FAIL and re-run it after the fix. Record the date and the tester.

**10. Limitations and unverified points.** No live automation was tested. Platform billing rules and prices were not verified; the cost sheet holds example values only.
