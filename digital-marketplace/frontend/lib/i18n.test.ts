import { describe, expect, it } from "vitest";
import { DICT, LANGS, localeTag } from "./i18n";
import { money } from "./api";

describe("i18n", () => {
  it("every language defines every key (no missing translations)", () => {
    const keys = Object.keys(DICT.en).sort();
    for (const l of LANGS) { expect(Object.keys(DICT[l.code]).sort()).toEqual(keys); for (const k of keys) expect((DICT as any)[l.code][k].length).toBeGreaterThan(0); }
  });
  it("localises numbers per locale", () => {
    expect(money(123456789, "INR", localeTag("en"))).toBe("₹12,34,567.89");
    expect(money(123456789, "INR", localeTag("mr"))).toMatch(/१२,३४,५६७\.८९|12,34,567\.89/);
  });
});
