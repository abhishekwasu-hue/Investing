# लेखन मार्गदर्शिका: अष्टावक्र गीता — मराठी अनुवाद व विवरण (writer brief)

Reader: Abhi (owner), reading for personal study. The book is in **Marathi** (Devanagari). Later it may become a production-grade book.
Binding rule from the owner: **nothing from your own imagination.** Every translation and explanation must rest on the
sources below. Where the sources differ, say so. Do not invent stories, quotes, dates, statistics or attributions.

## Sources (all in /home/user/Investing/books/ashtavakra-gita/sources/)
1. `sa_wikisource_main.txt`: Sanskrit text (Devanagari), all 20 chapters and 298 verses, with speaker lines.
   A parsed copy is in `../build/verses_wikisource.json` (key "c.v" → {"sa": [lines], "speaker"}).
2. `gretil_ashtavakragita_IAST.htm`: the GRETIL IAST text (input by John Richards). Parsed: `../build/verses_gretil_iast.json`.
   `../build/mismatch.txt` lists the 92 verses where the two texts differ after normalisation.
3. `Richards_en_wikisource.txt`: John Richards' English translation (free licence).
4. `Baijnath_1904_djvu.txt` (and PDF): Rai Bahadur Lala Baijnath, *The Ashtavakra Gita* (1904), English translation with notes (public domain). The OCR is imperfect; read around errors.
5. `JalimSingh_1903_djvu.txt` (and PDF): अष्टावक्र सटीक, Hindi commentary by Raibahadur Babu Jalim Singh (1903). The OCR is poor; use it where readable.

## Establishing the Sanskrit text (do this for every verse in your range)
- Start from Wikisource. Compare with GRETIL (transliterate it in your head or with Python's
  `indic_transliteration`, which is already installed).
- Fix clear typos in Wikisource, for example 1.14 "तःनिकृत्य" → "तन्निकृत्य", or a wrong person or number
  such as 1.15 "अनुतिष्ठति" → "अनुतिष्ठसि", where grammar and the translations support the change.
- Where both readings are plausible, keep the Wikisource reading and add a one-line **पाठभेद** note.
- Print the verse in two half-lines in standard Devanagari, with sandhi as in Wikisource, ending with ॥c.v॥.

## Output format (Markdown with fenced divs; follow it exactly)
Write ONE file per chapter: `/home/user/Investing/books/ashtavakra-gita/manuscript/chNN.md` (NN = 01…20).
For chapter 18, two writers each write half: `ch18a.md` (verses 1–50) and `ch18b.md` (verses 51–100).
Only `ch18a.md` carries the chapter heading and introduction; `ch18b.md` starts directly with verse 18.51 and ends with the chapter summary.

```
# प्रकरण १: <short Marathi title> 

::: {.chapter-intro}
<120–180 words: what this chapter is about, who speaks (जनक / अष्टावक्र, as the sources mark it), and how it follows from the previous chapter. Base the title on the theme of the verses; Baijnath's English chapter titles are a guide.>
:::

::: {.verse}
::: {.speaker}
जनक उवाच
:::
<first half-line>  
<second half-line> ॥१.१॥
:::

::: {.words}
**शब्दार्थ:** कथम् — कसे; ज्ञानम् — ज्ञान; अवाप्नोति — प्राप्त होते; …
:::

::: {.meaning}
**अर्थ:** <a faithful Marathi translation of the verse, 1–3 sentences>
:::

<विवरण: 90–150 words of explanation in Marathi paragraphs. Explain the image and logic of the verse (for example the rope and the snake, or the ocean and the waves), connect it to other verses (cite them by number), and add a practical "how to reflect on this" line when the verse invites it. Base this on the verse and the sources; do not add outside stories or claims.>

::: {.note}
**पाठभेद / टीप:** <only when needed: variant readings, or where the translators differ (name them: Richards, Baijnath, जालिमसिंह)>
:::
```

- Put the `{.speaker}` block only on the first verse after the speaker changes.
- Separate verses with a blank line. Keep Marathi clear and simple, as for an educated lay reader. Use technical terms (साक्षी, चैतन्य, अध्यास, वासना, मुक्ती, बंध) with a short gloss the first time they appear in a chapter.
- End each chapter with:

```
::: {.summary}
**प्रकरण-सार:**
- <4–6 bullet points that capture the chapter>
:::
```

## Highlights (owner request)
In every verse's विवरण, mark the single most important sentence as [वाक्य]{.key} (printed as a coloured highlight), and bold key terms with **…**.

## Everyday examples (owner request, binding)
The owner stresses that these concepts are very hard for ordinary readers. For EVERY verse, add a box after the विवरण:

```
::: {.example}
**उदाहरण:** <a concrete everyday example from ordinary Indian life, 50–110 words, that makes the verse's idea tangible: for example watching a film (screen and pictures), a dream and waking up, a clay pot and space, sky and clouds, a mirror, a rope in dim light, the sea and its waves, gold and ornaments, an actor playing a role, a cricket match seen from the stands, a mother's love, a traffic jam, an office promotion, an exam result.>
:::
```
- The example illustrates the verse; it must not change or add to the verse's teaching. Label it clearly as an example.
- Vary the examples. Do not repeat the same one throughout a chapter.
- Where useful, end it with one short **"स्वतः करून पाहा:"** practice line.

## Length
Target **about 230–300 Marathi words per verse** (शब्दार्थ + अर्थ + विवरण), plus the chapter introduction and summary.
Chapter 18's verses can be a little shorter (about 200 words).

## Do not
- Do not copy any modern copyrighted commentary. The sources listed above are free or public domain; write your own Marathi from them.
- Do not quote Osho or any modern teacher, and do not attribute sayings to anyone.
- Do not add dates or historical claims.
- Do not write any AI model name in any file.
- Do not edit files outside your assigned chapter files, apart from appending to the variant log below.

## Variant log
Append your text decisions to `/home/user/Investing/books/ashtavakra-gita/build/text_decisions_<your-range>.md`
(verse: Wikisource reading → chosen reading, with the reason and the source).
