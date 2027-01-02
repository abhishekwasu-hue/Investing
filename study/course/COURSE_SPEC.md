# Marathi Price-Action Trading Course - chapter production spec (for chapter agents)

Model chapter (copy its quality): research/course/ch_supply_demand/ (content.json, charts/, charts/gallery/manifest.json, PPTX). Builder: `node research/course/build_chapter.js <chapter_dir>` -> writes `Ch<NN>_<slug>_MR.pptx` in that dir. Validate + render: python3 <pptx skill>/scripts/office/validate.py, soffice.py -> pdf -> pdftoppm; view contact sheets of EVERY slide and fix overflow / overlap / small text.

## Owner rules
- Language: plain natural Marathi for Indian retail traders; English technical term in brackets on first use per slide, e.g. "मागणी क्षेत्र (Demand zone)". Own words only - never copy sentences or images from the books; no author / school / brand names on slides.
- Charts: ONLY our own charts drawn from real data in research/course/data_pack/ (NIFTY and BANKNIFTY; owner allowed ALL data incl. previously held-out NIFTY rows for the course). Schematic diagrams drawn with matplotlib in the same style are fine.
- MANY examples: every concept chart slide uses a real example; each chapter that teaches a chart pattern gets a gallery of >= 12 real examples (mix NIFTY / BANKNIFTY, several timeframes, incl. 2-4 failure cases). Non-chart chapters (psychology, plan, risk) still get >= 6 visuals (diagrams, payoff/risk charts, equity-curve illustrations).
- Numbers in rules are "reference values - adjust to your market"; no profit promises; last slide = disclaimer (education only, not advice).
- Each chapter: ~22-35 content slides + gallery. Order: title -> what you will learn -> concepts (one message per slide) -> real examples -> how to use / checklist -> common mistakes + psychology note -> summary -> quiz (5 MCQ) -> answers -> glossary -> disclaimer.

## Data pack (research/course/data_pack/, CSV: timestamp,open,high,low,close[,volume,oi])
NIFTY_D (2015-2026), NIFTY_W, NIFTY_15M + NIFTY_5M (Jul-Oct 2026), NIFTY_FUT_5M (+volume, Sep30-Oct13 2026), NIFTY_FUT_D (near-month futures daily OHLC+volume+OI 2018-12..2024-03 - use for VSA / Wyckoff volume on daily), BANKNIFTY_D (2015-2026), BANKNIFTY_W, BANKNIFTY_1H + _15M (Jul-Oct 2026), *_FUT_5M_v / *_IDX_5M_v (volume, 1 week). Option chain EOD: research/../nse_fo_bhavcopy/NIFTY/*.parquet (pyarrow installed) - options + futures with OI 2018-12..2024-03 (use for OI / PCR / max pain charts). Index spot has no volume: volume charts use futures.

## Chart style (identical everywhere; reuse research/course/lib.py, place.py, sd.py)
Dark navy 0F1B2D bg, grid 22324A, up 2EC4A6, down F2545B, text DCE6F2, gold F4B942 labels; 11 x 6.2 in @ 170 dpi; title top-left "<SYMBOL> · <TF> · <what>"; English labels on charts; annotation text >= 11 pt; labels never overlap candles or each other (leader lines); first-touch / signal marked with gold circle.

## content.json schema
{"meta": {"chapter_no": N, "title_mr": "...", "slug": "Ascii_Slug", "cover_chart": "chart_x.png", "panel_chart": "chart_y.png",
  "gallery_title_mr": "उदाहरण गॅलरी (Example gallery)", "gallery_subtitle_mr": "...", "gallery_notes_mr": "...", "gallery_order": ["label1", ...]},
 "slides": [ {"id": "S01", "title_mr": "...", "subtitle_mr": "...", "blocks": [...], "chart": "chart_a.png" | null, "charts": ["a.png","b.png"] (optional, one big slide each), "fill_chart": "chart_b.png" (optional visual under cards/steps-only slides), "layout": "gallery" (a slide object with only this key + id inserts the gallery at that point), "speaker_notes_mr": "3-6 sentences"} ]}
Block kinds: bullets{items[]} (<= 6 items, <= 14 words), cards{items[{title,body}]} (<= 4), steps{items[{title,body}]} (<= 5; > 5 renders vertical), table{headers[],rows[][]} (chart slides move tables to the next slide automatically), stat{items[{value,label}]} (+ steps on the same slide), quiz{questions[{q,options[4],answer}]}, glossary{items[{mr,en,meaning_mr}]}. First slide = title (blocks[0].items = 3-4 lines), last slide = disclaimer (bullets).
Gallery manifest charts/gallery/manifest.json: [{file, label (e.g. "Spring", "DBR"), tf, date, outcome ("held"|"failed" optional), badge_mr (optional), caption_mr}].
Speaker notes = the full spoken explanation (later used as video voice-over).
