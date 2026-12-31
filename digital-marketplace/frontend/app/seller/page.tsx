"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, ApiError, loginUrl, money } from "@/lib/api";

export default function Seller() {
  const router = useRouter();
  const [me, setMe] = useState<any>(undefined);
  const [products, setProducts] = useState<any[]>([]);
  const [an, setAn] = useState<any>(null);
  const [orders, setOrders] = useState<any[]>([]);
  const [cats, setCats] = useState<any[]>([]);
  const [msg, setMsg] = useState("");
  const [reviews, setReviews] = useState<any[]>([]);
  const [p, setP] = useState({ title: "", description: "", category_id: "", inr: "", usd: "" });
  const run = async (fn: () => Promise<unknown>, ok = "Done") => { setMsg(""); try { await fn(); setMsg(ok); await load(); } catch (e) { setMsg((e as Error).message); } };
  const load = async () => {
    try { const m = await api("/api/seller/me"); setMe(m);
      if (m.status === "active" && m.shop) { setProducts(await api("/api/seller/products")); setAn(await api("/api/seller/analytics")); setOrders(await api("/api/seller/orders")); setReviews(await api("/api/seller/reviews")); } }
    catch (e) { if (e instanceof ApiError && e.status === 401) router.push(loginUrl()); else setMe(null); }
  };
  useEffect(() => { load(); api("/api/categories").then(setCats); }, []);
  if (me === undefined) return <p>Loading…</p>;
  if (me === null) return <div className="card p-6 max-w-lg"><h1 className="text-2xl font-bold">Sell on AMW</h1><p className="mt-2 text-ink/85">Create a shop, list digital products, and track earnings. Listings are moderated before going live.</p>
    <form className="mt-4 flex flex-col gap-3" onSubmit={(e) => { e.preventDefault(); run(() => api("/api/seller/register", { method: "POST", body: { legal_name: (e.currentTarget.elements.namedItem("n") as HTMLInputElement).value } })); }}>
      <label className="text-sm font-semibold">Legal name / business name<input name="n" className="input mt-1" required minLength={2} /></label><button className="btn">Register as seller</button></form><p role="alert" className="text-bad mt-2">{msg}</p></div>;
  const addProduct = (e: React.FormEvent) => { e.preventDefault(); run(async () => {
    const prices = [p.inr && { currency: "INR", amount_minor: Math.round(parseFloat(p.inr) * 100) }, p.usd && { currency: "USD", amount_minor: Math.round(parseFloat(p.usd) * 100) }].filter(Boolean);
    await api("/api/seller/products", { method: "POST", body: { title: p.title, description: p.description, category_id: Number(p.category_id) || null, prices } }); setP({ title: "", description: "", category_id: "", inr: "", usd: "" }); }, "Draft created"); };
  const brand = (kind: "logo" | "banner", file?: File | null) => { if (!file) return; const fd = new FormData(); fd.append("file", file); run(() => api(`/api/seller/shop/${kind}`, { method: "POST", form: fd }), `${kind} updated`); };
  const bulk = (file?: File | null) => { if (!file) return; const fd = new FormData(); fd.append("file", file); fd.append("version", "1.0");
    run(async () => { const r = await api("/api/seller/products/bulk", { method: "POST", form: fd }); setMsg(`Bulk upload: ${r.created} created, ${r.results.filter((x: any) => x.status === "error").length} rows failed${r.results.filter((x: any) => x.error).map((x: any) => ` (row ${x.row}: ${x.error})`).join("")}`); }, ""); };
  const upload = (id: number, version: string, file?: File | null) => { if (!file) return; const fd = new FormData(); fd.append("file", file); fd.append("version", version.trim() || "1.0");
    run(async () => { const r = await api(`/api/seller/products/${id}/files`, { method: "POST", form: fd }); return r; }, "File uploaded. A product that was already approved or live goes back to review; existing buyers keep the current version until the new one is published."); };
  return (<div className="flex flex-col gap-6"><h1 className="text-2xl font-bold">Seller dashboard</h1>
    <div className="grid sm:grid-cols-3 gap-3 text-sm">
      <div className="card p-3">Account<b className="block text-lg capitalize">{me.status}</b></div><div className="card p-3">KYC<b className="block text-lg capitalize">{me.kyc_status.replace("_", " ")}</b></div><div className="card p-3">Shop<b className="block text-lg">{me.shop?.name ?? "Not created"}</b></div></div>
    {["not_submitted", "rejected"].includes(me.kyc_status) && <form className="card p-4 grid sm:grid-cols-2 gap-3 max-w-2xl" onSubmit={(e) => { e.preventDefault(); const f = new FormData(e.currentTarget); run(() => api("/api/seller/kyc", { method: "POST", body: Object.fromEntries(f) }), "KYC submitted for review"); }}>
      <h2 className="font-bold sm:col-span-2">Identity details (KYC){me.kyc_status === "rejected" && <span className="text-bad text-sm font-normal"> — not accepted; correct the details and submit again</span>}</h2>
      <label className="text-sm font-semibold">PAN — last 4 characters only<input name="pan_last4" className="input mt-1" required minLength={4} maxLength={4} pattern="[A-Za-z0-9]{4}" autoComplete="off" /></label>
      <label className="text-sm font-semibold">GSTIN (if registered)<input name="gstin" className="input mt-1" maxLength={15} pattern="[A-Za-z0-9]{15}" autoComplete="off" /></label>
      <label className="text-sm font-semibold sm:col-span-2">Business address<input name="address" className="input mt-1" required maxLength={200} autoComplete="street-address" /></label>
      <button className="btn w-fit">Submit KYC details</button></form>}
    {!me.shop && <form className="card p-4 flex gap-2" onSubmit={(e) => { e.preventDefault(); run(() => api("/api/seller/shop", { method: "POST", body: { name: (e.currentTarget.elements.namedItem("s") as HTMLInputElement).value } })); }}><input name="s" className="input" placeholder="Shop name" required /><button className="btn">Create shop</button></form>}
    {me.status !== "active" && <p className="card p-4">Your account is awaiting admin verification before you can list products.</p>}
    {me.status === "active" && me.shop && <>
      {an && <section aria-label="Earnings" className="grid sm:grid-cols-4 gap-3">{Object.entries<any>(an.by_currency).map(([c, v]) => <>
        <div key={c + 1} className="card p-3 text-sm">Gross sales ({c})<b className="block text-lg">{money(v.gross_sales_minor, c)}</b></div>
        <div key={c + 2} className="card p-3 text-sm">Platform commission<b className="block text-lg">{money(v.platform_commission_minor, c)}</b></div>
        <div key={c + 3} className="card p-3 text-sm">Refunds<b className="block text-lg text-bad">{money(v.refunds_minor, c)}</b></div>
        <div key={c + 4} className="card p-3 text-sm">Net earnings<b className="block text-lg text-ok">{money(v.net_earnings_minor, c)}</b></div></>)}
        <div className="card p-3 text-sm">Downloads<b className="block text-lg">{an.downloads}</b></div></section>}
      <form onSubmit={addProduct} className="card p-4 grid sm:grid-cols-2 gap-3"><h2 className="font-bold sm:col-span-2">New product</h2>
        <input className="input" required placeholder="Title" value={p.title} onChange={(e) => setP({ ...p, title: e.target.value })} aria-label="Title" />
        <select className="input" required value={p.category_id} onChange={(e) => setP({ ...p, category_id: e.target.value })} aria-label="Category"><option value="">Category…</option>{cats.map((c) => <option key={c.id} value={c.id}>{c.names.en}</option>)}</select>
        <input className="input" placeholder="Price INR (e.g. 499)" inputMode="decimal" value={p.inr} onChange={(e) => setP({ ...p, inr: e.target.value })} aria-label="Price INR" />
        <input className="input" placeholder="Price USD (e.g. 5.99)" inputMode="decimal" value={p.usd} onChange={(e) => setP({ ...p, usd: e.target.value })} aria-label="Price USD" />
        <textarea className="input py-2 sm:col-span-2" rows={4} placeholder="Description" value={p.description} onChange={(e) => setP({ ...p, description: e.target.value })} aria-label="Description" /><button className="btn sm:col-span-2">Create draft</button></form>
      <section className="card p-4 flex flex-wrap gap-2 items-center"><h2 className="font-bold mr-2">Shop &amp; bulk tools</h2>
        <label className="btn btn-ghost cursor-pointer">Upload logo<input type="file" accept="image/*" className="sr-only" onChange={(e) => brand("logo", e.target.files?.[0])} /></label>
        <label className="btn btn-ghost cursor-pointer">Upload banner<input type="file" accept="image/*" className="sr-only" onChange={(e) => brand("banner", e.target.files?.[0])} /></label>
        <label className="btn btn-ghost cursor-pointer">Bulk upload (ZIP + manifest.csv)<input type="file" accept=".zip" className="sr-only" onChange={(e) => bulk(e.target.files?.[0])} /></label></section>
      <section><h2 className="font-bold mb-2">My products</h2><ul className="flex flex-col gap-2">{products.map((x) => <li key={x.id} className="card p-3 flex flex-wrap items-center justify-between gap-2">
        <div><b>{x.title}</b> <span className="text-xs rounded bg-[#eee8dc] px-2 py-0.5">{x.status}</span></div>
        <div className="flex gap-2 items-center">{!["pending_review", "archived"].includes(x.status) && <><label className="text-sm">Version <input id={`v${x.id}`} className="input !w-20" defaultValue={x.version ?? "1.0"} aria-label={`Version for ${x.title}`} /></label>
            <label className="btn btn-ghost cursor-pointer">Upload file<input type="file" className="sr-only" onChange={(e) => upload(x.id, (document.getElementById(`v${x.id}`) as HTMLInputElement).value, e.target.files?.[0])} /></label></>}
          {["draft", "rejected"].includes(x.status) && <button className="btn" onClick={() => run(() => api(`/api/seller/products/${x.id}/submit`, { method: "POST" }), "Submitted for review")}>Submit for review</button>}</div></li>)}</ul></section>
      <section><h2 className="font-bold mb-2">Orders</h2>{orders.length === 0 ? <p className="text-ink/80">No sales yet.</p> : <div className="overflow-x-auto"><table className="w-full text-sm card"><thead><tr className="text-left"><th className="p-2">Order</th><th>Product</th><th>Net</th><th>Commission</th><th>Your share</th><th>Status</th></tr></thead>
        <tbody>{orders.map((o, i) => <tr key={i} className="border-t"><td className="p-2">{o.order_number}</td><td>{o.product}</td><td>{money(o.net_minor, o.currency)}</td><td>{money(o.commission_minor, o.currency)}</td><td>{money(o.seller_net_minor, o.currency)}</td><td>{o.status}</td></tr>)}</tbody></table></div>}</section></>}
    {me.status === "active" && reviews.length > 0 && <section><h2 className="font-bold mb-2">Reviews</h2><ul className="flex flex-col gap-2">{reviews.map((r) => <li key={r.id} className="card p-3 text-sm">★ {r.rating} — {r.body || "(no text)"}
      {r.seller_reply ? <p className="mt-1 text-ink/85">Your reply: {r.seller_reply}</p> : <button className="underline ml-2" onClick={() => { const t = prompt("Reply"); if (t) run(() => api(`/api/seller/reviews/${r.id}/reply`, { method: "POST", body: { reply: t } }), "Reply saved"); }}>Reply</button>}</li>)}</ul></section>}
    <p role="status" className="text-sm">{msg}</p></div>);
}
