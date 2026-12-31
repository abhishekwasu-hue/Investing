"use client";
import { Suspense, useEffect, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import ProductCard from "@/components/ProductCard";
import { api, Product } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { LANGS } from "@/lib/i18n";
import { usePublicConfig } from "@/lib/usePublicConfig";

const PAGE = 24;

function Inner() {
  const sp = useSearchParams();
  const router = useRouter();
  const { t, lang } = useLang();
  const [data, setData] = useState<{ items: Product[]; total: number } | null>(null);
  const [cats, setCats] = useState<any[]>([]);
  const [err, setErr] = useState("");
  const info = usePublicConfig();
  const currency = sp.get("currency") || "INR";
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
  return (
    <div className="grid md:grid-cols-[240px_1fr] gap-6">
      <aside className="card p-4 h-fit flex flex-col gap-3" aria-label="Filters">
        <label className="text-sm font-semibold">{t("filters_category")}
          <select className="input mt-1" value={sp.get("category") || ""} onChange={(e) => set("category", e.target.value)}>
            <option value="">{t("all_categories")}</option>{cats.map((c) => <option key={c.slug} value={c.slug}>{c.names[lang] ?? c.names.en}</option>)}</select></label>
        <label className="text-sm font-semibold">{t("sort")}
          <select className="input mt-1" value={sp.get("sort") || "new"} onChange={(e) => set("sort", e.target.value)}>
            <option value="new">{t("newest")}</option><option value="price_asc">{t("price_asc")}</option><option value="price_desc">{t("price_desc")}</option>
            <option value="rating">{t("top_rated")}</option><option value="bestsellers">{t("bestsellers")}</option><option value="trending">{t("trending")}</option></select></label>
        <form className="grid grid-cols-2 gap-2" onSubmit={(e) => { e.preventDefault(); const f = new FormData(e.currentTarget); const n = new URLSearchParams(window.location.search);
          for (const [k, name] of [["min_price", "min"], ["max_price", "max"]] as const) { const v = String(f.get(name) || "").trim(); if (v && !isNaN(parseFloat(v))) n.set(k, String(Math.round(parseFloat(v) * 100))); else n.delete(k); }
          router.push(`/search?${n}`); }}>
          <label className="text-sm font-semibold">{t("min_price")}<input name="min" className="input mt-1" inputMode="decimal" defaultValue={sp.get("min_price") ? String(Number(sp.get("min_price")) / 100) : ""} /></label>
          <label className="text-sm font-semibold">{t("max_price")}<input name="max" className="input mt-1" inputMode="decimal" defaultValue={sp.get("max_price") ? String(Number(sp.get("max_price")) / 100) : ""} /></label>
          <button className="btn btn-ghost col-span-2">{t("apply")}</button></form>
        <label className="text-sm font-semibold">{t("currency")}
          <select className="input mt-1" value={currency} onChange={(e) => set("currency", e.target.value)}>{(info?.currencies ?? ["INR", "USD"]).map((c) => <option key={c}>{c}</option>)}</select></label>
        <label className="text-sm font-semibold">{t("language")}
          <select className="input mt-1" value={sp.get("language") || ""} onChange={(e) => set("language", e.target.value)}>
            <option value="">{t("any")}</option>{LANGS.map((l) => <option key={l.code} value={l.code}>{l.label}</option>)}</select></label>
        <label className="text-sm font-semibold">{t("format")}
          <select className="input mt-1" value={sp.get("fmt") || ""} onChange={(e) => set("fmt", e.target.value)}>
            <option value="">{t("any")}</option>{["pdf", "epub", "xlsx", "docx", "zip", "png"].map((f) => <option key={f}>{f}</option>)}</select></label>
        <label className="flex items-center gap-2 text-sm"><input type="checkbox" checked={sp.get("free_sample") === "true"} onChange={(e) => set("free_sample", e.target.checked ? "true" : "")} />{t("free_samples")}</label>
      </aside>
      <section aria-live="polite">
        <h1 className="text-2xl font-bold mb-1">{sp.get("q") ? `${t("results_for")} “${sp.get("q")}”` : t("browse_products")}</h1>
        {err && <p role="alert" className="text-bad">{err}</p>}
        {!data && !err && <p>Loading…</p>}
        {data && <p className="text-sm text-ink/85 mb-3">{data.total} product{data.total === 1 ? "" : "s"}</p>}
        {data && data.items.length === 0 && <p className="card p-6">{t("no_match")}</p>}
        <div className="grid grid-cols-2 lg:grid-cols-3 gap-3">{data?.items.map((p) => <ProductCard key={p.id} p={p} currency={currency} />)}</div>
        {data && data.items.length < data.total && <button className="btn btn-ghost mt-4 w-full" onClick={more}>{t("load_more")} ({data.items.length} / {data.total})</button>}
      </section>
    </div>
  );
}
export default function Search() { return <Suspense fallback={<p>Loading…</p>}><Inner /></Suspense>; }
