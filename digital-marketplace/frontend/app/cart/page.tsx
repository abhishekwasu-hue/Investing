"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, ApiError, loginUrl, money } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { usePublicConfig } from "@/lib/usePublicConfig";

export default function Cart() {
  const [cur, setCur] = useState("INR");
  const [cart, setCart] = useState<any>(null);
  const [coupon, setCoupon] = useState("");
  const [order, setOrder] = useState<any>(null);
  const [msg, setMsg] = useState("");
  const info = usePublicConfig();
  const router = useRouter();
  const { t, locale } = useLang();
  const load = () => api(`/api/cart?currency=${cur}`).then(setCart).catch((e) => { if (e instanceof ApiError && e.status === 401) router.push(loginUrl()); else setMsg(e.message); });
  useEffect(() => { load(); }, [cur]);
  const remove = async (id: number) => { await api(`/api/cart/${id}`, { method: "DELETE" }); load(); };
  const [busy, setBusy] = useState(false);
  const checkout = async () => {
    setMsg(""); setBusy(true);  // a double click must not create two orders
    try { setOrder(await api("/api/checkout", { method: "POST", body: { currency: cur, coupon_code: coupon || null }, headers: { "Idempotency-Key": crypto.randomUUID() } })); }
    catch (e) { setMsg((e as Error).message); }
    setBusy(false);
  };
  const openRazorpay = async (o: any) => {
    setMsg("");
    await new Promise<void>((ok, bad) => { if ((window as any).Razorpay) return ok(); const s = document.createElement("script"); s.src = "https://checkout.razorpay.com/v1/checkout.js"; s.onload = () => ok(); s.onerror = () => bad(new Error("Could not load Razorpay Checkout")); document.body.appendChild(s); }).catch((e) => setMsg(e.message));
    const R = (window as any).Razorpay; if (!R) return;
    new R({ key: o.client.key_id, order_id: o.client.order_id, amount: o.client.amount, currency: o.client.currency, name: "AMW Digital Marketplace", description: `Order ${o.number}`,
      handler: async (r: any) => { try { await api("/api/payments/razorpay/confirm", { method: "POST", body: r }); router.push("/library"); } catch (e) { setMsg((e as Error).message); } },
      modal: { ondismiss: () => setMsg("Payment window closed — no money was taken unless the payment completed. You can try again.") } }).open();
  };
  const sandboxPay = async (outcome: string) => {
    try { await api(`/api/payments/sandbox/${order.payment.provider_order_id}/${outcome}`, { method: "POST" });
      if (outcome === "success") router.push("/library"); else setMsg("Sandbox payment failed — no access was granted."); }
    catch (e) { setMsg((e as Error).message); }
  };
  if (order) return (
    <div className="max-w-xl mx-auto card p-6"><h1 className="text-2xl font-bold">Order {order.number}</h1>
      <p className="mt-2">Total: <b>{money(order.total_minor, order.currency)}</b>{order.tax_minor > 0 && <span className="text-sm text-ink/85"> (includes tax {money(order.tax_minor, order.currency)})</span>}</p>
      {order.status === "paid" ? <button className="btn mt-4" onClick={() => router.push("/library")}>Go to library</button> :
        order.payment?.provider === "sandbox" ? <div className="mt-4 flex flex-col gap-2"><p className="rounded-lg bg-[#fff4d6] p-3 text-sm">Sandbox mode — no real money is charged. Live payments are disabled until provider and legal approvals are complete.</p>
          <button className="btn" onClick={() => sandboxPay("success")}>Complete sandbox payment</button><button className="btn btn-ghost" onClick={() => sandboxPay("fail")}>Simulate failed payment</button></div>
          : <button className="btn mt-4" onClick={() => openRazorpay(order)}>Pay securely with Razorpay{order.payment?.sandbox ? " (test mode)" : ""}</button>}
      <p role="alert" className="text-bad mt-2">{msg}</p></div>);
  return (
    <div className="max-w-3xl mx-auto"><h1 className="text-2xl font-bold mb-3">{t("your_cart")}</h1>
      <div className="flex gap-2 mb-3">{(info?.currencies ?? ["INR", "USD"]).map((c) => <button key={c} className={`btn ${cur === c ? "" : "btn-ghost"}`} onClick={() => setCur(c)}>{c}</button>)}</div>
      {cart?.items.length === 0 && <p className="card p-6">{t("empty_cart")}</p>}
      <ul className="flex flex-col gap-2">{cart?.items.map((i: any) => <li key={i.product.id} className="card p-3 flex items-center justify-between gap-3">
        <div><b>{i.product.title}</b><div className="text-sm text-ink/80">{i.license_kind} licence</div></div>
        <div className="flex items-center gap-3"><span>{!i.available ? <span className="text-bad">No longer available — remove it to continue</span> : i.amount_minor == null ? `No ${cur} price` : money(i.amount_minor, cur, locale)}</span><button className="underline text-sm" onClick={() => remove(i.product.id)}>{t("remove")}</button></div></li>)}</ul>
      {cart?.items.length > 0 && <div className="card p-4 mt-4 flex flex-col gap-3">
        <div className="flex gap-2"><input className="input" placeholder={t("coupon")} value={coupon} onChange={(e) => setCoupon(e.target.value)} aria-label="Coupon code" /></div>
        <p className="text-lg">{t("subtotal")}: <b>{money(cart.subtotal_minor, cur, locale)}</b></p>
        {info?.tax.enabled && <p className="text-sm text-ink/85">{info.tax.label} is added at checkout.</p>}
        {info?.refund_summary && <p className="text-sm text-ink/85">{info.refund_summary} <a className="underline" href="/legal/refunds">Refund policy</a></p>}
        <button className="btn" disabled={busy || cart.items.some((i: any) => i.amount_minor == null)} onClick={checkout}>{t("checkout")}</button></div>}
      <p role="alert" className="text-bad mt-2">{msg}</p></div>);
}
