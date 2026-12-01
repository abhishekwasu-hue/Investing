import Link from "next/link";
import { Product, discountPct, money, priceOf } from "@/lib/api";

export function Cover({ p, className = "" }: { p: Product; className?: string }) {
  return p.has_cover
    ? <img src={`/api/products/${p.slug}/cover`} alt={`Cover of ${p.title}`} className={`object-cover w-full ${className}`} loading="lazy" />
    : <div className={`flex items-center justify-center bg-gradient-to-br from-[#ece7dc] to-[#d9d2c2] text-center p-4 font-semibold text-ink/70 ${className}`} aria-label="No cover image">{p.title}</div>;
}

export default function ProductCard({ p, currency = "INR" }: { p: Product; currency?: string }) {
  const pr = priceOf(p, currency);
  const d = discountPct(pr);
  return (
    <Link href={`/p/${p.slug}`} className="card overflow-hidden flex flex-col hover:shadow-md transition-shadow">
      <Cover p={p} className="aspect-[4/3]" />
      <div className="p-3 flex flex-col gap-1">
        <span className="text-xs uppercase tracking-wide text-ink/60">{p.category?.names.en ?? "Digital product"}</span>
        <h3 className="font-semibold leading-snug line-clamp-2">{p.title}</h3>
        <span className="text-sm text-ink/70">{p.shop?.name ?? p.author}</span>
        <div className="mt-1 flex items-baseline gap-2">
          {pr ? <><span className="font-bold">{pr.amount_minor === 0 ? "Free" : money(pr.amount_minor, currency)}</span>
            {d && <><s className="text-sm text-ink/50">{money(pr.compare_at_minor!, currency)}</s><span className="text-xs font-semibold text-ok">{d}% off</span></>}</>
            : <span className="text-sm text-ink/60">Not sold in {currency}</span>}
        </div>
      </div>
    </Link>
  );
}
