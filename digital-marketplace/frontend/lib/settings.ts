/** The server stores seconds, basis points and minor units; staff read and type minutes, percent and normal amounts. */
export type Kind = "plain" | "minutes" | "percent" | "amount" | "list" | "fees";
export const FORM: Record<string, { label: string; text?: string; unit?: string; kind?: Kind }> = {
  "download.max_per_file": { label: "Downloads per file", unit: "times" },
  "download.link_ttl_seconds": { label: "Download link lifetime", text: "How long a private download link works", unit: "minutes", kind: "minutes" },
  "currency.supported": { label: "Currencies accepted", kind: "list" },
  "currency.default": { label: "Default currency" },
  "refund.window_days": { label: "Refund window", unit: "days" },
  "refund.policy_summary": { label: "Refund sentence shown to customers" },
  "tax.enabled": { label: "Add tax to orders" },
  "tax.rate_bps": { label: "Tax rate", text: "Added to the item price after discount", unit: "%", kind: "percent" },
  "tax.label": { label: "Tax name on receipts" },
  "payout.min_minor": { label: "Smallest seller payout", text: "Smaller balances wait (0 = no minimum; yen have no decimals, so 1 here means ¥100)", unit: "amount", kind: "amount" },
  "payout.hold_days": { label: "Hold seller earnings for", unit: "days" },
  "payout.live_enabled": { label: "Real-money seller payouts" },
  "featured.listing_fee_minor": { label: "Fee per featured listing", text: "Reference only, for example: INR 499, USD 5.99", kind: "fees" },
  "featured.billing_enabled": { label: "Charge for featured listings" },
  "subscriptions.paid_billing_enabled": { label: "Paid subscriptions" },
  "international.settlements_enabled": { label: "Payouts outside India" },
};
const unitsOf = (cur: string) => (cur === "JPY" ? 1 : 100);
export function toField(v: any, kind: Kind = "plain"): string {
  if (v === null || v === undefined) return "";
  if (kind === "minutes") return String(+(v / 60).toFixed(2));
  if (kind === "percent" || kind === "amount") return String(v / 100);
  if (kind === "list") return v.join(", ");
  if (kind === "fees") return Object.entries<number>(v).map(([c, n]) => `${c} ${n / unitsOf(c)}`).join(", ");
  return String(v);
}
export function fromField(raw: string, kind: Kind, numeric: boolean): unknown {
  const s = raw.trim();
  const num = (x: string) => { const n = Number(x); if (x === "" || Number.isNaN(n)) throw new Error("Enter a number."); return n; };
  if (kind === "list") return s.toUpperCase().split(/[\s,]+/).filter(Boolean);
  if (kind === "fees") return Object.fromEntries(s.split(",").map((x) => x.trim()).filter(Boolean).map((x) => { const m = /^([A-Za-z]{3})\s+(\d+(?:\.\d+)?)$/.exec(x); if (!m) throw new Error("Write each fee as a currency and an amount, for example: INR 499, USD 5.99"); const c = m[1].toUpperCase(); return [c, Math.round(Number(m[2]) * unitsOf(c))]; }));
  if (kind === "minutes") return Math.round(num(s) * 60);
  if (kind === "percent" || kind === "amount") return Math.round(num(s) * 100);
  if (numeric) return s === "" ? null : num(s);
  return raw;
}
