# Storefront UI translations: AI review

Scope: `frontend/lib/i18n.ts` (hi, mr) and `frontend/lib/i18n_world.ts` (es, fr, de, pt, ar, zh, ja). English was the source and is unchanged.

## Method
- Every key (87 per language) of every language was compared with the English source, and each key's rendering context was checked in the components (for example `by` is a prefix before a shop name, `off` follows `{d}%`, `results_for` precedes a quoted query).
- Checks: meaning, register and naturalness, terminology consistency across keys, grammar and agreement, punctuation conventions, length at 390px, RTL handling for Arabic. There are no `{…}` interpolation tokens in the dictionaries; none were introduced.
- Edits were applied by script per language and key. Keys, exported structure and types are unchanged. `reviewed` flags were not touched: non-English stays unreviewed (no native-speaker sign-off).
- Verification: `npx tsc --noEmit` clean; `npm test` 2 files, 8 tests passed (key parity and registry invariants hold).

## Counts
| Lang | Strings reviewed | Strings changed |
|---|---|---|
| hi | 87 | 15 |
| mr | 87 | 13 |
| es | 87 | 4 |
| fr | 87 | 13 (3 of them only for non-breaking spaces) |
| de | 87 | 5 |
| pt | 87 | 4 |
| ar | 87 | 4 |
| zh | 87 | 6 |
| ja | 87 | 6 |

## Main classes of corrections (3 examples each, before -> after)
1. Mistranslation of `by` (was "author", but the page shows a shop name): hi "लेखक" -> "विक्रेता:"; zh "作者" -> "来自"; ja "著者" -> "販売者：". Also mr "लेखक" -> "विक्रेता:" and ar "بقلم" ("written by") -> "من".
2. Number agreement (singular adjectives on plural "licences"): es "Licencias personal y comercial" -> "Licencias personales y comerciales"; fr "Licences personnelle et commerciale" -> "Licences personnelles et commerciales"; pt "Licenças pessoal e comercial" -> "Licenças pessoais e comerciais".
3. Unnatural or machine-like terms: mr "परीक्षणे" (exam-like) -> "रिव्ह्यू"; mr "उप-एकूण" -> "उप-बेरीज"; mr "क्रम" -> "क्रमवारी"; hi "विशेष" -> "चुनिंदा"; de "Kostenlose Probe" -> "Kostenlose Leseprobe"; ar "المرشّحات" -> "عوامل التصفية" (standard Arabic UI term); ja "お会計" -> "レジに進む"; fr "Paiement" -> "Passer au paiement"; zh "许可" -> "授权".
4. Spelling and terminology consistency: mr "खाजगी" -> "खासगी" (2 places); hi "मूल्य" -> "कीमत" in min/max price (matches "कीमत" elsewhere); es/pt "Biblioteca" capitalised mid-sentence -> "biblioteca"; pt legal_h "Legal" (colloquially "cool") -> "Jurídico"; es copyright "copyright" -> "derechos de autor" (as fr/de/pt).
5. Punctuation conventions: fr space before `: ? ;` -> non-breaking space (no line break before the mark); ar `;` and missing commas -> `؛` and `،`-style clause commas ("إذا لم يُفتح الملف، فقارن …") and «تنزيل» quotes; hi trouble_text quotes the button name “डाउनलोड”.
6. Prefix strings that read wrongly before a variable: hi "इसके लिए परिणाम" -> "खोज परिणाम:"; mr "यासाठी निकाल" -> "शोध निकाल:" (the query follows in quotes).
7. Naturalness (hi/mr, Maharashtrian vocabulary): mr hero_title "आजच वापरण्यासाठी." -> "आजच वापरण्यासाठी तयार."; mr "श्रेणीनुसार खरेदी" -> "श्रेणीनुसार खरेदी करा"; mr "यात काय आहे" -> "यात काय समाविष्ट आहे"; hi "श्रेणी के अनुसार खरीदें" -> "…खरीदारी करें"; mr trust_3 "खासगी लिंक ज्या मुदतीनंतर संपतात" -> "मुदत असलेल्या खासगी लिंक" (also shorter).

Not changed (considered and left): mr cart gender ("तुमची कार्ट", feminine); zh "你" (informal) kept; de "Proben" for non-book items is now "Leseproben" (best fit for the PDF samples); es "Pagar" kept for checkout; the `apply` label in zh ("应用") kept.

## Honest statement and residual risk
This is an AI review, not a native-speaker sign-off. `reviewed` stays false for all non-English languages and must only be set after a native speaker checks them. Residual risks:
- Marathi and Hindi: choice of "विक्रेता:" for `by`, the grammatical gender of "कार्ट" in Marathi, "रिव्ह्यू" vs "परीक्षणे", and "उप-बेरीज" are judgement calls; a Maharashtrian reader should confirm.
- `by` now says "seller" while the page falls back to `p.author` when there is no shop; if the author is a person, a neutral prefix may suit better.
- Arabic: bidi was reviewed from the strings only, not rendered; check "SHA-256", "(PDF)" and "{d}% خصم" on a device.
- Chinese, Japanese: wording is plausible but not compared with a live reference app; button widths at 390px were judged by character count, not rendered.
- No screenshots were taken (text-only change).
