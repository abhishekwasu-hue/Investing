# Master the Markets (3rd ed., Tom Williams / TradeGuider) - Volume Spread Analysis - notes
Source: SlideShare 8554267 (188 slides). Page images could NOT be downloaded (SlideShare bot challenge); notes are from the page text only (read in 3 parts). Paraphrased. If the owner attaches the PDF, add page images + INDEX like the other books.

## Core ideas
- Price moves from supply and demand as perceived by professional ("smart") money; markets are chaotic, not random; cause and effect readable from volume + spread + close.
- Accumulation (after bear moves, absorbing floating supply quietly) and distribution (selling into strength near tops). Bull market = stock moving weak -> strong holders; bear = strong -> weak. Professionals trap via gaps, wide spreads, stop runs.
- Volume = activity, not direction; read RELATIVE to recent bars (book cites ~30 bars); volume is half the story, spread the other half. Avoid open-interest volume; tick volume only if no traded volume.
- Bullish volume: rising on up-moves, falling on down-moves. Bearish: rising on down-moves, falling on up-moves.
- Spread = high-low judged wide / average / narrow vs recent bars. Close position = high / middle / low of bar. Up-bar / down-bar = close above / below previous close.
- Background (recent strength/weakness) outweighs the latest bar; never read one bar alone. News = short catalyst.
- Path of least resistance: falling selling on down-moves -> up; falling buying on up-moves -> down. Markets rise because selling is absent, not necessarily more buying.
- Multi-timeframe: check the wider timeframe (weekly for stocks); intraday can hint next day. Cash leads limits of futures via arbitrage; futures can move first on large blocks.

## Signals of weakness (supply)
- No Demand: narrow-spread up-bar, volume lower than each of the previous two bars. Professionals not buying. Repeated near tops -> "mushroom" rollover. Shorting needs confirmation and weak background.
- Buying Climax: after a long rise, wide up-spread (or narrow into new highs) on ultra-high volume, closing off the highs / mid. Professionals sell into public buying -> top / bear market.
- Up-thrust: wide up-spread intraday into new high ground, closes on or near the LOW; high volume = supply swamping demand, low volume = no demand. Appears after a rise or in weakness; rare in strong markets; trap for both sides.
- Failed rally: high-volume up-day into new highs then flat/down next day.
- Narrow spread, high volume up-day into new highs (closing on the high is weaker evidence).
- High-volume up-day followed by a wide down-day closing below the prior low.
- Failed test: test on high volume.
- Effort to rise without result (rising volume, no progress) = weak.
- Bear rallies on low volume / sluggish response = continued weakness; low-volume up-moves into an old trading range = lower prices strongly indicated.
- Distribution tops: early phase high-volume up-bars where selling swamps demand; late phase low-volume up-bars (no demand); mushroom top = rounding with high-volume up-thrusts.

## Signals of strength (demand)
- No Supply: down-bar (often narrow spread) on volume lower than the previous two bars, closing mid / high. Selling absent.
- Test: down-move into a prior high-volume (supply) area on LOW volume, closing on / near the high -> higher prices soon. Test on high volume -> retest likely ("W"). A test not followed by higher prices within about a bar = weakness.
- Selling Climax: after a bear market, ultra-wide down-spread on exceptionally high volume, closing near the HIGH (or mid). Weak -> strong transfer; prepares a bull move.
- Stopping Volume: in a bear move / reaction, down-bar on very high volume closing on its highs (buying entered). If it closes on lows, judge by the next bar (level or higher = buying was there). Later low-volume test = strength.
- Professional support / Reverse up-thrust: milder climax - wide down-day into recent lows, closes near highs on high volume; more reliable with gap down then gap up next bar.
- Absorption volume: very high volume wide-spread bar closing below prior bar but on its high, ends a downtrend; also high volume wide up-moves through resistance absorbing old sellers. Followed by sideways drift and a test; low-volume test of the area = buy signal.
- Shake-out: after a bull move has run, sudden wide-spread down-move (often bad news) to create panic; low-volume return into the shake-out area = up expected. Differs from selling climax: no bear market needed.
- Springboard: low-volume markdown catching stops below, then buying.
- Falling pressure: wide-spread down-bar on LOW volume closing on low = few sellers; becomes a buy signal if it closes on its high after piercing old support.
- Effort to fall without result = strong. Low-volume down-bars after resistance is cleared = strength.
- Rapid mark-up / gap-up through resistance with volume = strength (unsupported gap-ups into new highs = traps).
- Bull market anatomy: prolonged decline, panic selling into lows, quiet accumulation, little reaction to falling index, low-volume rallies, high-volume up-days knocked back (supply absorbed), test or shake-out near end of accumulation, then mark-up.

## Trend lines / channels
- Uptrend line: two lows with an intervening high; downtrend line: two highs with an intervening low. Higher bottoms / lows = strength; lower tops / highs = weakness; first lower top in a bull move (first higher bottom in a bear move) may be the first sign of change.
- Trend clusters (several old lines intersecting) = stronger S/R; ignore far ones. Trading range: watch the top and bottom quarters; above upper line overbought, below lower oversold. Broken line flips role.
- Breaking a line needs wide spread + increased volume (effort); low volume approaching a line = likely hold.

## Psychology
- No magic system; emotion overrides logic; cut losses early; do not sell winners too soon; large reported deals can be delayed (bar data distortion).

## Candidates for scanners / chart tools / templates (all thresholds user parameters)
1. Bar classifier per bar: spread (vs N-bar avg: narrow / average / wide / ultra-wide), relative volume (vs previous 2 bars and N-bar avg: low / avg / high / ultra-high), close position (thirds), up/down bar.
2. Signal scanners: No Demand, No Supply, Test (low-vol, closes high, into prior high-volume area), Up-thrust, Reverse up-thrust, Stopping Volume, Selling Climax, Buying Climax, Shake-out, Falling Pressure, Absorption, Effort-vs-Result (up / down), Failed Test.
3. Background filter: recent strength / weakness score from signals over the last K bars + higher-TF trend; a signal counts only when the background agrees (user toggle).
4. Confirmation rule: next-bar confirmation option (e.g. after No Demand, a lower close; after Stopping Volume closing low, next bar level or higher).
5. Chart overlay: VSA markers with "Why?" (spread, volume, close, background) - ties to M75/M93 explain-on-tap.
6. Trend-line clusters + range quarters tool.
7. Strategy templates: "Test after Stopping Volume / Selling Climax" long; "No Demand after Buying Climax / Up-thrust" short (entries / stops / exits user-set).
8. Volume source rule for indices: use futures (near-month) volume, since index spot has no volume (as in the Trade method).
