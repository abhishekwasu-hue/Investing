# Technique notes: Trend Strategist Handbook (BigTrends) and 25 Rules of Trading Discipline (Zalesky)

Source files: Trend_Strategist_Handbook_Option_Trading.txt (full text read, all 5 sections plus checkpoints and answer keys) and 25_Rules_of_Trading.txt (full text read). Figure pages were not opened; every number below comes from the text.

IMPORTANT scope finding. The "Handbook" is a general technical-analysis primer from BigTrends.com (stock/index examples, years 1999-2003). It contains NO option-structure selection: no spreads, no strikes, no expiry choice, no IV-based structure rules, no adjustments, no position sizing, no stop-loss placement numbers. Options appear only as a data source for sentiment (VIX, equity put/call ratio). Where the brief asks for strike/expiry/IV rules, the honest answer is "not in this book". Likewise the 25 Rules is an article about discipline for an intraday futures scalper; it gives behavioural rules, not chart setups.

---

## PART 1. Trend Strategist Handbook

### 1.0 Book philosophy (framing rules)
- Core idea: spot the trend, enter early, exit promptly when it ends; equally important is recognising a non-trending market and avoiding it or switching tools.
- Indicators are split into two families:
  - Oscillators = leading, reversal-oriented, more false signals (stochastics, RSI, parabolic SAR, plus the sentiment gauges VIX, put/call, Rydex).
  - Momentum/trend indicators = lagging, fewer errors, late entry (MACD, DMI/ADX, momentum/ROC, relative strength, moving averages).
- Market-type switch (the key "putting it together" rule): when price reaches a band/envelope/support-resistance line, it either crosses (trend continuation, momentum market, use trend indicators) or touches and reverses (range market, use oscillators). When an oscillator starts giving repeated wrong signals while price is pressing through a boundary, stop trusting it and switch to momentum tools.
- Mixed signals: do nothing. If a chart does not meet all your criteria, skip it and look for one that does.
- Do not use every indicator; pick a few, master them, avoid micro-tuning parameters. Simplest systems are best. Paper-trade first.
- Bar = any time segment (day, week, hour); rules apply per chosen timeframe.

### 1.1 Chart types
- Line = closes only. OHLC bar = open (left tick), close (right tick), high/low (vertical). Candlestick = same data, body between open and close; the book treats candles purely as visual aid.

### 1.2 Moving averages
- SMA: smooth, slow, few fake-outs, but lags. EMA: weights recent bars more, faster, more errant signals.
- Uses: (a) price closing above/below an MA = buy/sell; (b) fast MA crossing slow MA = buy/sell; MA as dynamic support/resistance.
- Length trade-off: shorter MA = earlier but more false crosses; longer = smoother but later. Example: a 10-EMA gave several bad crosses on one stock; switching to 20-EMA gave fewer crosses with better quality.
- Recommended set: short term 10 EMA and 20 EMA; long term 50 SMA and 200 SMA.
- Trend-still-intact test used in an example: 10 EMA staying above 20 EMA kept a trade valid despite false-looking sells from MACD/DMI.

### 1.3 Support / resistance (trend lines)
- Hand-drawn; resistance joins prior significant highs, support joins prior significant lows. Not necessarily horizontal; MAs can serve as dynamic lines.
- Use at least 3 touches (2 can work but 3 recommended). More touches and a longer time inside the range = more meaningful line and stronger eventual breakout.
- A break through resistance/support often starts a strong trend. An example confirmed breakout after the second close above resistance.

### 1.4 Moving-average envelope
- Middle line = moving average (20-day in the example); bands = fixed percentage above and below (5% in the example). Percentage envelopes do not adapt to volatility.
- Close outside the envelope = possible new trend; persistent closes outside = strong trend (bands move with the MA).
- Trend-end logic from the example: a few closes back inside the envelope is a warning only; confirmation of the end is price closing through the middle MA (MA fails to act as support in an uptrend, or as resistance in a downtrend).

### 1.5 Bollinger bands
- Bands at a set number of standard deviations around an exponential MA (book says exponential; the text also loosely says the bands use daily highs/lows; the answer key states standard deviations). Expand with volatility, contract when quiet.
- Signal: a CLOSE outside a band (not just an intraday poke) is a possible breakout/trend start; the first close outside is often followed by more. Intraday pierce that reverses and closes inside is not a buy signal (checkpoint answer).
- Trend-end confirmation: close back through the middle EMA (e.g. after three closes above the EMA failing to hold as support).
- Contracting bands followed by an acceleration close outside = "acceleration" principle, often explosive.
- Dual role: in a range the band acts like support/resistance (touch and reverse); on breakout it flags momentum. The book says the bands showed tighter ranges than hand-drawn lines in a stock that moved between 25 and 29.
- Bands are also applied to sentiment series (VIX, put/call, Rydex ratio) to flag relative extremes.

### 1.6 Parabolic SAR
- Dots below price = bullish, above = bearish. Flip happens the bar after price touches the dot. Always in the market, long or short; dots accelerate towards price as the trend matures.
- Buy when the dot moves from above to below price; sell on the reverse. Works in sustained trends, poor in choppy markets (late flips, whipsaws).
- Settings: step 0.02, limit 0.2. Classified as an oscillator in the final section; it picked range tops and bottoms well in a range, but its sells during a strong uptrend were to be ignored while momentum stayed above zero and rising.

### 1.7 Candle/bar patterns (Section 2)
- Inside day: today's high-low range sits fully within yesterday's. Signals indecision; not a reversal by itself; use as supporting evidence.
- Outside day: today's high above and low below yesterday's. After a narrow first bar, a bearish outside day suggests panic selling and a possible multi-day sell-off. Answer key labels a bearish outside reversal as down.
- Hammer: opens near high, trades far lower, closes near the open (long lower shadow, small body near top). Bullish reversal after a downtrend.
- Elephant Trunk (BigTrends sell signal): after an up day, the next (down) day must open below the prior close, close below the prior open, and trade below the prior day's low. Best applied after an excessive run-up. Bearish.
- Doji: open about equal to close. Equilibrium; often precedes a change of momentum. Dragonfly doji (high equal to open/close, long lower tail) = bullish reversal potential. Gravestone doji (low equal to open/close, long upper tail) = bearish.
- Two-bar tail reversal: day 1 opens at one extreme and closes at the other extreme; day 2 mirrors it (opens at day-1 close, closes at day-1 open or beyond). Bearish case: day 1 closes at its high, day 2 opens at that high and closes at its low. Bullish case: day 1 opens at high and closes at low, day 2 opens at that low and closes at its high. Symmetry matters; taller bars than the recent average strengthen the signal. Perfect form is rare.
- Gaps: unfilled price zone between bars. Up-gap bullish, down-gap bearish. Types:
  - Breakaway gap: first gap of a new trend, on much higher volume with follow-through next day.
  - Measuring gap(s): mid-trend, moderate volume; the bars from the breakaway gap to the measuring gap are roughly equal to the bars from there to the last gap. Example: rally 31 to 44 with 4 gaps; measuring gap came 14 days after the breakaway gap and exhaustion gap 13 days after that.
  - Exhaustion gap: last gap, volume usually rising (not required), momentum already lost.
  - Bullish gap soon followed by a bearish gap = reversal; island formation (bars isolated by two opposite gaps) marks a major reversal.
- Head and shoulders: three peaks (left shoulder, higher head, lower right shoulder) with a neckline. Bearish only after the third rally fails and price falls below the neckline; do not anticipate it while forming. Target: decline about equal to the distance from head top to the neckline/shoulder base (the text says from the bottom of the first shoulder to the head top). Inverted version is bullish.
- Cup and handle: price sells off sharply on higher volume, recovers to the prior high on higher volume (completing the cup's other side), pulls back (handle), then reclaims the prior level and makes new highs on higher volume. Takes weeks; intermediate/long-term use. Never perfect; volume pattern must accompany.

### 1.8 DMI / ADX (Wilder)
- DMI+ tracks the change in successive highs (rising = higher highs, bullish). DMI- tracks change in successive lows (rising DMI- = lower lows, bearish). Both can rise on the same day if a bar makes a higher high and a lower low.
- ADX = smoothed (moving average) measure of the gap between DMI+ and DMI-; high ADX = strong trend in either direction, low ADX = weak trend; ADX alone gives no direction. Typical periods: 14 for DMI+, DMI-; ADX 14 or 25.
- Official signal: DMI+ crossing above DMI- = buy; DMI- crossing above DMI+ = sell. Waiting for the cross avoids early false signals but is late.
- Earlier, unofficial cue: the dominant DMI line falling back through the ADX line (momentum of new extremes is exhausted); the book warns that multiple crossings of ADX and DMI near each other produce noise; wait for a clear separation. Entry by ADX does not have to be used for exits.
- In a final example, rising ADX with DMI+ over DMI- after a resistance break confirmed the breakout; DMI- crossing over DMI+ with ADX rising confirmed a sell for a stock rejected at the upper Bollinger band.

### 1.9 MACD
- Parameters 12, 26, 9. The plotted fast line is EMA12 minus EMA26 (the difference), the slow line is a 9-bar average of that line; the histogram is the gap between the two plotted lines (zero line reference). Shrinking histogram = convergence, end of trend.
- Signal: fast line crosses the slow line. Quality filter by location relative to zero: bullish crosses are best when the lines are above zero; bearish crosses best below zero. Examples: sell crosses above zero in a strong uptrend were all false (four in one example); a bullish cross far below zero gave little follow-through; a bullish cross just above zero was a good buy.
- Strong confirmation: bullish lines crossing up through zero at the same time as a resistance break.

### 1.10 Stochastics
- %K = (close minus lowest low over N bars) / (highest high minus lowest low over N bars) x 100. %D = moving average of %K. Worked example: 7-bar high 9.60, low 6.61, close 7.34, gives about 24.4.
- Zones: overbought above 70-80, oversold below 20-30 (30/70 or 20/80 both mentioned). Crossovers matter only in the extreme zones; mid-range crosses are ignored.
- Trade trigger: a buy is when the lines LEAVE the oversold zone (K crossing above D below 30, then rising back above the line); merely being oversold is not a buy. Sell mirrored from overbought. Stocks can stay oversold or overbought for a long time during strong trends.
- Recommended: 14 bars (9-21 acceptable), smoothing 3, 20/80 (some use 30/70). Adjusting thresholds is OK; unlike RSI.

### 1.11 Volume
- Rule of thumb: trade with the crowd; rising price on rising volume is healthy (three up days on increasing volume started a bull run); gains on shrinking volume warn the rally is ending, confirmed by a very high-volume sell-off day.
- Exception: abnormal volume spikes with big price moves (esp. gaps) signal exhaustion/capitulation; the extreme day often marks the pivot. Book admits there are no specific volume rules and that volume sometimes says little.

### 1.12 RSI
- RSI = 100 - 100/(1 + U/D), U = average gain on up bars, D = average loss on down bars over N bars (the text's examples use simple averages: 72.1 and 20.0 worked cases). Only compares a security with its own recent history.
- Settings given in the book: length 14 (alternative 10); oversold 30-35, overbought 65-70 (earlier section quotes 20/80 as typical extremes). Advice: adjust thresholds rather than shortening length (short lengths make the line erratic). Signal on leaving the zone. Also fails in strong trends (erroneous sell in an uptrend, erroneous buys in a downtrend).

### 1.13 Relative strength (not RSI)
- Ranks an instrument's percentage return over a chosen window versus peers/index (0-100 rank, or ratio line with fast and slow MAs). Buy the strongest, avoid the weakest. Signals: fast MA of the RS line crossing the slow one (or RS line crossing the slow MA); direction of RS line. High RS does not mean price will rise; a stock may only be losing less in a bear market.

### 1.14 Momentum (ROC)
- Today's price minus price N bars ago, oscillating around zero; N = 10 (short term) or 20 (intermediate). Full buy = line above zero AND rising; sell = below zero and falling. Rising but below zero = not a buy. Turning down from a high = take profits.

### 1.15 Acceleration Bands (BigTrends)
- Upper band = high x (1 + 2 x (high - low)/((high + low)/2)); lower band = low x (1 - 2 x (high - low)/((high + low)/2)); each averaged over N bars (20 suggested), with a 20-period MA of closes as the centre. Bands widen with range, so a close outside is significant. Close above upper band = buy, below lower band = sell (an answer key stated that a close under the lower band implies a downtrend that persists until proven otherwise). Example used weekly bars.

### 1.16 Sentiment (contrarian)
- Theory: crowds overreact; tops occur when everyone is bullish (buyers exhausted), bottoms when everyone is bearish. Always wait for the extreme to reverse before acting.
- VIX (described in the book as an index of S&P 100 option implied volatility; the text's description of it as a "put/call price ratio" is loose, treat as fear gauge):
  - Daily: buy-side fear signal when VIX trades above 40 intraday but CLOSES below 40; if it stays above 40, the next threshold is 50 (same intraday-above, close-below rule); allow at least one day to confirm it is falling.
  - Weekly confirmation: wait for a weekly VIX close below the prior week's low before going bullish (fewer fake-outs, later entry).
  - Complacency/sell warning: VIX near or below 20; highs are spiky inverted-V shapes, lows are rounded and drawn out.
  - Alternative for non-extreme periods: Bollinger bands on VIX; signal when it re-enters the bands after piercing them.
- Equity-only put/call ratio (puts volume / calls volume, excluding index options because institutions hedge with them): fear peak above 0.80 (buy once it turns down); greed peak below 0.40 (sell warning). Ignore spikes at or just before option expiration (closing trades distort it). Bollinger bands on the ratio for relative extremes inside 0.40-0.80.
- Rydex ratio (BigTrends): (assets of bullish funds Nova + OTC) / assets of bear fund Ursa. Bollinger bands around it; touch of upper band and reversal = sell, lower band = buy.

### 1.17 Recommended parameter table (from the book)
| Tool | Setting |
|---|---|
| Parabolic SAR | step 0.02, limit 0.2 |
| RSI | 14 (or 10), oversold 30-35, overbought 65-70 |
| Stochastics | 14 (9-21), smoothing 3, 20/80 (30/70 alt) |
| EMAs | 10, 20 |
| SMAs | 50, 200 |
| DMI/ADX | 14/14/14 or 25 |
| MACD | 12, 26, 9 |
| Momentum | 10 short, 20 intermediate |
| Acceleration bands | 20-bar averaging |
| Envelope | 20 MA, 5% |

### 1.18 Worked examples in the final exam
1. IBM: range 66-73 from June to August, break above resistance in August; RSI oversold buy early (insufficient alone), MACD crossed up early below zero (weak) then through zero together with the breakout (strong); volume unhelpful. Verdict: buy on the breakout confirmed by MACD zero-cross.
2. Pepsico: price under 10 EMA (sell), but VIX peaking (market rally likely), relative strength crossing down (sell), stochastics oversold but not yet turned up. Verdict: stay out because of conflict.
3. Coca-Cola: price rejected at the upper Bollinger band, then fell under the 10 EMA, stochastics K crossed under D and both fell under overbought, DMI- crossed over DMI+ with ADX rising. Verdict: sell/short, all tools agree.

### 1.19 What the book does NOT cover (so do not attribute it)
- Option strategy selection by trend/IV, strikes, expiries, delta, adjustments/rolls, credit spreads, hedging, stop-loss distances, risk per trade, position size, risk:reward. None of this exists in the text; the only risk advice is "paper trade first" and "don't force trades with mixed signals".

---

## PART 2. 25 Rules of Trading Discipline (Doug Zalesky, CBOT scalper, SFO Magazine, Feb 2003)

Framework: a "Wheel of Success" with three spokes: content (live time/price information), mechanics (order execution and the method used for entries/exits; an entry keystroke error can cost thousands), and discipline (the most important, practised in 100% of trades). The author reads the 25 rules daily before the session (about 3 minutes).

1. The market pays you to be disciplined. Discipline = more money kept and less given away; the only constant truth is discipline equals more profit.
2. Be disciplined every trade, every day. Disciplined 9 of 10 trades is not disciplined; the one lapse does the damage. "Reward" often means losing less: exiting a $200 loss that would have become $1,000 saves $800.
3. Lower size when trading poorly. After two losing trades in a row drop to one lot; go back to normal size after two winning trades. Like a batter shortening his swing: aim to make a tick or scratch.
4. Never turn a winner into a loser. This is a greed problem; a small winner held for more usually reverts and ends in a bigger loss. No single trade should make or break the day.
5. Biggest loser must not exceed biggest winner of the day. Keep a log; if best win is 5 points, no loss beyond 5 points, otherwise the net of the two is negative.
6. Develop a methodology and stick with it. Write down the exact prerequisites (setups/price action) for entry. If it works in more than half of sessions, do not change it after a bad day.
7. Be yourself. Know your size comfort zone (the author's was 10-20 lots, never above 50; at above 20 he "butchered" trades). Don't copy bigger traders.
8. Always be able to play tomorrow. Set a hard daily loss limit (example $500); when hit, shut down for the day.
9. Earn the right to trade bigger. Account equity does not entitle size. Must show a profit over ten consecutive days at one lot before trading two lots for the next ten; if poor at two, return to one.
10. Get out of your losers. A losing trade does not make you a loser; staying in one does. Trust the gut that a trade is no good. His typical day: about a third losers, a third scratches, a third winners, yet net positive because losers are cut fast.
11. The first loss is the best loss. Phrases like "it's not a loser till you get out" mean you already know it is wrong; exit immediately.
12. Don't hope and pray. Prayer never works; just exit.
13. Don't worry about news. It is history; the pros have already consumed it; TV commentators are entertainment, not edge.
14. Don't speculate. No successful speculator known to the author; trade short term for small winners and smaller losers, which raises the probability of winning days and weeks.
15. Love to lose money (quickly). Accept that losses are part of each session and be glad to exit fast; this protects capital. Author says this rule draws the most reader questions.
16. If the trade isn't going anywhere in the timeframe, exit. Stagnation means participants are satisfied with the current bid/offer (capital flow is not pushing price); it wastes time, capital and emotion; wait for the market to heat up.
17. Never take a big loss. Only a big loss can hurt you: it erases many small wins and damages confidence. Following rules 5, 8, 10, 11 and 15 prevents it.
18. Make a little bit every day; dig your ditches, don't fill them. Example: 10 bond ticks (each worth $31.25) daily, about $312.50/day, which his mentor said would be $72,500 a year; for e-mini S&P suggested 5-6 points a day.
19. Hit singles, not home runs. Never enter expecting a huge winner; big winners are luck (under five in 20 years for him).
20. Consistency builds confidence and control. Few losing days per year gives confidence; small daily gains justify bigger size later (links to rules 9, 18, 19).
21. Sweat out (scale out of) your winners. Never scale out of losers: exit whole position. For winners, sell half at the first target and move the stop on the remainder to breakeven (entry price), adjusting stop order quantity; then place a limit order just beyond the market and relax ("house money").
22. Make the same trades over and over, like a bricklayer. Same methodology and execution for 20 years.
23. Don't over-analyse, procrastinate or hesitate. Traders who "knew" direction but did not enter (waiting for the absolute best price, or for a third indicator out of three) earned zero. Place the trade, then manage it; if wrong, exit.
24. All traders are equal in the eyes of the market. Everyone starts at zero each day; behaviour determines the result.
25. The market is the ultimate scale of justice. It does not care or discriminate; it is always right; respect it or be punished.

Tensions worth noting when borrowing: rule 23 (do not wait for the third confirming indicator) conflicts with the Handbook's advice to wait for agreeing indicators; rule 16 and rule 14 come from a scalping context (short time stop) and may not translate to multi-day option spreads; rule 5 and rule 21 are unit-agnostic and translate easily.

---

## PART 3. Candidates for scanners, chart tools and strategy templates

All thresholds below are the book's own numbers unless marked "param". Keep them as parameters, not hard-coded. Two caveats: (a) the Handbook is a stock/daily-bar book from 2003; nothing in it is validated for NIFTY/BANKNIFTY options; (b) the owner's method is price-action with RSI divergence as the only indicator, so items that add indicators are listed as optional research candidates, not as additions to the core reader.

### A. Pure price-action candidates (fit existing method best)
1. Inside bar flag: high[t] <= high[t-1] AND low[t] >= low[t-1]. Outside bar flag: high[t] > high[t-1] AND low[t] < low[t-1]. Use as context tag only; the book says these are not signals alone.
2. Hammer: open and close both in the top part of the range (param: body within top 30-35% of range), lower shadow >= 2x body (param), upper shadow small; require prior down leg (param: N bars lower closes). Dragonfly doji: |close-open| <= small fraction of range (param), high about equal to max(open, close). Gravestone doji: mirror.
3. Elephant Trunk (bearish): prior bar bullish; current open < prior close; current close < prior open; current low < prior low; optional context: price extended far above a mean (param). A bullish mirror can be defined symmetrically (the book states only the sell version).
4. Two-bar tail reversal: bearish = bar1 close within a small distance of its high and bar2 open within a small distance of bar1 close and bar2 close within a small distance of its low; bullish mirror; both bars' ranges >= k x average range (param k about 1.5-2; the book gives no exact number, only "taller is stronger").
5. Gap classifier: breakaway (first gap after a range, on top-quartile volume), measuring (mid-trend), exhaustion (after a long run, volume rising, then failure). Measuring-gap projection: bars_remaining ~ bars between breakaway and measuring gap. Island: up-gap followed by down-gap enclosing bars (or the mirror).
6. Head and shoulders / inverse: swing pivots P1 < P2 > P3 with P2 above both shoulders; neckline through the two troughs; trigger only on a close beyond the neckline after the third rally fails; target = head to neckline distance projected from the break. The book warns not to pre-empt.
7. Support/resistance quality score: count touches (>= 3), duration inside the range; breakout flag after a close beyond; breakout strength greater with more touches.
8. Cup-and-handle detector (daily/weekly): prior high H, drop on rising volume, recovery to H on rising volume, shallow pullback (handle), then close above H on volume above average. Low priority for index spreads.

### B. Indicator-based candidates (optional, evidence layers, never blocks)
9. Market-regime tag (book's central idea): "trending" if price closes outside the Bollinger/envelope/acceleration band or beyond a swing S/R line; "range" if price repeatedly touches and reverses at those lines. Use to choose which family of confirmations to display (oscillator in range, trend tools in trend). Could be implemented from structure alone (S/R breaks) for the owner's price-action-only method.
10. Bollinger close-outside scanner: close > upper (or < lower) band (20, 2 as a standard param; the book gives no explicit numbers) AND band width expanding vs N bars ago; exit warning on close back through the middle line. Intraday poke without a close = no signal.
11. DMI/ADX trend scanner: DMI+ > DMI- and ADX rising and above a floor (param; the book gives none, 25 is a common value but not from this text); early warning when the dominant DMI line drops through ADX; avoid when ADX is low.
12. MACD zero-line filter: bullish cross only counts when both lines > 0; bearish only when both < 0; strongest when the lines cross zero within a few bars of a resistance break.
13. Stochastic exit-from-zone trigger: slow %K(14,3) crossing above %D while previous value below 20 (buy) or crossing below while previous above 80 (sell); ignore mid-range crosses. Pair with RSI(14) leaving 30-35 / 65-70.
14. RSI exit-from-zone trigger as above; flag "RSI failing in trend" when price makes new extremes and RSI zone signals fire against it repeatedly (regime-switch indicator).
15. Momentum rule: ROC(10 or 20) > 0 and rising = long bias; < 0 and falling = short bias; "rising but below zero" = not tradable.
16. Parabolic SAR (0.02/0.2) flip as trend tag; suppress flips against a strong-momentum reading (momentum above zero and rising).
17. EMA stack: 10 EMA vs 20 EMA for short trend; 50/200 SMA for long trend; a "trend intact" flag while the fast stays beyond the slow.
18. Volume sanity flags: three consecutive advancing bars with rising volume = healthy; gains on falling volume = warning; extreme volume spike with a gap = capitulation/exhaustion candidate (param: volume > k x 20-bar average, k not given in the book).
19. Sentiment dashboard for the index (VIX is directly relevant to NIFTY via India VIX, but the book's thresholds 20/40/50 are US VIX levels and must be re-calibrated, not copied):
    - Fear-peak signal: intraday high above upper threshold but close below it; then weekly close below prior week's low as confirmation.
    - Complacency flag: VIX at or near the lower threshold, rounded base.
    - Put/call ratio (index PCR is a different series from the book's equity-only ratio; the 0.80 and 0.40 levels are not transferable without re-calibration); Bollinger-band re-entry on any sentiment series as a relative-extreme signal; exclude expiry-day spikes.
20. Confluence checklist (Pepsico/Coca-Cola style): count agreeing tools (price vs EMA, stochastic, ADX/DMI, band position, relative strength) and show agree/disagree; per the book, conflicting readings = stand aside. (Recorded as a display idea only.)

### C. Strategy-template / risk-management candidates from the 25 Rules (operational, owner decides)
21. Daily loss limit circuit-breaker (rule 8): fixed money cap per day; at breach, disable new entries for the day (exits never blocked). The owner's rules say stops/exits are his own settings; this would be an optional operational setting only.
22. Size step-down / step-up (rules 3, 9): after two consecutive losers reduce size to minimum; return to normal after two consecutive winners; scale size up only after ten consecutive-session profitable stretch at the smaller size (the 10-day proof). Paper-bot analogue: lot multiplier state machine.
23. Largest-loss-vs-largest-win cap (rule 5): track the best win in the current period and flag any open trade whose loss approaches it. Pure monitoring.
24. Scale-out template (rule 21): exit half at first target, move stop on remainder to entry. For a credit spread this maps to partial buy-back at a profit fraction; no numbers in the source, so parameters belong to the owner.
25. Stagnation exit flag (rule 16): trade not progressing over a time window = review. Source context is intraday scalping; for multi-day spreads it would need a structure-based definition (no new swing in the trade direction) rather than a clock, in line with the owner's no-clock-framing rule for reading logic. Operational-only use.
26. Trade journal metrics (rules 6, 10, 17, 20): % losers/scratches/winners, average loss vs average win, count of rule breaches (e.g. loss beyond plan, trades outside written setup list). Useful as bot self-audit.
27. "Written setup list" gate (rules 6, 22): a trade is only logged if it matches a named setup from a closed concept list (matches the repo's closed concept list rule).

### Summary of usefulness
- Strongest items for the owner's price-action reader: the gap/ET/two-bar-tail/hammer/doji/inside-outside definitions, the S/R-touch count rule, the regime idea (trend versus range changes which evidence matters), and head-and-shoulders confirmation discipline.
- Items needing re-calibration before any use: all sentiment thresholds, ADX floor, volume spike multiple.
- Nothing here supplies option structure, strike, expiry or IV rules; those must come from another source.
