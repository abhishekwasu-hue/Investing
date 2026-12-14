# Page review: chapters 9–14 (43 verses)

Partial build: `tools/build.py --only ch09,ch10,ch11,ch12,ch13,ch14`.

## Pages read
- First build: **106 of 106** pages rendered at 80 dpi and read as images, two at a time.
- After the fixes: rebuilt (**110 pages**; the summaries are now real lists, which made them longer). I read again every page with a change, and the chapter openings and ends.
- I also read the manuscript text of all six files in full.
- Sources checked:
  - Every verse compared with Wikisource and GRETIL (script).
  - Every Baijnath and Richards quotation and title checked against `sources/`.
  - Jalim Singh claims spot-checked where the OCR is readable: chapter titles निर्वेदाष्टक, ज्ञानाष्टक and शान्तिचतुष्टय, and verses 9.1, 9.2, 9.5, 9.7, 9.8.
  - Every cross-reference checked against the verse it cites.

## Corrections by type
| Type | Count |
|---|---|
| Sanskrit (punctuation) | 43 (the "।" at the end of the first half-line was missing in all 43 verses) |
| Language (grammar, gender/number, mixed-language phrasing) | 14 |
| शब्दार्थ | 2 |
| Meaning (अर्थ) | 1 |
| विवरण content (the writer's own analogies, repetition, key-sentence logic) | 10 |
| Cross-reference | 3 |
| Example | 5 |
| Layout | 6 (the summary bullets printed as one run-on paragraph in every chapter) |

## Significant corrections
| Verse | Before → After | Reason |
|---|---|---|
| all 43 | first half-line had no "।" → "…।" | Brief's punctuation rule. Same style as ch01/ch18a (attached "।") |
| 9–14 summaries | `**प्रकरण-सार:**` directly followed by `- …` → a blank line inserted | Pandoc printed the bullets inline as "- … - …" on one line; now a real list |
| 12.1 विवरण | "शरीराची धावपळ थांबवणे तुलनेने सोपे, बोलणे … कठीण, विचार … सर्वांत कठीण" → removed | The writer's own graded-difficulty comparison, not in any source. The क्रम "स्थूलातून सूक्ष्माकडे" stays, and so does the चिंतन line that invites the reader to observe it |
| 12.3 key | "[औषध आजार असेपर्यंतच लागते; …]" → "[समाधीचा प्रयत्न अध्यासातून आलेला विक्षेप दूर करण्यासाठीच असतो; अध्यास गेल्यावर त्या प्रयत्नाचीही गरज उरत नाही.]" | The writer's own medicine analogy, removed. The example box already has a matching analogy (the umbrella). The key sentence now states the verse's point in Jalim Singh's and Baijnath's terms |
| 9.7 विवरण | the clay-pot analogy, and "मन भूतांच्या संस्कारांचे" → removed / "देह-इंद्रियांना पाहणारा साक्षी…" | Same principle: the writer's own analogy (the example box already uses gold and ornaments), and a claim that is in no source. Jalim Singh says देह-इंद्रियादिक |
| 11.1 विवरण | "ऋतू बदलतात, पाने गळतात, लाटा…" → removed; Baijnath quoted twice → merged into one | The writer's own images, which duplicated the mango-tree example; repetition within the verse |
| 11.3 विवरण | "काले"/"each in its own turn" explained twice → once | Repetition |
| 10.5 | 1.15 quoted as "तू नित्य मुक्त आहेस; …" → "तू निःसंग, निष्क्रिय, स्वयंप्रकाश आणि निर्मळ आहेस; …" | Misquotation of 1.15 (निःसङ्गो निष्क्रियोऽसि त्वं स्वप्रकाशो निरंजनः) |
| 10.7 | 5.1–5.4 quoted as "तू विलयाला, विश्रांतीला जाऊ शकतोस" → "एवमेव लयं व्रज", म्हणजे "असाच लय पाव" | The quotation did not match the refrain of chapter 5 |
| 11.6 | "जनकाने हेच शब्द … (२.२२)" → "… 'मी देह नाही, देह माझा नाही' हेच शब्द …" | 2.22 matches only that part of the verse |
| 10.6 अर्थ | "जन्मोजन्मी तुझ्याकडून नष्ट झाली" → "जन्मोजन्मी नष्ट झाली आहेत; ती तुझ्या हातून गेली आहेत" | "तुझ्याकडून" implied that Janaka destroyed them; Richards and Baijnath say "lost to thee" |
| 10.7 शब्दार्थ | सुकृतेन — पुण्य → पुण्याने, सत्कृत्याने | Case (instrumental) |
| 11.2 शब्दार्थ | अन्तः — अंतर्यामी → आत, अंतःकरणात | "अंतर्यामी" is a different concept (the inner ruler) |
| 12.8 key | "…दोघेही एकाच ठिकाणी पोहोचतात" → "…दोघांसाठीही आता करायचे काही उरत नाही; दोघेही कृतार्थ आहेत" | The one who is so by nature does not "reach" anywhere |
| 14.2 key | "…तेच शास्त्र केवळ घटना उरतात" → "…धन, मित्र आणि शास्त्र तसेच असतात, पण त्यांची पकड उरत नाही" | Unclear phrasing |
| 13.5 | "Richards आणि बैजनाथ दोघेही हा श्लोक एकाच अर्थाने घेतात" → "स्थित्या: Richards 'standing', बैजनाथ 'sitting'; भाव एकच" | Inaccurate: the two translations differ on स्थित्या |
| 13.6 | "जे पूर्ण आहे, त्यात ना घट होते ना वाढ" → removed | The key sentence and the example say the same thing |
| 10.6 example | sand slipping through a fist → an old family वाडा, friends, the body lost over time | Repeated the fist image of 10.4 |
| 13.1 example | a train passenger clutching a small bag → a devotee who keeps worrying about his old chappals outside a temple | Repeated the train-and-bag example of 10.8 |
| 13.7 example | an office promotion → a farmer seeing good and bad years over many seasons | Promotion was already used in 10.1 (and 9.4), and the sentence "आनंद टिकला नाही, आणि त्याच्याबरोबर…" repeated 9.3. The new one also fits "भूरिशः" (many times) |
| 14.4 example | a swimmer floating on his back → a classical singer absorbed in an आलाप, understood only by another musician | Repeated the floating swimmer of 9.6 |
| 10.1 example | "बढतीसाठी नवस बोलतो … पुण्याच्या फळातून" → "पूजा-अनुष्ठान आणि दानधर्म करतो" | A नवस is not पुण्यकर्म, and the example is about धर्म as the cause of अर्थ |
| language | 10.8 "तीन साधन" → "तीन साधने"; 11.6 "हे तिन्ही वाक्य" → "ही तिन्ही वाक्ये"; 11.8 "एखादा सुंदर दृश्य" → "एखादे"; 12.2 "हे श्लोक" → "हा श्लोक"; 12.4 "ही दोन्ही यादी" → "या दोन्ही याद्या" (×2); 12.8 "एकाने … पोहोचला आहे" → "एक जण …"; 13.1 "येणारी स्वास्थ्य" → "येणारे"; 13.2 `"पुरुषार्थ" मध्ये` → "पुरुषार्थात"; 13.3 "यांचे सुंदर समन्वय" → "यांचा"; 14.2 "हे सर्व कुठे जाते? ते नष्ट होत नाहीत" → "या सर्व गोष्टी कुठे जातात? त्या…"; 9.6 note "भाष्यकार भिन्न आहेत … कर्म स्पष्ट नाही" → "अनुवादक आणि भाष्यकार यांचे अर्थ भिन्न … 'कोणाला' हे स्पष्ट नाही"; 14.1 note "deliberate remembering पासून मुक्त" → English quotation plus a Marathi gloss | Grammar and शुद्धलेखन |

Checks that found nothing to change:
- Every verse matches the variant log.
- No stray Latin letters or broken conjuncts. "ब्रह्मन्न् एवमेव…" in 12.4 is Wikisource's halant-and-space style, as in "तस्माद् एवमेव…".
- Exactly one key sentence and one example box per verse (checked by script).
- These cross-references are correct: 1.3, 1.6, 1.8, 1.10, 3.5, 7.2, 7.5, 8.1–8.4, 13.3, 15.2, 17.5, 18.25, 18.33.
- Baijnath's chapter titles and preface summaries match the source.

## Left open
1. **Layout that the manuscript cannot fix (CSS):**
   - `.example` and `.note` have `break-inside:avoid`. When a box does not fit, it moves to the next page and leaves a quarter to a third of the page empty (for example pp. 4, 11, 13 of the partial build).
   - The first verse of ch09 starts on a new page after the chapter intro, leaving p. 2 half empty.
   - None of these pages is "mostly empty". Changing this needs `tools/book.css`, which is outside my files.
2. **Unlogged orthography:** the manuscript prints half-line-final "म्" where Wikisource has anusvāra: 9.4 नृणाम्, 13.1 दुर्लभम्, and 9.3 दूषितम् (part of the logged GRETIL reading). Elsewhere anusvāra is kept, for example 10.1 संकुलं and 12.5 वर्जनं. This is harmless but inconsistent. I left it, because I may not edit the variant log.
3. **Other chapters** probably have the same two faults fixed here: summary bullets printed inline (ch03–ch08 and ch15–ch17 put `- …` directly after `**प्रकरण-सार:**`), and no "।" on the first half-line (ch03–ch17). The coordinator may want to check them.
4. Jalim Singh claims were spot-checked, not all verified, because the OCR is poor.
5. I made no git commits. My working-tree edits already appear in the repository history through the coordinator's checkpoint commits.
