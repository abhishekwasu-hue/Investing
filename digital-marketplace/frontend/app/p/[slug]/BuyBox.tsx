"use client";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { api, ApiError, discountPct, money, Product } from "@/lib/api";
import { useLang } from "@/components/LangProvider";

export default function BuyBox({ product: initial }: { product: Product }) {
  const [product, setProduct] = useState(initial);
  // show the same country-specific price the checkout will charge for the signed-in buyer
  useEffect(() => { api("/api/auth/me").then((u) => api(`/api/products/${initial.slug}?country=${u.country}`)).then(setProduct).catch(() => {}); }, [initial.slug]);
  const [cur, setCur] = useState("INR");
  const [lic, setLic] = useState("personal");
  const [msg, setMsg] = useState("");
  const [cfgInfo, setCfgInfo] = useState<{ refund_summary: string; tax: { enabled: boolean; label: string } } | null>(null);
  useEffect(() => { api("/api/public-config").then(setCfgInfo).catch(() => {}); }, []);
  const router = useRouter();
  const { t, locale } = useLang();
  const currencies = [...new Set(product.prices.map((x) => x.currency))];
  const licenses = [...new Set(product.prices.filter((x) => x.currency === cur).map((x) => x.license_kind))];
  const pr = product.prices.find((x) => x.currency === cur && x.license_kind === lic);
  const act = async (fn: () => Promise<unknown>, ok: string) => {
    try { await fn(); setMsg(ok); } catch (e) { if (e instanceof ApiError && e.status === 401) router.push("/login"); else setMsg((e as Error).message); }
  };
  return (
    <div className="card p-4 flex flex-col gap-3">
      <div className="flex gap-2 flex-wrap">
        {currencies.map((c) => <button key={c} onClick={() => setCur(c)} aria-pressed={cur === c} className={`btn ${cur === c ? "" : "btn-ghost"}`}>{c}</button>)}
      </div>
      {licenses.length > 1 && <label className="text-sm font-semibold">Licence<select className="input mt-1" value={lic} onChange={(e) => setLic(e.target.value)}>
        {licenses.map((l) => <option key={l} value={l}>{l === "personal" ? "Personal use" : "Commercial use"}</option>)}</select></label>}
      {pr ? <p className="text-3xl font-extrabold">{pr.amount_minor === 0 ? t("free") : money(pr.amount_minor, cur, locale)}
        {discountPct(pr) && <span className="ml-2 text-base font-normal"><s className="text-ink/80">{money(pr.compare_at_minor!, cur, locale)}</s> <b className="text-ok">{discountPct(pr)}% off</b></span>}</p>
        : <p className="text-ink/85">Not available in {cur}.</p>}
      <div className="flex gap-2">
        <button className="btn flex-1" disabled={!pr} onClick={() => act(async () => { await api("/api/cart", { method: "POST", body: { product_id: product.id, license_kind: lic } }); router.push("/cart"); }, "")}>{t("add_to_cart")}</button>
        <button className="btn btn-ghost" aria-label="Add to wishlist" onClick={() => act(() => api(`/api/wishlist/${product.id}`, { method: "PUT" }), "Saved to wishlist")}>♡</button>
      </div>
      {cfgInfo?.refund_summary && <p className="text-xs text-ink/85">{cfgInfo.refund_summary} <a className="underline" href="/legal/refunds">Refund policy</a></p>}
      {cfgInfo?.tax.enabled && <p className="text-xs text-ink/85">{cfgInfo.tax.label} is added at checkout.</p>}
      <p role="status" className="text-sm text-ink/85">{msg}</p>
    </div>
  );
}
