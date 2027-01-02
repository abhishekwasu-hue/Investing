# Marathi study notes: Elliott Wave + Supply & Demand + Options (Bennett) + Sadowski 9 strategies

Owner: Abhi. Personal study copy (book figures included; do not publish).

- `EW_SD_Marathi_Notes.pdf` / `.html`: the notes (6 parts, mind maps, answer key; 204 pages).
  Black background, Times New Roman + Sakal Marathi (Tiro Devanagari Marathi embedded as fallback), 13 pt.
- Parts: 1 Elliott Wave (Gorman & Kennedy, Frost & Prechter); 2 Supply & Demand (MK ebook, S&D 2024 booklet);
  3 Combined method; 4 Options (Bennett "Trading Volatility", VG ch 7-8, real NIFTY bhavcopy charts from research/course
  ch18 / ch19); 5 Sadowski "9 Advanced and Profitable Trading Strategies".
- Real-data charts: research/course chapter charts (NIFTY / BANKNIFTY 2015-2026) + `img/` (confluence examples, NR7).
- Option trade boxes under charts: premiums are Black-Scholes model values with assumed IV (NIFTY 14%, BANKNIFTY 16%);
  the spot path after entry is real data; strike rule = first strike beyond the chart stop (OPT-FIT OF-Q3 default),
  width NIFTY 200 / BANKNIFTY 500 (example settings).
- Independent review (18 Dec): 26 items fixed (figure numbers, Kennedy entries = break not close, setups (2)(4)(5)(B) /
  trade (3)(5)(A)(C), diagonal invalidation, triangle rules and thrust, depth of correction, wave-5 Fibonacci, MK leg-out rule).
- `src/`: build scripts (were run from /tmp/notes; paths inside point there). `content.py` = all text; `bookfigs.py` = book
  figure list; `mindmap.py`; `opt.py` = option boxes; `build.py` = HTML; PDF printed with Chrome headless.
- `book_figs/`: figures extracted from the books in research/books.
- Study notes for Bennett + Sadowski: research/books/notes/notes_Bennett_TradingVolatility_Sadowski_9Strategies.md

## Added 18 Dec (v5)
- Part 5: 15-minute candlestick sample trades (Sadowski engulfing / long shadow / hammer) on NIFTY (48) and BANKNIFTY (26),
  every signal in the 15M data (NIFTY 1 Jul-13 Oct 2026, BANKNIFTY 13 Jul-9 Oct 2026), one trade at a time per index.
  Turning point = pattern candle makes the 16-candle low / high (example setting). Entry next candle open, stop at the
  pattern extreme, sold strike first strike beyond the stop, NIFTY next Tuesday (>= 1 day), BANKNIFTY monthly (>= 3 days).
  Result A = exit on a 15M close beyond the stop (model value); result B = held to expiry (intrinsic).
- Part 6: Sadowski strategies #1-#9 each with the rules used, results of all signals in the data and picked examples
  (last trade per index + the worst loss + a winner). Scripts: src/samples.py (signals, trades, charts),
  src/samples_render.py (sections); data: src/samples.json; charts: img/samples/.

## Stop rule correction (v6, owner question 18 Dec)
- All chart stops are now price (stop) orders filled on touch (at the open on a gap), as the books give them (Sadowski,
  Kennedy, MK); before, a candle close beyond the level was used (my deviation).
- Strategies whose book gives no stop: #1 momentum reversal and #6 role reversal held to expiry; #2 MA crossover and
  #9 RSI(2) exit only on the book's opposite signal. Their level is used only to place the sold strike (owner setting).
- #3 Heikin-Ashi: book "100 pips flat or local levels" -> local level; #4 swing: book "minor swing / lowest point of the
  correction"; #7 preceding candle; #8 NR candle's other end.

## v7 (owner correction 18 Dec): Part 5 replaced by full-process trades
Owner: a trade is never taken on a single candle; examples must follow the whole process (mind map "ट्रेडचा क्रम").
Part 5 now = 26 full-process setups (owner's vision_method plan A): trend (Daily for 15M, Weekly for daily) -> 1H / daily leg
being corrected, area .382-.786, rule level = leg start -> A-B-C correction against the trend, C reaches / passes A, weakening
(correction points per bar < impulse) -> REZ (fresh MK zone touched first time) or "REZ none" -> commitment candle (closes in
the trend direction beyond the previous candle's high / low; example setting) -> entry next open, stop = REZ distal or C
extreme (stop order, never beyond the rule level) -> hedged credit spread to expiry. Bar-by-bar, pivots confirmed before entry.
Scripts: src/process.py, src/process_render.py; data src/process.json; charts img/process/.
The earlier single-candle 15M examples were removed (images deleted); Part 6 keeps the Sadowski strategies as the book states
them, with a note that trades in the owner's method follow Part 5.

## v8 — Part 5 replaced (quality full-process examples)
- Part 5 now holds 5 hand-picked AMW A1 plan-A examples (NIFTY E1-E3, BANKNIFTY E4-E5), each with 4 charts:
  Daily (Q1 trend) · 1 Hour (count + seller area) · 15 Min (a-b-c + commitment candle) · after entry to expiry.
- Marking follows vision_method section 10 (degree colours, labels at wave ends, short tags); SL = book stop (end of c),
  targets = book projections only; option = bear call spread, sold strike first beyond SL; premiums are Black-Scholes model values.
- Each example has a Marathi card (Q1-Q6, area basis, time PR/TR, REZ, entry/SL, option, results A/B) and a "weak points" note.
- Sources: src/examples/ (ex_make.py specs + render, vd.py = vision_draw copy with range/date-tick changes, zones.py, rd.py),
  results.json, img/examples/*.png. Old mechanical scan (process.py) kept in src/ but no longer used in the build.

## v8.1
- Each Part 5 example now opens its card with a 7-step process checklist (Daily trend → 1H area → pattern → momentum → commitment candle → entry/SL → spread) and a decision line; results are marked "for record only". Intro reframed: the goal is trading by setup, not profit/loss.

## v8.2 — Part 6 strategy charts redrawn (strat_plot.py)
- Every Sadowski example chart now shows the strategy concepts: #1 120-day S/R zone, prior trend, reversal candle + daily/weekly stochastic panel; #2 SMA 20/60/100, entry and exit crossovers + close-vs-100 SMA panel; #3 Heikin-Ashi candles, series + 2 reversal candles, stop-order level + stochastic panel; #4 trend, correction, overlap range box, break candle; #6 old S/R level, breakout, new high/low, role-reversal zone, 20 SMA and 50% Fib entries; #7 Bollinger bands + band-width panel; #8 7-day window, NR7 high/low triggers + daily range panel; #9 RSI(2) panel with 90/10, extra (add) signals and exit.
- Each chart has a "what to see" caption; numbers the book does not give are labelled as settings. Charts: img/strategies/.

## v8.3
- Guide (मार्गदर्शक) Abhishek Wasu, mobile 9420235913: on the cover, under the foreword, on the back page and in every page footer.
- New मनोगत (foreword) after the cover: what trading is, online platforms today, SEBI FY22-FY24 study (93% of individual F&O traders lost), why learn, mindset, greed, daily practice schedule, 5-year study plan, risk management with a lot-size example, capital protection (loss-recovery table), trading as a lifelong skill. Source: SEBI press release 23 Sep 2024.

## v8.4 — print edition (white background)
- EW_SD_Marathi_Notes_PRINT.pdf / .html, made by src/make_print.py from the dark edition: every CSS / inline / SVG colour and every dark chart image converted by inverting HSL lightness while keeping hue (dark backgrounds -> white / light tint, saturated colours kept dark enough to read); book figures untouched.
- Designer cover (src/cover.py, original SVG): title band, Elliott 0-5-A-B-C candle chart with demand / supply zones, green bull vs red bear, guide box. Preview: img/cover_preview.png.

## v9 (final audit rounds 1-4)
- 4 rounds of independent page-by-page audit (reports in audit/). One MK zone standard (leg > 50% body, base ≤ 50%, leg-out ideally ERC ≥ 75%); Part 5 = 3 TRADE + 2 NO TRADE; unverifiable triangle examples removed; same count used across parts; option boxes reconcile; holiday / data-end expiry rules; white print edition with designer cover.
- Open (not done, owner stopped the work): Part 2 trade-plan TG1 gives 1.67R < MK 2:1 (planned: move plan to DBR 2024 zone, 2.49R); leg-out wording unify (F5), SD mind-map leaf (F6), MK 50% credit wording (F7); a few half-empty pages.
