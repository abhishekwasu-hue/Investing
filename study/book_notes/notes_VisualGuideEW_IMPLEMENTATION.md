# Visual Guide to Elliott Wave Trading: implementation spec (code view)

Companion to `notes_VisualGuideEW.md` (summary and worked examples). This file re-reads the same book (Gorman and Kennedy, 294 pp, read in full) with one question: **what can be coded, as which module, with which exact rule, formula and input, and what cannot be coded as written.**
All text is paraphrase. Diagrams are original schematics in `../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/`.

Owner-rule notes that shape this spec (OWNER_RULES.md):
- C.3: the book's R:R (3:1) and position size (1-3%) are **recorded as book statements only**. They are not to be coded as filters. R:R, SL, target, lots and exits come from the owner's dashboard settings.
- C.4: no rule below uses day, date, session or clock time. Every duration is counted in **bars of the chart being read**. The book's example dates appear nowhere in rule text; book numbers appear only in the answer keys (section 13).
- Labels used below: **RULE** = book calls it a rule (violation means the count is wrong, so reject). **GUIDE** = book calls it a guideline (soft evidence, score only). **BOOK-AMBIG** = the book text is ambiguous or self-contradictory, so it is not codable as written; see section 14.

---

## 0. Module map

![module map](../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/08_module_map.png)

| ID | Module | Book source | Output |
|---|---|---|---|
| M1 | Swing / pivot detector, several degrees | fractal principle (ch.1, App. A) | ordered pivots per degree |
| M2 | Pattern recogniser | App. A pattern definitions | candidate labels (impulse, diagonal, zigzag, flat, triangle, combination) |
| M3 | Rule validator | the RULE items in sections 2-3 | PASS / FAIL per rule; FAIL rejects the candidate |
| M4 | Guideline scorer | the GUIDE items | evidence list, never a reject |
| M5 | Fibonacci engine and cluster finder | App. A Fibonacci section, ch.2-5, 8 | price and bar-count projections, clusters |
| M6 | Count manager | ch.2-4 (primary + alternate counts) | primary count, alternate count, agreement flag |
| M7 | Setup / trigger engine | ch.1 entry guidelines | trigger level, invalidation level, target levels |
| M8 | Confirmation | ch.6 (RSI, MACD, candles), ch.2 single-bar reading | evidence tags |
| M9 | Trade manager | ch.2-6 stop handling | stop state machine |
| M10 | Options structure selector | ch.7-8 | structure, strikes, breakevens |

Fit with the owner's stated method (trend, then buyer/seller area, then correction pattern for weakening momentum, then commitment candle):
- Trend = direction of the last **five-wave** move at the higher degree (M2/M3). The book: five waves define the trend; three waves are counter-trend.
- Area = M5 projections and clusters, plus the "depth of correction" zone (section 4.6).
- Correction pattern = M2 zigzag / flat / triangle / combination detection at the middle degree.
- Commitment = M7 trigger: price moving beyond a structural level (wave-4-of-C extreme, wave-B extreme, wave-D extreme, 2-4 line).

---

## 1. Data model

```
Bar      { t_close, open, high, low, close }         # closed bars only
Pivot    { idx, price, kind: HIGH|LOW, degree }
Wave     { label, start: Pivot, end: Pivot, degree, subwaves: [Wave] }
length(w)     = abs(w.end.price - w.start.price)
bars(w)       = w.end.idx - w.start.idx
dir(w)        = sign(w.end.price - w.start.price)
net(wi..wj)   = abs(end(wj).price - start(wi).price)   # "net distance traveled", e.g. waves 1 through 3
slope(w)      = length(w) / bars(w)                    # used for "shallower / steeper" guidelines
```
- The book never defines a pivot algorithm. The swing threshold (percent, ATR or bar-count) is an **implementation parameter**, not a book rule. It has to come from the owner's existing chart-reader settings.
- Degree: the book only requires that each wave be part of a larger wave and divisible into smaller ones. Code needs at least 3 degrees: higher (trend), middle (pattern), lower (trigger and subdivision check).
- Timeframe roles stated by the book (Kennedy): longest chart for trend, middle chart for the pattern, shortest chart to fine-tune entry and exit (see the config note in section 14).

---

## 2. Motive waves

### 2.1 Impulse (5-3-5-3-5)
![impulse](../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/01_impulse_rules.png)

Inputs: P0..P5 at one degree, plus subwaves if available. Write `d = dir(0->1)` (+1 up, -1 down) and `beyond(a, b) = d*(a - b) > 0`.

| ID | Check | Type | Code |
|---|---|---|---|
| I-R1 | wave 2 does not go beyond the start of 1 | RULE | `not beyond(P0, P2)`, i.e. `d*(P2 - P0) > 0` |
| I-R2 | wave 3 is never the shortest of 1, 3, 5 | RULE | `length(w3) > min(length(w1), length(w5))` |
| I-R3 | wave 4 does not enter wave-1 territory | RULE | `d*(P4 - P1) > 0` |
| I-R4 | waves 1 and 5 are motive, wave 3 is an impulse, waves 2 and 4 are corrective | RULE | needs subwave labels; if no subwaves, mark UNVERIFIED (not PASS) |
| I-G1 | wave 4 should not enter wave-2 territory | GUIDE, BOOK-AMBIG | see Q1 in section 14 |
| I-G2 | channel: line through P2 and P4, parallel through P3 (use P1 if wave 3 is very steep); wave 5 tends to end near the parallel | GUIDE | section 4.4 |
| I-G3 | alternation: one of waves 2 and 4 sharp, the other sideways | GUIDE | section 3.6 |
| I-G4 | wave 2 is usually less steep than wave 1 (a steeper wave 2 warns that wave 2 is unfinished) | GUIDE | `slope(w2) < slope(w1)` |
| I-G5 | Fibonacci multiples and dividers | GUIDE | section 4 |

Extension (GUIDE): one of 1/3/5 is extended when its own motive subwaves are as long as or longer than the non-extended motive waves of the same impulse.
```
is_extended(wk) = max(length(sub1), length(sub3), length(sub5) of wk) >= max(length(wj) for the non-extended wj)
```
Consequences (GUIDE): wave 1 extended -> waves 3 and 5 about equal. Wave 3 extended -> wave 5 about equal to wave 1 (or .618 of it). Waves 1 and 3 about equal -> expect wave 5 extended. Equities: wave 3 extends most often; commodities: wave 5. A double extension is rare (usually 3 and 5). An extension inside an extension sits in the same position (3 of 3).
After an extended wave 5 ends: expect a sharp reversal back to the area of wave 2 of the extension.

Truncation: `not beyond(P5, P3)` while wave 5 still has five subwaves. Sign of exhaustion, usually after a very strong wave 3, often followed by a sharp reversal.

Third of a third: the strongest part of an impulse ("point of recognition"). Detect as a stack of 1-2, i-ii at successive degrees with no completed wave 3 yet. That is when the book's authors entered immediately.

Gap tagging (GUIDE; a gap = current bar's range does not overlap the previous bar's range): gap inside 3 of 1 = breakaway, 3 of 3 = acceleration, 3 of 5 = exhaustion. A gap's tag is provisional and is re-tagged when later depth is known.

### 2.2 Diagonals
![diagonal](../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/02_ending_diagonal_entries.png)

| ID | Check | Type |
|---|---|---|
| D-R1 | I-R1 and I-R2 hold | RULE |
| D-R2 | wave 4 almost always enters wave-1 territory (`d*(P4 - P1) <= 0`) | GUIDE (book says "almost always") |
| D-R3 | contracting: `len3 < len1`, `len5 < len3`, `len4 < len2`; 1-3 line and 2-4 line converge | RULE for the contracting type. Expanding (each larger) exists but is rare and the book drops it. |
| D-R4 | ending diagonal only as wave 5 of an impulse or wave C of a zigzag or flat | RULE (position) |
| D-R5 | ending diagonal subwaves 1-5 are each a zigzag or multiple zigzag (3-3-3-3-3) | RULE (needs subdivision; else UNVERIFIED) |
| D-R6 | leading diagonal only as wave 1 or wave A; waves 1/3/5 all impulses or all zigzags, waves 2/4 zigzags | RULE (book: exceptionally rare) |
| D-G1 | throw-over: P5 beyond the 1-3 line; it often marks completion; the bigger the throw-over, the more violent the reversal | GUIDE |
| D-G2 | after an ending diagonal: sharp reversal at least to the diagonal's origin P0, usually further | GUIDE (target) |
| D-G3 | that reversal takes about 1/3 to 1/2 of the diagonal's bar count | GUIDE (bar-count target, informational) |
| D-G4 | after a leading diagonal, wave 2 retraces a large part of wave 1 | GUIDE |

Invalidation price for a contracting diagonal while wave 5 runs: `inval = P4 + d*length(w3)` (wave 5 would become as long as wave 3).
The book says novices see diagonals far too often: require D-R3 plus a position match (D-R4) before tagging, never shape alone.

---

## 3. Corrective waves

Sharp vs sideways (used by alternation): a **sharp** correction never makes a new extreme beyond the end of the wave it corrects. A **sideways** correction usually does so before it ends.
```
kind(corr) = SIDEWAYS if any internal pivot of corr is beyond corr.start (in the prior wave's direction) else SHARP
```
Every correction must achieve some net retracement of the wave it corrects (RULE in the ch.8 key point).

### 3.1 Zigzag (5-3-5) and multiples
![zigzag vs flat](../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/03_zigzag_vs_flat_entries.png)

| ID | Check | Type |
|---|---|---|
| Z-R1 | A = impulse or leading diagonal; B = any corrective; C = impulse or ending diagonal | RULE (subdivision) |
| Z-R2 | B never goes beyond the start of A | RULE |
| Z-G1 | C almost always goes beyond the end of A (else "truncated C") | GUIDE |
| Z-G2 | slope(C) < slope(A); the book calls this almost a qualifying trait | GUIDE |
| Z-G3 | B retracement of A depends on B's type (table 4.2) | GUIDE |
| Z-G4 | zigzags often travel in a channel; a break of the zigzag's own channel line opposite to its direction signals completion | GUIDE |
| ZZ-R1 | double zigzag W-X-Y, triple W-X-Y-X-Z; three is the limit | RULE |
| ZZ-R2 | in a double zigzag, X cannot go beyond the start of W | RULE (the book used it to reject a count) |
| ZZ-G1 | X is any corrective, usually a zigzag, and moves opposite to W | GUIDE |

### 3.2 Flat (3-3-5)
| ID | Check | Type |
|---|---|---|
| F-R1 | A and B corrective (three-wave), C motive (five) | RULE (subdivision) |
| F-R2 | A and B are never triangles; rarely flats | RULE / GUIDE (the book: "a flat's A is normally not a flat") |
| F-G1 | B retraces at least 90% of A | GUIDE ("usually") |
| F-T1 | regular: B ends about at A's start, C ends slightly beyond A's end; A, B, C about equal | type |
| F-T2 | expanded (most common): B beyond A's start, C well beyond A's end; B = 1.236 or 1.382 A; C = 1.618 A, or C ends .618 A beyond A's end | type + GUIDE ratios |
| F-T3 | running (rare): B beyond A's start, C stops short of A's end | type |
| F-G2 | slope(C) usually steeper than slope(A); a shallow C argues against a flat | GUIDE |
| F-G3 | expanded flats often precede strong moves and whipsaw traders | GUIDE (tag) |

"About the same level" needs a tolerance. The book gives none, so it is an implementation parameter.

Zigzag vs flat discriminator for the entry engine (the book's own reason for different entries): in a zigzag, wave (iv) of C ends before A's extreme. In a flat, wave (iv) of C usually ends beyond A's extreme.

### 3.3 Triangle (3-3-3-3-3)
![triangle](../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/04_triangle_entry_thrust.png)

| ID | Check | Type |
|---|---|---|
| T-R1 | stand-alone position only wave 4, wave B or wave X (never wave 2); it precedes the final wave of the sequence | RULE |
| T-R2 | contracting / barrier: C not beyond A's end, D not beyond B's end, E not beyond C's end | RULE |
| T-R3 | price beyond C's end: the E label is invalid (the triangle may survive); price beyond A's end: the triangle is invalid | RULE (invalidation levels) |
| T-R4 | at most one subwave is complex (usually C, D or E); if one subwave is a triangle it is usually E | GUIDE |
| T-G1 | subwaves are zigzags or multiple zigzags | GUIDE ("in most cases") |
| T-T1 | contracting: lines converge; barrier: B-D line horizontal (D at about B), A-C line points in the main-trend direction; expanding: lines diverge; running: B beyond A's start (common) | type |
| T-G2 | alternate legs: contracting about .618 of each other; expanding about 1.618 | GUIDE |
| T-G3 | E may end at, short of or beyond the A-C line | info |

Thrust (minimum target after the triangle):
```
line_AC(x), line_BD(x) through the pivot pairs
width   = abs(line_BD(x_startA) - line_AC(x_startA))   # contracting/barrier: measured at the start of wave A
width_e = abs(line_BD(x_E) - line_AC(x_E))             # expanding: measured at the end of wave E
thrust_min = P_E + d_next * width                      # d_next = direction of the next-higher-degree trend
```
If wave E is itself a triangle, still measure the larger triangle. A thrust well beyond `thrust_min` means a prolonged final wave.

### 3.4 Combinations
| ID | Check | Type |
|---|---|---|
| C-R1 | double three W-X-Y; triple three W-X-Y-X-Z; three structures is the limit | RULE |
| C-R2 | at most one triangle, and only as the last structure | RULE ("never appears / always seems") |
| C-R3 | X never a triangle; usually a zigzag; moves opposite to the previous structure | RULE / GUIDE |
| C-G1 | a combination is sideways in character | GUIDE |

### 3.5 Corrections as trade candidates
- GUIDE: corrective legs are low-confidence trades (complex, time-consuming, deceptive). Trade only waves 3, 5, A and C. Waves 2, 4, 5 and B are the setups for them.
- GUIDE: on a short chart, do not trade inside waves 2 and 4; wait for them to end.

### 3.6 Alternation
`kind(w2) != kind(w4)` scores +1. Equal kinds score 0, never a reject.

---

## 4. Fibonacci engine (M5)
![fibonacci](../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/05_fibonacci_engine.png)

Ratio set: .090 .146 .236 .382 .5 .618 .786 1.0 1.618 2.0 2.618 4.236 6.854 11.089 (powers of 1.618 plus .5, .786, 1, 2).

### 4.1 Retracements
| Wave | Typical | Note |
|---|---|---|
| 2 of 1 | deep, near .618 | |
| 4 of 3 | shallow, near .382; .236 acceptable | the book worries when wave 4 has not yet reached the prior lower-degree wave-4 span |
| whole impulse after it ends | .382 of 0->5 (shallow case) | after an extended wave 5: back to the area of wave 2 of the extension |

### 4.2 Zigzag B retracement of A, by B's type
| B type | Net retracement |
|---|---|
| zigzag | .50 - .79 |
| triangle | .38 - .50 |
| running triangle | .10 - .40 |
| flat | .38 - .79 |
| combination | .38 - .50 |

### 4.3 Multiples (projection formula: `end = anchor + d * ratio * base_length`)
| Target | Base | Anchor | Ratios (in order of preference) |
|---|---|---|---|
| wave 3 | length(w1) | P2 | 1.618, then 2.618 |
| wave 5 | net(w1..w3) | P4 | .618, .382; if exceeded, larger multiples; extended 5: 1.618 |
| wave 5 when 3 is extended | length(w1) | P4 | 1.0, .618 |
| waves 3..5 when 1 is extended | length(w1) | P2 | net(3..5) = .618 |
| zigzag C | length(A) | P_B | 1.0 (most common), .618, 1.618; also "C ends .618 A beyond A's end" = `P_A_end + d*.618*len(A)` |
| double zigzag Y | length(W) | P_X | 1.0, .618, 1.618; also .618 W beyond W's end |
| triple zigzag | W, Y, Z equal, or Z = .618 Y | | |
| regular flat | A = B = C (about) | | |
| expanded flat C | length(A) | P_B | 1.618; or C ends .618 A beyond A's end |
| expanded flat B | length(A) | P_A_end | 1.236, 1.382 |
| triangle legs | previous alternate leg | | .618 contracting, 1.618 expanding |

### 4.4 Channels
- Impulse: base line through P2 and P4; parallel line through P3 (through P1 if wave 3 is very steep). Wave 5 target = parallel line projected forward. If wave 5 breaks well beyond it, redraw the parallel through P3.
- Throw-over = close/extreme beyond the parallel (impulse) or the 1-3 line (diagonal).
- A break back through the P2-P4 base line after wave 5 = evidence the impulse ended.
- Zigzag: base line through the start of A and the end of B, parallel through the end of A. C tends to end near the parallel. A break of the opposite line = completion evidence.
- After a collapse, the old channel's lower line acts as resistance to later rallies.

### 4.5 Dividers (Golden Section)
The start or end of wave 4 often divides the whole impulse 0->5 into .382 / .618 or 50 / 50:
```
for anchor in (P3, P4):           # start or end of wave 4
   P5_golden = P0 + d * (abs(anchor - P0) / .618)    # anchor sits at the .618 point of the whole move
   P5_golden2 = P0 + d * (abs(anchor - P0) / .382)   # anchor sits at the .382 point
   P5_half   = P0 + d * (abs(anchor - P0) / .5)
```
The book uses both orientations (which part is the .618 depends on the case). Code all of them and let the cluster finder rank them.

### 4.6 Depth of correction (target zone for a pullback)
After a five-wave move, the correction (especially a fourth wave) tends to reach into the span of the previous fourth wave of one lesser degree, often near its end:
`zone = [P_iv_start_lower, P_iv_end_lower]`, focus at `P_iv_end_lower`.

### 4.7 Clusters
- Cluster = 2 or more projections from **independent** anchors that land within a tolerance. The book calls this the most powerful use and prefers never to rely on one ratio.
- Projections from primary and alternate counts may cluster too (a book example). The tolerance is not given by the book, so it is a parameter.
- Do not count two formulas that are mathematically the same measurement twice.

### 4.8 Bar-count projections (no clock time)
- wave 5 bars = .382 / .5 / .618 x bars(w1..w3), counted from P4.
- whole-impulse bar counts landing on Fibonacci numbers (book example: 144).
- ending-diagonal reversal = 1/3 to 1/2 of diagonal bars.
- Use: informational and option-expiry choice only (section 10). The book never uses time as an entry trigger.

---

## 5. Count manager (M6)
- Always hold a primary and at least one alternate count (book: the alternate is the contingency plan).
- Agreement flag: the best case is when primary and alternate imply the same direction and similar targets. The book: "most advantageous" setups.
- Only price action confirms a count. Each count carries its invalidation price (from the RULE checks). On a breach, demote or drop the count and promote the alternate.
- If the counts point in opposite directions (e.g. a triangle as bullish wave 4 vs bearish wave B), arm a dual plan (section 6.6) or stand aside.
- Post-mortem flags the book used after a failed trade, coded as warnings: wave 2 steeper than wave 1; a "flat" whose A wave is itself a flat; an "extension" whose subwaves are not larger than the next-higher-degree waves; projected C slope shallower than A in a supposed flat.

---

## 6. Setup and trigger engine (M7)

General principle (Kennedy): let the market commit first. A trigger is price moving **beyond a prior structural extreme**, never the anticipation of one. Gorman's alternative style: early entry at a strong Fibonacci cluster with the tightest invalidation stop. Code both as a per-user style flag, default = confirmation style.

Trigger semantics the book uses:
- "break / exceed / give way" = a stop order filled when price trades beyond the level, **plus a buffer of a few ticks** (book example: order a little beyond the wave-D extreme to avoid a premature fill).
- "decisive close beyond the 2-4 line" (diagonal, moderate style) = a closed bar beyond the line.
- Whether a break needs a closed bar is a config switch. The book mostly uses intrabar breaks; the owner's ATP / A1 workflow uses closed bars (see Q4).

### 6.1 Setup table (long side shown; mirror for short)
| Setup | Required structure | Trigger | Initial stop (= invalidation) | Targets (M5) |
|---|---|---|---|---|
| S1 After a down impulse (trade the reversal up) | 5 waves down complete | price beyond the extreme of wave (iv) of 5 | extreme of the move (end of 5) | depth-of-correction zone; .382 of the impulse |
| S2 Ending diagonal (conservative) | contracting diagonal in 5 or C | beyond the wave-4 extreme | diagonal extreme (end of 5) | diagonal origin P0 (minimum), further |
| S3 Ending diagonal (moderate) | same | decisive close beyond the 2-4 line | diagonal extreme | same |
| S4 Ending diagonal (aggressive) | wave 5 forming | enter or scale in during wave 5 | price where length(w5) = length(w3) | same |
| S5 Zigzag end, variant 1 | C impulse with visible (iv) | beyond the (iv)-of-C extreme, **only if that level lies beyond A's end** | extreme of C | next impulse (3 or C) projections |
| S6 Zigzag end, variant 2 | complete A-B-C | beyond the B extreme | extreme of C | same |
| S7 Zigzag end, most conservative | S6 plus a 5-wave move through B and a following correction | entry on that correction | extreme of C | same |
| S8 Flat end | C impulse; (iv)-of-C lies beyond A's end | beyond the (iv)-of-C extreme | extreme of C | same |
| S9 Triangle (confirmation) | contracting/barrier A-E, position 4/B/X | beyond the D extreme (+ buffer) | E extreme | thrust_min; for wave 5: channel and wave-5 multiples |
| S10 Triangle (aggressive) | E forming | entry before D breaks | A extreme (not C: C gets overrun in thin markets) | same |
| S11 Triangle (line) | E done | break of the B-D line | below E, or below the B-D line (conservative) | same |
| S12 Third-of-third ride | stacked 1-2s inside C or 3 | immediate entry | 50% retracement of the run since entry (book example) | wave C = A, channel |
| S13 Correction-channel break (risk-averse) | correction channel (e.g. zigzag wave 2) | an impulse breaking the correction's channel, then entry on wave i of 3 breaking the wave-2 channel | below the new wave 2 | wave 3 projections |
| S14 Cluster early entry (Gorman) | 3 Fibonacci relationships at the current price | at the cluster | one tick beyond the start of wave (1) of the expected move | wave 3 projections |

### 6.2 Entry modifiers (from the examples)
- Scale in: a small first position on the early trigger, add on the conservative trigger, then move the stop to the newest second-wave extreme (diagonal example).
- Add to a position only when the count is intact and the stop is already defined (S&P example; the book warns this needs confidence in the model).
- Two-position split with options (cover the cost first, then run the rest) is in section 10.

### 6.3 Dual plan (triangle / opposite counts)
Arm a buy-stop beyond one side's trigger and a sell-stop beyond the other side's trigger, each with its own invalidation (the opposite E extreme). One-cancels-other. The market chooses the direction.

---

## 7. Confirmation (M8)

Book position: when wave analysis and an indicator disagree, skip the trade (or trade smaller, which is a sizing decision and so the owner's setting). Agreement of several independent tools raises confidence.

| Tag | Exact definition in the book | Code |
|---|---|---|
| Bearish divergence | price makes a new high, the indicator does not | compare indicator values at matched price pivots (wave 3 vs wave 5, or A vs C) |
| Bullish divergence | price makes a new low, the indicator does not | mirror |
| MACD | line = EMA12 - EMA26; signal = EMA9 of the line; histogram = line - signal | divergence on line and histogram (book example: MACD higher during wave C than during wave A of a flat = bullish) |
| RSI | Wilder RSI (period not stated in the book; Q3) | divergence only |
| Bullish engulfing | opens below the prior candle's close and closes above the prior candle's open | 2-bar pattern |
| Dark cloud cover | a bullish candle, then a bearish candle that opens above the prior high and closes well into the prior body | "well into" is undefined; parameter (Q5) |
| Single-bar close location | if bears controlled the bar, the close would sit in the bottom 10-20% of the range; a close above 50% means they did not (mirror for bulls) | `loc = (C - L) / (H - L)` |
| Gap | current range does not overlap the previous range | tag per section 2.1 |

The owner's method keeps RSI divergence as the only indicator. MACD and candle tags are documented here because they are in the book; enabling them is the owner's choice (A.5).

---

## 8. Trade manager (M9)
![states](../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/06_trade_management_states.png)

States: ARMED -> OPEN -> LESSEN -> FREE (break-even) -> PROTECT -> EXIT. The book's three phases: lessen risk, eliminate risk, protect open profit.

Stop placement rules (from the examples):
- The initial stop is always the count's invalidation price (section 6.1), never a fixed distance.
- During an impulse in your favour, stops go to the latest swing extreme, which in wave terms is a second or fourth wave of some degree.
- Tightening triggers: (a) target multiple reached (e.g. wave 3 = 2.618 x wave 1, so the upside is limited and wave 4 is next); (b) a triangle forms in wave 4 (only one wave left); (c) a gap in the trade direction; (d) five subwaves complete in the target leg; (e) fast move: trail by the previous bar's high/low; (f) minimum target reached: tighten sharply.
- "Bird in hand": when the minimum target is hit, the book exits or tightens rather than waits for the stretch target.
- Exit actions (target / stop / OCO pairs) are the owner's dashboard settings (C.3). This module only produces the **structural** levels.

---

## 9. Risk statements in the book (documentation only, not filters, per C.3)
- Reward:risk written reward first; the book prefers at least 3:1.
- Arithmetic example: 70% wins at 1:1 nets +4 per 10 trades; 40% wins at 3:1 nets +6.
- Risk per trade 1-3% of capital.
- Psychology weighting 60 / 30 / 10 (psychology / risk / technique). Capture 60-80% of a trend; first-year aim not to lose money.

---

## 10. Options structure selector (M10)
![options](../images/Visual_Guide_to_Elliott_Wave_Trading/impl_diagrams/07_options_payoffs.png)

| Wave scenario (from M6) | Structure in the book | Construction | Formulas |
|---|---|---|---|
| short counter-trend move to a known target (wave 2/4 at low degree; reversal after a diagonal) | bear put spread (bull call spread mirror) | buy ATM put, sell OTM put with strike nearest the wave target, same expiry | max risk = net debit; max reward = (K_long - K_short) - debit; BE = K_long - debit |
| bias with the main trend for a big wave 5, but wave 4 may continue sideways or down | bear call ladder (short call ladder) | sell ITM/ATM call K1, buy OTM call K2, buy further OTM call K3 (K3 near the first wave-5 projection), aim for a net credit | max risk = (K2 - K1) - credit; BE_low = K1 + credit; BE_high = K3 + max risk; puts mirror = bull put ladder |
| big move expected either way (wave 5 near end: blow-off vs reversal) | long straddle (cheaper: long strangle) | buy ATM call + ATM put, same strike and expiry | BE = K +/- total debit; trade only if both BEs sit inside the M5 targets; check IV vs its 1-year range |

Expiry choice: after the M5 bar-count projection (e.g. diagonal reversal 1/3-1/2 of its bars), plus a buffer. The book rejected the expiry that matched the guideline exactly because time decay risk was too high.
Unwind rules: at the target, close both legs. Buy back the short leg once the long leg is cashed, otherwise it is uncovered. Deep ITM options carry little time value; ATM options are the most sensitive to time and IV.
Note: the owner trades directional credit spreads; the book does not cover credit vertical spreads. Nothing is added here (A.5).

---

## 11. Book-stated psychology / process items (not code)
Methodology fits on an index card; discipline; patience (few high-quality setups per timeframe); news lags trend (ignore news, trade the pattern); round-number "resistance" is a myth; emotional re-entry after a missed move is the classic loss.

---

## 12. What cannot be automated from the book alone
1. Subdivision recognition (5 vs 3 inside a leg). The book's examples rely on visual reading at lower timeframes. Code: run M2 on the lower degree; if not resolvable, mark UNVERIFIED and keep the count provisional.
2. Degree assignment (book: "wave (iv) of [iii] or [iv]: either way the message is the same"). Code: degree-agnostic triggers wherever the book shows the message does not depend on degree.
3. "Right look", "decisive", "well into", "about the same level", "very steep" have no numbers (Q5).
4. The book shows no backtest statistics; no expectancy can be derived from it.

---

## 13. Answer keys (unit-test fixtures from the book's numbers)
Inputs and expected outputs are as printed. They test formula code only, not pattern detection.

| # | Formula | Inputs | Expected |
|---|---|---|---|
| K1 | triangle thrust | width 3.03, E 20.81, down | 17.78 |
| K2 | wave 5 = wave 1 / .618 wave 1 (3 extended) | book levels | 15.50 / 17.53; book target zone 17.53-17.78, midpoint 17.66 |
| K3 | retarget when E moves | E 20.81 -> 20.30 (-0.51) | target 17.66 -> 17.15 |
| K4 | wave 5 = .618 x net(1..3) from P4 | silver example (inputs only in the book's figure, not in text) | 677.5: formula-identity test only |
| K5 | (C) = 1.618 x (A) | silver example (inputs only in the figure) | 720.5: formula-identity test only |
| K6 | wave 5 = .382 / .618 x net(1..3) | heating oil | 352.47 / 394.21 |
| K7 | wave-4 divider golden / half | heating oil | 371.16 / 424.48 (actual top 415.86) |
| K8 | wave 3 = 1.618 / 2.618 x wave 1 | gold | 834.8 / 858.1 |
| K9 | diagonal reward:risk | entry 1.5957, stop 1.6161, target 1.5273 | risk .0204, reward .0684, ratio 3.35 |
| K10 | bear put spread | long 1.5850 put .0228, short 1.5250 put .0054 | debit .0174, max reward .0426, BE 1.5676 |
| K11 | bear call ladder | sell 300C 31.40, buy 330C 18.11, buy 350C 12.68 | credit .61, max risk 29.39, BE 300.61 / 379.39 |
| K12 | long straddle | 1340C 60 + 1340P 61 | debit 121, BE 1461 / 1219 |
| K13 | close location | H .9192, L .9127, C .9166 | loc = .60 (> .5, bears not in control) |
| K14 | truncation flag | (iii) 70.80, (v) 70.78 | truncated = true |
| K15 | win-rate arithmetic | 70% at 1:1; 40% at 3:1, 10 trades | +4; +6 |
| K16 | wave 2 = .618 retrace of wave 1 | wave 1 from 854.4 to 1000.0 | 1000.0 - .618 x 145.6 = 910.0 |
| K17 | double zigzag Y = W / 1.618 W | S&P | 927.4 / 887.2 |
| K18 | zigzag [c] = 1.618 x [a] from end of [b] | [a] 1000.0 -> 957.5, [b] ends 992.50 | 992.50 - 1.618 x 42.5 = 923.7 |
| K19 | diagonal invalidation (w5 = w3) | euro example | 1.6161 |
| K20 | equality check | SLW wave (5) = wave (1) (inputs only in the figure) | 29.55: formula-identity test only |

---

## 14. Logged questions (provisional default in brackets)
- Q1 (BOOK-AMBIG): "wave 4 should not enter wave-2 territory". Wave-2's price range lies inside wave-1's range, so as written it duplicates rule I-R3. [Default: not coded; revisit with the Frost-Prechter text already in the course audit.]
- Q2: pivot threshold per degree. [Default: reuse the owner's existing chart-reader pivot settings; never invent a value.]
- Q3: RSI period. The book does not state one. [Default: read from the owner's dashboard / ATP setting.]
- Q4: break = intrabar trade beyond the level, or closed bar beyond it? [Default: closed bar, matching the owner's A1 workflow; the book's intrabar version stays a config option.]
- Q5: tolerances for "about equal", "about the same level", cluster width, "well into the body". [Default: parameters with no hard-coded value until set by the owner.]
- Q6: confirmation style vs Gorman's early-cluster style. [Default: confirmation style.]
