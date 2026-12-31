import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { cookies } from "next/headers";
import ProductCard from "@/components/ProductCard";
import { api, Product } from "@/lib/api";
import { isLang } from "@/lib/i18n";

export const dynamic = "force-dynamic";
type Cat = { id: number; slug: string; parent_id: number | null; names: Record<string, string>; supported_formats: string[] };

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params; const cats = await api<Cat[]>("/api/categories").catch(() => []); const c = cats.find((x) => x.slug === slug);
  return c ? { title: c.names.en, alternates: { canonical: `/category/${slug}` } } : {};
}
export default async function CategoryPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const lang = (await cookies()).get("amw_lang")?.value; const L = isLang(lang) ? lang : "en";
  const cats = await api<Cat[]>("/api/categories");
  const cat = cats.find((c) => c.slug === slug);
  if (!cat) notFound();
  const subs = cats.filter((c) => c.parent_id === cat.id);
  const { items, total } = await api<{ items: Product[]; total: number }>(`/api/products?category=${slug}&limit=48`);
  return (<div><nav aria-label="Breadcrumb" className="text-sm text-ink/80"><Link href="/" className="underline">Home</Link> / {cat.names[L] ?? cat.names.en}</nav>
    <h1 className="text-3xl font-extrabold mt-1">{cat.names[L] ?? cat.names.en}</h1>
    {cat.supported_formats.length > 0 && <p className="text-sm text-ink/80 mt-1">Formats: {cat.supported_formats.join(", ")}</p>}
    {subs.length > 0 && <div className="flex gap-2 flex-wrap mt-3">{subs.map((s) => <Link key={s.id} href={`/category/${s.slug}`} className="btn btn-ghost">{s.names[L] ?? s.names.en}</Link>)}</div>}
    <p className="text-sm text-ink/85 mt-4">{total} product{total === 1 ? "" : "s"}</p>
    {items.length === 0 ? <p className="card p-6 mt-2">No published products in this category yet. <Link className="underline" href="/search">Browse everything</Link></p>
      : <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mt-2">{items.map((p) => <ProductCard key={p.id} p={p} />)}</div>}
    {total > items.length && <Link href={`/search?category=${slug}`} className="btn btn-ghost mt-4">Show all {total} products</Link>}</div>);
}
