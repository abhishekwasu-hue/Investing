# Production review brief: अष्टावक्र गीता (Marathi). Read every page and fix what you find.

You are a senior Marathi editor and a Sanskrit/Advaita reviewer. The owner (Abhi) wants this book at **production grade**.
Your job is to read **every page** of your assigned chapters at readable size and correct everything that falls short.

## Files
- Manuscript (edit these files only): `/home/user/Investing/books/ashtavakra-gita/manuscript/<your files>`
- Rules the text was written to: `WRITER_BRIEF.md`. Variant logs: `build/text_decisions_*.md`.
- Sources: `sources/` (Sanskrit from Wikisource and GRETIL, Richards, Baijnath 1904, Jalim Singh 1903).
- Partial build of your chapters only (safe to run in parallel with other reviewers):
  `cd /home/user/Investing/books/ashtavakra-gita && python3 tools/build.py --only ch03,ch04 --out /tmp/claude-0/rev_<you>.pdf`
  Never run the full build (`tools/build.py` without `--only`); the coordinator runs it.

## Method (no sampling)
1. Build your partial PDF. Render every page with `pdftoppm -r 80` and read every page as an image, two pages side by side at most.
2. Also read the manuscript text itself, so you catch language problems the images might hide.
3. Fix issues in the manuscript files, rebuild your partial PDF, and look again at every page you changed.

## Checklist for every verse and page
**Sanskrit**
- The verse matches the chosen reading in the variant log.
- Punctuation is uniform: the first half-line ends with "।" and the second with "॥c.v॥", in Devanagari numerals.
- There are no stray Latin letters or broken conjuncts.

**शब्दार्थ**
- Every word of the verse is covered, in the same order, with correct Marathi glosses.
- Format: `पद — अर्थ;`.

**अर्थ**
- It is faithful to the Sanskrit; check meaning against Richards and Baijnath where in doubt.
- It is clear modern Marathi.

**विवरण**
- Correct Marathi grammar, spelling (शुद्धलेखन), punctuation and sentence flow, with no Hindi-isms or English-isms (unless a quoted translator's English is marked as such).
- No repetition of the same point within a verse.
- Cross-references (१.३, २.७ …) point to verses that actually say that.
- Each verse has exactly one `[…]{.key}` sentence, and it really is the central point.

**उदाहरण**
- It fits the verse and does not change the teaching.
- It is not repeated elsewhere in your range, and it is realistic for Indian readers.

**टीप / पाठभेद**
- Accurate, and the sources are named.

**Consistency**
- Use the same Marathi rendering of key terms throughout: साक्षी, चैतन्य, आत्मा, बंध, मोक्ष/मुक्ती, वासना, अध्यास, धीर/ज्ञानी, संसार.

**Chapter intro and summary**
- Accurate, and the summary matches the verses.

**Layout (from the page images)**
- No stranded heading at the bottom of a page.
- No box broken badly.
- No overlong box that leaves a mostly empty page. Split an over-long example or विवरण paragraph only if it reads better.

**Rules that still hold**
- Nothing from imagination: no new stories, quotations, dates or teachers.
- Do not delete content that is substantive and correct; improve it instead.
- Do not write any AI model name. Do not commit to git.

## Report
Write `reviews/PAGE_REVIEW_<range>.md` in `/home/user/Investing/books/ashtavakra-gita/` containing:
- pages read (N of N);
- counts of corrections by type (language, Sanskrit, शब्दार्थ, meaning, cross-reference, example, layout);
- a table of the significant corrections (verse, before → after, reason);
- anything left open.

Return a concise summary.
