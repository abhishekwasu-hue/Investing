"use client";
import { Suspense, useEffect, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import ProductCard from "@/components/ProductCard";
import { api, Product } from "@/lib/api";

function Inner() {
  const sp = useSearchParams();
  const router = useRouter();
  const [data, setData] = useState<{ items: Product[]; total: number } | null>(null);
  const [cats, setCats] = useState<any[]>([]);
  const [err, setErr] = useState("");
  const currency = sp.get("currency") || "INR";
  useEffect(() => { api("/api/categories").then(setCats).catch(() => {}); }, []);
  useEffect(() => {
    setData(null);
    api(`/api/products?${sp.toString()}`).then(setData).catch((e) => setErr(e.message));
  }, [sp]);
  const set = (k: string, v: string) => { const n = new URLSearchParams(sp.toString()); v ? n.set(k, v) : n.delete(k); router.push(`/search?${n}`); };
  return (
    <div className="grid md:grid-cols-[240px_1fr] gap-6">
      <aside className="card p-4 h-fit flex flex-col gap-3" aria-label="Filters">
        <label className="text-sm font-semibold">Category
          <select className="input mt-1" value={sp.get("category") || ""} onChange={(e) => set("category", e.target.value)}>
            <option value="">All categories</option>{cats.map((c) => <option key={c.slug} value={c.slug}>{c.names.en}</option>)}</select></label>
        <label className="text-sm font-semibold">Sort
          <select className="input mt-1" value={sp.get("sort") || "new"} onChange={(e) => set("sort", e.target.value)}>
            <option value="new">Newest</option><option value="price_asc">Price: low to high</option><option value="price_desc">Price: high to low</option>
            <option value="bestsellers">Best sellers</option><option value="trending">Trending</option></select></label>
        <label className="text-sm font-semibold">Currency
          <select className="input mt-1" value={currency} onChange={(e) => set("currency", e.target.value)}><option>INR</option><option>USD</option></select></label>
        <label className="text-sm font-semibold">Language
          <select className="input mt-1" value={sp.get("language") || ""} onChange={(e) => set("language", e.target.value)}>
            <option value="">Any</option><option value="en">English</option><option value="hi">हिन्दी</option><option value="mr">मराठी</option></select></label>
        <label className="text-sm font-semibold">File format
          <select className="input mt-1" value={sp.get("fmt") || ""} onChange={(e) => set("fmt", e.target.value)}>
            <option value="">Any</option>{["pdf", "epub", "xlsx", "docx", "zip", "png"].map((f) => <option key={f}>{f}</option>)}</select></label>
        <label className="flex items-center gap-2 text-sm"><input type="checkbox" checked={sp.get("free_sample") === "true"} onChange={(e) => set("free_sample", e.target.checked ? "true" : "")} />Free samples only</label>
      </aside>
      <section aria-live="polite">
        <h1 className="text-2xl font-bold mb-1">{sp.get("q") ? `Results for “${sp.get("q")}”` : "Browse products"}</h1>
        {err && <p role="alert" className="text-bad">{err}</p>}
        {!data && !err && <p>Loading…</p>}
        {data && <p className="text-sm text-ink/70 mb-3">{data.total} product{data.total === 1 ? "" : "s"}</p>}
        {data && data.items.length === 0 && <p className="card p-6">No products match these filters.</p>}
        <div className="grid grid-cols-2 lg:grid-cols-3 gap-3">{data?.items.map((p) => <ProductCard key={p.id} p={p} currency={currency} />)}</div>
      </section>
    </div>
  );
}
export default function Search() { return <Suspense fallback={<p>Loading…</p>}><Inner /></Suspense>; }
