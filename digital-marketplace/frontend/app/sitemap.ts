import type { MetadataRoute } from "next";
import { api, Product } from "@/lib/api";
export const dynamic = "force-dynamic";
const SITE = process.env.SITE_URL || "http://localhost:3000";
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  if (process.env.NOINDEX === "true") return [];
  const base: MetadataRoute.Sitemap = ["", "/search", "/help", "/legal/terms", "/legal/privacy", "/legal/refunds"].map((p) => ({ url: SITE + p }));
  try {
    const { items } = await api<{ items: Product[] }>("/api/products?limit=100");
    return [...base, ...items.map((p) => ({ url: `${SITE}/p/${p.slug}` }))];  // published products only (API never returns drafts)
  } catch { return base; }
}
