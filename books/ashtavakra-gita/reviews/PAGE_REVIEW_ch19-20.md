# Page review: chapters 19–20 (`manuscript/ch19.md`, `manuscript/ch20.md`)

Build: `python3 tools/build.py --only ch19,ch20 --out /tmp/claude-0/rev_ch19-20.pdf`

## Pages read
- First pass: **63 of 63** pages (before edits), rendered at 80 dpi, two pages side by side.
- After the edits, and after the coordinator's `.verse{break-after:avoid}` rule reached `tools/book.css`: final build **65 of 65** pages, all read again.
- Manuscript text of both files read in full. All 22 verses were checked against `build/verses_wikisource.json`, `build/verses_gretil_iast.json` and `build/text_decisions_ch19-20.md`.
- Every cross-reference was checked against the Sanskrit of the cited verse (35 verses cited from chapters 1–18).
- Quotations and attributions were checked against Richards (`Richards_en_wikisource.txt`), Baijnath (preface, ch.19–20, and the footnote after 20.14) and the Jalim Singh OCR of ch.19–20 (bhāvārtha and anvaya).

## Corrections by type
| Type | Count |
|---|---|
| Language (grammar, word choice, style) | 4 |
| Sanskrit (verse text) | 0 (all 22 verses match the chosen readings; punctuation is uniform) |
| शब्दार्थ | 20 verses (missing words added) |
| Meaning (अर्थ) | 0 |
| Cross-reference | 2 |
| Example | 1 |
| टीप / पाठभेद | 3 |
| Key sentence / repetition | 2 |
| Summary | 1 |
| Layout | 3 |

## Significant corrections
| Verse | Before → after | Reason |
|---|---|---|
| 19.2–19.7, 20.1–20.14 (शब्दार्थ) | The particles क्व, च, वा (and च वा) were missing from 20 verses → added in verse order (`क्व — कोठे; च — आणि; वा — किंवा; च वा — आणि, किंवा;`) | Checklist: every word of the verse must be covered, in order. |
| 19.1 विवरण | "…ज्ञान, योग आणि मुक्ती यांच्याच चर्चेला 'पुरे' म्हणतो (१९.८, २०.४, २०.६)" → "…त्रिवर्ग, योग आणि ज्ञान यांच्या चर्चेला 'पुरे' म्हणतो (१९.८), आणि बंध-मोक्ष व जीवन्मुक्ती यांनाही 'क्व?' म्हणतो (२०.३, २०.४)" | Wrong cross-reference: 20.4 and 20.6 say "क्व", not "अलम्". 19.8 lists trivarga, yoga and vijñāna, not mukti. |
| 19.2 विवरण | "पहिली ओळ जवळजवळ जशीच्या तशी १८.१२ मध्ये" → "जशीच्या तशी" | 18.12 line 1 is identical to 19.2 line 1. |
| 19.6 विवरण | The last paragraph repeated the key sentence's "सर्वत्र परिपूर्ण" idea and the Baijnath "question form" remark already made at 19.3 → reduced to the explanation of परिपूर्ण only | Repetition. |
| 19.7 विवरण | The key highlight was on the 1.15 quotation → moved to Jalim Singh's statement of the verse's core (the self is the same in all three times; birth, death, worlds, laya and samādhi are not in it) | The key sentence must state the verse's central point, not a cross-quotation. |
| 20.2 example | The second analogy (a healthy man does not keep thinking "I don't need medicine") was removed | It duplicated the 19.2 crutch example (a healed man does not keep saying "I walk without a crutch"). |
| 20.5 टीप | Jalim Singh's gloss of अपरोक्ष/फल repeated the विवरण → shortened to a pointer to the विवरण | Repetition inside one verse. |
| 20.6 टीप | "क्व लोकं (नपुंसकलिंगी द्वितीयेसारखे रूप)" → "(द्वितीया विभक्तीचे किंवा नपुंसकलिंगी रूप)" | Grammatical description was imprecise: लोकम् is masculine accusative or a neuter form. |
| 20.10 टीप | "वृत्ताच्या दृष्टीने दोन्ही रूपे चालतात" → "वृत्ताच्या दृष्टीनेही 'दुःखं' हेच रूप योग्य ठरते: … पाचवे अक्षर लघू आणि सहावे गुरू असल्याने सातवे अक्षर गुरू असावे लागते, आणि 'दुखं' या रूपाने ते लघू होते" | Factual error. In the odd pāda "क्व सुखं क्व च वा दुःखं", "दुखं" gives ∪–∪ at syllables 5–7, which the anuṣṭubh does not allow in an odd pāda. The chosen text is unchanged. |
| 20.12 विवरण | "…असलेल्या माझ्यात प्रवृत्ती … यांपैकी काहीही निर्विकार आत्म्याला कधीच लागू होत नाही" → "जालिमसिंहांच्या भावार्थानुसार, … अशा माझ्यात प्रवृत्ती, निवृत्ती, मुक्ती आणि बंध कोठे आहेत? यांपैकी काहीही निर्विकार आत्म्याला कधीच लागू होत नाही." | Broken sentence construction (two subjects, माझ्यात / आत्म्याला). |
| 20.12 विवरण | "आज जनक तेच विशेषण…" → "आता जनक…" | No time words in the commentary. |
| 20.14 key | "बोलणे इथे थांबते" → "येथे" | Matches the book's usage elsewhere (येथे). |
| ch20 summary | "ज्ञाता-ज्ञान-ज्ञेय (२०.८)" → "प्रमाता-प्रमाण-प्रमेय (२०.८)" | The summary should use the verse's own terms. |
| ch19, ch20 summaries (layout) | `**प्रकरण-सार:**` was followed directly by "- …" → a blank line was added | Pandoc printed the bullets as one run-on paragraph with literal "-" signs (seen on the page images). They now render as a list. |
| ch20 summary (layout) | The bullets were tightened, with no content dropped except the repeated "माया" | Once it rendered as a list, the box was taller than an A5 page and its last bullet spilled onto a near-empty page. It now fits on one page. |

## Layout check (final build, 65 pages)
- No verse box is stranded at the bottom of a page. The first build had six (pp. 16, 29, 34, 50, 56, 59), each with its शब्दार्थ on the next page.
  - In a scratch render, `.verse{break-after:avoid}` removed all six.
  - The coordinator's rule now in `tools/book.css` (line 38) has the same effect in the real build, confirmed by re-reading all 65 pages.
- No box is broken badly. A few शब्दार्थ boxes continue over a page turn (pp. 13→14, 32→33, 37→38); they read correctly.
- Some pages are partly empty where a whole box moved to the next page (pp. 16, 24). This is acceptable.

## Left open (outside my files)
1. **`build/text_decisions_ch19-20.md`, 20.10:** the log says "metre allows either". This is wrong, as explained under 20.10 above. The chosen reading दुःखं is correct and does not change; only the log's reason needs updating. I did not edit the log (my edits are limited to the manuscript).
2. **Book-wide summary bug:** every other chapter's `**प्रकरण-सार:**` (and the "सार" box in `00e`) is followed directly by "- " bullets. The bullets therefore print as one paragraph with literal hyphens. The fix is a blank line after the heading, as done here.
   - After the fix, check that long summaries still fit on one page.
3. **Optional:** `.words{break-inside:avoid}` would keep the शब्दार्थ boxes whole.
4. **Jalim Singh, 20.1 नैराश्यम्:** the OCR gloss is garbled ("…का अभाव"). The note keeps saying it is not legible, rather than guessing.
