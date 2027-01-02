# V2 build brief (owner approved all v2 lists and all 15 defaults)

## Goal
Build v2 of every chapter by applying its correction list `research/course/SOURCE_AUDIT/v2/<chapter>.md` exactly, then build one new chapter, "Trade entry conditions (our method)".

## Hard rules
- **v1 stays untouched.** Do not edit anything in `research/course/ch*/`, the root `pa.py` / `sd.py` / `lib.py` / `place.py`, or `build_chapter.js`.
- **Where to work.**
  - Copy the v1 chapter folder to `research/course/v2/<chapter>/` with `cp -r`, then work only in the copy.
  - Shared libs: copy them once into `research/course/v2/lib/` (create the folder only if it does not exist) and import them from there in v2 scripts.
  - Several agents run at the same time. To avoid clashing in `v2/lib`, a change in a shared lib goes into a new file named after your chapter set, for example `v2/lib/sd_v2.py`. Never overwrite another agent's file.
- **Build** with `cd research/course && node build_chapter.js v2/<chapter>`. Name the output `<same name>_v2_MR.pptx`, renaming the file after the build if needed.
- **Validate** with `python3 /root/.claude/skills/synced/d7e40bb8-6ce7-4486-9e34-05278f5d2b93_dafb7652-fbbe-43be-ae4f-a15174d81e5c/pptx/scripts/office/validate.py <pptx>`.
- **Render** to a contact sheet in your scratchpad and check every slide by eye: no overflow, no overlapping labels, no empty half-slides.
- **No git. No deleting** outside your own scratchpad.
- **Language.** Plain Marathi with the English term in brackets. Use your own words; never copy book sentences or images. No author names on slides, except where the list says "show both", which is written as "पुस्तक म्हणते … / आपली पद्धत / चाचणी म्हणते …".
- **Content source.** Content comes ONLY from the correction list and its cited sources: the books in `research/books/`, and the KB at `/tmp/claude-0/-home-claude/1092679b-b4b5-50ab-b220-d7069478cd79/scratchpad/KB.md` plus the method files via `git -C /home/claude/atp-private show origin/main:knowledge/<file>`. Invent nothing.
  - Where the list says "drop number", drop it and do not replace it.
  - MARK-GENERAL points carry a small grey tag on the slide: "सर्वसामान्य माहिती (आपल्या ग्रंथालयाबाहेरची)".
- **Labels.** The owner's 15 defaults apply as listed in `SOURCE_AUDIT/v2/V2_SUMMARY.md`. Where a default says "label X as ours", label it on the slide.
- **Entry rules stay out of concept chapters.** MOVE-TO-ENTRY rows leave the chapter. Where the topic needs one, add a one-line pointer: "Entry च्या अटी: प्रकरण 26".
- **Charts.** Every changed rule is re-run on the real NIFTY/BANKNIFTY data in `data_pack/`. Galleries keep at least as many examples as v1, including failures. Use only closed bars, with no look-ahead.
- **Numbers and facts.** Every number on a slide must come from a script output. Write each chapter's numbers to `v2/<chapter>/charts/facts_v2.json`. Never type a number by hand.
- **Privacy.** The KB and method text is private. It may appear only inside trade-data.

## Report (reply)
For each chapter, give 4 lines:
1. Slide count.
2. What changed: counts of applied FIX / MOVE / REPLACE / SHOW-BOTH / MARK.
3. New data findings, if any.
4. Open issues.

Do not commit; the overseer commits.

## New chapter 26 (agent E only): `v2/ch26_Entry_Conditions/`
- **Sources.** Build it from the "Feeds the entry chapter" sections of all 25 `SOURCE_AUDIT/v2/*.md` files, plus KB A3, CHART_READER_METHOD §2–§4, method_pack §5–§7 and golden setups G1–G10.
- **Order.** trend side → area (buyer/seller) → correction weakening → handover → commitment candle (dominant body, more volume than the approach leg) → 5M change of character → invalidation → targets / R:R as the owner's dashboard settings.
- **Inside the method files, the method wins.** Missing futures volume means no entry. Use comparison wording, not ratios.
- **What else it teaches.** The ban on breakout entries (A3) as part of our method. Also the 86 rows that moved out of the other chapters; each list's MOVE rows name them.
- **Charts.** Real NIFTY/BANKNIFTY charts that show each condition. Include a gallery of at least 15 real cases, with failures, each annotated condition by condition.
- **Disclaimer.** One clear slide: "ही आपली पद्धत आहे; प्रत्येक trader साठी नियम नाही".
- **Builder.** If `build_chapter.js` cannot handle something, adapt the content to it. Do not edit the builder.
