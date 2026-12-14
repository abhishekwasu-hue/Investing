# Page review: ch18b (verses 18.51–18.100 and the chapter-18 summary)

## Pages read
- 97 of 97 pages of the partial build (`--only ch18b`) were rendered at 80 dpi and read two at a time. Page 1 is the title page of the partial build.
- All 1,185 lines of the manuscript were also read.
- After the fixes I rebuilt the file. Six pages changed (34, 40, 74, 84, 96, 97). I read all six again.

## What was checked
- **Sanskrit:** all 50 verses were compared by script with Wikisource and the variant log. Every difference is a logged decision.
- **Cross-references:** every one was checked against the Sanskrit text and Richards. These include 1.10, 2.18, 15.18, 17.5 and 17.10, and the ch18a verses 18.1–18.50.
- **Translator attributions in the notes:** every Richards attribution was checked against `Richards_en_wikisource.txt`. Every Baijnath attribution was checked against the OCR of his verses 18.51–100, his footnotes and his introduction.
- **Jalim Singh:** I spot-checked his commentary on 18.51 (the cat-and-mouse comparison, the passage on the "mature" conviction) and on 18.68. Both match the OCR.

## Corrections by type
| Type | Count |
|---|---|
| Sanskrit (punctuation) | 50 (every verse) |
| Language | 9 |
| शब्दार्थ | 3 |
| Meaning / source attribution | 6 |
| Cross-reference | 2 |
| Example | 3 |
| Layout | 2 |

## Significant corrections
| Verse | Before → After | Reason |
|---|---|---|
| All 50 | The first half-line had no "।" → "… ।" added | The brief requires "।" at the end of the first half-line. It was missing from every verse in ch18b. |
| Summary | `**प्रकरण-सार:**` followed directly by "- …" → blank line inserted | With no blank line, Pandoc printed the six bullets as one paragraph with " - " dashes (pages 96–97). They now print as a proper list. |
| Summary, bullet 1 | "…बोधस्वरूप, सुखस्वरूप, शांत तेजाला नमस्काराने होतो (१८.१)", placed at the end → "ज्याच्या बोधोदयाने भ्रम स्वप्नासारखा होतो त्या सुखस्वरूप, शांत तेजाला…", moved to the start | 18.1 says *यस्य बोधोदये… भ्रमः स्वप्नवत्*. It does not call the light "बोधस्वरूप". The bullet also now follows the order of the verses. |
| 18.59 note | Richards: आस्ते = "उभा राहतो/राहतो (stands)" → Richards gives both "stands" and "sits" for this one verb; Baijnath gives only "sits" | Richards' line is "Happy he stands, happy he sits…". |
| 18.86, 18.91, 18.99, 18.100 | "बैजनाथ अध्यायाच्या सारांशात" → "बैजनाथ प्रस्तावनेतील या प्रकरणाच्या सारांशात" | These quotations come from the synopsis of chapter 18 in Baijnath's introduction (OCR lines 616–633). Baijnath has no summary at the end of the chapter. |
| 18.87 | "हा विचार १८.५० (स्वातंत्र्य) आणि १८.९२ यांच्याशी जुळतो" → "…१८.५० शी जुळतो; पुढे १८.९२ मध्ये हा स्वच्छंदपणाही पलीकडे नेला आहे" | 18.92 asks "क्व स्वाच्छन्द्यं", so it negates this freedom. It does not agree with it. |
| 18.57 शब्दार्थ | "न पश्यन्ति — पाहत नाहीत; ताम् — तिला" → "न — नाहीत; ताम् — तिला (त्या भावनेला); पश्यन्ति — पाहतात" | The words now follow the verse order. |
| 18.90 शब्दार्थ | "निर्वासनात् — वासनारहित पुरुषाशिवाय; ऋते — वाचून" → "निर्वासनात् — वासनारहित पुरुषाच्या; ऋते — शिवाय, वाचून" | The meaning "शिवाय" had been given twice. |
| 18.67 शब्दार्थ | "अकृत्रिमः — सहज, न ओढूनताणून आणलेली" → "सहज, ओढूनताणून न आणलेली (समाधी)" | Word order, and it now names the noun the word describes. |
| 18.95 example | A pair of glasses (the same image as the 18.83 example) → a carpenter and his tools | The brief says an example must not be repeated within the range. |
| 18.98 example | "एक अधिकारी… एखादा सहकारी… दुसरा" (unclear who is who; a third "officer" example after 18.53 and 18.91) → two traders hand their shops to their sons and retire | The comparison is now clear and the setting is not repeated. |
| 18.77 example | "एक पाऊलही चालवले नाही; गाडी चालत होती" → "एक पाऊलही चालला नाही; गाडी धावत होती" | Wrong verb form. |
| 18.66 | "…आकाशासारखे पाहून पाहावे" → "…आकाशासारखे स्वतःकडे पाहण्याचा प्रयत्न करावा" | The original sentence was awkward. |
| 18.79 key sentence | "सद्गुणांची लेबलेही" → "सद्गुणांची विशेषणेही" | Replaces the English loanword "लेबल". |
| 18.93, 18.95 | "तो तो लोकांना…", "तो तो इतर कशात…" → "तो आनंद तो लोकांना…", "स्वतःतील आनंद तो इतर कशात…" | The repeated "तो तो" read badly. |
| 18.63 example | "पुढची एक मिनिट" → "पुढचे एक मिनिट" | "मिनिट" is neuter in Marathi. |
| 18.94 example | "तिन्ही वेळेला" → "तिन्ही वेळी" | Idiom. |
| 18.95 | "'निर्-' (रहित)" → "'निर्-'/'अन-' (रहित)" | The fourth word of the pair is अनहंकृतिः. |
| 18.67 note | The sentence on Richards had no verb → "…असा अर्थ देतात" added | Incomplete sentence. |
| 18.71 verse | The line broke inside "॥१८.७१॥", leaving "॥" on line 2 and "१८.७१॥" on line 3 → an invisible word joiner (U+2060) added after the first "॥" | The verse number now stays in one piece. |

## Open items for the coordinator
1. **Verse box alone at the bottom of a page.**
   - In two places a verse box is the last item on a page and its शब्दार्थ starts on the next page: 18.56 (pages 11–12) and 18.64 (pages 26–27).
   - This cannot be fixed from the manuscript. Adding `break-after: avoid` to `.verse` in `tools/book.css` would fix it in every chapter. I did not edit `tools/`.
2. **Unlogged spelling changes in the Sanskrit.** The manuscript differs from Wikisource in three places that are not in `build/text_decisions_ch18b.md`. All three are spelling or sandhi only:
   - 18.64: सर्वारंभेषु → सर्वारम्भेषु
   - 18.69: विजृंभितं → विजृम्भितं
   - 18.100: नारण्यं उपशान्तधीः → नारण्यमुपशान्तधीः (joined by sandhi)

   The readings are correct. I left the log unchanged because this review edits only manuscript files.
3. **Spelling convention.** The text mixes anusvāra and the nasal-consonant spelling (संगवान् / सर्वारम्भेषु), as Wikisource does. Choosing one convention is a decision for the whole book.
4. **Jalim Singh paraphrases.** The OCR is poor, so only some passages could be checked line by line. The two passages I checked (18.51, 18.68) are faithful to the text.

Not committed to git.
