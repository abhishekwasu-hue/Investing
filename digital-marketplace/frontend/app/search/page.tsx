"use client";
import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import ProductCard from "@/components/ProductCard";
import { api, Product } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { Skeleton } from "@/components/ui";
import { LANGS } from "@/lib/i18n";
import { fill } from "@/lib/i18n_ux";
import { usePublicConfig } from "@/lib/usePublicConfig";

const PAGE = 24;
const FILTERS = ["category", "min_price", "max_price", "language", "fmt", "free_sample", "kind"];

function Inner() {
  const sp = useSearchParams();
  const router = useRouter();
  const { t, lang } = useLang();
  const [data, setData] = useState<{ items: Product[]; total: number } | null>(null);
  const [cats, setCats] = useState<any[]>([]);
  const [err, setErr] = useState("");
  const [open, setOpen] = useState(false); // phone only: filters stay folded so that results come first
  const info = usePublicConfig();
  const currency = sp.get("currency") || "INR";
  const active = FILTERS.filter((k) => sp.get(k)).length;
  const [country, setCountry] = useState("");
  useEffect(() => { api("/api/auth/me").then((u) => setCountry(u.country)).catch(() => {}); }, []);
  useEffect(() => { api("/api/categories").then(setCats).catch(() => {}); }, []);
  const url = (offset: number) => `/api/products?${sp.toString()}${country ? `&country=${country}` : ""}&limit=${PAGE}&offset=${offset}`;
  const more = async () => { if (!data) return; try { const d = await api(url(data.items.length)); setData({ total: d.total, items: [...data.items, ...d.items.filter((x: Product) => !data.items.some((y) => y.id === x.id))] }); } catch (e) { setErr((e as Error).message); } };
  useEffect(() => {
    setData(null); setErr("");
    let live = true;  // a slow answer to an earlier filter must not replace the newer one
    api(url(0)).then((d) => live && setData(d)).catch((e) => live && setErr(e.message));
    return () => { live = false; };
  }, [sp, country]);
  const set = (k: string, v: string) => { const n = new URLSearchParams(window.location.search);  // read the live URL: two filters changed in quick succession must not overwrite each other
    v ? n.set(k, v) : n.delete(k); router.push(`/search?${n}`); };
  const clear = () => { const n = new URLSearchParams(window.location.search); FILTERS.forEach((k) => n.delete(k)); router.push(`/search?${n}`); };
  const names = info?.currencies ?? ["INR"];
  return (
    <div className="grid md:grid-cols-[240px_1fr] gap-4 md:gap-6">
      <aside aria-label="Filters" className="flex flex-col gap-3">
        <div className="flex gap-2 items-end">
          <label className="text-sm font-semibold grow">{t("sort")}
            <select className="input mt-1" value={sp.get("sort") || "new"} onChange={(e) => set("sort", e.target.value)}>
              <option value="new">{t("newest")}</option><option value="price_asc">{t("price_asc")}</option><option value="price_desc">{t("price_desc")}</option>
              <option value="rating">{t("top_rated")}</option><option value="bestsellers">{t("bestsellers")}</option><option value="trending">{t("trending")}</option></select></label>
          <button className="btn btn-ghost md:!hidden" aria-expanded={open} aria-controls="filters" onClick={() => setOpen(!open)}>{t("filters")}{active > 0 && <span className="badge badge-info">{active}</span>}</button>
        </div>
        <div id="filters" className={`card p-4 flex-col gap-3 ${open ? "flex" : "hidden"} md:flex`}>
          <label className="text-sm font-semibold">{t("filters_category")}
            <select className="input mt-1" value={sp.get("category") || ""} onChange={(e) => set("category", e.target.value)}>
              <option value="">{t("all_categories")}</option>{cats.map((c) => <option key={c.slug} value={c.slug}>{c.names[lang] ?? c.names.en}{c.product_count ? ` (${c.product_count})` : ""}</option>)}</select></label>
          <form key={`${sp.get("min_price")}-${sp.get("max_price")}`} className="grid grid-cols-2 gap-2" onSubmit={(e) => { e.preventDefault(); const f = new FormData(e.currentTarget); const n = new URLSearchParams(window.location.search);
            for (const [k, name] of [["min_price", "min"], ["max_price", "max"]] as const) { const v = String(f.get(name) || "").trim(); if (v && !isNaN(parseFloat(v))) n.set(k, String(Math.round(parseFloat(v) * 100))); else n.delete(k); }
            router.push(`/search?${n}`); }}>
            <label className="text-sm font-semibold">{t("min_price")}<input name="min" className="input mt-1" inputMode="decimal" defaultValue={sp.get("min_price") ? String(Number(sp.get("min_price")) / 100) : ""} /></label>
            <label className="text-sm font-semibold">{t("max_price")}<input name="max" className="input mt-1" inputMode="decimal" defaultValue={sp.get("max_price") ? String(Number(sp.get("max_price")) / 100) : ""} /></label>
            <button className="btn btn-ghost col-span-2">{t("apply")}</button></form>
          {(names.length > 1 || currency !== names[0]) && <label className="text-sm font-semibold">{t("currency")}
            <select className="input mt-1" value={currency} onChange={(e) => set("currency", e.target.value)}>{[...new Set([...names, currency])].map((c) => <option key={c}>{c}</option>)}</select></label>}
          <label className="text-sm font-semibold">{t("language")}
            <select className="input mt-1" value={sp.get("language") || ""} onChange={(e) => set("language", e.target.value)}>
              <option value="">{t("any")}</option>{LANGS.map((l) => <option key={l.code} value={l.code}>{l.label}</option>)}</select></label>
          <label className="text-sm font-semibold">{t("format")}
            <select className="input mt-1" value={sp.get("fmt") || ""} onChange={(e) => set("fmt", e.target.value)}>
              <option value="">{t("any")}</option>{["pdf", "epub", "xlsx", "docx", "zip", "png"].map((f) => <option key={f} value={f}>{f.toUpperCase()}</option>)}</select></label>
          <label className="flex items-center gap-2 text-sm min-h-11"><input type="checkbox" className="h-5 w-5" checked={sp.get("free_sample") === "true"} onChange={(e) => set("free_sample", e.target.checked ? "true" : "")} />{t("free_samples")}</label>
          {active > 0 && <button className="btn btn-ghost" onClick={clear}>{t("clear_filters")} ({active})</button>}
        </div>
      </aside>
      <section>
        <h1 className="text-2xl font-bold mb-1">{sp.get("q") ? `${t("results_for")} “${sp.get("q")}”` : t("browse_products")}</h1>
        {err && <p role="alert" className="text-bad">{err}</p>}
        <p role="status" className="text-sm text-ink/85 mb-3 min-h-5">{data ? fill(t("n_products"), data.total) : ""}</p>
        {!data && !err && <div role="status" aria-label="Loading" className="grid grid-cols-2 lg:grid-cols-3 gap-3">{Array.from({ length: 6 }, (_, i) => <div key={i} className="skeleton aspect-[4/6]" />)}</div>}
        {data && data.items.length === 0 && <div className="card p-6"><p>{t("no_match")}</p><div className="mt-4 flex flex-wrap gap-2">{active > 0 && <button className="btn btn-ghost" onClick={clear}>{t("clear_filters")}</button>}<Link className="btn" href="/search">{t("browse_all")}</Link></div></div>}
        <div className="grid grid-cols-2 lg:grid-cols-3 gap-3">{data?.items.map((p) => <ProductCard key={p.id} p={p} currency={currency} />)}</div>
        {data && data.items.length < data.total && <button className="btn btn-ghost mt-4 w-full" onClick={more}>{t("load_more")} ({data.items.length} / {data.total})</button>}
      </section>
    </div>
  );
}
export default function Search() { return <Suspense fallback={<Skeleton />}><Inner /></Suspense>; }
