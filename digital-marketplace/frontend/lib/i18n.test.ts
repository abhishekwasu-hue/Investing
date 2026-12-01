import { describe, expect, it } from "vitest";
import { DICT, LANGS, isLang, langDir, localeTag, t } from "./i18n";
import { money } from "./api";

describe("i18n registry", () => {
  it("every registered language has a dictionary and no unknown keys", () => {
    const en = Object.keys(DICT.en);
    for (const l of LANGS) { expect(DICT[l.code]).toBeDefined(); for (const k of Object.keys(DICT[l.code])) expect(en).toContain(k); }
  });
  it("all shipped languages are complete (no silent English fallbacks)", () => { for (const l of LANGS) expect(Object.keys(DICT[l.code]).sort()).toEqual(Object.keys(DICT.en).sort()); });
  it("Arabic is right-to-left; codes are unique", () => { expect(langDir("ar")).toBe("rtl"); expect(new Set(LANGS.map((l) => l.code)).size).toBe(LANGS.length); });
  it("a partially translated new language falls back to English per key", () => {
    DICT.xx = { browse: "XX-browse" }; LANGS.push({ code: "xx", label: "Test", tag: "en-US", dir: "rtl" });
    expect(t("xx", "browse")).toBe("XX-browse"); expect(t("xx", "cart")).toBe(DICT.en.cart);
    expect(isLang("xx")).toBe(true); expect(langDir("xx")).toBe("rtl"); expect(localeTag("xx")).toBe("en-US");
    delete DICT.xx; LANGS.pop();
    expect(isLang("xx")).toBe(false); expect(t("zz", "cart")).toBe(DICT.en.cart); // unknown code never crashes
  });
  it("localises numbers per locale", () => {
    expect(money(123456789, "INR", localeTag("en"))).toBe("₹12,34,567.89");
    expect(money(123456789, "INR", localeTag("mr"))).toMatch(/१२,३४,५६७\.८९|12,34,567\.89/);
  });
});
