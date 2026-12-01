import Link from "next/link";
import ProductCard from "@/components/ProductCard";
import { api, Product } from "@/lib/api";

export const dynamic = "force-dynamic";

async function load() {
  try {
    const [f, c] = await Promise.all([api<{ featured: Product[]; new: Product[]; bundles: Product[]; creators: { slug: string; name: string }[] }>("/api/featured"), api<any[]>("/api/categories")]);
    return { f, c, down: false };
  } catch { return { f: { featured: [], new: [], bundles: [], creators: [] }, c: [], down: true }; }
}

function Row({ title, items, href }: { title: string; items: Product[]; href?: string }) {
  if (!items.length) return null;
  return <section className="mt-10" aria-label={title}><div className="flex items-end justify-between mb-3"><h2 className="text-xl font-bold">{title}</h2>{href && <Link href={href} className="text-sm underline">View all</Link>}</div>
    <div className="grid grid-cols-2 md:grid-cols-4 gap-3">{items.slice(0, 8).map((p) => <ProductCard key={p.id} p={p} />)}</div></section>;
}

export default async function Home() {
  const { f, c, down } = await load();
  const empty = !f.new.length;
  return (<>
    <section className="rounded-2xl bg-ink text-white p-8 sm:p-12">
      <p className="text-accent font-semibold text-sm uppercase tracking-wider">Digital products, delivered instantly</p>
      <h1 className="text-3xl sm:text-5xl font-extrabold mt-2 max-w-2xl leading-tight">Ebooks, templates and tools — made to use today.</h1>
      <p className="mt-3 text-white/80 max-w-xl">Buy once, download securely from your library. Personal and commercial licences, clearly stated on every product.</p>
      <div className="mt-6 flex gap-3 flex-wrap"><Link href="/search" className="btn bg-accent text-ink hover:bg-[#d4912c]">Browse all products</Link><Link href="/seller" className="btn btn-ghost">Become a seller</Link></div>
    </section>
    {down && <p role="alert" className="mt-6 card p-4 text-bad">The catalogue is temporarily unavailable. Please try again shortly.</p>}
    {c.length > 0 && <section className="mt-8" aria-label="Categories"><h2 className="text-xl font-bold mb-3">Shop by category</h2>
      <div className="flex gap-2 overflow-x-auto pb-2">{c.map((x) => <Link key={x.slug} href={`/search?category=${x.slug}`} className="btn btn-ghost whitespace-nowrap">{x.names.en}</Link>)}</div></section>}
    <Row title="Featured" items={f.featured} />
    <Row title="New releases" items={f.new} href="/search?sort=new" />
    <Row title="Bundles" items={f.bundles} href="/search?kind=bundle" />
    {f.creators.length > 0 && <section className="mt-10"><h2 className="text-xl font-bold mb-3">Featured creators</h2><div className="flex gap-2 flex-wrap">{f.creators.map((s) => <Link key={s.slug} href={`/search?shop=${s.slug}`} className="btn btn-ghost">{s.name}</Link>)}</div></section>}
    {empty && !down && <p className="mt-10 card p-6 text-ink/70">No products have been published yet. Published products appear here automatically once approved.</p>}
  </>);
}
