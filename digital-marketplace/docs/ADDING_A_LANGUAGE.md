# Adding a language
Interface text and product content are separate.
**UI strings (storefront only; dashboards stay English):** edit `frontend/lib/i18n.ts` — add an entry to `LANGS` (`code`, native `label`, BCP-47 `tag` for number/date formatting, `dir: "rtl"` for right-to-left scripts), add a dictionary and register it in `DICT`. Partial dictionaries are allowed: missing keys fall back to English. Run `npx vitest run` (registry tests) and have a native speaker review before launch.
**Content:** categories (`names`), category attributes (`labels`) and products (`translations`) store text per language code in the database — add them in the admin or via the AI translate job (human approval required before applying).
**Currencies / prices:** independent of language (`AMW_SUPPORTED_CURRENCIES`, per-product prices, optional country prices).

Shipped: en, hi, mr, es, fr, de, pt, ar (RTL), zh, ja. All non-English dictionaries are machine-drafted; set `reviewed: true` in `LANGS` only after a native speaker has checked them. Keep `DICT[code]` complete — the unit test fails if a shipped language is missing keys.
