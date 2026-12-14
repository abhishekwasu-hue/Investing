# Page review: chapters 3–8 (37 verses)

Partial build: `python3 tools/build.py --only ch03,ch04,ch05,ch06,ch07,ch08 --out /tmp/claude-0/rev_ch03-08.pdf`

## Pages read
- First build: 91 pages. After the edits: 95 pages (the summaries now print as real lists).
- I read the final build at 80 dpi, **94 of 94 content pages plus the contents page (95 of 95)**, two pages side by side. After the summary-list fix I read again every page that had changed (the ch03 summary pages 31–33, and the summary and 6.4 pages of ch04–ch08).
- I also read the full manuscript text of ch03–ch08 and checked the quotations against Richards (wikisource text), Baijnath (djvu OCR, plus the PDF page images for 4.1–4.6 and the 5.1 footnote) and Jalim Singh (djvu OCR).

## Corrections by type
| Type | Count |
|---|---|
| Sanskrit (missing "।" at the end of the first half-line) | 37 (all verses) |
| Language / repetition / sentence order in विवरण | 24 |
| चिंतन lines removed from the विवरण (28): moved into the example as "स्वतः करून पाहा:" (19), or dropped because the example already had the same practice line (9) | 28 |
| Meaning / source accuracy (wrong claims, misquotes, a hollow citation) | 9 |
| Cross-reference | 3 |
| Example (repeated or unrealistic image replaced or adjusted) | 6 |
| शब्दार्थ | 1 |
| Spelling (धृवपद → ध्रुवपद, 5×; क्रियापद → क्रियापदे) | 6 |
| Layout (summary lists that did not render; a broken summary box) | 7 |

## Significant corrections
| Verse | Before → after | Reason |
|---|---|---|
| all 37 | `…तत्त्वतः  ` → `…तत्त्वतः।  ` | The brief requires "।" after the first half-line. |
| ch03–ch08 summaries | `**प्रकरण-सार:**` followed directly by `- …` → blank line added | Pandoc ran the bullets together into one paragraph ("- … - …"). They now print as lists, as in the other chapters. |
| ch03 summary | 6 bullets, with 3.3, 3.4 and 3.12 missing and no verse numbers → 5 bullets that cover all 14 verses and carry verse numbers | The summary did not match the verses. After the list fix, the box broke and left one bullet alone on the next page; I tightened it to fit on one page. |
| ch03–06 (28 verses) | "चिंतन: …" sentence inside the विवरण, often followed by more explanation → removed. A practice line now ends the example box, as in ch07–08. | Requested for consistency. Every example in ch03–08 now ends with exactly one "स्वतः करून पाहा:" line. 6.1's चिंतन ("when a problem must be solved, remember jar and space") misapplied the verse; I replaced it with a practice line that fits the example. |
| 3.1 | The "examination" point from Baijnath and Jalim Singh was made twice; it also said the disciple answers in the next chapter | Merged into one statement. The "disciple answers in ch04" claim was dropped because it contradicts this book's speaker choice for ch04 (the ch04 note already records the difference). |
| 3.2, 3.3, 3.4, 3.12, 3.14, 4.4, 5.4 | The same point was stated twice within one विवरण (shell-and-silver lesson; 2.25 cited twice; "ऐकले पण आत्मसात नाही"; the rhetorical "तुलना केन जायते"; "यदृच्छया … ४.४"; "क्षमेत कः"; JS on 5.4 after the practice line) | Repetition removed. Source sentences that trailed after the practice line were moved up into the argument. |
| 3.8 | "जालिमसिंह 'विभीषिका' चा अर्थ 'भय' असाच देतात" → Jalim Singh's actual bhāvārtha: the fear of being parted from wife, sons and wealth, and his dream-wealth illustration | The old sentence was an empty citation. The new one states what the source actually says. |
| 3.9 | "धीर पुरुष सुखात उदासीन आणि दुःखात कठोर होत नाही" (confused) → removed; Richards' "feted or tormented" added next to Baijnath | Clarity and source parity. |
| 3.11 | "मृत्यूचे भय हे सर्व भयांचे मूळ मानले जाते" → "हा श्लोक मृत्यूच्या भयावर उपाय सांगतो" | The claim was unsourced. |
| 3.13 / 5.3 | "अष्टावक्र गीतेचा केंद्रबिंदू" / "सर्वांत महत्त्वाचे उदाहरण" → "या ग्रंथात वारंवार येतो" / "वारंवार येणारे उदाहरण" | These were evaluative claims with no source. |
| 3.7 शब्दार्थ | आकाङ्क्षेत् — "इच्छा करावी" → "इच्छा करतो" | It now matches the अर्थ. |
| 3.7 example | Jalebi "in a wedding pangat" → jalebi in a sweet-shop window | The wedding pangat is repeated in 3.14. |
| 3.5 example | "सगळी मुले माझीच नातवंडे" / "स्वतःच्या मुलाच्या मुलासाठी" → "सगळी मुले माझीच" / "स्वतःच्या नातवासाठी" | Internal logic of the example. |
| ch04 intro, 4.2 summary, 8.2 | "इंद्रपदानेही हुरळत नाही" / "इंद्रपदातही" → "the state that Indra and the other gods long for" | 4.2 speaks of the state the gods long for, not Indra's own post (Richards and Baijnath agree). |
| ch04 intro | "चार लक्षणे" while listing four of six verses → all six marks listed | It now matches the verses. |
| 4.3 | "जालिमसिंह एका दृष्टान्ताने हे स्पष्ट करतात:" followed by no illustration → "…एका लोककथेच्या दृष्टान्तानंतर हाच निष्कर्ष सांगतात" | Accurate: Jalim Singh tells a ploughman story and then draws this conclusion. The story itself is not reproduced. |
| 4.4 example | Own-house kitchen → hand and eye of one body | The 4.2 example also uses "one's own house"; the new image carries the verse's point (no outsider to forbid). |
| 4.5 | Jalim Singh cited three times, with the same point twice and a tautology ("चार प्रकारच्या जीवांचा समूह असाच देतात") → one accurate summary of his bhāvārtha | Repetition removed. Note extended with the स्तंब gloss: Richards "last clump of grass", Baijnath "blade of grass", Jalim Singh "चींटीपर्यन्त". |
| 5.1 | संघात gloss: "शरीर, इंद्रिये, मन इत्यादी" (twice) → once, as Baijnath's footnote: "body, senses, mind, reason, vital airs" | Checked against the Baijnath PDF page image. Also "हेच बंधन" → "हाच बंध" (consistent term). |
| 5.2 | "इथे त्याहूनही नाजूक प्रतिमा: बुडबुडा" → notes that 2.4 already names bubbles along with waves and foam | Cross-reference accuracy (2.4: तरंगाः फेनबुद्बुदाः). |
| 5.4 | "Richards and Baijnath both: 'equal in life and death'" → Richards "equal in life and in death", Baijnath "equal in life and death"; "सर्वांत मोठा द्वंद्व" → "मोठे द्वंद्व" | Exact quotation; noun gender. |
| 6.2 | Added Jalim Singh's reason for the second image (the jar example could suggest that body and Self are different) | Parallels his objection-and-answer that 6.3 and 6.4 already cite; checked in the source. |
| 6.3 example | Shadow-figures on a wall → spoon that looks bent in a glass of water | The lamp-and-shadow image was already used in 4.6. |
| 6.4 | "आकाश, समुद्र किंवा शिंपला … मर्यादित वाटू शकतात" → "प्रत्येक उपमेला मर्यादा असते" plus Jalim Singh's shell objection; "वेगळेपण (आकाश-घडा)" → "असंगता" | Jalim Singh raises the limitation objection only about the shell, and space is not limited. |
| 7.1 example | Mumbai fishing boats "in the monsoon" → anchored Konkan fishing boats on a windy day | Monsoon fishing is not realistic. |
| ch07 intro | "मय्यनन्तमहाम्भोधौ" → "मय्यनंतमहांभोधौ" | Matches the printed verse spelling. |
| 8.1 | "बंध हा मनाचा धर्म … हे १.६ मध्येही सांगितले होते" → quotes what 1.6 actually says (धर्म-अधर्म, सुख-दुःख are the mind's) | 1.6 does not use the word बंध. |
| 8.2 | "तेच सहा क्रियापद" → "तीच सहा क्रियापदे"; the redundant Baijnath sentence turned into an exact quotation | Grammar; precision. |
| 8.4 note | Jalim Singh named twice in one sentence | Trimmed. |

## Checked and found correct (no change)
- Every Sanskrit verse matches the chosen reading in `build/text_decisions_ch03-08.md`, with no stray Latin letters or broken conjuncts.
- Each verse has exactly one `{.key}` sentence (37 in all).
- All cross-references (1.2, 1.3, 1.5, 1.6, 1.7, 1.10, 1.15, 1.20, 2.4, 2.7, 2.9, 2.11–2.14, 2.23–2.25, and every internal ch03–08 reference) point to verses that say what the text claims. I checked them against `verses_wikisource.json`.
- These quotations match their sources:
  - Richards and Baijnath: the English quoted in ch03–08.
  - Jalim Singh: मालिन्यम् = मूढता; दैवयोगाने; प्रारब्धवश; द्वितीयाद्वै भयं भवति; the moon "बित्ताभर / दस हजार योजन"; मणि-सूत and आकाशात नीलता; the योगवासिष्ठ verse at 8.1; the 6.x speaker lines and colophon.

## Left open
- The ch04 and ch06 speakers follow Wikisource and Richards (अष्टावक्र). Baijnath and Jalim Singh differ, and the notes, intros and summaries record this. Whether the book should change the speaker is the owner's decision.
- Baijnath's footnote on 4.6 glosses "Some one" as "the Jiwanmukta". It is not mentioned in the note; it could be added if wanted.
- Several pages end about one third empty, because an example box is kept whole on the next page. That is the build's keep-together rule, and I did not override it.
