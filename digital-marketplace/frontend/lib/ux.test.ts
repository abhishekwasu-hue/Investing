import { describe, expect, it } from "vitest";
import { fileSize, readable, regionName } from "./api";
import { COLS, UX, fill } from "./i18n_ux";
import { fromField, toField } from "./settings";

describe("settings are shown in everyday units and stored exactly", () => {
  it("round-trips every kind", () => {
    for (const [v, k, shown] of [[300, "minutes", "5"], [90, "minutes", "1.5"], [30, "minutes", "0.5"], [1800, "percent", "18"], [1825, "percent", "18.25"], [49999, "amount", "499.99"], [["INR", "USD"], "list", "INR, USD"], [{ INR: 49900, USD: 599, JPY: 500 }, "fees", "INR 499, USD 5.99, JPY 500"], [{}, "fees", ""]] as const) {
      expect(toField(v, k)).toBe(shown); expect(fromField(shown, k, true)).toEqual(v);
    }
  });
  it("empty optional number is null, text stays text, nonsense is refused", () => {
    expect(fromField("", "plain", true)).toBeNull(); expect(fromField("7", "plain", true)).toBe(7); expect(fromField(" GST ", "plain", false)).toBe(" GST ");
    for (const [s, k] of [["abc", "percent"], ["", "minutes"], ["499", "fees"], ["INR x", "fees"]] as const) expect(() => fromField(s, k, true)).toThrow();
    expect(() => fromField("seven", "plain", true)).toThrow();
  });
});

describe("messages and labels", () => {
  it("server errors become sentences, never JSON", () => {
    expect(readable("Coupon is not valid")).toBe("Coupon is not valid");
    expect(readable([{ loc: ["body", "legal_name"], msg: "Field required" }])).toBe("Legal name: Field required");
    expect(readable({ not_ready: ["cover missing", "no price"] })).toBe("Not ready: cover missing; no price"); expect(readable(null)).toBe("");
  });
  it("counts, sizes and names", () => {
    expect(fill(UX.n_products[0], 1)).toBe("1 product"); expect(fill(UX.n_products[0], 2)).toBe("2 products"); expect(fill(UX.n_left[0], 1)).toBe("1 download left"); expect(fill(UX.n_reviews[0], 1)).toBe("1 verified review");
    expect(fileSize(500)).toBe("1 KB"); expect(fileSize(2 * 1048576)).toBe("2.0 MB"); expect(regionName("IN", "region", "en")).toBe("India"); expect(regionName("??", "region", "en")).toBe("??");
  });
  it("every new string exists in all ten languages with the same placeholders", () => {
    for (const [k, row] of Object.entries(UX)) { expect(row.length, k).toBe(COLS.length); for (const s of row) { expect(s.trim(), k).not.toBe(""); expect(s.match(/\{[nx]\}/g) ?? [], `${k}: ${s}`).toEqual(row[0].match(/\{[nx]\}/g) ?? []); } }
  });
});
