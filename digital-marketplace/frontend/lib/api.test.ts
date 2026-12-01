import { describe, expect, it } from "vitest";
import { discountPct, money } from "./api";

describe("money", () => {
  it("formats INR minor units without floats drifting", () => { expect(money(49900, "INR")).toBe("₹499.00"); expect(money(1, "INR")).toBe("₹0.01"); });
  it("formats USD", () => { expect(money(599, "USD", "en-US")).toBe("$5.99"); });
  it("computes discount", () => { expect(discountPct({ currency: "INR", license_kind: "personal", amount_minor: 75, compare_at_minor: 100 })).toBe(25); });
});
