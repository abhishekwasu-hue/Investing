"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, ApiError, money } from "@/lib/api";
import { useLang } from "@/components/LangProvider";

export default function Cart() {
  const [cur, setCur] = useState("INR");
  const [cart, setCart] = useState<any>(null);
  const [coupon, setCoupon] = useState("");
  const [order, setOrder] = useState<any>(null);
  const [msg, setMsg] = useState("");
  const router = useRouter();
  const { t, locale } = useLang();
  const load = () => api(`/api/cart?currency=${cur}`).then(setCart).catch((e) => { if (e instanceof ApiError && e.status === 401) router.push("/login"); else setMsg(e.message); });
  useEffect(() => { load(); }, [cur]);
  const remove = async (id: number) => { await api(`/api/cart/${id}`, { method: "DELETE" }); load(); };
  const checkout = async () => {
    setMsg("");
    try { setOrder(await api("/api/checkout", { method: "POST", body: { currency: cur, coupon_code: coupon || null }, headers: { "Idempotency-Key": crypto.randomUUID() } })); }
    catch (e) { setMsg((e as Error).message); }
  };
  const sandboxPay = async (outcome: string) => {
    try { await api(`/api/payments/sandbox/${order.payment.provider_order_id}/${outcome}`, { method: "POST" });
      if (outcome === "success") router.push("/library"); else setMsg("Sandbox payment failed — no access was granted."); }
    catch (e) { setMsg((e as Error).message); }
  };
  if (order) return (
    <div className="max-w-xl mx-auto card p-6"><h1 className="text-2xl font-bold">Order {order.number}</h1>
      <p className="mt-2">Total: <b>{money(order.total_minor, order.currency)}</b></p>
      {order.status === "paid" ? <button className="btn mt-4" onClick={() => router.push("/library")}>Go to library</button> :
        order.payment?.sandbox ? <div className="mt-4 flex flex-col gap-2"><p className="rounded-lg bg-[#fff4d6] p-3 text-sm">Sandbox mode — no real money is charged. Live payments are disabled until provider and legal approvals are complete.</p>
          <button className="btn" onClick={() => sandboxPay("success")}>Complete sandbox payment</button><button className="btn btn-ghost" onClick={() => sandboxPay("fail")}>Simulate failed payment</button></div>
          : <p className="mt-4">Redirecting to payment provider…</p>}
      <p role="alert" className="text-bad mt-2">{msg}</p></div>);
  return (
    <div className="max-w-3xl mx-auto"><h1 className="text-2xl font-bold mb-3">{t("your_cart")}</h1>
      <div className="flex gap-2 mb-3">{["INR", "USD"].map((c) => <button key={c} className={`btn ${cur === c ? "" : "btn-ghost"}`} onClick={() => setCur(c)}>{c}</button>)}</div>
      {cart?.items.length === 0 && <p className="card p-6">{t("empty_cart")}</p>}
      <ul className="flex flex-col gap-2">{cart?.items.map((i: any) => <li key={i.product.id} className="card p-3 flex items-center justify-between gap-3">
        <div><b>{i.product.title}</b><div className="text-sm text-ink/60">{i.license_kind} licence</div></div>
        <div className="flex items-center gap-3"><span>{i.amount_minor == null ? `No ${cur} price` : money(i.amount_minor, cur)}</span><button className="underline text-sm" onClick={() => remove(i.product.id)}>{t("remove")}</button></div></li>)}</ul>
      {cart?.items.length > 0 && <div className="card p-4 mt-4 flex flex-col gap-3">
        <div className="flex gap-2"><input className="input" placeholder={t("coupon")} value={coupon} onChange={(e) => setCoupon(e.target.value)} aria-label="Coupon code" /></div>
        <p className="text-lg">{t("subtotal")}: <b>{money(cart.subtotal_minor, cur, locale)}</b></p>
        <button className="btn" onClick={checkout}>{t("checkout")}</button></div>}
      <p role="alert" className="text-bad mt-2">{msg}</p></div>);
}
