"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { api, ApiError, loginUrl, discountPct, money, Product } from "@/lib/api";
import { cartChanged } from "@/components/Header";
import { useLang } from "@/components/LangProvider";
import { useFeedback } from "@/components/ui";
import { fill } from "@/lib/i18n_ux";
import { usePublicConfig } from "@/lib/usePublicConfig";

export default function BuyBox({ product: initial }: { product: Product }) {
  const [product, setProduct] = useState(initial);
  const [owned, setOwned] = useState(false);
  const [wished, setWished] = useState(false);
  const [busy, setBusy] = useState(false);
  useEffect(() => { api("/api/auth/me").then((u) => {
    api(`/api/products/${initial.slug}?country=${u.country}`).then(setProduct).catch(() => {}); // the same country-specific price the checkout will charge
    api(`/api/library/owns/${initial.id}`).then((r) => setOwned(r.owned)).catch(() => {});
    api<Product[]>("/api/wishlist").then((w) => setWished(w.some((x) => x.id === initial.id))).catch(() => {});
  }).catch(() => {}); }, [initial.slug, initial.id]);
  const [cur, setCur] = useState(initial.prices.some((x) => x.currency === "INR") ? "INR" : initial.prices[0]?.currency ?? "INR");
  const [lic, setLic] = useState("personal");
  const { toast } = useFeedback();
  const info = usePublicConfig();
  const router = useRouter();
  const { t, locale } = useLang();
  const currencies = [...new Set(product.prices.map((x) => x.currency))];
  const licenses = [...new Set(product.prices.filter((x) => x.currency === cur).map((x) => x.license_kind))];
  const pr = product.prices.find((x) => x.currency === cur && x.license_kind === lic);
  const licName = (l: string) => t(l === "commercial" ? "lic_commercial" : "lic_personal");
  const act = async (fn: () => Promise<unknown>) => {
    setBusy(true);
    try { await fn(); } catch (e) { if (e instanceof ApiError && e.status === 401) router.push(loginUrl()); else toast((e as Error).message, "bad"); }
    setBusy(false);
  };
  const add = () => act(async () => { await api("/api/cart", { method: "POST", body: { product_id: product.id, license_kind: lic } }); cartChanged(); router.push(`/cart?currency=${cur}`); });
  const wish = () => act(async () => { await api(`/api/wishlist/${product.id}`, { method: wished ? "DELETE" : "PUT" }); setWished(!wished); toast(t(wished ? "wish_del" : "wish_add")); });
  return (
    <div className="card p-4 flex flex-col gap-3">
      {currencies.length > 1 && <div className="flex gap-2 flex-wrap" role="group" aria-label={t("currency")}>
        {currencies.map((c) => <button key={c} onClick={() => setCur(c)} aria-pressed={cur === c} className={`btn btn-sm ${cur === c ? "" : "btn-ghost"}`}>{c}</button>)}</div>}
      {pr ? <p className="text-3xl font-extrabold">{pr.amount_minor === 0 ? t("free") : money(pr.amount_minor, cur, locale)}
        {discountPct(pr) && <span className="ms-2 text-base font-normal"><s className="text-ink/80">{money(pr.compare_at_minor!, cur, locale)}</s> <b className="text-ok">{discountPct(pr)}% {t("off")}</b></span>}</p>
        : <p className="text-ink/85">{fill(t("not_sold_in"), cur)}</p>}
      {licenses.length > 1 ? <label className="text-sm font-semibold">{t("licence")}<select className="input mt-1" value={lic} onChange={(e) => setLic(e.target.value)}>
        {licenses.map((l) => <option key={l} value={l}>{licName(l)}</option>)}</select></label>
        : <p className="text-sm text-ink/85">{t("licence")}: <b>{licName(lic)}</b> · <a className="underline" href="/legal/licenses">{t("licences")}</a></p>}
      {owned && <p className="rounded-lg bg-[#dcf5e4] text-[#11602f] p-3 text-sm font-semibold">✓ {t("owned")}</p>}
      <div className="flex gap-2">
        {owned ? <Link href="/library" className="btn flex-1">{t("open_library")}</Link>
          : <button className="btn flex-1" disabled={!pr || busy} onClick={add}>{t("add_to_cart")}</button>}
        <button className="btn btn-ghost !px-3" aria-label="Add to wishlist" title={t("wishlist")} aria-pressed={wished} disabled={busy} onClick={wish}><span aria-hidden="true" className={`text-xl leading-none ${wished ? "text-bad" : ""}`}>{wished ? "♥" : "♡"}</span></button>
      </div>
      {info?.refund_summary && <p className="text-xs text-ink/85">{info.refund_summary} <a className="underline" href="/legal/refunds">{t("refunds")}</a></p>}
      {info?.tax.enabled && <p className="text-xs text-ink/85">{fill(t("tax_added"), info.tax.label)}</p>}
    </div>
  );
}
