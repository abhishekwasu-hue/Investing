import type { MetadataRoute } from "next";
const SITE = process.env.SITE_URL || "http://localhost:3000";
export const dynamic = "force-dynamic";
export default function robots(): MetadataRoute.Robots {
  if (process.env.NOINDEX === "true") return { rules: [{ userAgent: "*", disallow: "/" }] };  // private staging: never indexable
  return { rules: [{ userAgent: "*", allow: "/", disallow: ["/admin", "/seller", "/library", "/cart", "/api/"] }], sitemap: `${SITE}/sitemap.xml` };
}
