# Andrew Aziz — "Advanced Techniques in Day Trading": technique study

Owner copy of the book: `research/books/Aziz_Advanced_Techniques_in_Day_Trading.epub` (private repo; personal study only).
Scope of the book: US small/mid-cap stocks, intraday (1-min / 5-min), "stocks in play". Chapter 1 (intro) and Chapter 2 (platform, order types, hotkeys) are tooling and are summarised only where they matter.
All text below is paraphrased; numbers are the author's.

## Part 0 — What carries over to an index-options price-action trader (overseer reading, not the author's)
The book is intraday stock trading; you read NIFTY/BANKNIFTY by structure and hold ~2 days. These parts transfer as concepts (no new rule is added to your method by this note — any use goes through your decision):
| Book idea | Where it matches your method | Note |
|---|---|---|
| Horizontal levels only; recency; zones not lines; daily extremes/"kangaroo tails" (Ch 4) | buyer/seller areas from structure | He grades levels by how many times price reacted and how recent; same idea as area tests/state |
| Entry near support with a defined stop, never at the extended high (ABCD: buy near C, stop below C) | trend -> area -> correction -> commitment candle | ABCD/flags are his names for "pullback into support in a trend" |
| Bull/Bear flag = strong move, shallow consolidation, break of consolidation high | correction pattern showing weakening momentum | His trigger is the first candle making a new high after the flag |
| Doji / indecision at a level, then a strong candle away from it (Ch 5) | commitment candle | He treats named patterns as psychology, not as signals alone |
| Exit when price makes a new low against you on the 5-min / when momentum fades (Ch 5-6) | exits | Your exits stay your dashboard settings |
| Partial at first target, stop to break-even, never widen a stop (Ch 5) | trade management | Settings, not rules — your choice |
| Risk per trade from account % and stop distance; 2:1 minimum; Elder 6% monthly stop (Ch 7) | position size | Your R:R / lots stay your own settings (no R:R filter is added) |
| VWAP, ORB, pre-market gappers, Level 2, float | — | Intraday stock tools; little use for a 2-day index read |

# Notes A: Aziz, "Advanced Techniques in Day Trading", Chapters 3-5

Scope: watchlist and stocks in play (Ch.3), support and resistance (Ch.4), price action, candlesticks, trade management, position sizing, Level 2 (Ch.5). All text below is paraphrased. The strategies themselves (Bull Flag, Fallen Angel, VWAP, ORB, ABCD, reversals) are in Chapter 6 and are not covered here; they are only named where the author refers to them. Context: the author is a US intraday equity trader, so the "day" framing is his; the structural ideas (levels, candle logic, management) are the portable part.

---

## CHAPTER 3: Building the watchlist (Stocks in Play)

### 3.1 Core philosophy
- A trader is only as good as the stocks traded. A stock that does not move, or moves without a readable direction, wastes the day.
- A Stock in Play offers frequent, catchable, readable moves with excellent risk/reward. His example ratios: risk 5 cents for 25 cents, or risk 20 cents for 1 dollar (about 1:5).
- Retail traders should trade only stocks showing unusual (relative) volume plus a fundamental catalyst, trading independently of the overall market.
- Stocks in Play are the ones that the algorithms and high-frequency desks do not fully dominate. He calls them "alpha" stocks.

### 3.2 What makes a stock "in play"
- Fresh news or a catalyst (list given): earnings, earnings warnings or pre-announcements, earnings surprises, FDA approval or rejection, mergers/acquisitions, partnerships or major product launches, big contract wins or losses, restructurings/layoffs/management changes, splits, buybacks, debt offerings.
- Up or down more than 2% pre-market.
- Unusual pre-market activity.
- A stock that develops important intraday levels to trade off.
- A stock in play yesterday often stays in play for a few more days.

### 3.3 Relative volume (not absolute volume)
- High volume must be high relative to that stock's own average. Example logic: 30 million shares of a mega-cap that trades that much routinely is not unusual, so it is not in play.
- If volume is normal, price is being driven by institutions and algorithms; stay away.
- How to see it: on a daily chart, only a few days in a period show heavy relative volume, and those days usually coincide with gaps. Trade the stock only on those days (his KORS example: three such days in a summer).
- Stocks in play move independently of the index (SPY, Dow) and of their sector. Example: a stock gapping down 8% pre-market that rallied while SPY sold off.
- Use the index fund (SPY/Dow) as the market-health reference.

### 3.4 Float and market cap classification (three classes)
Definitions: float = shares available to trade; market cap = price times shares.

| Class | Float | Price | Favoured strategies |
|---|---|---|---|
| Low float | under ~20M | under $10 | Bull Flag, Fallen Angel only |
| Medium float | ~20M to 500M | $10 to $100 | all, mostly VWAP, ORB, ABCD |
| Large/mega float | over 500M | usually over $20 | all, mostly VWAP (ABCD too), only with a catalyst |

- Low float ("runners"): moves of 10%, 100%, even 1,000% a day; a tiny float means demand moves price fast. Examples: a 11.4M-float name went about 300% intraday on news; a 7.6M-float name about 600% on a crypto theme. Mostly dormant until news plus volume arrive.
- Low float warnings: highly manipulated; a 1 cent tick on a $1 stock is 1% of the position, so risk control is very hard; shorting is usually impossible (no borrow) and dangerous; he discourages beginners from them and calls trading them the number one cause of blown accounts. He takes small size there even though buying power allows more.
- Medium float is his recommended home for developing skill: smaller, more manageable swings.
- Mega caps: move only when institutions move; only trade on a real catalyst.
- Stocks above $100 per share: he avoids (few shares possible, dominated by computers/institutions).
- Mixing float classes in one account causes inconsistent results (big loss on low float, small wins on medium).

### 3.5 Pre-market Gappers scanner (his criteria)
- Gapped up or down at least 2% in pre-market.
- Traded at least 100,000 shares by 9 a.m. pre-market.
- Average daily volume above 500,000 shares (so 1,000 shares can be traded with ease).
- ATR (average true range) at least 50 cents (he likes about $1: roughly what the stock moves daily; a 10-cent ATR is not attractive).
- A fundamental catalyst exists.
- Process: from about 7,000 stocks, the scanner leaves a handful (his example: 5). Check news on each. Narrow to the best 2-3 (he watches 3-5 on four monitors). Plan trades before the open, then trade the plan.
- Free alternatives: Finviz scanner; DAS platform Top List (many Gappers also appear there, but it lacks ATR/float filters).
- On days without a candidate, rely on real-time scanners; the pre-market watchlist remains the first choice.

### 3.6 Narrowing the final watchlist: pre-market quality tests
Need both unusual volume and clean pre-market price action:
- Volume uniformly distributed through the pre-market (not one print).
- Gradual moves, clear pre-market levels, respect of VWAP and moving averages (e.g. holding the 9 EMA on a 5-minute chart).
- Rejections:
  - Buyout gaps: heavy volume at a fixed price, price almost flat and just under the deal price. Not tradeable (no volatility). Check news to confirm.
  - Single block-trade volume: one large print (his example: 200,000 shares in one transaction) that triggered the scan with no other interest. Block trade = about 10,000+ shares or about $200,000 notional, arranged privately.
  - Messy or erratic pre-market action with unclear volume.
- Judgement is partly subjective and improves with experience. Better to have no stocks than poor ones.
- Then review daily charts of the shortlisted names for key levels (see Chapter 4).

### 3.7 Real-time intraday scanners (for names not on the pre-market list)
Each scanner just draws attention; he never trades an alert blindly.
- New High of the Day (feeds Bull Flag): price $1-$10; volume today at least 200,000; float at most 10M; volume in the last 5 minutes 400%-2,000% of normal; current volume at least 2x normal average; 15-minute range at least $0.30.
- Top and Bottom Reversal scanners: find stocks surging or collapsing intraday for the reversal strategies (details in Ch.6).
- VWAP Breaking Out: stock crossing VWAP up or down on heavy volume. (Example: short at 42.80, stop 43.00, covered at the pre-market level 41.91 after the stock failed at the previous-day close and crossed VWAP with volume.)
- Turbo Breakup / Turbo Breakdown: new high / new low of the day with unusual 1-minute volume. Filters out new highs/lows that lack relative volume. (Example: a news-driven drop from 44.20 to 43.45 on a name not on the watchlist; another trade shorted a break of VWAP toward the daily 200 SMA as target.)
- Circuit-breaker Halt/Resume: exchanges halt a stock after extreme moves (roughly 15% in 5 minutes as a typical trigger); halts last about 5 minutes and wild moves often end after 2-3 halts. Scanner alerts on halts.
- RSI Extreme: 5-minute RSI above 90 or below 10; daily volume at least 1 million; price $10-$100. He says almost all hits are Stocks in Play.
- Evaluation takes longer for scanner-found names since they are unfamiliar; one example name hit the scanner at the open, and he spent about 20 minutes patiently waiting for an entry at a daily level.

### 3.8 Process warnings
- Overtrading (20-60 trades a day) costs commissions and adds risk; good traders make roughly 2-3 trades a day and stop. If day trading is not boring, you are overtrading.
- High-frequency noise is built to shake out retail traders; avoid exposure to it.
- No scanner gives 100% tradeable alerts; treat alerts as a "hunting" prompt (guerrilla style: in and out quickly, small risk).
- Needs months of simulator practice because decisions come in seconds.

---

## CHAPTER 4: Support and resistance levels

### 4.1 Philosophy
- He uses only horizontal levels. Diagonal trend lines are called subjective and self-deceptive (the same chart can be drawn bullish or bearish depending on mood). The market remembers prices, not slopes. He avoids trend lines, triangles, wedges and channels (admits others use them).
- Definition: support = price where buyers (or covering shorts) stepped in with enough force to stop a decline; resistance = price where sellers (or old buyers exiting) halted a rise. These matter because many participants know them (herd behaviour): buyers wait for support, shorts cover there, longs sell at resistance.
- Balance of power shifts at these levels. Remembered strong reversals make a future reaction likelier.
- Old support can become resistance and vice versa, depending on the approach direction.

### 4.2 Two families of levels
1. Predetermined (auto-plotted, no judgement): previous day close (PCL), yesterday's high and low (Y High / Y Low), two days ago high and low (YY High / YY Low), all-time high/low, 52-week high/low.
2. Discretionary (must be found): extreme prices (wicks/reversals) on daily charts, moving averages on daily and 5-minute charts, important pre-market levels.

### 4.3 Previous day close (his most important level)
- Why: price agreed by market makers and institutions at the close; block trades cluster there; funds and regulators reference it.
- Evidence he shows: a stock bounced off the same close price weeks before an earnings gap; a stock that gapped up then sold off to the prior close twice in a day and bounced both times (short from VWAP to prior close was available).
- Usage: with no other nearby levels, short from VWAP with the PCL as profit target (his example: short around 47.80 targeting 46.52, about 1.20 gain). Failure to break the PCL on a gap is a signal.

### 4.4 Y / YY levels (PriceMarker study in DAS)
- Four levels plus PCL are automatically plotted for any stock clicked. "Previous day" means the previous trading day (weekends skipped).
- Uses: as profit targets for longs and shorts (e.g. long target at yesterday's low; short at open targeting the Y and YY high zone), and as resistance the stock repeatedly fails at (a YY low acted as resistance all morning; a Y high capped the afternoon).
- Example of management around such a level: he sold partials before the level was reached and missed the extra move because he sold impatiently.

### 4.5 Pre-market high and low
- Clean pre-market stocks give two usable levels: the pre-market high and low. They often act as intraday support/resistance after the open (examples: a stock ran to the pre-market high at the open, fell to the pre-market low, then returned to the high which became the day's high; another sold from the open to the pre-market low and held, later testing the pre-market high).
- At this stage he asks only that the reader learn to find and watch levels, not to trade them yet.

### 4.6 Moving averages as levels
- Daily chart 50 SMA, 200 SMA (also 20 EMA and 9 EMA) cause bounces; 200 SMA on the daily chart is perhaps the strongest level of all.
- Pre-market check: look at the daily chart for the nearest MA to the gap price; mark it; then see if the pre-market price reacts to it (e.g. a gap-down stock sold to the daily 50 SMA in pre-market and bounced).
- Intraday MAs on 5-minute and 1-minute charts also work (he covered a short at the 5-minute 200 SMA; another short targeted the 1-minute 200 SMA). Resistance examples: gap-down day where the 9 EMA capped, then the 20 EMA capped on later days.
- Strength hierarchy (rule of thumb): timeframe: daily over 5-minute over 1-minute. Period: 200 SMA over 50 SMA over 20 EMA over 9 EMA. A 20 EMA on 5-minute is stronger than a 20 EMA on 1-minute.

### 4.7 Extremes and reversals on daily charts ("kangaroo tails")
- Look for big wicks and multi-day reversal points on the daily chart. Draw a horizontal line through as many of these extremes (wick tips) as possible; more touches means a better level.
- A level must show a clear bounce; if unsure, it is probably not a level. Real ones "stand out" visibly. If nothing is clear, draw nothing and plan from VWAP, moving averages or other levels instead.
- Day trading vs swing trading: day traders draw through wick extremes (made by day traders); swing traders draw through the edges of congestion where bodies/closes cluster and ignore wicks.
- Recency and relevance: use the data nearest the current price. If the stock gapped to $20, levels from when it traded at $40 are irrelevant; go back weeks or even years to find the nearest levels (example: a gap-down large-cap had only the daily 200 SMA nearby, so he went back several months to find a level; the stock later held that older level after breaking others).
- Levels are zones, not exact prices: allow about 5-10 cents of tolerance depending on price.
- All-time high/low and 52-week high/low are extremely important (examples: a stock rallied into a 2014 all-time high of 41.47 and was rejected for over an hour, then faded to VWAP; another sold off hard at its 52-week high of 46.86 after a long trade from a 50 SMA bounce, taking 1,600 shares profit at the prior intraday high then the 52-week high).

### 4.8 His summary rules (chapter 4)
1. PCL is among the most important lines.
2. Y and YY highs/lows are important.
3. Clean pre-market highs/lows often become intraday levels.
4. Moving averages (higher period and higher timeframe stronger).
5. Daily-chart extremes/wicks where price clearly bounced.
6. Use the most recent relevant data near the pre-market price.
7. Mark ATH/ATL and 52-week extremes in the pre-market screen.

---

## CHAPTER 5: Price action, candlesticks, trade management

### 5.1 Candlestick basics
- Needs open, high, low, close per period; any timeframe (daily, hourly, 5-min, 1-min).
- Body = open-to-close; shadows/wicks/tails = high/low range. Close above open = hollow/white (buying pressure); close below open = filled/red (selling pressure).
- Origin story: Japanese rice trading (Homma, Sakata) in the 17th century; modern form after 1850.

### 5.2 Price action as mass psychology
- Three groups: buyers, sellers and undecided traders. Undecideds create urgency and accelerate moves in whichever direction wins.
- "Aggressive buyers" accept higher prices; "aggressive sellers" accept lower ones.
- Day trader's job: decide who will end in control, then bet on that side; if the sides are equal, stand aside and wait.
- A candle is "born neutral" and its meaning is only known when it closes; during its life it shows who is winning.

### 5.3 Reading bullish and bearish candles
- Large bodies in one direction = that side in control, and likely to keep pushing.
- Do not go long after a series of big bearish candles ("don't stand in front of the bears"). Once price is extended and candles shrink, a reversal trade may be considered.
- Wait for a clear winner; avoid being on the wrong side.

### 5.4 Indecision candles (Dojis)
- Doji = no body or very small body; buyers and sellers about equal; volume usually lower; trend may change right after.
- Types:
  - Simple Doji: similar upper and lower wicks.
  - Long upper wick (shooting star type): buyers failed to hold higher prices; buyers may be losing power, sellers may take over.
  - Long lower wick (hammer type): sellers failed to push lower; bulls may take over.
- In an uptrend a Doji suggests exhaustion of bulls; in a downtrend, exhaustion of bears. These are the entry signals in his Top/Bottom Reversal strategies (an indecision candle at the extreme).
- Warning: a Doji in a trend is not a reversal on its own. Trading every Doji produces large losses. Require a confirmation candle and confluence with support/resistance levels.

### 5.5 Chart patterns he respects (and the ones he rejects)
- Rejects: the long list of named candle patterns (Morning/Evening Star, Harami, Three Soldiers, etc.), head-and-shoulders, cup-and-handle, diagonal trend lines: he calls them subjective and prone to wishful thinking (you find the pattern that matches your mood). He keeps the ABCD pattern (Chapter 6) as his one formation.
- Respects two on the 5-minute (and daily) charts, not on 1-minute:

**Higher Highs / Higher Lows (HH/HL) and Lower Lows / Lower Highs (LL/LH)**
- Definition (two-candle logic): candle 2 makes a higher high AND a higher low than candle 1 (bullish); lower low AND lower high (bearish). Candle colour is irrelevant; only the position of high and low versus the prior candle matters.
- Meaning: HH/HL = buyers aggressive and sellers unable to push below the prior low. A series of them is a trend.
- Early recognition: the uptrend is identifiable after the second candle closes (candles A,B in his teaching figure), not after it is obviously extended; professionals buy at that point for a better entry and tighter risk, amateurs chase later.
- Trend end: the uptrend remains intact even after a red candle or a red Doji as long as HH/HL continues; the trend is considered broken when a new 5-minute low is made (price breaks the last higher low). Pros keep part of the position until that happens rather than selling at the first red candle.
- Rule: do not go long during LL/LH sequences; if short and HH/HL appears, exit before it is too late.
- Not a standalone entry signal; one input among many.

**Bullish and Bearish Engulfing (5-minute)**
- Bullish: first candle small body; second candle opens below the first candle's close and closes above the first candle's open (body engulfs prior body). Represents a surprise defeat of sellers: bears pushed lower at the open, then buyers overwhelmed them.
- Bearish: mirror image at the end of an uptrend (second opens above prior close, closes below prior open).
- Confirmation: needs subsequent price action and other indicators; if price trades back through the pattern, it failed.
- Imperfect versions count in practice: he treated a big bullish bar after a bearish bar (not fully engulfing) as a sign of exhausted sellers/strong buyers, especially near VWAP and a prior-day level (the bullish bar was read as institutions buying at VWAP, "trade with the big players").
- Entry signal he describes: a bullish bar next to a bearish bar indicates exhausted sellers; he joins the bulls as the "undecided" trader.

### 5.6 Trade management (his central message)
Management = what you do between entry and exit. Novices set a target and stop and wait; professionals keep processing new price action because it confirms or contradicts the original reason for the trade.

**Scaling in**
- Start with a small starter size (e.g. 100 shares) on a level break; when the level breaks and scalpers take 5-10 cents profit, price often retests the broken level; if it holds as new resistance, add on the way down. If it fails, the small starter size means only a small loss.
- Examples of splits: 500/500 or 100/200/700 for a 1,000-share trade. Requires low commissions. Add to winners only; never to losers.

**Partial profits**
- Core rule: when a trade works, take 1/2 or 1/4 of the position off at the next potential target and let the rest run.
- His personal habit: sell 1/4 of the remaining position at each target via a hotkey (e.g. 800 shares: first press 200, second press 150 of remaining 600).
- Plan beforehand at what open profit you begin protecting (example: with a $1,000 target, protect at $250); sell part and move the stop to break-even. After that "house money" status, book another quarter at the next level. Percentages are flexible by confidence and risk tolerance.

**Two fundamentals**
1. Never let a winning trade turn into a loss.
2. Move the stop only in the direction of the trade (tighten, never widen).

**Never widen a stop ("just this once")**
- When a trade goes bad, accept the small loss, then re-evaluate the chart and re-enter if a new setup appears. Taking several small stabs at a trade before it runs is normal for professionals.
- Rule-breaking analogy: easier to hold a rule 100% than 98% (his diet "cheat meal" story).

**Using price action to exit before the stop**
Case studies and the lessons they carry:
- Short with 2-stage entry (avg 145.25), stop just above VWAP (about 145.70), targets 144.25 and the 5-minute 50 SMA. Covered half at 144.25, moved stop to break-even, then HH/HL appeared on the 5-minute chart without a new low; exited at break-even. Price later squeezed above VWAP (a VWAP false breakout). Lesson: new information after entry justifies changing the plan; re-enter at the next valid setup.
- Losing short below VWAP after a big sell-off candle was followed by a strong bullish candle and an HH/HL sequence back to VWAP. Mistake: failed to notice the pattern change from bearish to bullish; shorting into HH/HL. A properly weak stock would consolidate in small candles/Dojis and then sell again.
- Another short stopped out: second 5-minute candle failed to make a new low and HH/HL formed toward VWAP; he should have exited early or at break-even once the plan was invalid, rather than waiting for the original stop above VWAP.
- Short entered after a large bearish candle rejected a resistance level (read as a near-engulfing defeat of buyers); stop just above VWAP; targets a daily level and the 5-minute 200 SMA; sold 1/4 at the daily level and 1/4 lower, moved stop to break-even, then covered everything when the next 5-minute candle failed to make a new low and a bullish candle followed. Saved profit versus being stopped at the entry price later.
- Similar short below VWAP after the first 5-minute candle closed below VWAP; stop about 10 cents above; targets two daily levels; 1/4 off at the first level, stop to break-even; covered another 1/4 when no new low formed; covered the rest at the second failure to make a new 5-minute low. Lesson: failure to make a new low (for a short) or new high (for a long) means the dominant side is tiring.
- Definition detail: "new low/high of the day" counts only regular-session range, excluding pre-market.
- Long case: price sold to VWAP, then a bullish bar next to a bearish bar (almost-engulfing) formed at VWAP with a nearby prior-day-high target; long with target at the resistance level.

### 5.7 Position sizing
- Size depends on conviction, stock type and ability to handle the loss; "can you handle the size?" is the right question, not "how much buying power do I have?"
- Retail margin is 4:1 intraday; prop firms give more but control it tightly.
- Rule of thumb for beginners: start with 100 shares and grow slowly.
- His usual size: about 2,000 shares for $20-$50 stocks; about 1,000 shares for $50-$100; rarely trades above $100.
- Low float stocks: never large size, regardless of price.
- The 2% rule: never risk more than 2% of the account on one trade, however good it looks (details deferred to his risk chapter).
- Implied calculation from his statements (not given by him as an equation): shares = (account risk allowed, up to 2% of equity) divided by (entry minus stop price per share), then reduced by size comfort and stock type. This is my reading; the text only states the 2% cap and example share counts.
- Averaging down: adding to a losing position is the most common beginner mistake. Example: 1,000 shares bought at 10 above support; support breaks, price at 8; buying 1,000 more gives an average of 9, hoping for a bounce to 9. It works about 85% of the time, but the other 15% wipe out the account. If the level you bought above breaks, the idea is invalid: exit.
- Scaling up into winners is acceptable for experienced traders; scaling down into losers is not.

### 5.8 Level 2 (Nasdaq depth) signals
- Counterintuitive rule: a large resting bid is bearish; a large resting ask is bullish.
- Reasoning: big buyers sitting on the bid are patient low-ballers waiting for the price to come to them (they expect lower prices); aggressive buyers lift the ask. Likewise, big sellers resting on the ask are patient and expect higher prices; aggressive sellers hit the bid.
- Use the Time and Sales window to see whether trades print at/above the ask (aggressive buying) or at/below the bid (aggressive selling).
- Example: price kept falling while many visible bids sat at round numbers; as price hit them, the bids moved lower; a short signal. Another: two large bids at 42 on a name falling hard; price fell to 41.84, the bids slid to 41.80, price fell to 41.66.
- Requirement: a very obvious imbalance (huge orders on one side, almost nothing on the other). If it is hard to say which side is stronger, it is noise.
- Fake orders ("no intention to fill", NITF): large orders far from the inside bid/ask (e.g. 40,000 at 24.98 when price is 24.56-24.57, over 40 cents away) are posted to mislead and can be cancelled instantly. Real orders sit within a cent or a few cents of the inside market (his example of real bids: several market makers one cent away). Only the signals near the inside spread count.
- Limits: HFT makes signals appear and vanish quickly. Never trade a Level 2 signal alone; check the position versus VWAP, the daily chart, nearby levels, volume, 5-minute pattern.
- Example confluence: the heavy bids at 42 plus a Turbo Breakdown alert, 5-minute LL/LH sequence with bearish candles, and a daily chart selling below all moving averages toward a key level at 41.73; price reached that level.
- Example use for exit: short below VWAP (opening-range-style breakdown) but big, patient sellers on the ask and a far NITF ask appeared; he covered early and avoided a short squeeze (from 36.92 to over 37.42 within about 40 seconds). He did not flip long because the broader price action did not support it. Level 2 served to manage the trade, not to originate a counter-trend entry.

---

## Quick reference: numbers the author states
- Gappers: gap at least 2%, pre-market volume at least 100,000 by 9 a.m., average volume over 500,000, ATR at least 0.50, plus a catalyst.
- New High of Day scanner: price $1-$10, volume at least 200,000, float at most 10M, 5-minute volume 400%-2,000% of normal, volume at least 2x average, 15-minute range at least $0.30.
- RSI Extreme: 5-minute RSI over 90 or under 10, volume at least 1M, price $10-$100.
- Float classes: under 20M / 20M-500M / over 500M.
- Level tolerance: roughly 5-10 cents zone.
- Partials: 1/4 (or 1/2) at first target, stop to break-even; hotkey sells 1/4 of what remains.
- Sizes: start 100 shares; 2,000 shares for $20-$50; 1,000 for $50-$100; max risk 2% per trade.
- Typical trade count: 2-3 trades per day.
- Block trade: about 10,000+ shares or $200,000.
- Circuit-breaker: about 15% in 5 minutes, 5-minute halt.


# Notes B: Aziz, "Advanced Techniques in Day Trading", Ch. 6-7 (technique extraction)

Source-context caveats (author's frame, not ours): US equities day trading, "Stocks in Play" (gappers with news and heavy relative volume), 1-min and 5-min charts, time-of-day segmentation (Open 9:30-10:30, Late-Morning 10:30-12, Mid-day 12-3, Close 3-4 NY time). Indicators he uses: VWAP, 9 and 20 EMA, 50 and 200 SMA (default settings), plus pre-market high/low, previous-day high/low/close ("daily levels"), whole and half dollars. He says indicators "indicate, not dictate"; trading is discretionary. All of his strategies need: a stock actually in play, a defined stop before entry, a favourable reward/risk, and volume confirmation.

## Chapter 6 framing
- Three pillars: price action, indicators, candlestick/chart patterns; must be learned together.
- Ignore fundamentals except as the reason a stock is in play. Over 60% of volume is algorithmic, so only trade the few names where retail volume dominates.
- Prefers 5-min charts, watches 1-min simultaneously (1-min gives finer entry and tighter stop).
- Master a few setups; simple method reduces stress. Best setups signal rarely and let you enter during quiet moments, not while price is running.

---

## Strategy 1: Fallen Angel (long, low float)

**Idea / psychology**
- The "Angel" is a low-float stock (under about 20M shares) gapped way up on news, with heavy pre-market volume (often 1M+ shares). The open spike is a trap: overnight holders and shorts sell hard. If the drop finds support and buyers return, price climbs back over VWAP and prior highs; that return leg is the trade.

**Setup conditions**
- Float under ~20M; large gap on important news; heavy pre-market volume (example: float 2.7M, ~700K shares by 9:00, gap near 70%). Without volume, avoid: low-volume low-float names are pump-and-dump prone.
- At the open it makes a new high of the day quickly, then sells off sharply.
- It must then consolidate at an identifiable support: pre-market low, 50 SMA on the 5-min, 200 SMA on the 1-min, or similar. Two moving averages (5-min and 1-min) clustering at the same price strengthen the level.

**Chart recognition (his examples)**
- SMIT: gap, opened to 4.36, fell below VWAP to about 3.70, held ~30 min; after 10:00 made a new 1-min and 5-min high on heavy volume above 9/20 EMA; entry ~3.80, stop under 3.70, targets VWAP ~4.00, day high 4.36, pre-market high 4.48. He made $883.
- GNCA (two days): spike to 5.70, drop to 5.30 where 50 SMA (5-min) and 200 SMA (1-min) sat, consolidated 5.30-5.40, new 1-min high on heavy volume; entry ~5.40, stop under 5.30, targets 5.70 and 5.75 (his real entry was worse, ~5.55, profit only $325). Next day same pattern: spike 6.55, base 6.20-6.30, entry ~6.35, stop under 6.30, targets 6.55 and 6.69 (it overshot to 6.79).
- DRYS: spike 2.75, base 2.30-2.45 on 50/200 SMA confluence, new 5-min high on volume; entry ~2.45, stop under 2.30, targets 2.75, 2.84, 2.95.
- CAPR: spike 1.56, base near pre-market low 1.30-1.35; entry ~1.40, stop under 1.30, targets 1.56 and 1.63 (R:R about 2).

**Entry trigger**
- After the consolidation, a new 1-min (or 5-min) high with massive volume, clearly above the volume of earlier candles.

**Stop**: below the consolidation low.

**Targets**: (1) VWAP, (2) high of day so far, (3) pre-market high, (4) other nearby levels such as yesterday's high or low.

**Management**: not detailed beyond quick exit; stresses sharp drops and that these stocks can lose most of the gap, so do not hold through falling volume.

**Do not take**
- No obvious support plus consolidation.
- Breakout without strong volume.
- Hard strategy: practice in simulator, trade small. Each cent on a ~$1 stock is ~1% of position. His own size for low-float stocks under $10: about 4,000 shares.

---

## Strategy 2: ABCD and Reverse ABCD

**Idea / psychology**
- Works because many retail traders watch the same pattern. Buyers push price from A to a new day high B; early buyers take profit, price pulls back; if the pullback stops at a higher low C (support), buyers return and drive toward B and beyond (D). You enter at C-zone, when risk is defined, not at B (extended, no stop reference) and not mid-pullback (unknown bottom).

**Setup conditions**
- Stock in play with a strong initial leg (A to B making new day highs), then a pullback that holds a higher low than A.
- Volume is high at B and D (and at b and d for smaller second patterns); later patterns of the day are smaller because volume fades.
- Support at C can be a prior level, VWAP, or on the 1-min the 9/20 EMA. Check both 1-min and 5-min; the 1-min often gives a nearer support and smaller stop.

**Chart recognition (examples)**
- OPTT (news: $50M contract): A 7.70, B 9.40 (~9:40), C 8.10 held. Bought 1,000 near C, stop below C, volume spiked near D, ran to ~12, exited when 5-min made a new low (~11.60).
- SPU: two patterns on one chart (ABCD then smaller abcd).
- AMD: open 14 to 14.21, back to VWAP, consolidated ~10 min above it; entry on 1-min as it found VWAP support and moved toward B with higher volume; stop = break of VWAP; target daily level 14.42.
- MU: A 56.38, B 57.75, pullback to VWAP (C), entry when 1-min bounced off VWAP on volume well above prior candle, stop under VWAP ~57.13. He sold 25% at high of day, moved stop to break-even, got stopped on 75% for break-even (illustrates the cost of selling too little).
- NXTD: A 4, B 6.74, pulled to VWAP, consolidated ~20 min; his entry 6.50 was late; better 6.25 from 1-min 9/20 EMA support, which also gives a much closer stop than VWAP (~5) on the 5-min. Exits above 7.
- FINL: entry 7.50, exits 7.98 and 7.80 on the 5-min ABCD.
- AAOI: two patterns offered as an exercise.

**Entry trigger**: buy close to C once price is holding it, anticipating D. Optional later confirmation (waiting for D) is dismissed by him as reducing reward and raising risk. Entry on the 1-min when price holds support and moves up with rising volume.

**Stop**: loss of point C (break below it). VWAP break used when C is VWAP. Buy near C so the stop is small.

**Targets / management**
- Sell half at D (or at target / prior high), move stop on the remainder to break-even.
- Exit the rest at target or when momentum fades; a new low on the 5-min chart signals buyer exhaustion.

**Reverse ABCD (short)**: mirror image. FOLD: from 16.50 (A) fell to 15.63 (B), consolidated below a pre-market level at 16.08, shorted as it moved to a new low (D), covered near the 5-min 200 SMA for $595. Stop: a new 5-min high or break above 16.08 (the resistance).

**Avoid**: chasing at B, buying with no known support, entries where C-based stop is too far for acceptable size.

---

## Strategy 3: Bull Flag / Bear Flag

**Idea / psychology**
- A flagpole (one or several big up candles) followed by a flag (small sideways candles). Early buyers take profit during the flag but sellers are not in control; traders who missed the run wait for the break. Basically a faster ABCD for low-float stocks under $10, with a shorter duration and higher volatility. Scalpers buy the breakout, not the consolidation (less exposure time; these stocks fall brutally).

**Setup conditions**
- Low float, price under $10, stock making a new high of the day with heavy relative volume (finds them with a "new high of the day" scanner; example relative volume 120x).
- A clean, recognisable consolidation on both 1-min and 5-min charts. If you cannot tell whether it is consolidating, running or selling off, skip: too choppy.
- Only first and second consolidations (flags). Third and later are riskier as the move is overextended.
- Only about 5% of scanner alerts are tradable; patience is needed.

**Chart recognition**
- PTI: scanner alert 9:43:12; breakout at 9:55:10 from 6.90 to over 7.20 on much heavier volume (about 12 minutes after alert).
- RIGL: scanner alert at 12:36 with relative volume 120x; waited out first consolidation, entered as price moved back to the day high, stop below consolidation.
- NVFY: run 1.85 to 2.30, ~20 min consolidation, new 5-min high on volume toward 2.60.
- AEZS: run, then ~1 hr consolidation, break on 5-min high; second flag after noon.
- Best entry: a new 1-min high coinciding with a new 5-min high, with strong volume (AEZS, HMNY).

**Entry trigger**: price moving above the high of the consolidation candles with volume clearly higher than during the flag.

**Stop**: break below the consolidation (flag low).

**Targets / management**
- Sell half on the way up, typically at the break of the high of the day; move stop to entry.
- Sell the rest at target or when buyers lose steam; with no target, exit on a new 1-min or 5-min low.
- Chasing (buying during the run) is called an account killer; he cannot place a sound stop there.

**Bear Flag**: mirror, but he does not trade it (shares often unavailable to short; low-float squeezes).

**Cautions**: beginners should avoid low floats; need fast execution; small size; simulator first.

---

## Strategy 4: Opening Range Breakout (ORB)

**Idea / psychology**
- The first minutes are a fight between overnight holders taking profit/cutting losses and new buyers/sellers. Let the range form and trade the side that wins. ORB gives only the entry; stop and target come from other levels.

**Setup conditions**
- Stocks in play from the gappers list; works best on mid and large caps, not on low-float gappers.
- Range window: at least 5 min (5-min ORB); he now favours 15- or 30-min ranges (less volatile); some use 60 min.
- Opening range must be clearly smaller than the stock's ATR (ATR column on scanner). Example PG: 2.6M shares in first 5 min but range of only 5 cents vs ATR 0.79: a tight, tradable range. A range near or above ATR means too volatile with no catchable direction.
- Liquidity check: many separate orders, not a few huge blocks (1M shares in ten 100K orders is illiquid). Prefer directional movement over up-down chop with no direction (computer-driven).

**Chart recognition**
- ELF: gapped up 19%, opened 31, sold under 30 in first 5 min (profit taking). He waited for the 5-min range to break down, shorted below VWAP, covered at daily level 28.62.
- PG: range break upward after a tight opening range, rode to resistance 91.01; alternative exit on a new 5-min low just below 91.

**Entry trigger**: break of the opening range high (long) or low (short) after the range candle(s) close.

**Stop**: long: close below VWAP; short: break/close above VWAP (his wording differs between "close" and "break" across passages).

**Targets**: next important technical level: pre-market intraday levels, daily-chart moving averages, previous close. If none, exit on weakness: long exits on a new 5-min low; short covers on a new 5-min high.

**Avoid**: low-float gappers, range near ATR, flat/choppy price, computer-dominated tape.

---

## Strategy 5: VWAP trading

**What VWAP means**
- Volume-weighted average price for the day; default settings; intraday only (meaningless on daily/weekly).
- Above VWAP = buyers in control; below = sellers. Institutions are judged against VWAP (buying under it, selling above it is a "good fill"), so they try to accumulate or distribute around it. After the first 10-15 minutes, a stock tests VWAP: a real institutional buyer lets it pop over and continue; a seller makes it reject and fall; no interest = sideways near VWAP (stay away).
- Many traders watch VWAP, so being on its side is easy for beginners. He shorts stocks that try and fail to break VWAP on the 5-min.
- Uses: support/resistance for entries, stops and targets.

**Basic VWAP trades (SCTY)**
- Long: ~10:30 found support above VWAP at ~21; bought 1,000; stop = 5-min close under VWAP; sold half at 21.50, stop to break-even, rest at 22 (whole/half dollars act as levels).
- Short: ~11:00 resistance at VWAP, shorted ~23, buyers gave up by noon, covered at 22 for about $1,000.

### 5a. VWAP False Breakout (his favourite; Late-Morning into early afternoon)
- **Idea**: a stock that was above VWAP (buyers/shorts covering) fails to hold it and loses it; the buying was exhausted, institutions done. Weak stock that lost VWAP is prey for shorts. (Reverse: weak stock reclaiming VWAP and beyond squeezes shorts; trade long with the squeeze.)
- **Conditions**: stock opened weak (under VWAP), bounced from a level, traded above VWAP for a while (e.g. 30-45 min), then could not establish a moving-average uptrend and fell back below VWAP, typically between 10:30 and 12. A rejection at a strong resistance (50 SMA, previous close, daily level, 20 EMA) while above VWAP is a clue.
- **Examples**: AAOI (bounce off prior close 44.20, lost VWAP, short ~43.75, targets new day low then daily 43.21); JWN (rejected 50 SMA, short ~42.20, target low of day then 41.52); TGT (after bullish engulfing bounce above VWAP 10:05-10:30, lost it; short ~56.13; targets low of day then 5-min 200 SMA, reached 1:35); ADBE (20 EMA rejection, short under VWAP, targets low 144.23 then 5-min 200 SMA ~143.50); AA (two failed pushes at 5-min 50 SMA; first short did not reach day low 52.10, second made a new low and more).
- **Entry**: short as it loses VWAP. He sometimes enters early on the drift down toward VWAP, but stresses "identification, not anticipation": small size, add on the way down only if setup is confirmed.
- **Stop**: above VWAP.
- **Targets**: low of the day, then the next level (daily level, 200 SMA 5-min).

### 5b. VWAP Reversal (Open and Late-Morning, long or short)
- **Idea**: stock extends away from VWAP, then fails to extend further; trapped traders on the other side must cover, causing a squeeze back to VWAP (and often beyond).
- **Signal**: below VWAP: failure to make a new 5-min low (best: higher highs and higher lows on 5-min) or stalling at a level (pre-market low, resistance flip). Above VWAP: failure to make a new day high/5-min high, then lower lows. Wait for the candle to close before concluding it did not make a new low (DE: waited for close, then price was already too far from the low and too close to VWAP, so no trade).
- **Entry**: drop to 1-min for timing: close above 9 EMA on 1-min, or new 1-min high (JD ~41.15 after bearish engulfing sell-off and failed new low; DLTR long 88.60 after stall at 88.10, target VWAP ~89.70, $409 on 400 sh; AA stalled at 52.10 = pre-market low, R:R about 2, target VWAP ~52.80; WATT long ~21 on new 1-min high, VWAP ~22, squeezed to 23.60; short side: SQ failed at 36.90; SIG short 57.10 after failing to hold highs, target VWAP and lower).
- **Stop**: long: below the low of the day or below the previous 5-min candle low (SYMC: stop ~19, entry 19.21; VIPS: entry 12.10, stop 11.95). Short: above high of day.
- **Targets (several)**: VWAP first; then 9 EMA, 20 EMA (5-min), further 50 SMA 5-min or 200 SMA 1-min; keep part for a "VWAP pop" above. DF example: planned long at 8.45, stop below low, targets VWAP 8.55, then 9 EMA, then 20 EMA; he exited too early out of fear.
- **Management**: take part at VWAP, stop to break-even on rest (VWAP can also reject). SYMC total $1,539; VIPS two trades $1,249 (first: partial at VWAP, got out rest at break-even on a new 5-min low, whipsaw, re-entered above VWAP at 12.21 toward 1-min 200 SMA).
- **Skip**: reversals that happen too fast to give a decent entry and R:R. "Even if direction is obvious, pass if entry is bad." Must not try to catch every move.

### 5c. VWAP Moving Average Trend (Mid-day and Close)
- **Idea**: after the open's volatility fades, many stocks pick a side of VWAP and ride the 9 or 20 EMA (1-min and 5-min) as a moving support/resistance. Also called trend continuation, trade2hold, all-day fade.
- **Conditions**: stock held VWAP (long) or lost it (short), ideally confirmed earlier in Late-Morning (e.g. by a VWAP False Breakout); the 9 or 20 EMA is clearly acting as support/resistance. Not identifiable at the open. Best around 11:00 onward, ends near 3:00 when professionals take over.
- **Examples**: AAOI (lost VWAP ~1 pm after two failed pushes, short with stop above MA break); FB (post-news, held MAs as resistance on 5-min and 1-min); JWN (lost VWAP 11:30, broke 9 EMA a few times, never 20 EMA, fell 42.20 to 41); TGT (sold from the false breakout at 56.38 toward 55; 9 EMA resistance; no candle closed above 9/20 EMA); TTD (above VWAP and 9 EMA after earnings, 47 to 53); GPRO (lost VWAP ~10:30, failed again ~12:30, short on failure at 9/20 EMA).
- **Entry**: as close to the moving average as possible, only after it has visibly held there and VWAP side is confirmed.
- **Stop**: 5-10 cents beyond the average, or a candle close beyond it. 20 EMA is stronger than 9; a sudden low-volume poke through is not a trend end, wait for a 5-min close.
- **Exits**: ride until the 9 or 20 EMA breaks (20 preferred); no trailing stops needed, watches visually. If price is far from the average with big open profit, take 1/4 to 1/2 off; add back on a pullback to the average. After booking profit, stop to break-even (never turn a booked winner into a loser).
- **Why useful**: little need for speed or hotkeys; just two orders (cheap in commissions). He rarely trades it because he finishes by midday.

---

## One Stock, All Strategies / time-of-day map
- Open (9:30-10:30): Bull Flag, ORB, ABCD, VWAP Reversal, Fallen Angel. Largest size.
- Late-Morning (10:30-12): VWAP Reversal, VWAP False Breakout; easiest period for beginners (lower volume and fewer surprises; new traders do worst at the open, best here). Bull Flag rarely traded after the open.
- Mid-day (12-3): VWAP Trend, VWAP False Breakout; wait to see if VWAP is held or lost first. Smaller size.
- Close (3-4): VWAP Trend with the direction of the last hour (professionals dominate; follow them). Size higher than mid-day but under open.
- Combination examples (FL, JWN): one stock moved through ORB, then VWAP false breakout, then a MA trend downward.
- Personal rule: do not give back more than 30% of the profits made at the open during later sessions; if breached, stop or switch to simulator.
- No ORB in the afternoon; pick strategies matching the hours you can trade.

## Other strategies / philosophy
- Many traders use RSI, MACD, MA crossovers. He keeps to VWAP plus a few MAs; extra indicators conflict and slow decisions. RSI only in scanners to find extremes (never a buy/sell signal). MACD for swing trades only.
- "Indicators only indicate; they should not dictate." Purely mechanical systems compete with institutional algorithms and lose.
- Skills over strategy: no best strategy; choose by personality, time zone, account size, risk tolerance. Need a written strategy with historic verification before live money; cannot alter plan once in a trade ("plan the trade, trade the plan").
- Training path: about 3 months simulator, 1 month small live size, back to simulator as needed. Skills list: right tools, right stock, support/resistance, buyer-vs-seller balance, a plan, risk management, discipline.
- JUNO case (non-textbook short): stock in play, daily level 59.45 rejected twice (~1:30 and ~2:15); reversal short at 57.80, stop 58.40 above 1-min 9 EMA (not the far day high), first target 1-min 200 SMA, later 5-min 50 SMA, ultimate VWAP (far, ~55). Covered some at 57, moved stop to entry, more at 56.80 at the 1-min 200 SMA, last at 57.30 when price squeezed over 9/20 EMA instead of waiting for break-even. Lesson: partials plus reading price action turned a would-be loser (stop at day high with VWAP target) into a win.

---

## Chapter 7: Risk and account management

**Foundations**
- Success = (1) a proven strategy, (2) risk management (size, entry, exit, stop), (3) emotional control. Even random entries can profit with sound risk control (Tharp).
- Positive expectancy still includes losing trades and losing streaks. Survive the learning curve ("live to play another day").
- Main reason beginners fail: not cutting losses, hoping for break-even. Your job is making money, not being right. He loses on roughly 30% of trades yet is profitable.
- Typical good traders have many small losses (1 to 7 cents, rarely above 30c per share); winners should usually work quickly.
- When the reason for the trade is invalidated (e.g. short breaks above resistance), the plan is dead: exit, re-enter later if setup returns. Commissions are cheap relative to a large loss.
- Prove you can respect stops in the simulator before going live. If you do not know your stop, do not enter.
- A good day = disciplined day, rules followed, not necessarily green. Review P&L periodically (professionals quarterly).

**Never convert a day trade into a swing trade**
- Closing at end of day even at a loss is his rule. Holding a loser overnight out of hope is "one of the deadliest sins." Swing trades are a separate deliberate plan (daily charts, conditions) with their own rules.
- Case studies: Sean (four losing positions held, more than 50% of account) and Trader MD ($55,000 in GBTC at the crypto peak, down $15,000, no plan). Lesson: define entry, stop, target before any trade (day or swing), never risk more than 2%. Also the crypto/blockchain mania (LBCC, LFIN) as a FOMO warning.

**Risk/reward**
- Minimum 2:1 reward-to-risk; with 2:1 you can be wrong 40% of the time and still profit (his claim). He seeks 3:1 or more.
- Stop must sit at a meaningful technical level (e.g. VWAP), never tightened artificially to improve the ratio. If the proper stop makes the ratio poor, skip or wait for a better entry.
- Examples:
  - MOH short: entry ~50 below VWAP, stop 50.40 (above VWAP), target 48.80: risk 0.40, reward 1.20 = 3:1. Entry at 49.60 later: stop ~50.20, risk 0.60 for reward 0.80 = ~1.3: not taken; a stop below VWAP would have been hit by the normal pullback at ~10:20.
  - MNKD long 6.10, stop ~6.00, target ~6.90: 0.10 vs 0.80 = ~8:1 (on 1-min resolution).
  - SQ long toward 200 SMA at 42.50: entry 41.75 with stop 41 = 1:1 (skip); ten minutes later entry 41.50, stop 41.25 (VWAP had risen), reward 1.00 vs risk 0.25 = 4:1.
  - XNET short 17.45, stop ~17.70, target ~16.70 (pre-market low): 3:1.
  - TEVA short ~14.70-14.80, stop above VWAP ~14.95 (gave room above VWAP and 1-min 200 SMA), targets prior close 14.65 then 5-min 200 SMA ~14.49: ~2:1; note that moving averages move during the trade.
- A good entry creates the R:R. Use the 1-min chart for a finer entry/stop even if the plan is from the 5-min. If entry quality is poor, keep watching rather than forcing it.

**Position sizing: the 2% rule**
- Never risk more than 2% of account equity per trade (equity only, not buying power or margin). Examples: $30,000 account max $600; $15,000 max $300. He personally uses 1%; recommends 0.5-1%; traders commonly use 0.25-2%.
- Compute the dollar risk before the day starts.
- Three steps: (1) max dollar risk = account x risk %; (2) per-share risk = entry minus stop; (3) shares = step 1 / step 2, then cap by available cash/buying power (you may take fewer, never more).
- Example: $20,000 account, 1% = $200 max loss. $40,000 account, 1% = $400; MOH risk 0.40/share gives 1,000 shares max, but cash limits to e.g. 800 or 500.
- If the technical stop would exceed your max loss at the size you want, reduce shares or skip the trade. Account small: trade fewer shares; if a logical stop needs more than 2% risk, pass.
- Practice at least three months in a live-data simulator so that sizing math becomes fast.

**The 6% rule (Elder)**
- 2% protects against the shark bite (a single big loss); 6% protects against piranha bites (many small losses).
- Cannot lose more than 6% of equity in a calendar month; the sum of the month's realised losses plus open-trade risk hitting 6% means no more live trading that month; switch to simulator.
- Purpose: stop revenge trading and "trading your way out of a hole."

**Psychology / behaviour rules**
- Have an emergency plan for emotional blowups; walk away (walk, run).
- Robert's story: great week, then two small losses, two hotkey errors (doubled instead of exited), then revenge trading on stocks not in play, 20 trades, 2 winners. Lessons: tilt starts after a small trigger; rules written in calm times fail without an enforced stop; stop trading after the first rule breach.
- Confidence plus caution (Elder): confidence alone = arrogance; caution alone = no execution.
- Start small; "first you get good, then you get fast." Commissions are tuition; early results are irrelevant; focus on process.
- Gambler's fallacy: trades are independent. After losses, reduce size as the account falls, never increase; doubling after losing is the roulette error (Monte Carlo 1913, 26 blacks).
- Trading differs from blackjack/casino: more trades means more emotion and no fixed rules.
- Do not set daily/weekly dollar goals as a beginner (they cause forced trades and oversizing).
- Expect 8-12 months of study and practice before consistent profitability; first six months' results do not matter. Oversizing early (after commission frustration) is a common failure.
- Beginner path: simulator first, small live size next, back to simulator after streaks or when learning a new strategy.

## Cross-strategy checklist distilled from the text
1. Is it a stock in play (news, gap, relative volume, liquidity with many orders)?
2. Right strategy for time of day and stock type (low float vs mid/large cap)?
3. Level identified: support/resistance, VWAP side, MA confluence on 1-min and 5-min?
4. Trigger candle with volume above prior candles; entry not chasing the extension?
5. Stop at a technical level known before entry; size from 1% (max 2%) rule.
6. Reward/risk at least 2:1 with multiple profit targets (VWAP, day extremes, MAs, whole/half dollars, prior close, pre-market levels).
7. Partial profit at first target, stop to break-even, exit on a new 5-min low/high against the trade.
8. If the setup is not clean or entry is late: pass.
