# Page review: प्रकरण १५–१७ (ch15.md, ch16.md, ch17.md)

Partial build: `python3 tools/build.py --only ch15,ch16,ch17` → 111 pages (front matter + ch15 pp. 2–42, ch16 pp. 43–67, ch17 pp. 68–111).

## Pages read
- **111 of 111** pages were rendered at 80 dpi and read as images, two pages side by side.
- All three manuscript files were read in full as text.
- Every Richards and Baijnath attribution in the range was checked against `sources/Richards_en_wikisource.txt` and `sources/Baijnath_1904_djvu.txt`. All quotations match, except the Baijnath "प्रकरण-सार" citation listed below.
- Every cross-reference outside the chapter (36 verses cited) was checked against `build/verses_wikisource.json`.
- Every printed verse was compared with Wikisource. All 16 differences are logged in `build/text_decisions_ch15-17.md` and explained in a पाठभेद note.
- Pages changed by the edits were rebuilt and read again. Because the coordinator has since added `.verse{break-after:avoid}`, I checked the final build for page-bottom verse boxes with `pdftotext` page by page and found none. A whitespace scan of all 111 pages flagged 7 pages that are less than 70 % full; I looked at each of them.

## Corrections by type
| Type | Count | What |
|---|---|---|
| Sanskrit | 51 verses | The first half-line now ends with "।" (no space), as in ch01/02/09–14/18–20. No change to any reading. |
| शब्दार्थ | 40 verses | Glosses reordered from prose (anvaya) order to **verse order**, as the brief requires (15.1, 3, 7, 8, 10, 12, 14–20; 16.1–5, 7–11; 17.1–12, 14–16, 18, 20). Also: बन्धः gloss → "बंध" (15.2, 15.18); compound वाग्मि-प्राज्ञ-महोद्योगम् glossed as one unit (15.3); the "क्व अपि" gloss in 17.10 tidied. |
| Language | 15 | Hindi-style "…नाही की…" changed to "ना…ना" (15.9 अर्थ, 16.10, 17.10 अर्थ, 17.1 example); "विचार करत नाही की '…'" changed to "'…' असा विचार करत नाही" (15.6, 15.18 examples); agreement errors (15.4 example "जाणणारे तुम्ही"; 15.13 note "विसर्ग … तसाच राहतो"; 16.10 example mixed gender); 17.10 "उघडझापीचा उल्लेख"; 15.13 "प्रत्येक विशेषणातच त्या प्रश्नाचे उत्तर आहे"; "प्रारब्धवशात" → "प्रारब्धानुसार" (×3); "सामान्यतः" repeated in 17.5. |
| Term consistency | 5 | "बंधन" → "बंध" where it is the technical term (15.2 अर्थ, ch15 summary, 16.2 ×2, 17.13). |
| Meaning | 0 | Every अर्थ was checked against Richards and Baijnath; none needed a change in substance. |
| Cross-reference | 9 | See the table. |
| Example | 2 | 16.10 (gender confusion), 17.9 (ambiguous "दुसऱ्या प्रकारची"). |
| Unsupported claim | 1 | 17.5: "बहुतेक आध्यात्मिक परंपरांत…" (no source) → "यांपैकी मुमुक्षु होणे हेच उच्च मानले जाते." |
| Layout | 3 | The प्रकरण-सार bullets of all three chapters printed as one run-on paragraph ("- … - …"), because no blank line followed **प्रकरण-सार:**. They now print as proper lists. |

## Significant corrections
| Verse | Before → after | Reason |
|---|---|---|
| all 51 | `…सत्त्वबुद्धिमान्  ` → `…सत्त्वबुद्धिमान्।  ` | Brief: the first half-line ends with "।". |
| 40 verses | शब्दार्थ in prose order → verse order | Brief: "every word … in the same order". |
| ch15/16/17 summary | bullets run together in one paragraph → real list | Rendering defect seen on pp. 42, 67, 111. |
| 15.19 | "जनकाने स्वतःला 'अंतर्विकल्पशून्य' म्हटले (१४.४)" → "…अशा पुरुषाचे वर्णन केले" | 14.4 is in the third person (अंतर्विकल्पशून्यस्य …). |
| 17.18 | "जनकाने स्वतःला 'प्रकृत्या शून्यचित्तः' म्हटले (१४.१)" → "…अशा पुरुषाचे वर्णन केले" | 14.1 says "यः … सः" (third person). |
| 17.16 | "जनकाने स्वतःला 'क्षीणसंस्मरण' म्हटले (१४.१)" → describes the ज्ञानी, and notes that संस्मरण (memory) ≠ संसरण (wandering) | Same third-person issue. The near-identical words could also mislead. |
| 16.11 | "बैजनाथ प्रकरण-सारात" → "बैजनाथ आपल्या प्रस्तावनेतील प्रकरण-परिचयात" | Baijnath's sentence is in his introduction (djvu l. 606–610), not in a chapter summary. |
| 15.18, 15.19, 16.10, 17.3 | "मागच्या श्लोकांत (१५.१६ / १५.१५ / १६.५ / १७.१)" → "आधी … मध्ये" / "पहिल्या श्लोकात" | The cited verse is not the previous verse. |
| 16.9, 17.17 | "सोळाव्या/सतराव्या प्रकरणातील (१६.६ / १७.७)" → "याच प्रकरणातील" | The verse is in the same chapter. |
| 17.17 | Repeated the 17.4 sentence on ३.१४ word for word → now cites "यदृच्छयागतो भोगः" (३.१४) briefly | Avoid repeating the same sentence. |
| 17 summary | "(१७.१४, १७.१०, १७.२०)" → ordered; 17.9 and 17.11 added to the "जोड्या" bullet | The summary now covers every verse. |
| 15.9 अर्थ | "आत्मा जाणारा नाही की येणारा नाही" → "आत्मा ना जाणारा आहे ना येणारा" | Marathi idiom. |
| 17.10 अर्थ | "तो जागा नसतो की झोपलेलाही नसतो; डोळे उघडत नाही की मिटतही नाही" → "तो ना जागा असतो ना झोपलेला; ना डोळे उघडतो ना मिटतो" | Marathi idiom. |
| 16.10 example | "एखादी व्यक्ती … करते … 'अलिप्त झालो' … त्याच्या … ती दुखावते" → "एक साधक … करतो … तो दुखावतो" | Gender mixed within one sentence. |
| 17.9 example | "'शून्य दृष्टी' याच दुसऱ्या प्रकारची" → "नदीकाठी बसलेल्या त्या पहिल्या माणसाच्या दृष्टीसारखी" | "दुसऱ्या" pointed to the wrong person. |

## Checked and found correct (no change)
- **Sanskrit readings:** every reading matches the variant log. There are no stray Latin letters in the verses (Latin appears only in quoted GRETIL/English forms inside notes) and no broken conjuncts in the images.
- **Key sentences:** each of the 51 verses has exactly one `{.key}` sentence and one example, and each key sentence is the central point.
- **Translator quotations** were verified line by line. All match, apart from the 16.11 location fixed above.
- **Chapter intros** were checked against Baijnath's chapter titles: "Twenty verses on knowledge of the Self" / "Eleven verses on special instruction" / "Twenty verses on the condition of the knower of Self". The intros are accurate.

## Left open
1. **Pages that stay partly empty.** Five pages remain 55–70 % full because a `break-inside:avoid` example or summary box does not fit:
   - p. 66 (end of ch16)
   - p. 70 (17.1)
   - p. 110 (end of ch17; the summary needs the full page 111)
   - pp. 41, 49
   
   For 17.1 I trimmed one clause of the example, but it still does not fit. Further cuts would remove useful content, so I made none.
2. **Similar example settings in this range.** These are different scenes, not repeats, so I left them:
   - 15.8 (glasses on the forehead) and 15.20 (studying a map inside one's own house) both make the "already there" point;
   - three office scenes (15.3, 16.3, 16.9);
   - two cricket scenes (16.11 batsman, 17.13 spectators);
   - two mirrors (17.2 hall of mirrors, 17.16 shop mirror).
3. **Book-wide "बंधन" vs "बंध".** Here I made "बंध" uniform only where it is the technical term. General words such as "बंधनकारक" are left as they are. A book-wide decision belongs to the coordinator.
4. **Already committed.** Commit f5b9725, made by another session, already contains most of these manuscript edits. I did not commit anything.
