import type { Metadata } from "next";
import { notFound } from "next/navigation";
import ProductCard, { Cover } from "@/components/ProductCard";
import BuyBox from "./BuyBox";
import Reviews from "./Reviews";
import { cookies } from "next/headers";
import Link from "next/link";
import { api, ApiError, fileSize, Product, regionName } from "@/lib/api";
import { isLang, localeTag, t as tr } from "@/lib/i18n";
import { fill } from "@/lib/i18n_ux";

export const dynamic = "force-dynamic";
async function get(slug: string): Promise<(Product & { related: Product[] }) | null> {
  try { return await api(`/api/products/${encodeURIComponent(slug)}`); }
  catch (e) { if (e instanceof ApiError && e.status === 404) return null; throw e; }  // an outage must show the error page (HTTP 500), not tell search engines the product is gone
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const p = await get((await params).slug).catch(() => null);
  return p ? { title: p.title, description: (p.description ?? "").slice(0, 155), alternates: { canonical: `/p/${p.slug}` }, openGraph: { title: p.title, type: "website", url: `/p/${p.slug}` } } : {};
}

export default async function ProductPage({ params }: { params: Promise<{ slug: string }> }) {
  const p = await get((await params).slug);
  if (!p) notFound();
  const ck = (await cookies()).get("amw_lang")?.value; const lang = isLang(ck) ? ck : "en";
  const t = (k: Parameters<typeof tr>[1]) => tr(lang, k);
  const main = p.prices.find((x) => x.currency === "INR" && x.license_kind === "personal") ?? p.prices[0];
  const jsonLd = { "@context": "https://schema.org", "@type": "Product", name: p.title, description: (p.description ?? "").slice(0, 300), inLanguage: p.language,
    ...(p.author ? { author: { "@type": "Person", name: p.author } } : {}),
    ...(main ? { offers: { "@type": "Offer", price: (main.amount_minor / (main.currency === "JPY" ? 1 : 100)).toFixed(2), priceCurrency: main.currency, availability: "https://schema.org/InStock" } } : {}),
    // rating markup only when real verified reviews exist
    ...(p.review_count ? { aggregateRating: { "@type": "AggregateRating", ratingValue: p.avg_rating, reviewCount: p.review_count } } : {}) };
  const sample = p.previews?.find((x) => x.kind === "pdf_sample");
  const pages = p.bundle_items?.reduce((a, b) => a + (b.pages ?? 0), 0) ?? 0;
  const cat = p.category && (p.category.names[lang] ?? p.category.names.en);
  return (<>
    <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, "\\u003c") }} />
    <nav aria-label="Breadcrumb" className="text-sm mb-2 flex flex-wrap items-center gap-x-2"><Link href="/" className="link">{t("home_crumb")}</Link>{p.category && <><span aria-hidden="true">/</span><Link href={`/category/${p.category.slug}`} className="link">{cat}</Link></>}</nav>
    <div className="grid md:grid-cols-[1.1fr_1fr] gap-6 md:gap-8">
      <div><div className="card overflow-hidden">{p.kind === "bundle" && p.bundle_items?.some((b) => b.has_cover)
        ? <div className="grid grid-cols-5 gap-1 p-2 bg-[#ece7dc]" role="group" aria-label="Covers of the titles in this set">{p.bundle_items.map((b) => b.has_cover && <img key={b.id} src={`/api/products/${b.slug}/cover`} alt="" className="aspect-[3/4] w-full object-cover rounded-sm" loading="lazy" />)}</div>
        : <Cover p={p} className="aspect-[4/3]" />}</div>
        {p.previews && p.previews.filter((x) => x.kind === "image").length > 0 && <div className="flex gap-2 mt-2 overflow-x-auto">{p.previews.filter((x) => x.kind === "image").map((x) => <img key={x.id} src={`/api/previews/${x.id}`} alt="Preview" className="h-20 rounded-lg border" />)}</div>}
        {sample && <a className="btn btn-ghost mt-3" href={`/api/previews/${sample.id}`} target="_blank" rel="noopener">{t("view_pdf_sample")}</a>}</div>
      <div className="flex flex-col gap-3">
        <h1 className="text-2xl sm:text-3xl font-extrabold leading-tight">{p.title}</h1>
        <p className="text-ink/85">{p.shop ? <>{t("by")} <a className="underline" href={`/shop/${p.shop.slug}`}>{p.shop.name}</a></> : <>{t("by_author")} {p.author}</>}</p>
        {p.review_count ? <p aria-label={`Rated ${p.avg_rating} out of 5`}>★ {p.avg_rating} <span className="text-ink/80">({fill(t("n_reviews"), p.review_count)})</span></p> : <p className="text-sm text-ink/80">{t("no_reviews")}</p>}
        <BuyBox product={p} />
        <dl className="card p-4 grid grid-cols-2 gap-y-2 text-sm">
          <dt className="text-ink/85">{t("language")}</dt><dd>{regionName(p.language, "language", localeTag(lang))}</dd>
          {pages > 0 && <><dt className="text-ink/85">{t("whats_included")}</dt><dd>{fill(t("n_products"), p.bundle_items!.length)} · {fill(t("n_pages"), pages)}</dd></>}
          {p.version && <><dt className="text-ink/85">{t("version")}</dt><dd>{p.version}</dd></>}
          {p.files?.map((f) => <><dt key={f.filename} className="text-ink/80">{t("file")}</dt><dd key={f.filename + "d"} className="break-words min-w-0">{f.filename} · {fileSize(f.size_bytes)}{f.page_count ? ` · ${fill(t("n_pages"), f.page_count)}` : ""}</dd></>)}
          {p.attributes && Object.entries(p.attributes).map(([k, v]) => <><dt key={k} className="text-ink/80 capitalize">{k.replace(/_/g, " ")}</dt><dd key={k + "v"}>{String(v)}</dd></>)}
        </dl>
        {p.ai_declaration && (p.ai_declaration as any).ai_assisted && <p className="text-sm card p-3">AI-assisted content: {String((p.ai_declaration as any).ai_disclosure ?? "disclosed by the publisher")}</p>}
      </div>
    </div>
    {p.kind === "bundle" && p.bundle_items && p.bundle_items.length > 0 && <section className="mt-8" aria-label="What is included"><h2 className="text-xl font-bold mb-3">{t("whats_included")} ({p.bundle_items.length})</h2>
      <ul className="grid grid-cols-2 md:grid-cols-5 gap-3">{p.bundle_items.map((b) => <li key={b.id} className="card overflow-hidden flex flex-col">
        {b.has_cover ? <img src={`/api/products/${b.slug}/cover`} alt={`Cover of ${b.title}`} className="aspect-[3/4] w-full object-cover" loading="lazy" /> : <div className="aspect-[3/4] bg-[#ece7dc]" />}
        <div className="p-2 text-sm"><b className="block leading-snug">{b.title}</b><span className="text-ink/85">{b.pages ? fill(t("n_pages"), b.pages) : ""}</span><span className="block text-xs text-ink/80">{(b.formats ?? []).join(" · ")}{b.size_mb ? ` · ${b.size_mb} MB` : ""}</span>
          {b.sample_preview_id && <a className="link mt-1" href={`/api/previews/${b.sample_preview_id}`} target="_blank" rel="noopener">{t("free_sample")}</a>}</div></li>)}</ul></section>}
    <section className="mt-8 max-w-3xl"><h2 className="text-xl font-bold mb-2">{t("description")}</h2><p className="whitespace-pre-line leading-relaxed">{p.description}</p>
      <h2 className="text-xl font-bold mt-6 mb-2">{t("after_purchase")}</h2><p className="text-ink/85">{t("after_purchase_text")}</p></section>
    <Reviews slug={p.slug} productId={p.id} />
    {p.related.length > 0 && <section className="mt-10"><h2 className="text-xl font-bold mb-3">{t("related")}</h2><div className="grid grid-cols-2 md:grid-cols-4 gap-3">{p.related.map((r) => <ProductCard key={r.id} p={r} />)}</div></section>}
  </>);
}
