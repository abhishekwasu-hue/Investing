# Page review: introduction and end matter (00a–00e, 99a–99b)

Build: `tools/build.py --only 00a-kase-vachave,00b-ashtavakra-katha,00c-granth-parichay,00d-mukhya-sankalpana,00e-sakshibhav-udaharane,99a-shabdasuchi,99b-sandarbh`

- **Pages read:** first build 54 of 54 (80 dpi, two pages side by side). Final build 51 of 51, all re-read after the fixes. Page 26 was also checked at 150 dpi to confirm the reduced diagram is readable.
- I also read the manuscript text of all 7 files in full, and checked the story against `sources/mbh_ganguli_vana_132-134_Ashtavakra_story_PD.txt` line by line.
- Every verse quoted in 00c–00e was compared by script with the current `manuscript/chNN.md` readings, ignoring spaces and the "।". All 8 full verses match. Every cited verse number was checked against the Wikisource text and the chapter meanings.

## Counts of corrections by type

| Type | Count |
|---|---|
| Mahabharata story (00b) made to match Ganguli | 14 |
| Sanskrit reading (00d) | 2 |
| Meaning brought in line with the chapter files | 12 |
| Cross-reference / verse number | 9 |
| Language (grammar, English loanwords, honorifics) | 7 |
| Example (repeated or incoherent) | 4 |
| Glossary (terms added; wrong or unsupported glosses fixed) | 20 added, 5 fixed, order fixed |
| References | 5 |
| Layout | 8 |
| Diagram (`tools/make_diagrams.py`) | 1 |

## Significant corrections

| Where | Before → after | Reason |
|---|---|---|
| 00b intro | "उद्दालक ऋषींच्या आश्रमाजवळ" → श्वेतकेतूंचा आश्रम, with Lomasa's lead-in and Yudhishthira's actual question | Ganguli: "the sacred hermitage of Swetaketu, son of Uddalaka" |
| 00b §1 | Kahoda's curse "आठ ठिकाणी वाकडा जन्मशील" → "शरीराच्या आठ ठिकाणी वाकडा होशील"; added Uddalaka's gift of Shastra knowledge and "अंगांसह वेद" | Source wording |
| 00b §2 | "बाळंतपणाचा काळ जवळ आला" → the tenth month; Sujata speaks in private; Kahoda had no wealth; "पाण्यात बुडवले जात असे" (a general custom) → he was immersed in water | Source |
| 00b §2 | Added that Shvetaketu was really his maternal uncle (मामा) of the same age | Source: "uncle and nephew … same age" |
| 00b §3 | "बारा वर्षांचा" → "बाराव्या वर्षात"; added Ashtavakra crying, and Sujata telling him "for fear of a curse"; the trip's reasons follow the source | Source: "in his twelfth year", "apprehending a curse" |
| 00b §4 | The warder's words now include "we carry out Vandin's orders"; the three replies reordered to the source order (fire first) | Source order |
| 00b §4 | Janaka's verdict → "मी तुला बालक नव्हे, तर परिपक्व पुरुष मानतो; वाणीच्या कलेत तुझी बरोबरी करणारा कोणी नाही" | Source |
| 00b §5 | **"बंदीने एक ते बारा संख्यांवर वचने सांगितली" → the two alternated: Vandin took the odd numbers and Ashtavakra the even ones, up to twelve** | Factual error: in Ganguli they alternate |
| 00b §5 | Added Ashtavakra's demand that Vandin be drowned, Kahoda's words "जे मला जमले नाही ते पुत्राने साध्य केले", and Vandin entering the sea with Janaka's leave; the Brahmanas "return honoured by Varuna" | Missing steps in the source sequence |
| 00b §6 | Added that Ashtavakra returned with Shvetaketu and the scene took place before his mother; "plunged into the river"; the river took the name Samanga and became purifying | Source |
| 00b lesson | "बालक अष्टावक्र राजाचा गुरू होतो" → he wins before the elders in Janaka's court; in the Gita he teaches Janaka. The verse 1.5 link was reworded so it says only what 1.5 says | The Mahabharata does not make him Janaka's guru |
| 00d 2.7 | आत्माज्ञानाज्जगद्भाति … तज्ज्ञानाद्भासते → आत्माज्ञानाज्जगद् भाति … तज्ज्ञानाद् भासते | Exact reading in ch02 (आत्मा- correction kept; sandhi spacing as in Wikisource) |
| 00d 8.1 | किंचिद् हृष्यति → किंचिद्धृष्यति | Chosen reading in ch08 / variant log ch03-08 |
| 00d, 00e 1.7 | "सदैव मुक्तच … द्रष्ट्याला दुसरे काहीतरी समजतोस" → "सदा पूर्ण मुक्त … द्रष्ट्याला स्वतःहून वेगळा, दुसरा कोणी म्हणून पाहतोस" | Matches the ch01 meaning |
| 00d meanings | 1.3, 2.4, 2.7, 6.1, 8.1, 9.8, 1.8, 1.11 aligned with the chapter अर्थ | One rendering across the book |
| 00d §3 | "मनाचा वारा शांत झाला की लाटा विरतात" → wind rises, waves rise (2.23); wind subsides, the world-ship of the trader-jīva perishes (2.24); jīva-waves arise and merge (2.25); no growth or loss (7.2) | 2.24 is about the ship, not the waves subsiding |
| Diagram `sagar-tarang` | "वारा थांबला → लाटा विरल्या (२.२४)" → "वारा शांत झाला → जगरूपी जहाज नष्ट (२.२४)"; left box adds "वारा उठला → लाटा (२.२३)" | Same wrong attribution; script edited and run (only this SVG changed) |
| 00d §5 example | Claimed "all six movements" but showed four → added मुंचति and गृह्णाति | Example now matches 8.1 |
| 00d §6 | "जनक राजा हे याचे उदाहरण आहे" → the teaching is given to a ruling king, and the verse itself ends "स्थिती जशी असेल तशी" | No unsupported claim |
| 00d §7 example | Incoherent "imagine you are driving" set-up and a cricket six (cricket repeats in 00e ex. 5) → body functions while reading, and a crop depending on many causes | Coherent; not repeated |
| 00d §3 example | Muddled sand-castle wave → watching waves: every wave is only water | Clarity |
| 00e ex. 2 | Exam result (repeats 00d §8) → a relative's hurtful words | No repetition |
| 00e | "प्रकरण १८" → १८.१८; 4.1 paraphrase made faithful; 1.19 wording aligned | Exact references |
| 00c | 20.14 quote aligned to ch20; dṛṣṭānta list now cites 1.10, 2.7, 2.4, 7.2, 6.1; "सूत-वस्त्र" → धागे-वस्त्र, "ऊस-साखर" → उसाचा रस-साखर (as in 2.5, 2.6) | Accuracy |
| Language | "ज्ञानी व्यक्ती … नसतो/वागतो" → ज्ञानी पुरुष (gender agreement); ऑफिस/प्रमोशन/बॉस → कार्यालय/बढती/साहेब; consistent honorifics in 00b; जल → पाणी (as in the chapters) | शुद्धलेखन / no English loanwords |
| 99a | 1.12 cited for "निराकार" (the word is in 1.5) → the 1.12 list; कूटस्थ "ऐरणीसारखा" (not in the book's usage) → अविकारी; निर्वेद "(प्रकरण ९, १०)" → 9.1 / chapter 9; ब्रह्म now cites 1.20; अज्ञान moved into alphabetical order | Defined only from the book's own usage |
| 99a added | अधिष्ठान, असंग, कैवल्य, गलितधी, द्रष्टा/दृश्य, द्वंद्व, निरालंब, निर्वासन, बुभुत्सा, ब्रह्म, मुमुक्षू, मूढ, यदृच्छा, विक्षेप, स्पृहा, स्वाराम, स्वास्थ्य, हेय/उपादेय, and अद्वय and ज्ञानी merged into existing entries; intro line explaining the basis | Key terms used across the chapters, glossed as the chapters gloss them |
| 99b | Licences added (Wikisource CC BY-SA, GRETIL no copyright claim, Richards free licence, Jalim Singh public domain); note that Yogavāsiṣṭha and Chāndogya material appears only as quoted by Jalim Singh; the misplaced text "दोन्ही पाठ…" taken out of item 2; the method note moved to the top ("वरील" → "खालील") | Every source actually used; no stranded box on the last page |
| Layout | 00c: chapter chart moved after the speaker note, and table column widths set. 00d: diagrams placed after the prose, and two reduced to 80% width. 00e: duplicate `sakshi.svg` removed (already in 00d) and the सार bullets fixed (they rendered as one run-on line). 99a: column widths set | Large empty half-pages and a broken list |

Speaker table (00c): checked against the speaker lines in ch01–ch20 (1.1 Janaka; 1.2–ch1 Ashtavakra; 2 J; 3–6 A; 7 J; 8–11 A; 12–14 J; 15–18 A; 19–20 J). Verse counts (20, 25, 14, 6, 4, 4, 5, 4, 8, 8, 8, 8, 7, 4, 20, 11, 20, 100, 8, 14 = 298) match the files and `chapter-map.svg`. The ch4 and ch6 note matches the variant log (Baijnath, Jalim Singh).

Diagrams: all 11 checked. Only `sagar-tarang` had a wrong fact. `katha-flow` ("बाराव्या वर्षी"), `chapter-map`, `journey`, `sakshi`, `rajju-sarpa`, `akash-ghat`, `bandh-moksh`, `concept-map`, `cinema` and `dream` are correct.

## Left open
1. **TOC page numbers:** in the partial build, the contents entries "ग्रंथ परिचय: रचना आणि प्रवाह" and "संदर्भ आणि स्रोत" show no page number. This comes from the text matching in `tools/build.py`, not the manuscript. Check it in the full build.
2. **"।" missing in the chapter files:** ch06 6.1, ch08 8.1 and ch09 9.8 lack the "।" after the first half-line. The intro quotes use "।" as the brief requires. Those chapters belong to other reviewers.
3. **ch18b:** while I was checking, one verse block in ch18b had no ॥c.v॥ number (शुद्धस्फुरणरूपस्य…), probably mid-edit by another reviewer.
4. **Literal wording kept:** the 00c table row 19–20 and the `journey.svg` label read "काहीच उठत नाही", a literal rendering of किंचिन्नोत्तिष्ठते. The full quote in 00c uses the ch20 wording.
5. **Legend:** the colour legend (00a) has no entry for the gold "मुख्य सूत्र" keybox. Adding one needs a CSS class, which is outside the manuscript.
6. **Age inconsistency in the source:** Ganguli has "twelfth year" (Lomasa) but also "tenth year" (the warder). The book follows Lomasa and does not mention this.
7. No commit was made.
