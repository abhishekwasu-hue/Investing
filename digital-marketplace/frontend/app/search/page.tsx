"use client";
import { Suspense, useEffect, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import ProductCard from "@/components/ProductCard";
import { api, Product } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { LANGS } from "@/lib/i18n";

function Inner() {
  const sp = useSearchParams();
  const router = useRouter();
  const { t, lang } = useLang();
  const [data, setData] = useState<{ items: Product[]; total: number } | null>(null);
  const [cats, setCats] = useState<any[]>([]);
  const [err, setErr] = useState("");
  const currency = sp.get("currency") || "INR";
  const [country, setCountry] = useState("");
  useEffect(() => { api("/api/auth/me").then((u) => setCountry(u.country)).catch(() => {}); }, []);
  useEffect(() => { api("/api/categories").then(setCats).catch(() => {}); }, []);
  useEffect(() => {
    setData(null);
    api(`/api/products?${sp.toString()}${country ? `&country=${country}` : ""}`).then(setData).catch((e) => setErr(e.message));
  }, [sp, country]);
  const set = (k: string, v: string) => { const n = new URLSearchParams(sp.toString()); v ? n.set(k, v) : n.delete(k); router.push(`/search?${n}`); };
  return (
    <div className="grid md:grid-cols-[240px_1fr] gap-6">
      <aside className="card p-4 h-fit flex flex-col gap-3" aria-label="Filters">
        <label className="text-sm font-semibold">{t("filters_category")}
          <select className="input mt-1" value={sp.get("category") || ""} onChange={(e) => set("category", e.target.value)}>
            <option value="">{t("all_categories")}</option>{cats.map((c) => <option key={c.slug} value={c.slug}>{c.names[lang] ?? c.names.en}</option>)}</select></label>
        <label className="text-sm font-semibold">{t("sort")}
          <select className="input mt-1" value={sp.get("sort") || "new"} onChange={(e) => set("sort", e.target.value)}>
            <option value="new">{t("newest")}</option><option value="price_asc">{t("price_asc")}</option><option value="price_desc">{t("price_desc")}</option>
            <option value="bestsellers">{t("bestsellers")}</option><option value="trending">{t("trending")}</option></select></label>
        <label className="text-sm font-semibold">{t("currency")}
          <select className="input mt-1" value={currency} onChange={(e) => set("currency", e.target.value)}><option>INR</option><option>USD</option></select></label>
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
        {data && <p className="text-sm text-ink/70 mb-3">{data.total} product{data.total === 1 ? "" : "s"}</p>}
        {data && data.items.length === 0 && <p className="card p-6">{t("no_match")}</p>}
        <div className="grid grid-cols-2 lg:grid-cols-3 gap-3">{data?.items.map((p) => <ProductCard key={p.id} p={p} currency={currency} />)}</div>
      </section>
    </div>
  );
}
export default function Search() { return <Suspense fallback={<p>Loading…</p>}><Inner /></Suspense>; }
