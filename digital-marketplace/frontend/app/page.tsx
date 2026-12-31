import Link from "next/link";
import ProductCard from "@/components/ProductCard";
import { cookies } from "next/headers";
import { api, Product } from "@/lib/api";
import { isLang, t as tr } from "@/lib/i18n";

export const dynamic = "force-dynamic";

async function load() {
  try {
    const [f, c, home] = await Promise.all([api<{ featured: Product[]; new: Product[]; bundles: Product[]; creators: { slug: string; name: string }[] }>("/api/featured", { revalidate: 10 }), api<any[]>("/api/categories", { revalidate: 30 }), api<any>("/api/home-content", { revalidate: 10 }).catch(() => ({}))]);
    return { f, c, home, down: false };
  } catch { return { f: { featured: [], new: [], bundles: [], creators: [] }, c: [], home: {}, down: true }; }
}

function Row({ title, items, href, more }: { title: string; items: Product[]; href?: string; more: string }) {
  if (!items.length) return null;
  return <section className="mt-10" aria-label={title}><div className="flex items-end justify-between mb-3"><h2 className="text-xl font-bold">{title}</h2>{href && <Link href={href} className="link text-sm">{more}</Link>}</div>
    <div className="grid grid-cols-2 md:grid-cols-4 gap-3">{items.slice(0, 8).map((p) => <ProductCard key={p.id} p={p} />)}</div></section>;
}

export default async function Home() {
  const { f, c, home, down } = await load();
  const ck = (await cookies()).get("amw_lang")?.value;
  const lang = isLang(ck) ? ck : "en";
  const hero = home?.hero?.[lang] ?? {};
  const t = (k: Parameters<typeof tr>[1]) => tr(lang, k);
  const bundle = f.featured.find((p) => p.kind === "bundle" && p.cover_slugs?.length) ?? f.bundles.find((p) => p.cover_slugs?.length);
  const live = c.filter((x) => x.product_count > 0); const cats = live.length ? live : c;  // no dead ends: only categories that have something to sell
  const seen = new Set<number>();
  const uniq = (xs: Product[]) => xs.filter((p) => !seen.has(p.id) && seen.add(p.id));
  const featured = uniq(f.featured), bundles = uniq(f.bundles), fresh = uniq(f.new);
  const empty = !featured.length && !bundles.length && !fresh.length;
  return (<>
    <section className="rounded-3xl bg-ink text-white overflow-hidden grid md:grid-cols-[1.2fr_1fr] gap-6 items-center">
      <div className="p-6 sm:p-12">
        <p className="text-accent font-semibold text-sm uppercase tracking-wider">{hero.kicker ?? t("hero_kicker")}</p>
        <h1 className="text-3xl sm:text-5xl font-extrabold mt-2 leading-tight">{hero.title ?? t("hero_title")}</h1>
        <p className="mt-3 text-white/85 max-w-xl">{hero.sub ?? t("hero_sub")}</p>
        <div className="mt-6 flex gap-3 flex-wrap items-center"><Link href="/search" className="btn bg-accent text-ink hover:bg-[#d4912c]">{t("browse_all")}</Link>{bundle && <Link href={`/p/${bundle.slug}`} className="btn btn-ghost">{bundle.title}</Link>}</div>
      </div>
      {bundle?.cover_slugs && <div className="hidden md:flex justify-center items-center py-8 pr-10" aria-hidden="true"><div className="flex -space-x-10">
        {bundle.cover_slugs.slice(0, 3).map((s, i) => <img key={s} src={`/api/products/${s}/cover`} alt="" className="h-60 w-44 object-cover rounded-md shadow-2xl border border-white/20" style={{ transform: `rotate(${(i - 1) * 6}deg) translateY(${Math.abs(i - 1) * 10}px)` }} />)}</div></div>}
    </section>
    <ul className="mt-4 card px-4 py-3 grid sm:grid-cols-3 gap-2 text-sm font-medium" aria-label="Why buy here">{(["trust_1", "trust_2", "trust_3"] as const).map((k) => <li key={k} className="flex items-center gap-2"><span aria-hidden="true" className="text-ok">✓</span>{t(k)}</li>)}</ul>
    {down && <p role="alert" className="mt-6 card p-4 text-bad">{t("down")}</p>}
    {cats.length > 0 && <section className="mt-8" aria-label="Categories"><h2 className="text-xl font-bold mb-3">{t("by_category")}</h2>
      <div className="flex gap-2 flex-wrap">{cats.map((x) => <Link key={x.slug} href={`/category/${x.slug}`} className="btn btn-ghost">{x.names[lang] ?? x.names.en}</Link>)}</div></section>}
    <Row title={t("featured")} items={featured} more={t("see_all")} />
    <Row title={t("bundles")} items={bundles} href="/search?kind=bundle" more={t("see_all")} />
    <Row title={t("new_releases")} items={fresh} href="/search?sort=new" more={t("see_all")} />
    {f.creators.length > 0 && <section className="mt-10"><h2 className="text-xl font-bold mb-3">{t("creators")}</h2><div className="flex gap-2 flex-wrap">{f.creators.map((s) => <Link key={s.slug} href={`/shop/${s.slug}`} className="btn btn-ghost">{s.name}</Link>)}</div></section>}
    {empty && !down && <p className="mt-10 card p-6 text-ink/85">{t("none_yet")}</p>}
  </>);
}
