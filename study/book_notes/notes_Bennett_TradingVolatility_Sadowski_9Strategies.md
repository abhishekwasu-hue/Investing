# Study notes: Colin Bennett, "Trading Volatility" + Roman Sadowski, "9 Advanced and Profitable Trading Strategies"

Books: `research/books/Trading_Volatility_Colin_Bennett.pdf` (317 pp, 2014) and
`research/books/Sadowski_9_Advanced_Profitable_Trading_Strategies.pdf` (42 pp, HumbleTraders).
Page numbers below are PDF pages (Bennett printed page = PDF page - 12/13).
Used by: ATP order OPT-FIT v2 (atp docs/owner-orders/ATP_ORDER_OPT_FIT_V2.md, section 3) and the Marathi study notes
(`research/notes_marathi/`, Part 4 and Part 5).

## Part 1: Bennett, the option seller's facts (Ch 1, 2.1, 3.1-3.2, 7)
- Call = right to buy, put = right to sell. Selling gives the opposite exposure: short put is bullish, short call bearish (p15).
- Option value = intrinsic + time value; with zero volatility an option is worth only intrinsic; ATM has the largest time value;
  ITM options trade less, OTM are more liquid; low-strike puts are more liquid than high-strike calls (p15, p19).
- Index options are European (p23).
- Choosing the expiry is the hardest decision. A short-volatility position should expire just BEFORE a key (volatile) date,
  a long-volatility position just after it (p16-17).
- An option trade needs two views: equity direction and volatility (Fig 1, p17):
  bullish + vol high = short put; bearish + vol high = short call; bullish + vol low = long call; bearish + vol low = long put.
- Delta is not the probability of finishing ITM: call P(ITM) = N(d2) < delta N(d1); put P(ITM) = 1 - N(d2) (p20-21).
- Put underwriting: strike at the highest level one would buy at; if only the premium is wanted, an OTM strike at a support
  level likely to remain firm; put underwriting also sells (normally overpriced) skew (p22).
- Call overwriting: sell the call at the top of a range / at technical resistance (p28). Best on an index (index implieds are
  more overpriced than single-stock implieds); near-dated options give the most carry (highest theta); slightly OTM is best,
  c.25-delta, about 103-104% strike for one-month SX5E in a rising period (p30-33). It underperforms in strongly rising,
  low-volatility bull markets (p31). Its downside risk equals a long position (Sortino), so it enhances return, not risk (p33).
- Implied volatility is on average 1-2 vol points above the volatility realised over the option's life; the premium is larger
  for indices. Causes: demand for protection, unwillingness to sell low-premium options, gap-risk premium of near-dated gamma (p27).
- Structures (1.6, Fig 19-21, p43-45): call spread (sold strike at target / resistance, about one-third cheaper than a call),
  risk reversal (benefits from selling skew), call spread vs put (best when IV is high, two options sold per one bought),
  ladders vs 1x2 spreads, straddles / strangles (no direction, long or short volatility), butterfly ~ short calendar (p46).
  Fig 21 map: market view (bearish - bullish) x volatility view (implied expensive - implied cheap).
- Rules of thumb (p53-56): annualised vol ~ 16 x daily % move (weekly x 7, monthly x 3.5); ATM premium (%) ~ 0.4 x vol x sqrt(T);
  OTM price from ATM using ~50% delta; delta-hedged P&L ~ return squared; carry depends on realised - implied.
- Short gamma must cross the bid-offer to hedge; long gamma can sit on bid / offer (p53).
- Short volatility has similar risk and return to long equity: vol is negatively correlated with equity (Fig 43, R2 0.56),
  so a short-vol position is implicitly long the market and loses most in sharp falls (p86).
- Far-dated implieds are the most overpriced (upward-sloping term structure), but selling near-dated gives more total profit
  (12 one-month sales vs one one-year) with more risk (p87). Volatility overpricing is structural (demand for protection,
  OTM wings, structured products) but likely smaller than before; do not rely on back tests (p87-88).
- Long volatility has negative returns on average and is a poor hedge compared with futures (p89-92).
- Ch 7: term structure is normally upward sloping and inverts when equities fall (Fig 98); equity skew is normally inverted and
  largest for near-dated expiries (Fig 100); skew and term structure rise when implied falls; realised vol mean-reverts in
  about 8 months; vol move x sqrt(time) roughly constant (square-root-of-time rule); skew is usually overpriced due to hedging;
  vol regimes: sticky delta (trending / long horizon), sticky strike, jumpy (panicked / short horizon) (p195-229).

## Part 2: Sadowski, 9 strategies (forex intraday; author's claims, not independently tested)
1. Momentum reversal: fundamental trend (COT), weekly + daily stochastic > 70 / < 30, price at major S/R zone -> switch to
   intraday for a reversal pattern; counter-trend setups skipped or smaller size (p5-7).
2. MA crossover 20 / 60 / 100: buy when 20 crosses above 60, sell below; bars staying beyond 100 = strong trend (p8-11).
3. Heikin-Ashi: two completed opposite-colour HA candles after a series + Stochastic (14,7,3) filter; stop order beyond the
   second candle; optional Accelerator Oscillator filter; avoid holidays / NFP / FOMC / central-bank speeches; BE after 50 pips,
   stop 100 pips or local levels (p11-21). (Text on p15 swaps the stochastic condition; read with care.)
4. Swing: a correction = lots of overlapping candles and a contracting range; enter when the first candle leaves the
   contracting range in the trend direction (or after two candles beyond the line, buy the next open); stop at the most recent
   minor swing / correction extreme (p22-25).
5. Candlestick patterns: engulfing (more candles engulfed = stronger), long shadow (shadow >= 2 x body), hammer; enter on the
   next candle (open), stop at the pattern candle's extreme, then trail (p25-29).
6. Role reversal: broken resistance becomes support in an uptrend (and the reverse); S/R is a zone, not a price; author splits
   entries 1/3 at 20MA, 1/3 at role reversal, 1/3 at 50% Fib (p29-34).
7. Bollinger squeeze: BB(20,2) with band width near its low; buy on a full candle above the SMA, sell below; stop at the
   preceding candle's extreme or 3% of capital, whichever is smaller (p35-36).
8. Narrow range: narrowest range candle of the past 4 or 7 days; buy above its high, sell below its low; stop at the other end,
   trailed (p36-38).
9. 2-period RSI: buy above 90, sell below 10; add on extra signals; close on the opposite signal (p39-40).
Money management: never risk more than 3% per trade ("3 / 1000 rule"), always a stop (p42).
The contents page lists a binary-options strategy that is not in the text.

## Part 3: Mapping to the owner's method (for the notes; no new rules)
- Bennett direction x IV table is the basis of OPT-FIT v2. Owner's own rule (playbooks / AMW A1): hedged net-credit structures
  only; strike rule, width, lots, exits are owner settings.
- Sadowski items that match the Elliott + S&D method: swing (correction = overlap, break entry, stop at correction extreme),
  candle patterns (commitment candle), role reversal (= S&D swap level), narrow range (= base / NRC, compression).
  The indicator systems (stochastic, MA, HA, Bollinger, RSI(2)) are not part of the owner's method (RSI is used only for
  divergence).
