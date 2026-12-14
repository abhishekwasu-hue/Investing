# Translation brief: अष्टावक्र गीता, Marathi → Hindi / English

The Marathi book (`manuscript/*.md`) has been reviewed page by page and is final. Translate it faithfully into your
target language. Keep the structure, the markup, the meaning and all the highlights exactly as they are.

## Output
- Hindi: `/home/user/Investing/books/ashtavakra-gita/manuscript_hi/<same file name>`
- English: `/home/user/Investing/books/ashtavakra-gita/manuscript_en/<same file name>`
Create the folder if it is missing. Translate only the files you are assigned.

## Rules
1. **Sanskrit verses stay exactly as they are**: the `{.verse}` blocks, every Sanskrit word in the शब्दार्थ entries, and the `॥c.v॥` numbers.
   - Only the glosses after "—" are translated.
   - English: keep the Sanskrit in Devanagari; do not transliterate the verses. In the word-meaning entries, keep the Sanskrit word in Devanagari and give the English gloss after the dash.
2. **Markup is kept exactly**:
   - fenced divs: `::: {.verse}`, `{.speaker}`, `{.words}`, `{.meaning}`, `{.example}`, `{.note}`, `{.summary}`, `{.chapter-intro}`, `{.keybox}`, `{.legend}`;
   - highlight spans `[…]{.key}` (and any other `[…]{.class}`);
   - `**bold**` and lists;
   - tables and image lines `![caption](diagrams/x.svg)`: translate the caption, keep the path.
   - Exactly one `{.key}` span per verse, around the translated version of the same sentence.
3. **Labels:**

   | Marathi | Hindi | English |
   |---|---|---|
   | **शब्दार्थ:** | **शब्दार्थ:** | **Word meanings:** |
   | **अर्थ:** | **अर्थ:** | **Meaning:** |
   | **उदाहरण:** | **उदाहरण:** | **Example:** |
   | **स्वतः करून पाहा:** | **स्वयं करके देखें:** | **Try it yourself:** |
   | **पाठभेद / टीप:** | **पाठभेद / टिप्पणी:** | **Variant reading / Note:** |
   | **प्रकरण-सार:** | **प्रकरण-सार:** | **Chapter summary:** |
   | प्रकरण १ | अध्याय १ | Chapter 1 |

   Speaker lines:
   - Hindi: जनक उवाच / अष्टावक्र उवाच stay as they are.
   - English: "Janaka said" / "Ashtavakra said".
4. **Numerals:**
   - Hindi keeps Devanagari numerals, as in the Marathi.
   - English uses Western numerals in running text (verse references 1.3, 18.12) but keeps `॥१.३॥` inside the verse blocks.
5. **Language quality:**
   - Hindi: natural, warm, standard Hindi (शुद्ध हिंदी, but not stiff); no Marathi words left in.
   - English: clear, graceful modern English for a general reader. Translator names stay as given: Richards, Baijnath, Jalim Singh.
   - The examples stay Indian in setting; adapt only a word if it would not be understood. Do not change what an example shows.
6. **Nothing new.** No added content, no deletions, no new claims, no new quotations. English quotations from Richards or Baijnath stay exactly as in the Marathi text.
7. Do not write any AI model name. Do not commit to git. Do not edit the Marathi files.

## Check before you finish
For each file you translate:
- the number of `॥c.v॥` markers and `{.key}` spans equals the Marathi file's;
- every fenced div is balanced (the opening and closing `:::` lines);
- no Devanagari Marathi prose is left in English output (Sanskrit is fine).

Run a short Python check and report the counts.
