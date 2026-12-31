"use client";
import Link from "next/link";
import { useLang } from "./LangProvider";
import { Product, discountPct, money, priceOf } from "@/lib/api";
import { fill } from "@/lib/i18n_ux";

export function Cover({ p, className = "" }: { p: Product; className?: string }) {
  if (p.kind === "bundle" && p.cover_slugs && p.cover_slugs.length > 1)  // set: show the real covers of its titles
    return <div className={`grid grid-cols-3 gap-1 p-2 bg-[#ece7dc] content-center ${className}`} role="img" aria-label={`Covers of the titles in ${p.title}`}>{p.cover_slugs.slice(0, 6).map((s) => <img key={s} src={`/api/products/${s}/cover`} alt="" className="w-full aspect-[5/7] object-cover rounded-sm shadow-sm" loading="lazy" />)}</div>;
  return p.has_cover
    ? <img src={`/api/products/${p.slug}/cover`} alt={`Cover of ${p.title}`} className={`object-cover w-full ${className}`} loading="lazy" />
    : <div className={`flex items-center justify-center bg-gradient-to-br from-[#ece7dc] to-[#d9d2c2] text-center p-4 font-semibold text-ink/85 ${className}`} role="img" aria-label="No cover image">{p.title}</div>;
}

export default function ProductCard({ p, currency }: { p: Product; currency?: string }) {
  const { t, lang, locale } = useLang();
  const pr = currency ? priceOf(p, currency) : priceOf(p, "INR") ?? p.prices[0]; // no currency chosen: show the price that exists
  const d = discountPct(pr);
  return (
    <Link href={`/p/${p.slug}`} className="card overflow-hidden flex flex-col hover:shadow-md transition-shadow">
      <Cover p={p} className="aspect-[4/5]" />
      <div className="p-3 flex flex-col gap-1 grow">
        <span className="text-xs text-ink/80">{p.category?.names[lang] ?? p.category?.names.en}</span>
        <h3 className="font-semibold leading-snug line-clamp-3">{p.title}</h3>
        <span className="text-sm text-ink/85">{p.shop?.name ?? p.author}</span>
        <div className="mt-auto pt-1 flex flex-wrap items-baseline gap-x-2">
          {pr ? <><span className="font-bold">{pr.amount_minor === 0 ? t("free") : money(pr.amount_minor, pr.currency, locale)}</span>
            {d && <><s className="text-sm text-ink/80">{money(pr.compare_at_minor!, pr.currency, locale)}</s><span className="text-xs font-semibold text-ok">{d}% {t("off")}</span></>}</>
            : <span className="text-sm text-ink/80">{fill(t("not_sold_in"), currency ?? "")}</span>}
        </div>
      </div>
    </Link>
  );
}
