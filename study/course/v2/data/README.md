# v2 merged FUT 5M volume (near-month, front contract only)
Built by merging every stored front-month FUT 5M file in trade-data: futures/, futures_volume/, live_export/2026-10-13*, banknifty/vps_history/, review/diagnosis_today/2026-10-21/*/inputs and review/vps_days/*.
`_all` files (front + next contract mixed) and SENSEX are excluded. Duplicate timestamps keep the last copy. Session is 09:15–15:30 IST.
- NIFTY_FUT_5M_merged.csv: 35 full days, 2026-09-07 to 2026-10-28
- BANKNIFTY_FUT_5M_merged.csv: 30 full days, 2026-09-15 to 2026-10-28
The Trade VPS is not active, so there is no newer collector data.

## ⚠️ Do not use these merged files as near-month volume
The QA check found that the merged series mixes contracts. Some sessions alternate between two price levels above spot, some bars have close = spot with volume 0, and the series before the September expiry is next-month data. Ch26/Ch16 use only the files labelled near-month ("27 OCT 26"), through `lib/f_futclean.py`: NIFTY has 11 days, BANKNIFTY 14. Proof chart: `qa_fut_merged.png`.
