"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, ApiError, loginUrl, money } from "@/lib/api";
import { Badge, Field, Pick, Skeleton, Stat, useFeedback } from "@/components/ui";

export default function Seller() {
  const router = useRouter();
  const [me, setMe] = useState<any>(undefined);
  const [products, setProducts] = useState<any[]>([]);
  const [an, setAn] = useState<any>(null);
  const [orders, setOrders] = useState<any[]>([]);
  const [cats, setCats] = useState<any[]>([]);
  const { toast, ask } = useFeedback();
  const [reviews, setReviews] = useState<any[]>([]);
  const [p, setP] = useState({ title: "", description: "", category_id: "", inr: "", usd: "" });
  const run = async (fn: () => Promise<unknown>, ok = "Done") => { try { await fn(); await load(); if (ok) toast(ok); } catch (e) { toast((e as Error).message, "bad"); } };
  const load = async () => {
    try { const m = await api("/api/seller/me"); setMe(m);
      if (m.status === "active" && m.shop) { setProducts(await api("/api/seller/products")); setAn(await api("/api/seller/analytics")); setOrders(await api("/api/seller/orders")); setReviews(await api("/api/seller/reviews")); } }
    catch (e) { if (e instanceof ApiError && e.status === 401) router.push(loginUrl()); else setMe(null); }
  };
  useEffect(() => { load(); api("/api/categories").then(setCats).catch(() => {}); }, []);
  if (me === undefined) return <Skeleton />;
  if (me === null) return <div className="card p-6 max-w-lg"><h1 className="text-2xl font-bold">Sell on AMW</h1><p className="mt-2 text-ink/85">Create a shop, list digital products, and track earnings. Listings are moderated before going live.</p>
    <form className="mt-4 flex flex-col gap-3" onSubmit={(e) => { e.preventDefault(); const legal_name = (e.currentTarget.elements.namedItem("n") as HTMLInputElement).value; run(() => api("/api/seller/register", { method: "POST", body: { legal_name } }), "Registered. Next: identity details"); }}>
      <label className="text-sm font-semibold">Legal name / business name<input name="n" className="input mt-1" required minLength={2} /></label><button className="btn">Register as seller</button></form></div>;
  const addProduct = (e: React.FormEvent) => { e.preventDefault(); run(async () => {
    const prices = [p.inr && { currency: "INR", amount_minor: Math.round(parseFloat(p.inr) * 100) }, p.usd && { currency: "USD", amount_minor: Math.round(parseFloat(p.usd) * 100) }].filter(Boolean);
    await api("/api/seller/products", { method: "POST", body: { title: p.title, description: p.description, category_id: Number(p.category_id) || null, prices } }); setP({ title: "", description: "", category_id: "", inr: "", usd: "" }); }, "Draft created"); };
  const brand = (kind: "logo" | "banner", file?: File | null) => { if (!file) return; const fd = new FormData(); fd.append("file", file); run(() => api(`/api/seller/shop/${kind}`, { method: "POST", form: fd }), `${kind} updated`); };
  const bulk = (file?: File | null) => { if (!file) return; const fd = new FormData(); fd.append("file", file); fd.append("version", "1.0");
    run(async () => { const r = await api("/api/seller/products/bulk", { method: "POST", form: fd }); const bad = r.results.filter((x: any) => x.status === "error").length; toast(`Bulk upload: ${r.created} created, ${bad} rows failed${r.results.filter((x: any) => x.error).map((x: any) => ` (row ${x.row}: ${x.error})`).join("")}`, bad ? "bad" : "ok"); }, ""); };
  const upload = (id: number, version: string, file?: File | null) => { if (!file) return; const fd = new FormData(); fd.append("file", file); fd.append("version", version.trim() || "1.0");
    run(async () => { const r = await api(`/api/seller/products/${id}/files`, { method: "POST", form: fd }); return r; }, "File uploaded. A product that was already approved or live goes back to review; existing buyers keep the current version until the new one is published."); };
  return (<div className="flex flex-col gap-6"><h1 className="text-2xl font-bold">Seller dashboard</h1>
    <div className="stats sm:grid-cols-3"><Stat label="Account" value={<Badge s={me.status} />} /><Stat label="Identity (KYC)" value={<Badge s={me.kyc_status} />} /><Stat label="Shop" value={me.shop?.name ?? "Not created"} /></div>
    {me.status !== "active" && <p className="card p-4 bg-[#fff4d6]">{me.kyc_status === "not_submitted" ? "Next: send your identity details below. " : ""}Your account is awaiting admin verification before you can list products.</p>}
    {["not_submitted", "rejected"].includes(me.kyc_status) && <form className="card p-4 grid sm:grid-cols-2 gap-3 max-w-2xl" onSubmit={(e) => { e.preventDefault(); const f = new FormData(e.currentTarget); run(() => api("/api/seller/kyc", { method: "POST", body: Object.fromEntries(f) }), "KYC submitted for review"); }}>
      <h2 className="font-bold sm:col-span-2">Identity details (KYC){me.kyc_status === "rejected" && <span className="text-bad text-sm font-normal"> — not accepted; correct the details and submit again</span>}</h2>
      <label className="text-sm font-semibold">PAN — last 4 characters only<input name="pan_last4" className="input mt-1" required minLength={4} maxLength={4} pattern="[A-Za-z0-9]{4}" autoComplete="off" /></label>
      <label className="text-sm font-semibold">GSTIN (if registered)<input name="gstin" className="input mt-1" maxLength={15} pattern="[A-Za-z0-9]{15}" autoComplete="off" /></label>
      <label className="text-sm font-semibold sm:col-span-2">Business address<input name="address" className="input mt-1" required maxLength={200} autoComplete="street-address" /></label>
      <button className="btn w-fit">Submit KYC details</button></form>}
    {!me.shop && <form className="card p-4 flex gap-2 items-end max-w-2xl" onSubmit={(e) => { e.preventDefault(); const name = (e.currentTarget.elements.namedItem("s") as HTMLInputElement).value; run(() => api("/api/seller/shop", { method: "POST", body: { name } }), "Shop created"); }}><Field label="Shop name" name="s" className="grow" required /><button className="btn">Create shop</button></form>}
    {me.status === "active" && me.shop && <>
      {an && <section aria-label="Earnings" className="flex flex-col gap-2">{Object.entries<any>(an.by_currency).map(([c, v]) => <div key={c} className="stats lg:grid-cols-4"><Stat label={`Net earnings (${c})`} value={money(v.net_earnings_minor, c)} tone="ok" /><Stat label="Gross sales" value={money(v.gross_sales_minor, c)} /><Stat label="Platform commission" value={money(v.platform_commission_minor, c)} /><Stat label="Refunds" value={money(v.refunds_minor, c)} tone={v.refunds_minor ? "bad" : undefined} /></div>)}
        <p className="text-sm text-ink/85">Downloads: <b>{an.downloads}</b></p></section>}
      <details className="card p-4" open={products.length === 0}><summary><h2 className="font-bold inline">New product</h2></summary><form onSubmit={addProduct} className="mt-3 grid sm:grid-cols-2 gap-3">
        <Field label="Title" required value={p.title} onChange={(e) => setP({ ...p, title: e.target.value })} />
        <Pick label="Category" required value={p.category_id} onChange={(e) => setP({ ...p, category_id: e.target.value })}><option value="">Choose…</option>{cats.map((c) => <option key={c.id} value={c.id}>{c.names.en}</option>)}</Pick>
        <Field label="Price INR" placeholder="499" inputMode="decimal" value={p.inr} onChange={(e) => setP({ ...p, inr: e.target.value })} />
        <Field label="Price USD" placeholder="5.99" inputMode="decimal" value={p.usd} onChange={(e) => setP({ ...p, usd: e.target.value })} />
        <label className="text-sm font-semibold sm:col-span-2">Description<textarea className="input py-2 mt-1" rows={4} value={p.description} onChange={(e) => setP({ ...p, description: e.target.value })} /></label><button className="btn sm:col-span-2">Create draft</button></form></details>
      <section className="card p-4 flex flex-wrap gap-2 items-center"><h2 className="font-bold w-full">Shop &amp; bulk tools</h2>
        <label className="btn btn-ghost cursor-pointer">Upload logo<input type="file" accept="image/*" className="sr-only" onChange={(e) => brand("logo", e.target.files?.[0])} /></label>
        <label className="btn btn-ghost cursor-pointer">Upload banner<input type="file" accept="image/*" className="sr-only" onChange={(e) => brand("banner", e.target.files?.[0])} /></label>
        <label className="btn btn-ghost cursor-pointer">Bulk upload (ZIP + manifest.csv)<input type="file" accept=".zip" className="sr-only" onChange={(e) => bulk(e.target.files?.[0])} /></label></section>
      <section><h2 className="font-bold mb-2">My products</h2><ul className="flex flex-col gap-2">{products.length === 0 && <li className="card p-4 text-ink/85">No products yet. Create the first one above.</li>}{products.map((x) => <li key={x.id} className="card p-3 flex flex-wrap items-center justify-between gap-2">
        <div className="min-w-0"><b>{x.title}</b> <Badge s={x.status} />{x.rejection_reason && <p className="mt-1 rounded-lg bg-[#fde2e2] text-[#8f1616] p-2 text-sm">Why it was rejected: {x.rejection_reason}</p>}</div>
        <div className="flex flex-wrap gap-2 items-center">{!["pending_review", "archived"].includes(x.status) && <><label className="text-sm">Version <input id={`v${x.id}`} className="input !w-20" defaultValue={x.version ?? "1.0"} aria-label={`Version for ${x.title}`} /></label>
            <label className="btn btn-ghost cursor-pointer">Upload file<input type="file" className="sr-only" onChange={(e) => upload(x.id, (document.getElementById(`v${x.id}`) as HTMLInputElement).value, e.target.files?.[0])} /></label></>}
          {["draft", "rejected"].includes(x.status) && <button className="btn" onClick={() => run(() => api(`/api/seller/products/${x.id}/submit`, { method: "POST" }), "Submitted for review")}>Submit for review</button>}</div></li>)}</ul></section>
      <section><h2 className="font-bold mb-2">Orders</h2>{orders.length === 0 ? <p className="text-ink/80">No sales yet.</p> : <ul className="card divide-y text-sm">{orders.map((o, i) => <li key={i} className="p-3 flex items-start justify-between gap-3"><div className="min-w-0"><b>{o.product}</b><p className="text-ink/80">{o.order_number} · {new Date(o.created_at).toLocaleDateString()}</p><Badge s={o.status} /></div><div className="text-end whitespace-nowrap">{o.refunded_minor >= o.net_minor && o.net_minor > 0 ? <s className="block text-base text-ink/80">{money(o.seller_net_minor, o.currency)}</s> : <b className="block text-base text-ok">{money(o.seller_net_minor, o.currency)}</b>}{o.refunded_minor > 0 && <span className="block text-xs text-bad">refunded {money(o.refunded_minor, o.currency)}</span>}<span className="text-xs text-ink/80">sale {money(o.net_minor, o.currency)}<br />commission {money(o.commission_minor, o.currency)}</span></div></li>)}</ul>}</section></>}
    {me.status === "active" && reviews.length > 0 && <section><h2 className="font-bold mb-2">Reviews</h2><ul className="flex flex-col gap-2">{reviews.map((r) => <li key={r.id} className="card p-3 text-sm"><b>{r.product}</b> · ★ {r.rating}<p>{r.body || "(no text)"}</p>
      {r.seller_reply ? <p className="mt-1 text-ink/85">Your reply: {r.seller_reply}</p> : <button className="btn btn-sm btn-ghost mt-2" onClick={async () => { const t = await ask({ title: "Reply to this review", text: r.body, input: { label: "Your reply (everyone can read it)", required: true }, confirm: "Post reply" }); if (t) run(() => api(`/api/seller/reviews/${r.id}/reply`, { method: "POST", body: { reply: t } }), "Reply saved"); }}>Reply</button>}</li>)}</ul></section>}</div>);
}
