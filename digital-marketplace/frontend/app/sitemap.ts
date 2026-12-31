import type { MetadataRoute } from "next";
import { api, Product } from "@/lib/api";
export const dynamic = "force-dynamic";
const SITE = process.env.SITE_URL || "http://localhost:3000";
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  if (process.env.NOINDEX === "true") return [];
  const base: MetadataRoute.Sitemap = ["", "/search", "/help", "/legal/terms", "/legal/privacy", "/legal/refunds", "/legal/licenses", "/legal/copyright", "/legal/seller-agreement", "/legal/support-and-ai-content"].map((p) => ({ url: SITE + p }));
  try {
    const cats = await api<{ slug: string }[]>("/api/categories");
    const items: Product[] = [];
    for (let total = 1; items.length < total && items.length < 40_000;) {  // every published product, page by page (a sitemap file may hold 50,000 URLs)
      const d = await api<{ items: Product[]; total: number }>(`/api/products?limit=100&offset=${items.length}`);
      if (!d.items.length) break;
      items.push(...d.items); total = d.total;
    }
    return [...base, ...cats.map((c) => ({ url: `${SITE}/category/${c.slug}` })), ...items.map((p) => ({ url: `${SITE}/p/${p.slug}` }))];  // published products only (API never returns drafts)
  } catch { return base; }
}
