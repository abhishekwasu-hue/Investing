# अष्टावक्र गीता: हिंदी वीडियो सीरीज़ (YouTube): योजना

Owner's request (14 Dec 2026):
- 200+ videos of about 15 minutes each, based on the Marathi book.
- Show Ashtavakra, King Janaka and the Mahabharata episodes.
- Images change in sync with the story.
- High-quality, production-grade, for YouTube.
- Languages: Marathi, Hindi and English, with Hindi first.
- Voice: a female voice that is warm, sweet and very loving.

## Content source (nothing invented)
- The verse episodes follow the Marathi book `books/ashtavakra-gita/manuscript/` (Sanskrit text cross-checked, translations based on Richards, Baijnath and Jalim Singh), rendered in Hindi.
- The story episodes follow Mahabharata, Vana Parva 132–134 (Ganguli translation, public domain): `books/ashtavakra-gita/sources/mbh_ganguli_vana_132-134_Ashtavakra_story_PD.txt`.

## Episode plan (about 210 episodes × 15 minutes)
| Block | Episodes | Content |
|---|---|---|
| A. कथा | 1–3 | 1. अष्टावक्र का जन्म और शाप; पिता की हार; सत्य का पता चलना. 2. जनक के यज्ञ के द्वार पर: द्वारपाल और जनक की पहेलियाँ. 3. बंदी से शास्त्रार्थ, पिता की वापसी, समंगा नदी |
| B. परिचय | 4–10 (ep4 = ग्रंथ परिचय + verses 1.1–1.4, because the introduction alone is too short for 15 minutes; verse episodes later continue from 1.5) | ग्रंथ परिचय; साक्षी (7 रोज़मर्रा के उदाहरण); रस्सी-साँप; सागर-लहर; आकाश-घट; बंध-मोक्ष; वासना और कर्तृत्व |
| C. श्लोक | 11–210 | All 298 verses, about 1–2 verses per episode (chapter 18 takes about 65 episodes). Each episode has: verse recitation → meaning → explanation → everyday examples → "स्वयं करके देखें" practice → recap |

## Production stack (provisional default; owner to confirm)
| Part | Provisional choice | Licence / note |
|---|---|---|
| Voice | ai4bharat/indic-parler-tts, female speakers Divya and Rani, per-scene emotion prompts, run offline (v2). Kokoro-82M hf_alpha kept as fallback | Both Apache-2.0: commercial use allowed. The Piper Hindi voices are CC BY-NC-SA (non-commercial), so they are not used. |
| Images | Stable Diffusion 1.5 + LCM, run on CPU: Indian painting style scenes of Ashtavakra, Janaka, the ashram and the yajna | CreativeML OpenRAIL-M: commercial use allowed, with use restrictions. Quality is limited on CPU; a paid image service is an owner cost decision. |
| Video | ffmpeg, 1920×1080: slow pan/zoom on each image, synced to narration segments; Hindi subtitles burned in plus a separate .srt; gentle background drone | — |
| Upload | The owner's YouTube channel | Needs the owner's account; nothing is uploaded from here |

## Open decisions (owner)
1. Voice: hf_alpha chosen first (14 Dec 2026); after the pilot the owner found it flat ("पुस्तक वाचल्यासारखा").
   **v2 (15 Dec 2026): owner approved both Divya and Rani — "काही व्हिडिओ दिव्याचे, काही राणीचे".**
   Split used (provisional, owner may change): odd episodes = Divya, even episodes = Rani.
2. Images: the free CPU model (limited quality), or a paid image service (cost).
3. Storage and delivery: 210 × 15 minutes ≈ 50 hours of video, about 20–40 GB. This is too large for git. Proposed: deliver the files episode by episode, or upload to the owner's Google Drive or YouTube with the owner's account.
4. The background music source must be licence-clear. Default: a generated tanpura-style drone (no third-party music).
