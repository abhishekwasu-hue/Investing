# Elliott Wave Principle (Frost & Prechter), online-course edition (118 pages, 34 lessons): notes for implementation

Source: owner copy `elliott-wave-principle.pdf` (EWI comprehensive-course text adapted from *Elliott Wave Principle: Key to Market
Behavior*). Read in full: capsule summary, glossary, Lessons 1-15 (rules, patterns, guidelines), 20-25 (ratio and time analysis),
29 (commodities, gold). Skimmed: 16-19 (Fibonacci history / mathematics), 26-28 (long-term waves, stock history), 30-34 (Dow
theory, cycles, news, forecasts) - no method content beyond what is listed below.
Purpose: what this book adds to, confirms in, or contradicts the Gorman & Kennedy implementation spec
(`notes_VisualGuideEW_IMPLEMENTATION.md`, IDs I-R1 ... C-G1). Nothing here is in the engine yet; see section 9.

## 1. Core structure (L1-L3, L9)
- 5 waves with the trend (actionary 1,3,5), 3 against (reactionary 2,4); 5+3 = cycle; counts 2 / 8 / 34 / 144 per degree level.
- Mode follows relative direction: with the next larger trend = motive (5), against = corrective (3). Exceptions ("actionary
  corrective"): waves 1,3,5 of an ending diagonal; A of a flat; A, C, E of a triangle; W, Y of double corrections; Z of triples.
- Labels: actionary 1,3,5,A,C,E,W,Y,Z; reactionary 2,4,B,D,X. Degree notation table (9 degrees, Grand Supercycle to Subminuette).
- Degree is set by form (price AND time) and position relative to component, adjacent and encompassing waves, not by size alone;
  relative degree matters most.
- Wave counting check: 9 / 13 / 17 waves with few overlaps = likely motive; 7 / 11 / 15 with many overlaps = likely corrective
  (diagonals are hybrids).
- Orthodox top / bottom: the pattern's end can differ from the price extreme (truncated 5, expanded-flat B, combination W low).
  All length / time measurements and projections use orthodox ends, not raw extremes.

## 2. Motive waves (L4, L5)
| ID | Statement | Type | Gorman spec |
|---|---|---|---|
| EWP-M1 | wave 2 never retraces more than 100% of wave 1 | rule | = I-R1 |
| EWP-M2 | wave 4 never retraces more than 100% of wave 3 | rule | NEW (not in spec) |
| EWP-M3 | wave 3 always travels beyond the end of wave 1 | rule | NEW |
| EWP-M4 | wave 3 never the shortest of 1, 3, 5 - judged on PERCENTAGE movement (almost always also arithmetic) | rule | I-R2 (spec is arithmetic only) |
| EWP-M5 | impulse: wave 4 never overlaps wave 1 in cash markets; leveraged futures may show rare intraday overlap | rule + market note | I-R3 (CFD / futures note NEW) |
| EWP-M6 | actionary subwaves of an impulse are motive; subwave 3 is specifically an impulse | rule | = I-R4 |
| EWP-M7 | one and only one actionary subwave usually extends; 9-wave count = 5-wave count | guide | NEW detail |
| EWP-M8 | waves 1 and 3 about equal -> expect an extended 5; wave 3 extended -> 5 simple and like 1 | guide | NEW |
| EWP-M9 | improper middle wave (4 overlaps 1, or 3 shortest): relabel as 1-2, i-ii (extended 3 in the making) - "single most useful guide to real-time counting" | relabel heuristic | NEW (fits prompt 4 Part B) |
| EWP-M10 | extensions within extensions: third of an extended third usually extends; fifth-of-fifth extension uncommon except commodity bull markets | guide | NEW |
| EWP-M11 | truncated fifth: must contain 5 subwaves; usually after a very strong third | rule check + guide | spec has truncation |
| EWP-D1 | diagonal: no reactionary wave fully retraces the previous actionary one; 3 never shortest; 4 almost always overlaps 1; may truncate only by a slim margin | rule/guide | D-R1, D-R2 |
| EWP-D2 | ending diagonal mainly wave 5 after "too far too fast"; rarely C of A-B-C; in double / triple threes only as the final C | position | D-R4 (adds combination case) |
| EWP-D3 | ending diagonal 3-3-3-3-3 in converging lines; expanding version NOT accepted as valid | rule | D-R3, D-R5 |
| EWP-D4 | throw-over of the 1-3 line common, with a volume spike; sometimes 5 falls short of the line | guide | D-G1 |
| EWP-D5 | after a rising diagonal: sharp decline at least to its start (falling diagonal: thrust up) | guide | D-G2 |
| EWP-D6 | fifth extension, truncated fifth, ending diagonal all mean dramatic reversal; two at different degrees compound it | guide | NEW |
| EWP-D7 | leading diagonal: wave 1 or A, subdivides 5-3-5-3-5 ONLY | rule | CONFLICT: D-R6 also allows all-zigzag 1/3/5 |
| EWP-D8 | leading diagonal vs series of 1-2s: diagonal shows decided slowing in its 5th subwave; 1-2 series shows speed increasing | discriminator | NEW |

## 3. Corrective waves (L6-L9)
- Most important rule: corrections are never fives. An initial five against the larger trend is never the end of a correction,
  only part of it (its A, or wave 1 of a new trend). [EWP-C0, NEW as an explicit engine rule]
- Sharp (angle against trend, no new extreme beyond the orthodox end of the prior impulse) vs sideways (net retracement but a move
  back to or beyond its start) - same as spec.
| ID | Statement | Type | Gorman spec |
|---|---|---|---|
| EWP-Z1 | zigzag 5-3-5; top of B noticeably lower than the start of A | rule/guide | Z-R1, Z-R2 |
| EWP-Z2 | double / triple zigzag when the first falls short of a normal target; analogous to an extension; X usually a zigzag | guide | ZZ-R1, ZZ-G1 |
| EWP-Z3 | second waves frequently zigzags; fourth waves rarely | guide | NEW (position weight) |
| EWP-F1 | flat 3-3-5; regular: B about at A's start, C slightly beyond A's end | rule/type | F-R1, F-T1 |
| EWP-F2 | expanded flat (B beyond A's start, C well beyond A's end) FAR more common than regular | type freq | F-T2 |
| EWP-F3 | running flat very rare - "never label prematurely, wrong nine times out of ten"; if B subdivides in five it is wave 1 of the next degree | strong guide | F-T3 (adds the warning) |
| EWP-F4 | flats retrace less than zigzags, precede or follow extensions; stronger trend = briefer flat; fourth waves often flats, second waves less | guide | NEW |
| EWP-T1 | triangle 3-3-3-3-3, a-c and b-d lines; e under- / overshoots the a-c line more often than not | guide | T-G3 |
| EWP-T2 | contracting (symmetrical, ascending, descending) and expanding; running triangle (b beyond a's start) EXTREMELY common | type freq | T-T1 |
| EWP-T3 | subwaves mostly zigzags; one (usually c) may be complex; rarely e is itself a triangle (9-wave) | guide | T-R4, T-G1 |
| EWP-T4 | position: wave 4, B, final X of a double / triple zigzag or combination, or final actionary pattern (Y / Z) of a combination; "extremely rare" apparent wave-2 triangles | position | T-R1 (spec: never wave 2; EWP softer) |
| EWP-T5 | thrust after a triangle: swift, about the widest part of the triangle; in powerful markets a prolonged 5th instead; in commodities above Intermediate, the post-triangle wave is usually the longest | target guide | NEW |
| EWP-T6 | the time the triangle lines reach the apex often coincides with a turning point | time guide | NEW |
| EWP-K1 | double / triple three: W, Y, Z any simple corrective; X any corrective, mostly zigzag; horizontal in character | rule/guide | C-R1, C-R3, C-G1 |
| EWP-K2 | never more than one zigzag and never more than one triangle in a combination; triangle only as the final pattern | rule | C-R2 (one-zigzag limit NEW) |
| EWP-K3 | purpose of combinations = extend TIME after price targets are met (or to reach a channel line / match the other correction) | guide | NEW (supports prompt 7 time logic) |
| EWP-K4 | double / triple zigzag = price is not yet enough; combination = price already enough, time extends | discriminator | NEW |

## 4. Guidelines (L10-L13)
- Alternation within impulses: 2 sharp -> 4 sideways and vice versa; sharp = almost always zigzags (or a double three starting with
  a zigzag); rare: a regular triangle in 4 replaces the sharp correction. Diagonals: no alternation (2 and 4 both zigzags).
  Extensions are alternation of lengths. [= I-G3, details NEW]
- Alternation within corrections: A flat -> B zigzag, and vice versa; A simple zigzag -> B a more complex zigzag; sometimes C even
  more complex. [NEW]
- Depth: corrections, especially fourth waves, reach their maximum within the span of the previous fourth wave of one lesser
  degree, most commonly near its end. If wave 1 extended: the correction after wave 5 usually stops at the bottom of wave 2 of
  lesser degree. Flats / triangles after extensions may barely miss the fourth-wave area; zigzags that are second waves may cut
  into the second-wave area of lesser degree ("double bottoms"). [spec depth guide + 3 refinements NEW]
- After a fifth-wave extension: the next correction is sharp and finds support at the low of wave 2 of the extension; usually
  that is wave A. Not for a fifth-of-fifth extension. [spec has it; EWP adds "sharp, swift"]
- Equality: the two non-extended motive waves tend to equality in TIME and magnitude (else .618); above Intermediate degree use
  percentage. [spec has price; TIME part NEW]
- Charting: hourly closes; arithmetic acceptable for short-term channels; semilog for long-term; if price does not fit a parallel
  channel on one scale, switch to the other; keep both. [scale rule NEW]
- Channeling: (a) after wave 3: line 1-3, parallel through 2 = expected boundary for wave 4; (b) if 4 ends off that parallel:
  base 2-4, parallel through 3 for wave 5 (through 1 if wave 3 almost vertical); draw both upper lines when unsure. [(a) NEW; (b)
  = I-G2]
- Throw-over: fifth approaching the line on falling volume = meets / falls short; on heavy volume = likely throw-over; often a
  small fourth moves sideways just under the line first; a throw-under (by 4, or 2 of 5) can telegraph it; confirmed by an
  immediate reversal back inside. [details NEW]
- Volume: below Primary degree, fifth-wave volume < third; fifth volume >= third = fifth extending; low volume late in a
  correction = selling pressure drying up; volume spike at throw-over. [NEW; index cash data has no volume - futures only]
- Right look: never force a five into a three (long 3 with 4 well above 1 = five); reject misshapen, disproportionate counts.

## 5. Wave personality (L14) - qualitative evidence for ranking
| Wave | Personality / usable evidence |
|---|---|
| 1 | half are "basing" (heavily retraced by 2); half rise from big bases / compression and are dynamic, moderately retraced |
| 2 | often retraces most of 1; fear returns; low volume / volatility at its end; holds above the prior low |
| 3 | strongest, broadest, most volume and range; third-of-third = breakouts, continuation gaps; usually the extension |
| 4 | predictable in depth and form (alternation); usually sideways; base for 5 |
| 5 | less breadth and lower max speed than 3 (unless 5 extends); optimism high; no blow-off at peaks in stocks |
| A | seen as a pullback; a five-wave A means a zigzag, a three-wave A means a flat or triangle |
| B | "phony", narrow, unconfirmed, nearly always fully retraced by C; also X waves and D of expanding triangles |
| C | like third waves: persistent, broad; upward C in bear markets can be mistaken for a new uptrend (it is a five) |
| D | often higher volume (non-expanding triangles); as phony as B |
| E | false breakdown through the triangle line with supportive news; then a substantial move the other way |

## 6. Practice (L15)
- Preferred count = the one satisfying the most guidelines; alternates = valid counts with fewer; keep the alternate updated, it
  becomes preferred the moment the market violates the preferred one.
- Method = elimination ("whatever remains must be the truth"); a pattern is either complete or not - a move beyond what it allows
  proves the count wrong, immediately.
- A clear three-wave rally after a low = a correction (bear not over); five-wave = trend.
- No clear preferred count: wait until later waves clarify.
- Set targets in advance as a backdrop; a target ignored / gapped -> expect the next calculated level; a target exceeded by a
  wide margin -> reconsider the count.

## 7. Ratio and time analysis (L20-L25)
- Retracements: sharp corrections (2, B of a larger zigzag, X of a multiple zigzag) tend to .618 / .50; sideways (esp. 4) to .382.
  Alternate-wave multiples are more reliable than retracements.
- Motive multiples: 1, 3, 5 related by 1 / 1.618 / 2.618 (inverse .618 / .382), usually in percentage terms. Wave 5 related to the
  length of 1-to-3: .382 / .618 when 5 is not extended, 1.618 when it is. Wave 1 extended: wave 2 divides the impulse at the
  golden section. Otherwise wave 4 divides it: the later part = .382 of the total if 5 not extended, .618 if extended; the dividing
  point may be 4's start, end or extreme -> 2-3 clustered wave-5 targets; the retracement after 5 is doubly indicated by the prior
  4th and .382.
- Corrective multiples: zigzag C = A (also 1.618 / .618); second zigzag vs first the same; regular flat A = B = C; expanded flat
  C = 1.618 A or ends .618 A beyond A, rarely 2.618 A, B = 1.236 / 1.382 A; triangles: alternate waves .618 (e = .618 c,
  c = .618 a, d = .618 b), expanding 1.618, rarely adjacent waves; combinations: net travel of one simple pattern = the other or
  .618 (esp. with a triangle); wave 4 vs wave 2: equality or a Fibonacci ratio in gross and / or net range.
- Form first: ratio analysis is backup; measure only from orthodox ends.
- Multiple relationships: all degrees act at once; a level hit by several relationships of different degrees has a higher chance
  of a turn (example: .618 of [1] by [2] = 1.618 (a) for (c) = 1.00 of 1 for 5).
- Time: no sure way to use time alone; Fibonacci time spans (bars / periods) mark possible turns, especially when they coincide
  with price targets and the count; bear phases about .618 of bull time (Rhea); an A-B-C taking .618 of the time of the 1-3
  advance marked the end of pressure; equality applies to time too; triangle apex time.
- Commodities (L29): bull and bear markets can overlap (a full five may not make a new high); fifth-wave extensions are the most
  common in commodity bull markets (fear-driven); triangles in fourth position often precede extended blowoffs; best counts come
  from long-term breakouts out of long bases; commodity target: the length from the start to the peak of wave 3 x .618 (or 1.618)
  = wave 5, measured from the peak of 3, the low of 4, or between (wave 4 divides the move at the golden section). Gold example:
  expanded flat [A]-[B]-[C] with C = 1.618 A ending in the previous fourth-wave zone, followed by great thrust.

## 8. Differences from the Gorman & Kennedy spec (for the owner's decision)
| Topic | Gorman spec | EWP | Note |
|---|---|---|---|
| Wave 4 vs wave 3 | not stated | 4 never retraces > 100% of 3 | add as rule |
| Wave 3 vs wave 1 end | implied | 3 always beyond the end of 1 | add as rule |
| Wave 3 not shortest | arithmetic | percentage basis | compute both |
| Leading diagonal | 5-3-5-3-5 or all zigzags | 5-3-5-3-5 only | conflict |
| Triangle as wave 2 | never | "extremely rare" apparent cases | keep the rule; EWP gives no exception to code |
| Triangle positions | 4, B, X | 4, B, final X, final Y / Z of a combination | EWP wider |
| Combination | one triangle, last | also never more than one zigzag | add |
| Channels | 2-4 base + parallel through 3 (or 1) | also the earlier 1-3 line with a parallel through 2 for wave 4; scale switch | add or not (owner said book logic = Gorman for prompt 8) |
| Volume | - | several volume checks | index data has no volume; futures only |
| Equality | price | price and time | supports prompt 7 |

## 9. Candidates for the engine (not ordered; nothing built)
EWP-M2, M3, M4 (percentage), M5 (futures / CFD note), M7-M10, M9 relabel heuristic, D6-D8, C0 (corrections are never fives),
Z3, F3 warning, F4, T2 frequency, T4 positions, T5 thrust target, T6 apex time, K2 one-zigzag limit, K3 / K4 discriminator, wave
counting check (9/13/17 vs 7/11/15), orthodox ends, alternation within corrections, depth refinements, equality in time, wave-4
channel (1-3 line), scale switch, volume checks (futures), personality tags, practice items (sec. 6), all ratio items of sec. 7,
commodity rules for XAUUSD.
