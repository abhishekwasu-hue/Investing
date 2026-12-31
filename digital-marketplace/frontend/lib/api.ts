export type Price = { currency: string; license_kind: string; amount_minor: number; compare_at_minor: number | null };
export type Product = { cover_slugs?: string[]; id: number; slug: string; title: string; author: string; language: string; kind: string; prices: Price[]; has_cover: boolean;
  category: { slug: string; names: Record<string, string> } | null; shop: { slug: string; name: string } | null; is_featured: boolean; version: string | null;
  description?: string; files?: { filename: string; size_bytes: number; page_count: number | null }[]; previews?: { id: number; kind: string }[];
  bundle_items?: { id: number; slug: string; title: string; author: string; has_cover: boolean; pages: number | null; formats?: string[]; size_mb?: number; sample_preview_id: number | null }[]; review_count?: number; avg_rating?: number | null; related?: Product[]; attributes?: Record<string, unknown>; ai_declaration?: Record<string, unknown> };

const SERVER = process.env.BACKEND_URL || "http://localhost:8000";
const base = () => (typeof window === "undefined" ? SERVER : "");

function csrf(): string {
  if (typeof document === "undefined") return "";
  return document.cookie.split("; ").find((c) => c.startsWith("amw_csrf="))?.split("=")[1] ?? "";
}

export async function api<T = any>(path: string, opts: { method?: string; body?: unknown; form?: FormData; headers?: Record<string, string>; revalidate?: number } = {}): Promise<T> {
  const headers: Record<string, string> = { ...(opts.headers ?? {}) };
  if (opts.body !== undefined) headers["Content-Type"] = "application/json";
  if ((opts.method ?? "GET") !== "GET") headers["X-CSRF-Token"] = csrf();
  // public, non-personal server-side reads may opt in to a short shared cache (opts.revalidate seconds); everything else is never cached
  const cacheOpts: RequestInit = opts.revalidate && typeof window === "undefined" ? ({ next: { revalidate: opts.revalidate } } as RequestInit) : { cache: "no-store" };
  const res = await fetch(base() + path, { method: opts.method ?? "GET", headers, credentials: "include", ...cacheOpts,
    body: opts.form ?? (opts.body !== undefined ? JSON.stringify(opts.body) : undefined) });
  const data = res.headers.get("content-type")?.includes("json") ? await res.json() : null;
  if (!res.ok) throw new ApiError(res.status, readable(data?.detail) || (res.status >= 500 ? "Something went wrong on our side. Please try again." : res.statusText));
  return data as T;
}
/** Turns the server's error detail into a sentence (never raw JSON on screen). */
export function readable(d: any): string {
  if (!d) return "";
  if (typeof d === "string") return d;
  const cap = (x: string) => x.charAt(0).toUpperCase() + x.slice(1);
  if (Array.isArray(d)) return d.map((e) => (typeof e === "string" ? e : `${cap(String(e.loc?.filter((x: unknown) => typeof x === "string" && x !== "body").pop() ?? "Input").replace(/_/g, " "))}: ${e.msg ?? "not valid"}`)).join(". ");
  if (typeof d === "object") return Object.entries(d).map(([k, v]) => (k === "message" || k === "detail" ? readable(v) : v === true ? cap(k.replace(/_/g, " ")) : `${cap(k.replace(/_/g, " "))}: ${Array.isArray(v) ? v.map((x) => (typeof x === "string" ? x : readable(x))).join("; ") : readable(v)}`)).join(". ");
  return String(d);
}
export class ApiError extends Error { constructor(public status: number, message: string) { super(message); } }

const SYMBOL: Record<string, string> = { INR: "₹", USD: "$", EUR: "€", GBP: "£" };
export function money(minor: number, currency: string, locale = "en-IN"): string {
  const exp = currency === "JPY" ? 0 : 2;
  return (SYMBOL[currency] ?? currency + " ") + new Intl.NumberFormat(locale, { minimumFractionDigits: exp, maximumFractionDigits: exp }).format(minor / 10 ** exp);
}
export const priceOf = (p: Product, cur: string, lic = "personal") => p.prices.find((x) => x.currency === cur && x.license_kind === lic);
export function discountPct(pr?: Price): number | null {
  return pr?.compare_at_minor && pr.compare_at_minor > pr.amount_minor ? Math.round((1 - pr.amount_minor / pr.compare_at_minor) * 100) : null;
}

/** Sign-in address that brings the visitor back to the page (and purchase) they came from. */
export const loginUrl = () => (typeof window === "undefined" ? "/login" : `/login?next=${encodeURIComponent(window.location.pathname + window.location.search)}`);
/** Only paths inside this site are accepted as a return address ("//host", "/\\host" and full URLs are refused). */
export const safeNext = (v: string | null | undefined): string => (v && /^\/(?![\/\\])[^\s\\]*$/.test(v) && !/^\/(login|register|forgot)(\/|\?|$)/.test(v) ? v : "/");

export const fileSize = (n: number) => (n > 1048576 ? `${(n / 1048576).toFixed(1)} MB` : `${Math.max(1, Math.round(n / 1024))} KB`);
/** Readable language / country name in the visitor's language ("en" → "English", "IN" → "India"); the code itself when unknown. */
export const regionName = (code: string, type: "language" | "region", locale: string): string => { try { return new Intl.DisplayNames([locale], { type }).of(code) ?? code; } catch { return code; } };
