# Page review: chapters 1–2 (verses 1.1–1.20, 2.1–2.25)

Files: `manuscript/ch01.md`, `manuscript/ch02.md`. Partial build: `tools/build.py --only ch01,ch02`.

## Pages read
- First build: **98 of 98** pages read at 80 dpi, two pages side by side. I also read the full manuscript text.
- After the fixes, plus the coordinator's new `.verse{break-after:avoid}` rule, the build has 102 pages. I read **102 of 102** again (four pages per image), and every changed page at two pages per image.

## Checks run on every verse
- **Sanskrit:** all 45 verses match Wikisource, with only the 8 logged emendations (1.14, 1.15, 2.3, 2.7, 2.10, 2.11, 2.16, 2.18). I checked this with a script.
  - Every first half-line ends with "।" and every second half-line with "॥c.v॥" in Devanagari numerals.
  - No Latin letters and no broken conjuncts.
- **Structure:** each verse has exactly one शब्दार्थ, one अर्थ, one उदाहरण and one `{.key}` sentence. I checked this with a script.
- **Quotations:**
  - Every Richards and Baijnath quotation was checked against `Richards_en_wikisource.txt` and `Baijnath_1904_djvu.txt`.
  - The Jalim Singh attributions were spot-checked against the OCR and all were confirmed: 1.10 (dream of lions and tigers, mirage), 2.19 (rope in dim light, doubt and answer) and 1.14 (Janaka's request to hear it again).

## Corrections by type
| Type | Count |
|---|---|
| Language / grammar / spelling | 17 |
| Consistency of names (बायजनाथ → बैजनाथ, ~44 occurrences in both files, to match the other 18 chapters and the title page) | 1 (global) |
| Sanskrit | 0 |
| शब्दार्थ | 0 |
| Meaning / faithfulness | 2 |
| Cross-reference | 1 |
| Repetition within a verse | 1 |
| Example (repeated within the range, replaced) | 4 |
| Chapter summary (coverage) | 2 |
| Layout | 2 (+1 trim to stop the ch01 summary spilling onto a new page) |

## Significant corrections
| Verse | Before → After | Reason |
|---|---|---|
| ch01, ch02 summaries | `**प्रकरण-सार:**` followed directly by `- …` → blank line inserted | Pandoc did not see a list, so the bullets printed inline as " - " in one paragraph (old p.46 and p.98). |
| ch01 summary | 1.13, 1.16 and 1.17 not mentioned → folded into the existing bullets; wording trimmed so the box fits one page | Summary must match the verses. A one-line spill onto a new page was seen and fixed. |
| ch02 summary | 2.3 missing → added to bullet 1 | Coverage. |
| All | बायजनाथ → बैजनाथ | The rest of the book, the title page and the introduction use बैजनाथ. |
| 1.5 | देह जन्मतो, वाढतो, विशिष्ट कुळात जन्मतो → देह विशिष्ट कुळात जन्मतो, वाढतो, वृद्ध होतो | जन्मतो was repeated. |
| 1.7 example | ज्या चष्म्यातून ते शोधत होते, तोच शोधत होते → …ते पाहत होते, तोच ते शोधत होते | The sentence was illogical. |
| 1.8 | महा काळ्या सापाने → मोठ्या काळ्या सापाने; ते रक्तात पसरते तसे → विष रक्तात पसरते तसा; उतारा सुद्धा → उताराही | Grammar and agreement. |
| 1.11 example | हत्तीचा पिल्लू … ओढतो → हत्तीचे पिल्लू … ओढते | पिल्लू is neuter. |
| 1.12 | एका ओळीत आणि अर्ध्या ओळीत → दीड ओळीत | Idiom. |
| 1.12 example | Sun hidden by clouds → sunrise/sunset is only how it appears; the earth turns | 1.6 already used the cloud image. |
| 1.17 key | "वासना पूर्णपणे नाहीशी करण्याआधी तिची दिशा बदलायची" → "वासना अनेक विषयांत विखरू द्यायची नाही; तिची एकच दिशा ठेवायची: केवळ चैतन्य" | "Before eliminating it" is not in the verse or the sources. |
| 2.1 key | "जे होतो ते कधीच बदलले नव्हते; बदलली ती…" → "मी कधीच बदललो नव्हतो; दूर झाली ती फक्त डोळ्यांवरची मोहाची पट्टी" | The old sentence was ungrammatical and said the blindfold "changed". |
| 2.3 example | गणिताचे एक उदाहरण … उत्तर उदाहरणातच → गणिताचा एक प्रश्न … प्रश्नातच दडलेले | Using "उदाहरण" inside the उदाहरण box was ambiguous. |
| 2.5 example | विश्वही असेच आत्म्याचाच आकार दिसते → …आकार असल्याचे दिसते | Grammar. |
| 2.6 note | Baijnath reading marked "(OCR अस्पष्ट)" → his actual reading quoted ("sugar pervades the juice of the sugarcane, and sweetness pervades sugar") | The OCR is readable, so the note is now precise. |
| 2.11 | मोठ्या (ब्रह्मदेव) पासून … (गवताची काडी) पर्यंत → मोठ्या ब्रह्मदेवापासून … गवताच्या काडीपर्यंत | Broken postpositions. |
| 2.13 | "…आग आरशाला जाळत नाही (१.१९)" → "(१.१९)" moved to the mirror clause | 1.19 does not mention fire. |
| 2.14 | सर्व-शून्य मालकी → "काहीच नाही, तरी सर्व माझे" | The coined phrase was unclear. |
| 2.15 example | Dream of a river → a sentence in a novel: seer, seen and seeing are all ink on one page | The dream device was already used in 1.10 (the tiger dream from Jalim Singh). |
| 2.15, 2.18, 2.22 | Detached सुद्धा → विभागणीही / हाही / हीसुद्धा / माझाही | शुद्धलेखन. |
| 2.18 example | Rumour of a frozen bank account → rumour of failing in an exam result | 2.1 already used a bank example. Exam results are on the brief's list. The teaching is unchanged: "never failed, so not newly passed". |
| 2.19 | Rhetorical question in para 1 and a key sentence saying the same thing in para 2 → key sentence moved to the end of para 1, rhetorical question removed | The same point was made twice within the verse. |
| 2.25 example | Children in a society courtyard → a village fair ground | 2.20 already used children playing in a courtyard. |

## Left open (outside my files)
1. **Same summary-list bug in ch03–ch08.** `**प्रकरण-सार:**` is followed directly by `- …` with no blank line, so the bullets print inline. The fix is the same as mine: insert a blank line. Other chapters were not checked beyond this grep.
2. **`.words` has no `break-inside:avoid` in `tools/book.css`.** The शब्दार्थ box still splits across a page break in places, for example 1.20 (p.45–46) and 2.5 (p.57–58) of the current partial build. This needs a CSS decision by the coordinator.
3. **Large white space before some boxes.** Because of `break-inside:avoid` on boxes, a few pages are partly empty:
   - p.17, about 40% empty: the verse is kept with its शब्दार्थ;
   - p.101, about 60% empty, before the ch02 summary.
   These are not fixable from the text without cutting substantive content.
4. **Mirage point repeated across verses.** Jalim Singh's mirage point ("still seen, but no one runs to it") appears in 1.10, 2.7 and 2.25 (as बाधितानुवृत्ती). It is source-based and each time tied to a different verse, so I kept all three. The coordinator may prefer to shorten 2.7 to a bare cross-reference to 1.10.
5. **Variant log.** No Sanskrit was changed, so `build/text_decisions_ch01-02.md` needs no update.
