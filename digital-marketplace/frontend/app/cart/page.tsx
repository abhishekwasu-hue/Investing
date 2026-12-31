"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { api, ApiError, loginUrl, money } from "@/lib/api";
import { cartChanged } from "@/components/Header";
import { useLang } from "@/components/LangProvider";
import { Skeleton, Thumb } from "@/components/ui";
import { fill } from "@/lib/i18n_ux";
import { usePublicConfig } from "@/lib/usePublicConfig";

const Row = ({ l, v, cls = "" }: { l: string; v: string; cls?: string }) => <div className={`flex justify-between gap-3 ${cls}`}><dt>{l}</dt><dd>{v}</dd></div>;

export default function Cart() {
  const [cur, setCur] = useState("");
  const [cart, setCart] = useState<any>(null);
  const [coupon, setCoupon] = useState("");   // what is typed
  const [applied, setApplied] = useState(""); // what the server has checked
  const [order, setOrder] = useState<any>(null);
  const [msg, setMsg] = useState("");
  const [busy, setBusy] = useState(false);
  const info = usePublicConfig();
  const router = useRouter();
  const { t, locale } = useLang();
  useEffect(() => { setCur(new URLSearchParams(window.location.search).get("currency") || "INR"); }, []);
  const load = (code = applied) => api(`/api/cart?currency=${encodeURIComponent(cur)}${code ? `&coupon=${encodeURIComponent(code)}` : ""}`).then((c) => { setCart(c); cartChanged(); })
    .catch((e) => { if (e instanceof ApiError && e.status === 401) router.push(loginUrl()); else setMsg(e.message); });
  useEffect(() => { if (cur) load(); }, [cur]);
  const items: any[] = cart?.items ?? [];
  const currencies = [...new Set(items.flatMap((i) => i.product.prices.map((p: any) => p.currency as string)))];
  useEffect(() => { if (currencies.length && !currencies.includes(cur)) setCur(currencies[0]); }, [cart]); // nothing in the cart is sold in this currency: show one that works
  const remove = async (id: number) => { try { await api(`/api/cart/${id}`, { method: "DELETE" }); await load(); } catch (e) { setMsg((e as Error).message); } };
  const apply = async () => { const c = coupon.trim(); setApplied(c); setBusy(true); await load(c); setBusy(false); };
  const done = (number: string) => { cartChanged(); router.push(`/library?paid=${number}`); };
  const checkout = async () => {
    setMsg("");
    if (coupon.trim() !== applied) return apply(); // a code that was typed but not checked yet: show its effect first
    setBusy(true);  // a double click must not create two orders
    try { const o = await api("/api/checkout", { method: "POST", body: { currency: cur, coupon_code: applied || null }, headers: { "Idempotency-Key": crypto.randomUUID() } });
      if (o.status === "paid") done(o.number); else { setOrder(o); window.scrollTo(0, 0); } }
    catch (e) { setMsg((e as Error).message); }
    setBusy(false);
  };
  const openRazorpay = async (o: any) => {
    setMsg("");
    await new Promise<void>((ok, bad) => { if ((window as any).Razorpay) return ok(); const s = document.createElement("script"); s.src = "https://checkout.razorpay.com/v1/checkout.js"; s.onload = () => ok(); s.onerror = () => bad(new Error("Could not load Razorpay Checkout")); document.body.appendChild(s); }).catch((e) => setMsg(e.message));
    const R = (window as any).Razorpay; if (!R) return;
    new R({ key: o.client.key_id, order_id: o.client.order_id, amount: o.client.amount, currency: o.client.currency, name: "AMW Digital Marketplace", description: `Order ${o.number}`,
      handler: async (r: any) => { try { await api("/api/payments/razorpay/confirm", { method: "POST", body: r }); done(o.number); } catch (e) { setMsg((e as Error).message); } },
      modal: { ondismiss: () => setMsg(t("pay_closed")) } }).open();
  };
  const sandboxPay = async (outcome: string) => {
    setBusy(true); setMsg("");
    try { await api(`/api/payments/sandbox/${order.payment.provider_order_id}/${outcome}`, { method: "POST" });
      if (outcome === "success") done(order.number); else setMsg("Sandbox payment failed — no access was granted."); }
    catch (e) { setMsg((e as Error).message); }
    setBusy(false);
  };
  const m = (n: number, c = cur) => money(n, c, locale);
  if (order) return (
    <div className="max-w-xl mx-auto card p-5 sm:p-6"><h1 className="text-2xl font-bold break-words">{t("order")} {order.number}</h1>
      <dl className="mt-4 flex flex-col gap-2 text-sm">{order.items.map((i: any) => <Row key={i.id} l={i.title} v="" cls="font-semibold" />)}
        {order.items.length > 0 && (order.discount_minor > 0 || order.tax_minor > 0) && <Row l={t("subtotal")} v={m(order.subtotal_minor, order.currency)} cls="border-t pt-2" />}
        {order.discount_minor > 0 && <Row l={t("discount")} v={`−${m(order.discount_minor, order.currency)}`} cls="text-ok" />}
        {order.tax_minor > 0 && <Row l={info?.tax.label ?? t("tax")} v={m(order.tax_minor, order.currency)} />}
        <Row l={t("total")} v={m(order.total_minor, order.currency)} cls="border-t pt-2 text-lg font-bold" /></dl>
      {order.payment?.provider === "sandbox" ? <div className="mt-4 flex flex-col gap-2"><p className="rounded-lg bg-[#fff4d6] p-3 text-sm">Sandbox mode — no real money is charged. Live payments are disabled until provider and legal approvals are complete.</p>
          <button className="btn" disabled={busy} onClick={() => sandboxPay("success")}>Complete sandbox payment</button><button className="btn btn-ghost" disabled={busy} onClick={() => sandboxPay("fail")}>Simulate failed payment</button></div>
          : <button className="btn mt-4 w-full" onClick={() => openRazorpay(order)}>{fill(t("pay_now"), "Razorpay")}{order.payment?.sandbox ? " (test mode)" : ""}</button>}
      {msg && <p role="alert" className="mt-3 rounded-lg bg-[#fde2e2] text-[#8f1616] p-3 text-sm">{msg}</p>}
      <button className="link text-sm mt-3" onClick={() => { setOrder(null); setMsg(""); load(); }}>{t("your_cart")}</button></div>);
  const cp = cart?.coupon, off = cp && !cp.error ? cp.discount_minor : 0;
  const blocked = items.some((i) => i.amount_minor == null || i.owned);
  return (
    <div className="max-w-5xl mx-auto"><h1 className="text-2xl font-bold mb-3">{t("your_cart")}</h1>
      {!cart && !msg && <Skeleton n={2} />}
      {cart && items.length === 0 && <div className="card p-8 text-center"><p>{t("empty_cart")}</p><Link href="/search" className="btn mt-4">{t("browse_all")}</Link></div>}
      {items.length > 0 && <div className="grid gap-4 md:grid-cols-[1fr_340px] items-start"><div>
        {currencies.length > 1 && <div className="flex gap-2 mb-3" role="group" aria-label={t("currency")}>{currencies.map((c) => <button key={c} aria-pressed={cur === c} className={`btn btn-sm ${cur === c ? "" : "btn-ghost"}`} onClick={() => setCur(c)}>{c}</button>)}</div>}
        <ul className="flex flex-col gap-2">{items.map((i) => <li key={i.product.id} className="card p-3 flex gap-3">
          <Thumb p={i.product} />
          <div className="min-w-0 grow"><Link href={`/p/${i.product.slug}`} className="font-semibold hover:underline">{i.product.title}</Link>
            <p className="text-sm text-ink/80">{t(i.license_kind === "commercial" ? "lic_commercial" : "lic_personal")}</p>
            {(!i.available || i.owned) && <p className="text-sm text-bad">{t(!i.available ? "gone" : "owned_remove")}</p>}
            <button className="link text-sm" onClick={() => remove(i.product.id)}>{t("remove")}</button></div>
          <span className="font-semibold whitespace-nowrap">{i.amount_minor != null ? m(i.amount_minor) : i.available ? fill(t("not_sold_in"), cur) : ""}</span></li>)}</ul></div>
        <div className="card p-4 flex flex-col gap-3">
          <form className="flex gap-2 items-end" onSubmit={(e) => { e.preventDefault(); apply(); }}><label className="text-sm font-semibold grow">{t("coupon")}<input className="input mt-1 uppercase" autoCapitalize="characters" autoComplete="off" value={coupon} onChange={(e) => setCoupon(e.target.value)} /></label><button className="btn btn-ghost" disabled={busy || (!coupon.trim() && !applied)}>{t("apply")}</button></form>
          {cp?.error && <p role="alert" className="text-sm text-bad">{cp.error}</p>}
          <dl className="flex flex-col gap-2">{off > 0 && <Row l={t("subtotal")} v={m(cart.subtotal_minor)} />}{off > 0 && <Row l={`${t("discount")} (${cp.code})`} v={`−${m(off)}`} cls="text-ok" />}
            <Row l={off > 0 || !info?.tax.enabled ? t("total") : t("subtotal")} v={m(cart.subtotal_minor - off)} cls="text-lg font-bold border-t pt-2" /></dl>
          {info?.tax.enabled && <p className="text-xs text-ink/85">{fill(t("tax_added"), info.tax.label)}</p>}
          <button className="btn" disabled={busy || blocked} onClick={checkout}>{t("checkout")}</button>
          {info?.refund_summary && <p className="text-xs text-ink/85">{info.refund_summary} <a className="underline" href="/legal/refunds">{t("refunds")}</a></p>}</div></div>}
      {msg && <p role="alert" className="text-bad mt-3">{msg}</p>}</div>);
}
