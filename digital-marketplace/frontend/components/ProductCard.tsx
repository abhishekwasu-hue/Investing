"use client";
import Link from "next/link";
import { useLang } from "./LangProvider";
import { Product, discountPct, money, priceOf } from "@/lib/api";

export function Cover({ p, className = "" }: { p: Product; className?: string }) {
  if (p.kind === "bundle" && p.cover_slugs && p.cover_slugs.length > 1)  // set: show the real covers of its titles
    return <div className={`grid grid-cols-3 gap-1 p-2 bg-[#ece7dc] ${className}`} role="img" aria-label={`Covers of the titles in ${p.title}`}>{p.cover_slugs.slice(0, 6).map((s) => <img key={s} src={`/api/products/${s}/cover`} alt="" className="w-full h-full object-cover rounded-sm shadow-sm" loading="lazy" />)}</div>;
  return p.has_cover
    ? <img src={`/api/products/${p.slug}/cover`} alt={`Cover of ${p.title}`} className={`object-cover w-full ${className}`} loading="lazy" />
    : <div className={`flex items-center justify-center bg-gradient-to-br from-[#ece7dc] to-[#d9d2c2] text-center p-4 font-semibold text-ink/85 ${className}`} aria-label="No cover image">{p.title}</div>;
}

export default function ProductCard({ p, currency = "INR" }: { p: Product; currency?: string }) {
  const { t, locale } = useLang();
  const pr = priceOf(p, currency);
  const d = discountPct(pr);
  return (
    <Link href={`/p/${p.slug}`} className="card overflow-hidden flex flex-col hover:shadow-md transition-shadow">
      <Cover p={p} className="aspect-[4/5]" />
      <div className="p-3 flex flex-col gap-1">
        <span className="text-xs uppercase tracking-wide text-ink/80">{p.category?.names.en ?? "Digital product"}</span>
        <h3 className="font-semibold leading-snug line-clamp-2 min-h-[2.6em]">{p.title}</h3>
        <span className="text-sm text-ink/85">{p.shop?.name ?? p.author}</span>
        <div className="mt-1 flex items-baseline gap-2">
          {pr ? <><span className="font-bold">{pr.amount_minor === 0 ? t("free") : money(pr.amount_minor, currency, locale)}</span>
            {d && <><s className="text-sm text-ink/80">{money(pr.compare_at_minor!, currency, locale)}</s><span className="text-xs font-semibold text-ok">{d}% {t("off")}</span></>}</>
            : <span className="text-sm text-ink/80">Not sold in {currency}</span>}
        </div>
      </div>
    </Link>
  );
}
