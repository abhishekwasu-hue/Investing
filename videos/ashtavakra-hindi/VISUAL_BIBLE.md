# Visual bible — Ashtavakra Gita video series (v2, after owner feedback on pilot)

Owner feedback on pilot v1: images were from no recognisable era ("कोणत्या जमान्याचे"), mixed styles, poor quality.
Root causes (audit of work/ep001/i*.png): every scene prompt used a different style word (miniature / painting /
photo), no fixed character descriptions, SD1.5 at 768x432 produced modern photos, clip-art and a cylinder "city".

## 1. One fixed art style for every frame
- Classical Indian academic oil painting in the manner of Raja Ravi Varma (1848–1906; his works are public domain).
  This is the style most Indian viewers associate with epic and Puranic scenes.
- Suffix appended to every prompt (STYLE): `classical Indian oil painting in the style of Raja Ravi Varma, rich
  warm colours, soft chiaroscuro lighting, detailed realistic faces, ancient Vedic India, masterpiece`.
- Negative (NEG): modern objects, buildings with domes/arches (Mughal/Islamic architecture is ~2,000+ years later),
  stitched shirts, turbans, text, watermark, frame, border, photo, cartoon, deformed hands, extra limbs.

## 2. Period setting (what the sources support)
- Story source: Mahabharata, Vana Parva 132–134 (Ganguli translation, PD; in books/ashtavakra-gita/sources/).
- Clothing: draped unstitched cloth — antariya/dhoti below, uttariya over the shoulder; men usually bare-chested
  (Wikipedia "History of clothing in the Indian subcontinent"; "Uttariya"). Sages: bark-cloth / plain ochre-white
  cloth, sacred thread, rudraksha, matted hair. King: same draped garments in fine cloth, gold ornaments, crown.
- Architecture: no domes, no pointed arches, no marble palaces. Hermitage = thatched huts, banyan/peepal trees,
  river, fire altar (vedi). Janaka's sacrifice = large open timber-pillared hall with thatched/wooden roof,
  square brick fire altars, sacrificial posts (yupa), priests in white, kusha grass.
  (Artistic reconstruction, not archaeological claim.)

## 3. Fixed character sheets (repeat verbatim in every prompt where the character appears)
| Character | Text basis | Fixed description (artistic choice where not in text) |
|---|---|---|
| Ashtavakra | "crooked in eight parts of the body"; went to Janaka "in his twelfth year" | 12-year-old Indian boy sage, thin body bent and crooked at the knees, back and arms, radiant calm eyes, shaven head with small tuft, sacred thread, ochre dhoti, rudraksha beads |
| Janaka | King of Videha (Mithila), host of the sacrifice | middle-aged Indian king, short black beard, golden crown, white silk uttariya, gold armlets and necklace, gentle wise face |
| Uddalaka | Ashtavakra's grandfather, teacher | old Indian sage, long white beard, white matted hair bun, ochre cloth, sacred thread |
| Kahoda | Ashtavakra's father, Uddalaka's disciple | young thin Indian brahmin scholar, short beard, white dhoti, sacred thread |
| Sujata | Ashtavakra's mother, Uddalaka's daughter | young Indian woman in simple ochre sari draped in ancient style, gentle sad face |
| Shvetaketu | uncle, "same age" as Ashtavakra | 12-year-old Indian boy, straight body, shaven head with tuft, white dhoti, sacred thread |
| Vandin (Bandi) | court debater who defeated Kahoda | tall proud Indian court scholar, stern face, black beard, white and gold garments |
| Pandavas / Lomasha | narrators' frame (Vana Parva) | five Indian princes in forest exile in simple ochre garments with bows; old sage Lomasha with white beard |

## 4. Free tools only (owner: "फ्री रिसोर्सेस वापरा, जास्त खर्च करायला लावू नका")
- SDXL base 1.0 (openrail++) + SDXL-Lightning 8-step LoRA (openrail++), run locally on CPU.
- Public-domain artworks from Wikimedia Commons may be used where they exist (e.g. "Ashtavakra.jpg", Patna watercolour,
  early 19th c., British Museum 1880,0.2073 — PD tag to be verified on the file page before use).

## 5. Test log (ep001 samples)
- v1 test (guidance 0, no negative): good period style, but turbans, white marble pillars, children missing,
  a goddess figure in the "unborn child" scene.
- v2 test (guidance 2 + negative prompt, weighted "(12-year-old Indian boy)1.4"): turbans gone, boys appear,
  hut scene correct. Multi-person contact poses (child on a lap) still unreliable -> keep compositions simple.
- Production: 2 candidates per scene (seeds 1000 and 2000); the better one is picked by visual review.
- Speed on this 4-core CPU: ~60 s per 1216x688 image at guidance 2.

## Owner decision (15 Dec 2026): no self-generated images, use free-resource images
Owner feedback on the delivered ep001: the AI images had broken hands, wrong eyes and bad faces. My review had used small contact sheets and missed these defects. Decision: stop generating images; use free-licence images.
- Sources that work from this machine: Cleveland Museum of Art Open Access (CC0), Art Institute of Chicago (CC0 public-domain works), Wikimedia Commons public-domain files (download only at the standard thumbnail sizes; the API is rate-limited here).
- Library: tools/image_library.json (id → file URL, title, date, licence, credit). Per episode: episodes/epNNN_images.json (scene → library id, optional crop/trim).
- tools/place_images.py builds work/epNNN/iNNN.png; tools/fit_image.py shows the whole artwork over a blurred copy of itself (no cropping of the art unless a crop is chosen).
- Limitation: free images of this exact story are few (one public-domain Ashtavakra watercolour, British Museum). Most scenes use authentic Indian paintings of similar scenes (sages, hermitages, courts, sacrifices), not the exact event.
- Every chosen image is checked at full size before use. Credits go into the YouTube description.
