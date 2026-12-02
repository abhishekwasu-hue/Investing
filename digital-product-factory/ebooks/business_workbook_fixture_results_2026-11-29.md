# Business workbook fixture tests (LibreOffice recalculation)

Run: 02 Dec 2026. Actual local recalculation of copies of the packaged templates with synthetic inputs. Expected values are computed independently in Python. Not a test of any live service.

Result: 118/118 checks passed.

| Book | Case | Check | Cell | Expected | Recalculated | Result |
|---|---|---|---|---|---|---|
| EB002 | normal | billable hours = 46 x 22 | Capacity!B4 | 1012 | 1012 | PASS |
| EB002 | normal | required rate = 40000 / 1012 | Capacity!B6 | 39.52569169960474 | 39.5256916996047 | PASS |
| EB002 | normal | plannable hours = 22 x (1 - 0.3) | Capacity!B8 | 15.399999999999999 | 15.4 | PASS |
| EB002 | zero working weeks | billable hours = 0 | Capacity!B4 | 0 | 0 | PASS |
| EB002 | zero working weeks | required rate blank (no #DIV/0!) | Capacity!B6 | '' | None | PASS |
| EB003 | normal | total variance = 1970 - 1930 | Budget variance!D6 | 40 | 40 | PASS |
| EB003 | normal | Software 340 vs 300 is over 10% | Budget variance!F2 | 'YES' | 'YES' | PASS |
| EB003 | normal | Rent on budget | Budget variance!F3 | 'NO' | 'NO' | PASS |
| EB003 | normal | Supplies 310 vs 250 is over 10% | Budget variance!F4 | 'YES' | 'YES' | PASS |
| EB003 | normal | Travel under budget | Budget variance!F5 | 'NO' | 'NO' | PASS |
| EB003 | zero budget line | variance % blank when budget is 0 | Budget variance!E3 | '' | None | PASS |
| EB003 | zero budget line | flag blank when budget is 0 | Budget variance!F3 | '' | None | PASS |
| EB004 | normal | enquiry rate week 1 = 20/400 | Weekly measures!F2 | 0.05 | 0.05 | PASS |
| EB004 | normal | average enquiry rate weeks 1-4 | Weekly measures!F12 | 0.05024222140717648 | 0.0502422214071765 | PASS |
| EB004 | normal | average enquiry rate weeks 5-8 | Weekly measures!F13 | 0.055027780331117035 | 0.055027780331117 | PASS |
| EB004 | normal | change weeks 5-8 vs 1-4 | Weekly measures!F14 | 0.004785558923940558 | 0.00478555892394056 | PASS |
| EB004 | week 8 missing | rate blank for missing visits | Weekly measures!F9 | '' | None | PASS |
| EB004 | week 8 missing | all-weeks average refuses incomplete data | Weekly measures!F11 | 'INCOMPLETE' | 'INCOMPLETE' | PASS |
| EB004 | week 8 missing | weeks 1-4 still complete | Weekly measures!F12 | 0.05024222140717648 | 0.0502422214071765 | PASS |
| EB004 | week 8 missing | weeks 5-8 refuse incomplete data | Weekly measures!F13 | 'INCOMPLETE' | 'INCOMPLETE' | PASS |
| EB005 | normal | share within standard = 7 YES / 8 records | Response log!D12 | 0.875 | 0.875 | PASS |
| EB005 | normal | median hours all = 21 | Response log!D11 | 21 | 21 | PASS |
| EB005 | normal | median hours Priority = 16 | Response log!D13 | 16 | 16 | PASS |
| EB005 | normal | C06 30h vs 24h standard | Response log!F7 | 'NO' | 'NO' | PASS |
| EB005 | one hours value missing | blank hours not counted as YES | Response log!F2 | '' | None | PASS |
| EB005 | one hours value missing | share uses 7 answered records | Response log!D12 | 0.8571428571428571 | 0.857142857142857 | PASS |
| EB005 | one hours value missing | median ignores blank | Response log!D11 | 22 | 22 | PASS |
| EB005 | all hours missing | share blank when no records (no #DIV/0!) | Response log!D12 | '' | None | PASS |
| EB006 | normal | adjusted bank = 12400 + 800 - 1150 | Reconciliation!B5 | 12050 | 12050 | PASS |
| EB006 | normal | difference = 0 | Reconciliation!B7 | 0 | 0 | PASS |
| EB006 | normal | status | Reconciliation!B8 | 'Reconciled' | 'Reconciled' | PASS |
| EB006 | normal | current bucket | Receivables aging!D8 | 450 | 450 | PASS |
| EB006 | normal | 1-30 days bucket | Receivables aging!D9 | 500 | 500 | PASS |
| EB006 | normal | 31-60 days bucket | Receivables aging!D10 | 1200 | 1200 | PASS |
| EB006 | normal | over 60 days bucket | Receivables aging!D11 | 1100 | 1100 | PASS |
| EB006 | normal | buckets equal invoice total | Receivables aging!D13 | 'YES' | 'YES' | PASS |
| EB006 | normal | closing cash month 3 | Cash movement!E4 | 10600 | 10600 | PASS |
| EB006 | deposit in transit blank | blank input cannot show Reconciled | Reconciliation!B8 | 'INCOMPLETE INPUT' | 'INCOMPLETE INPUT' | PASS |
| EB007 | normal | 4-week average HM-101 | Replenishment!J2 | 12.5 | 12.5 | PASS |
| EB007 | normal | reorder point HM-101 = 25 + 6 | Replenishment!N2 | 31 | 31 | PASS |
| EB007 | normal | HM-101 at or below point | Replenishment!R2 | 'YES' | 'YES' | PASS |
| EB007 | normal | order quantity = roundup(43.5 - 20), cycle 1 week | Replenishment!S2 | 24 | 24 | PASS |
| EB007 | normal | order quantity HM-205 = roundup(22.0 - 8) | Replenishment!S3 | 14 | 14 | PASS |
| EB007 | position exactly at reorder point | flag at equality | Replenishment!R2 | 'YES' | 'YES' | PASS |
| EB007 | position exactly at reorder point | at reorder point: roundup(43.5 - 31) | Replenishment!S2 | 13 | 13 | PASS |
| EB007 | count threshold 5 | -12.5 value above threshold 5 | Count variance!G3 | 'YES' | 'YES' | PASS |
| EB007 | count threshold 5 | no variance | Count variance!G4 | 'NO' | 'NO' | PASS |
| EB007 | count threshold 5 | -24 above threshold 5 | Count variance!G5 | 'YES' | 'YES' | PASS |
| EB008 | normal | total logged minutes | Time audit!B8 | 2670 | 2670 | PASS |
| EB008 | normal | client share | Time audit!D2 | 0.4606741573033708 | 0.460674157303371 | PASS |
| EB008 | normal | shares total 100% | Time audit!D8 | 1.0 | 1 | PASS |
| EB008 | normal | client change in points | Audit comparison!D2 | 3.0 | 3 | PASS |
| EB008 | normal | interruptions change in points | Audit comparison!D8 | 6.0 | 6 | PASS |
| EB008 | all minutes zero | share blank when total is 0 (no #DIV/0!) | Time audit!D2 | '' | None | PASS |
| EB008 | all minutes zero | sum of blanks = 0 | Time audit!D8 | 0 | 0 | PASS |
| EB009 | normal | monthly units = 20 x 22 x 4 | Running cost!B5 | 1760 | 1760 | PASS |
| EB009 | normal | estimated cost = 20 + 0 overage | Running cost!B11 | 20 | 20 | PASS |
| EB009 | normal | failure rate enquiry intake | Test and run log summary!G2 | 0.011111111111111112 | 0.0111111111111111 | PASS |
| EB009 | normal | exception rate availability | Test and run log summary!H3 | 0.11666666666666667 | 0.116666666666667 | PASS |
| EB009 | normal | outcomes equal runs | Test and run log summary!H4 | 'YES' | 'YES' | PASS |
| EB009 | runs per day 120 | units above included | Running cost!B7 | 8560 | 8560 | PASS |
| EB009 | runs per day 120 | overage cost = 8560 x 0.01 | Running cost!B10 | 85.6 | 85.6 | PASS |
| EB009 | runs per day 120 | estimated monthly cost | Running cost!B11 | 105.6 | 105.6 | PASS |
| EB009 | runs zero for enquiry intake | failure rate blank when runs = 0 | Test and run log summary!G2 | '' | None | PASS |
| EB009 | runs zero for enquiry intake | outcomes no longer equal runs | Test and run log summary!H4 | 'NO' | 'NO' | PASS |
| EB010 | normal | subscription with tax | Rupee cost!B8 | 1180 | 1180 | PASS |
| EB010 | normal | extra units | Rupee cost!B7 | 150 | 150 | PASS |
| EB010 | normal | extra cost with tax = 150 x 1.5 x 1.18 | Rupee cost!B9 | 265.5 | 265.5 | PASS |
| EB010 | normal | estimated monthly cost | Rupee cost!B10 | 1445.5 | 1445.5 | PASS |
| EB010 | plan price missing | blank input cannot show a cost | Rupee cost!B10 | 'INCOMPLETE INPUT' | 'INCOMPLETE INPUT' | PASS |
| EB010 | units within included | no extra units | Rupee cost!B7 | 0 | 0 | PASS |
| EB010 | units within included | cost equals subscription with tax | Rupee cost!B10 | 1180 | 1180 | PASS |
| EB002 | reserve not billable | rate on plannable hours = 40000 / (46 x 15.4) | Capacity!B11 | 56.46527385657821 | 56.4652738565782 | PASS |
| EB002 | reserve not billable | no floor entered | Capacity!B13 | 'Enter floor rate' | 'Enter floor rate' | PASS |
| EB002 | floor 30 entered | 39.53 at or above floor 30 | Capacity!B13 | 'Meets floor' | 'Meets floor' | PASS |
| EB002 | zero weeks, plannable rate | plannable-hours rate blank when capacity is 0 | Capacity!B11 | '' | None | PASS |
| EB004 | blank enquiries week 2 | blank enquiries do not count as zero | Weekly measures!F3 | '' | None | PASS |
| EB004 | blank enquiries week 2 | weeks 1-4 incomplete | Weekly measures!F12 | 'INCOMPLETE' | 'INCOMPLETE' | PASS |
| EB004 | zero enquiries week 2 | zero enquiries is a valid zero rate | Weekly measures!F3 | 0 | 0 | PASS |
| EB004 | negative enquiries week 2 | negative enquiries blocked | Weekly measures!F3 | '' | None | PASS |
| EB005 | Priority hours missing (C04) | Priority median of 6, 22, 30 (blank excluded, not zero) | Response log!D13 | 22 | 22 | PASS |
| EB005 | no Priority cases | no Priority records gives blank | Response log!D13 | '' | None | PASS |
| EB005 | all hours blank, medians | overall median blank | Response log!D11 | '' | None | PASS |
| EB005 | all hours blank, medians | Priority median blank | Response log!D13 | '' | None | PASS |
| EB005 | standard missing (C01) | missing standard not counted | Response log!F2 | '' | None | PASS |
| EB005 | standard missing (C01) | share uses 7 comparable records (6 YES) | Response log!D12 | 0.8571428571428571 | 0.857142857142857 | PASS |
| EB009 | offsetting row errors | row 2 outcomes exceed runs | Test and run log summary!I2 | 'NO' | 'NO' | PASS |
| EB009 | offsetting row errors | row 3 outcomes below runs | Test and run log summary!I3 | 'NO' | 'NO' | PASS |
| EB009 | offsetting row errors | aggregate check refuses offsetting errors | Test and run log summary!H4 | 'NO' | 'NO' | PASS |
| EB002 | floor 45 (reserve treatment matters) | sellable-hours rate 39.53 below 45 | Capacity!B13 | 'Below floor' | 'Below floor' | PASS |
| EB002 | floor 45 (reserve treatment matters) | plannable-hours rate 56.47 at or above 45 | Capacity!B14 | 'Meets floor' | 'Meets floor' | PASS |
| EB007 | after order received (position at target) | position above reorder point: no re-order | Replenishment!R2 | 'NO' | 'NO' | PASS |
| EB007 | after order received (position at target) | no quantity | Replenishment!S2 | 0 | 0 | PASS |
| EB007 | zero demand at reorder point | zero average demand | Replenishment!J2 | 0 | 0 | PASS |
| EB007 | zero demand at reorder point | target equals position: no order | Replenishment!R2 | 'NO' | 'NO' | PASS |
| EB007 | zero demand at reorder point | no quantity | Replenishment!S2 | 0 | 0 | PASS |
| EB007 | HM-310 above reorder point | order-up-to 31.25 + 21.25 | Replenishment!T4 | 52.5 | 52.5 | PASS |
| EB007 | HM-310 above reorder point | position 40 above point 31.25 | Replenishment!R4 | 'NO' | 'NO' | PASS |
| EB007 | HM-310 above reorder point | no quantity | Replenishment!S4 | 0 | 0 | PASS |
| EB009 | blank row is INCOMPLETE, not YES | blank row | Test and run log summary!I2 | 'INCOMPLETE' | 'INCOMPLETE' | PASS |
| EB009 | blank row is INCOMPLETE, not YES | aggregate refuses incomplete row | Test and run log summary!H4 | 'NO' | 'NO' | PASS |
| EB009 | genuine zero-run row is YES | all counts entered as zero | Test and run log summary!I2 | 'YES' | 'YES' | PASS |
| EB009 | genuine zero-run row is YES | other row unchanged | Test and run log summary!I3 | 'YES' | 'YES' | PASS |
| EB009 | negative count | negative count refused | Test and run log summary!I2 | 'INVALID' | 'INVALID' | PASS |
| EB009 | non-whole count | non-whole count refused | Test and run log summary!I2 | 'INVALID' | 'INVALID' | PASS |
| EB007 | negative sales | negative sales refused | Replenishment!V2 | 'INVALID' | 'INVALID' | PASS |
| EB007 | negative sales | no flag on invalid input | Replenishment!R2 | 'CHECK INPUTS' | 'CHECK INPUTS' | PASS |
| EB007 | negative sales | no quantity on invalid input | Replenishment!S2 | 0 | 0 | PASS |
| EB007 | order cycle zero | zero order cycle refused | Replenishment!V3 | 'INVALID' | 'INVALID' | PASS |
| EB007 | missing lead time | missing lead time | Replenishment!V2 | 'INCOMPLETE' | 'INCOMPLETE' | PASS |
| EB007 | missing lead time | no flag on incomplete input | Replenishment!R2 | 'CHECK INPUTS' | 'CHECK INPUTS' | PASS |
| EB007 | valid rows show OK | complete valid row | Replenishment!V2 | 'OK' | 'OK' | PASS |
| EB007 | valid rows show OK | HM-310 complete | Replenishment!V4 | 'OK' | 'OK' | PASS |
| EB007 | shortage above threshold | value of variance = -5 x 12.50 | Count variance!F3 | -62.5 | -62.5 | PASS |
| EB007 | shortage above threshold | shortage of 62.50 flagged at threshold 50 | Count variance!G3 | 'YES' | 'YES' | PASS |
| EB007 | gain above threshold | value of variance = +5 x 12.50 | Count variance!F3 | 62.5 | 62.5 | PASS |
| EB007 | gain above threshold | gain of 62.50 flagged at threshold 50 | Count variance!G3 | 'YES' | 'YES' | PASS |
| EB007 | shortage exactly at threshold | 62.50 is not above a threshold of 62.50 | Count variance!G3 | 'NO' | 'NO' | PASS |
