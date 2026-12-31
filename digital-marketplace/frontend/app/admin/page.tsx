"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, ApiError, loginUrl, money } from "@/lib/api";
import { DICT, LANGS } from "@/lib/i18n";
import { BusinessTab, LedgerTab, PriceEditor, ReviewsPanel, SystemTab } from "./panels";

const TABS = ["Overview", "Products", "Orders", "Business", "Moderation", "Sellers", "Commission", "Categories", "Homepage", "Coupons", "Support", "System", "Ledger", "Audit"] as const;

export default function Admin() {
  const router = useRouter();
  const [tab, setTab] = useState<(typeof TABS)[number]>("Overview");
  const [raw, setRaw] = useState<{ tab: string; data: any } | null>(null);
  const d = raw && raw.tab === tab ? raw.data : null; // never render another tab's data
  const [mfa, setMfa] = useState<{ secret?: string; need?: boolean }>({});
  const [msg, setMsg] = useState("");
  const [denied, setDenied] = useState(false);
  const [otp, setOtp] = useState("");
  const [openPrice, setOpenPrice] = useState<number | null>(null);
  const load = async () => {
    setMsg("");
    const t = tab; const setD = (data: any) => setRaw({ tab: t, data });
    try {
      if (tab === "Overview") setD(await api("/api/admin/overview"));
      if (tab === "Moderation") setD(await api("/api/admin/products?status=pending_review").then(async (a) => [...a, ...(await api("/api/admin/products?status=approved")), ...(await api("/api/admin/products?status=draft"))]));
      if (tab === "Products") { const [p, c] = await Promise.all([api("/api/admin/products-governance"), api("/api/admin/categories")]); setD({ products: p, cats: c }); }
      if (tab === "Business") setD(await api("/api/admin/business-config"));
      if (tab === "Orders") setD(await api("/api/admin/orders"));
      if (tab === "Sellers") setD(await api("/api/admin/sellers"));
      if (tab === "Commission") setD(await api("/api/admin/commission-rules"));
      if (tab === "Categories") setD(await api("/api/admin/categories"));
      if (tab === "Coupons") setD(await api("/api/admin/coupons"));
      if (tab === "Support") { const [t, c, r] = await Promise.all([api("/api/admin/tickets"), api("/api/admin/copyright-complaints"), api("/api/admin/reviews").catch(() => null)]); setD({ tickets: t, complaints: c, reviews: r }); }
      if (tab === "System") { const [h, u, j, sc, q] = await Promise.all([api("/api/admin/health"), api("/api/admin/users").catch(() => null), api("/api/admin/ai/jobs").catch(() => []), api("/api/admin/scanner/status"), api("/api/admin/quarantine")]); setD({ health: h, users: u, jobs: j, scanner: sc, quarantine: q }); }
      if (tab === "Homepage") setD(await api("/api/home-content"));
      if (tab === "Ledger") setD(await api("/api/admin/ledger/reconciliation"));
      if (tab === "Audit") setD(await api("/api/admin/audit-logs"));
    } catch (e) {
      if (e instanceof ApiError && e.status === 401) router.push(loginUrl());
      else if (e instanceof ApiError && e.message.includes("MFA")) setMfa({ need: true });
      else if (e instanceof ApiError && e.status === 403) setDenied(true);
      else setMsg((e as Error).message);
    }
  };
  useEffect(() => { load(); }, [tab]);
  const act = async (path: string, body?: unknown) => { try { await api(path, { method: "POST", body }); await load(); } catch (e) { setMsg((e as Error).message); } };
  if (denied) return <div className="card p-6 max-w-md"><h1 className="text-xl font-bold">No access</h1><p className="mt-2 text-sm">This area is for staff accounts only. <a className="underline" href="/">Back to the shop</a></p></div>;
  if (mfa.need) return (<div className="card p-6 max-w-md"><h1 className="text-xl font-bold">Multi-factor authentication required</h1><p className="text-sm mt-2">Privileged accounts must use an authenticator app.</p>
    {!mfa.secret ? <button className="btn mt-3" onClick={async () => setMfa({ need: true, secret: (await api("/api/auth/mfa/setup", { method: "POST" })).secret })}>Set up MFA</button> :
      <div className="mt-3 flex flex-col gap-2"><p className="text-sm">Add this key to your authenticator app: <code className="break-all">{mfa.secret}</code></p><input className="input" placeholder="6-digit code" value={otp} onChange={(e) => setOtp(e.target.value)} />
        <button className="btn" onClick={async () => { try { await api("/api/auth/mfa/confirm", { method: "POST", body: { otp } }); window.location.href = "/login"; } catch (e) { setMsg((e as Error).message); } }}>Confirm &amp; re-login</button></div>}
    <p role="alert" className="text-bad mt-2">{msg}</p></div>);
  return (<div><h1 className="text-2xl font-bold mb-3">Admin control centre</h1>
    <div role="tablist" className="flex gap-2 overflow-x-auto mb-4">{TABS.map((t) => <button key={t} role="tab" aria-selected={tab === t} className={`btn ${tab === t ? "" : "btn-ghost"}`} onClick={() => setTab(t)}>{t}</button>)}</div>
    <p role="alert" className="text-bad">{msg}</p>
    {tab === "Overview" && d && <div className="flex flex-col gap-4"><div className="grid sm:grid-cols-4 gap-3 text-sm">
      <div className="card p-3">Customers<b className="block text-lg">{d.customers}</b></div><div className="card p-3">Sellers<b className="block text-lg">{d.sellers}</b></div>
      <div className="card p-3">Orders<b className="block text-lg">{Object.values<number>(d.orders_by_status).reduce((a, b) => a + b, 0)}</b></div><div className="card p-3">Products<b className="block text-lg">{Object.values<number>(d.products_by_status).reduce((a, b) => a + b, 0)}</b></div></div>
      {Object.keys(d.by_currency).length === 0 && <p className="card p-4 text-ink/85">No transactions yet. Financial figures are computed from real ledger entries only.</p>}
      {Object.entries<any>(d.by_currency).map(([c, v]) => <div key={c} className="grid sm:grid-cols-5 gap-3 text-sm">
        {[["GMV", v.gmv_minor], ["Platform commission", v.platform_commission_minor], ["Direct revenue", v.direct_revenue_minor], ["Refunds", v.refunds_minor], ["Owed to sellers", v.seller_payable_unsettled_minor]].map(([k, n]) => <div key={k as string} className="card p-3">{k} ({c})<b className="block text-lg">{money(n as number, c)}</b></div>)}</div>)}</div>}
    {tab === "Products" && d && <div className="flex flex-col gap-4">
      <form className="card p-4 grid sm:grid-cols-2 gap-2" onSubmit={async (e) => { e.preventDefault(); const f = new FormData(e.currentTarget);
        const prices = [["INR", "inr"], ["USD", "usd"]].filter(([, k]) => f.get(k)).map(([cur, k]) => ({ currency: cur, amount_minor: Math.round(parseFloat(String(f.get(k))) * 100) }));
        try { const p = await api("/api/admin/products", { method: "POST", body: { title: f.get("title"), author: f.get("author") || "", description: f.get("description") || "", category_id: Number(f.get("cat")) || null, language: f.get("lang") || "en", prices } });
          const file = (f.get("file") as File); if (file && file.size) { const fd = new FormData(); fd.append("file", file); fd.append("version", "1.0"); await api(`/api/admin/products/${p.id}/files`, { method: "POST", form: fd }); }
          const cover = (f.get("cover") as File); if (cover && cover.size) { const fd = new FormData(); fd.append("file", cover); await api(`/api/admin/products/${p.id}/cover`, { method: "POST", form: fd }); }
          (e.target as HTMLFormElement).reset(); await load(); setMsg("Draft created — submit it for review, approve, then publish."); } catch (x) { setMsg((x as Error).message); } }}>
        <h2 className="font-bold sm:col-span-2">New first-party product (draft)</h2>
        <input name="title" className="input" placeholder="Title" required aria-label="Product title" /><input name="author" className="input" placeholder="Author" aria-label="Author" />
        <select name="cat" className="input" required aria-label="Product category"><option value="">Category…</option>{d.cats.map((c: any) => <option key={c.id} value={c.id}>{c.names.en}</option>)}</select>
        <select name="lang" className="input" aria-label="Product language">{LANGS.map((l) => <option key={l.code} value={l.code}>{l.label}</option>)}</select>
        <input name="inr" className="input" placeholder="Price INR (e.g. 499)" inputMode="decimal" aria-label="Price INR" /><input name="usd" className="input" placeholder="Price USD (e.g. 5.99)" inputMode="decimal" aria-label="Price USD" />
        <textarea name="description" className="input py-2 sm:col-span-2" rows={4} placeholder="Description" aria-label="Description" />
        <label className="text-sm">Product file<input name="file" type="file" className="input py-2" aria-label="Product file" /></label><label className="text-sm">Cover image<input name="cover" type="file" accept="image/*" className="input py-2" aria-label="Cover image" /></label>
        <button className="btn sm:col-span-2">Create draft</button></form>
      <ul className="flex flex-col gap-2">{d.products.map((x: any) => <li key={x.id} className="card p-3"><div className="flex flex-wrap justify-between items-center gap-2"><span><b>{x.title}</b> <span className="text-xs rounded bg-[#eee8dc] px-2 py-0.5">{x.status}</span>{x.kind === "bundle" && <span className="text-xs rounded bg-[#e3ecff] px-2 py-0.5 ml-1">bundle</span>}{x.factory_product_id && <span className="text-xs text-ink/80 ml-2">factory {x.factory_product_id} v{x.version}</span>}{x.files_not_clean > 0 && <span className="text-xs rounded bg-[#fde2e2] px-2 py-0.5 ml-1">{x.files_not_clean} file(s) not scanned clean</span>}</span>
        <span className="flex gap-2"><button className="btn btn-ghost" onClick={() => setOpenPrice(openPrice === x.id ? null : x.id)} aria-expanded={openPrice === x.id}>Prices</button>
          {x.blockers.length > 0 && <button className="btn btn-ghost" onClick={() => confirm(`Clear ALL ${x.blockers.length} publication blockers for “${x.title}”? This is the owner's approval decision and is audited.`) && act(`/api/admin/products/${x.id}/blockers/clear`, { clear: x.blockers })}>Clear blockers (owner)</button>}
          {x.status === "published" && <button className="btn btn-ghost" onClick={() => act(`/api/admin/products/${x.id}/featured`, { featured: !x.is_featured })}>{x.is_featured ? "Unfeature" : "Feature"}</button>}
          {x.status === "published" && <button className="btn btn-ghost" onClick={() => confirm(`Take “${x.title}” off sale? Buyers keep their downloads.`) && act(`/api/admin/products/${x.id}/archive`)}>Archive</button>}</span></div>
        {x.blockers.length > 0 && <details className="mt-2 text-sm"><summary className="cursor-pointer">Publication blocked by {x.blockers.length} item(s)</summary><ul className="list-disc ml-5 mt-1">{x.blockers.map((b: string) => <li key={b}>{b}</li>)}</ul></details>}
        {openPrice === x.id && <PriceEditor p={x} onDone={() => { setOpenPrice(null); load(); }} say={setMsg} />}</li>)}</ul></div>}
    {tab === "Orders" && d && <div className="overflow-x-auto"><table className="w-full text-sm card"><thead><tr className="text-left"><th className="p-2">Order</th><th>Status</th><th>Total</th><th></th></tr></thead><tbody>
      {d.length === 0 && <tr><td className="p-3" colSpan={4}>No orders yet.</td></tr>}
      {d.map((o: any) => <tr key={o.number} className="border-t"><td className="p-2">{o.number}</td><td>{o.status}</td><td>{money(o.total_minor, o.currency)}</td>
        <td>{["paid", "partially_refunded"].includes(o.status) && <button className="underline" onClick={() => { const r = prompt("Refund reason (full refund)"); if (r !== null) act(`/api/admin/orders/${o.number}/refund`, { reason: r }); }}>Refund</button>}</td></tr>)}</tbody></table></div>}
    {tab === "Moderation" && d && <ul className="flex flex-col gap-2">{d.length === 0 && <li className="card p-4">Nothing awaiting action.</li>}{d.map((x: any) => <li key={x.id} className="card p-3 flex flex-wrap justify-between items-center gap-2"><div><b>{x.title}</b> <span className="text-xs rounded bg-[#eee8dc] px-2 py-0.5">{x.status}</span><div className="text-xs text-ink/80">{x.source ?? ""} {x.shop?.name ?? "first-party"}</div></div>
      <div className="flex gap-2">{x.status === "pending_review" && <><button className="btn" onClick={() => act(`/api/admin/products/${x.id}/approve`)}>Approve</button><button className="btn btn-ghost" onClick={() => { const r = prompt("Reason (the seller sees this)"); if (r?.trim()) act(`/api/admin/products/${x.id}/reject`, { reason: r.trim() }); }}>Reject</button></>}
        {x.status === "approved" && <button className="btn" onClick={() => confirm(`Publish “${x.title}” to the public store?`) && act(`/api/admin/products/${x.id}/publish`)}>Publish</button>}
        {x.status === "draft" && <button className="btn btn-ghost" onClick={() => act(`/api/admin/products/${x.id}/submit`)}>Submit for review</button>}</div></li>)}</ul>}
    {tab === "Sellers" && d && <ul className="flex flex-col gap-2">{d.length === 0 && <li className="card p-4">No sellers yet.</li>}{d.map((s: any) => <li key={s.id} className="card p-3 flex flex-wrap justify-between gap-2"><span><b>{s.legal_name}</b> · {s.status} · KYC {s.kyc_status}{s.kyc_data && <span className="block text-sm text-ink/85">{Object.entries(s.kyc_data).map(([k, v]) => `${k.replace(/_/g, " ")}: ${v}`).join(" · ")}</span>}</span><span className="flex gap-2"><button className="btn" disabled={!["submitted", "verified"].includes(s.kyc_status)} title={s.kyc_status === "not_submitted" ? "Waiting for the seller's identity details" : undefined} onClick={() => act(`/api/admin/sellers/${s.id}/decision`, { decision: "approve" })}>Verify &amp; activate</button>{s.status === "pending" && <button className="btn btn-ghost" onClick={() => confirm(`Reject the application of ${s.legal_name}?`) && act(`/api/admin/sellers/${s.id}/decision`, { decision: "reject" })}>Reject</button>}
          {s.status === "active" && <button className="btn btn-ghost" onClick={() => confirm(`Suspend ${s.legal_name}? All their products leave the store at once; buyers keep their downloads.`) && act(`/api/admin/sellers/${s.id}/decision`, { decision: "suspend" })}>Suspend</button>}</span></li>)}</ul>}
    {tab === "Commission" && d && <div className="flex flex-col gap-2"><p className="card p-3 text-sm bg-[#fff4d6]">Commission terms are inactive until approved by the owner role. No default rate is applied.</p>{d.map((r: any) => <div key={r.id} className="card p-3 flex justify-between"><span>{r.scope} · {(r.rate_bps / 100).toFixed(2)}%</span><span>{r.approved ? "Approved" : <button className="btn" onClick={() => act(`/api/admin/commission-rules/${r.id}/approve`)}>Approve (owner)</button>}</span></div>)}
      <form className="card p-3 flex flex-wrap gap-2 items-end" onSubmit={async (e) => { e.preventDefault(); const f = new FormData(e.currentTarget); await act("/api/admin/commission-rules", { scope: f.get("scope"), rate_bps: Math.round(parseFloat(String(f.get("pct"))) * 100) }); (e.target as HTMLFormElement).reset(); }}>
        <label className="text-sm">Applies to<select name="scope" className="input" aria-label="Rule scope"><option value="global">Marketplace commission (all seller sales)</option><option value="affiliate">Affiliate commission (referred orders)</option></select></label>
        <label className="text-sm">Rate %<input name="pct" className="input !w-28" required inputMode="decimal" aria-label="Rate percent" /></label><button className="btn">Propose (inactive until approved)</button></form></div>}
    {tab === "Categories" && d && <div className="flex flex-col gap-3">
      <form className="card p-4 grid sm:grid-cols-4 gap-2" onSubmit={async (e) => { e.preventDefault(); const f = new FormData(e.currentTarget);
        try { await api("/api/admin/categories", { method: "POST", body: { slug: f.get("slug"), names: { en: f.get("en"), hi: f.get("hi") || undefined, mr: f.get("mr") || undefined },
          parent_id: f.get("parent") ? Number(f.get("parent")) : null, supported_formats: String(f.get("fmts") || "").split(",").map((x) => x.trim()).filter(Boolean) } }); (e.target as HTMLFormElement).reset(); await load(); } catch (x) { setMsg((x as Error).message); } }}>
        <input name="slug" className="input" placeholder="slug" required aria-label="Slug" /><input name="en" className="input" placeholder="English name" required aria-label="English name" />
        <input name="hi" className="input" placeholder="हिन्दी नाव" aria-label="Hindi name" /><input name="mr" className="input" placeholder="मराठी नाव" aria-label="Marathi name" />
        <select name="parent" className="input" aria-label="Parent"><option value="">No parent (top level)</option>{d.map((c: any) => <option key={c.id} value={c.id}>{c.names.en}</option>)}</select>
        <input name="fmts" className="input sm:col-span-2" placeholder="formats e.g. pdf, epub" aria-label="Formats" /><button className="btn">Add category</button></form>
      <ul className="grid sm:grid-cols-2 gap-2">{d.map((c: any) => <li key={c.id} className="card p-3 text-sm"><b>{c.names.en}</b> <span className="text-ink/80">{c.slug}{c.parent_id ? " · sub" : ""}</span><div className="text-ink/80">{c.supported_formats.join(", ") || "any format"} · {c.attributes.length} attributes</div></li>)}</ul></div>}
    {tab === "Homepage" && d && <form className="card p-4 flex flex-col gap-3 max-w-xl" onSubmit={async (e) => { e.preventDefault(); const f = new FormData(e.currentTarget); const hero: any = {};
      Object.assign(hero, d.hero ?? {});  // keep wording saved for other languages
      for (const l of ["en", "hi", "mr"]) { delete hero[l]; const v = { kicker: f.get(l + "_k"), title: f.get(l + "_t"), sub: f.get(l + "_s") }; if (v.kicker || v.title || v.sub) hero[l] = Object.fromEntries(Object.entries(v).filter(([, x]) => x)); }
      try { await api("/api/admin/settings/home", { method: "PUT", body: { hero } }); setMsg("Homepage saved"); } catch (x) { setMsg((x as Error).message); } }}>
      <p className="text-sm text-ink/85">The grey text is the built-in wording that visitors see now; type only what you want to replace. Featured products are set from the product list (feature flag).</p>
      {["en", "hi", "mr"].map((l) => <fieldset key={l} className="flex flex-col gap-2"><legend className="font-semibold uppercase">{l}</legend>
        <input name={l + "_k"} className="input" placeholder={DICT[l as "en"].hero_kicker} defaultValue={d.hero?.[l]?.kicker} aria-label={l + " kicker"} /><input name={l + "_t"} className="input" placeholder={DICT[l as "en"].hero_title} defaultValue={d.hero?.[l]?.title} aria-label={l + " headline"} />
        <input name={l + "_s"} className="input" placeholder={DICT[l as "en"].hero_sub} defaultValue={d.hero?.[l]?.sub} aria-label={l + " sub"} /></fieldset>)}
      <button className="btn">Save homepage</button></form>}
    {tab === "Coupons" && d && <div className="flex flex-col gap-3">
      <form className="card p-4 grid sm:grid-cols-5 gap-2" onSubmit={async (e) => { e.preventDefault(); const f = new FormData(e.currentTarget); const kind = String(f.get("kind"));
        const raw = parseFloat(String(f.get("value"))); try { await api("/api/admin/coupons", { method: "POST", body: { code: f.get("code"), kind, value: kind === "percent" ? Math.round(raw * 100) : Math.round(raw * 100), currency: kind === "fixed" ? f.get("cur") : null, max_uses: f.get("max") ? Number(f.get("max")) : null } }); (e.target as HTMLFormElement).reset(); await load(); setMsg("Coupon created."); } catch (x) { setMsg((x as Error).message); } }}>
        <input name="code" className="input" placeholder="CODE" required aria-label="Coupon code" /><select name="kind" className="input" aria-label="Coupon type"><option value="percent">Percent off</option><option value="fixed">Fixed amount</option></select>
        <input name="value" className="input" placeholder="Value (10 = 10% or 50.00)" required inputMode="decimal" aria-label="Coupon value" /><select name="cur" className="input" aria-label="Currency for fixed coupons"><option>INR</option><option>USD</option></select>
        <input name="max" className="input" placeholder="Max uses (optional)" inputMode="numeric" aria-label="Max uses" /><button className="btn sm:col-span-5">Create coupon</button></form>
      <ul className="flex flex-col gap-2">{d.length === 0 && <li className="card p-4">No coupons yet.</li>}{d.map((c: any) => <li key={c.id} className="card p-3 flex flex-wrap justify-between gap-2"><span><b>{c.code}</b> · {c.kind === "percent" ? `${c.value / 100}%` : money(c.value, c.currency)} · used {c.used}{c.max_uses ? `/${c.max_uses}` : ""}{c.shop_id ? " · seller coupon" : ""}</span>
        <button className="underline" onClick={() => act(`/api/admin/coupons/${c.id}/toggle`)}>{c.active ? "Deactivate" : "Activate"}</button></li>)}</ul></div>}
    {tab === "Support" && d && <div className="flex flex-col gap-4"><section><h2 className="font-bold mb-2">Customer tickets</h2><ul className="flex flex-col gap-2">{d.tickets.length === 0 && <li className="card p-4">No tickets.</li>}
      {d.tickets.map((t: any) => <li key={t.id} className="card p-3"><div className="flex flex-wrap justify-between gap-2"><b>{t.subject}</b><span className="text-xs rounded bg-[#eee8dc] px-2 py-0.5">{t.kind} · {t.status}</span></div><p className="text-sm text-ink/85">{t.email}</p><p className="mt-1 whitespace-pre-line">{t.body}</p>
        <div className="mt-2 flex gap-2">{["in_progress", "resolved"].map((s) => <button key={s} className="btn btn-ghost" onClick={() => act(`/api/admin/tickets/${t.id}/status`, { status: s })}>{s === "resolved" ? "Mark resolved" : "In progress"}</button>)}</div></li>)}</ul></section>
      <section><h2 className="font-bold mb-2">Copyright complaints</h2><ul className="flex flex-col gap-2">{d.complaints.length === 0 && <li className="card p-4">No complaints.</li>}
      {d.complaints.map((c: any) => <li key={c.id} className="card p-3"><b>Product #{c.product_id}</b> · {c.name} · {c.status}<p className="mt-1 whitespace-pre-line">{c.details}</p>{c.status === "open" && <div className="mt-2 flex gap-2"><button className="btn" onClick={() => confirm("Uphold complaint and take the product down?") && act(`/api/admin/copyright-complaints/${c.id}/resolve`, { outcome: "upheld" })}>Uphold (take down)</button><button className="btn btn-ghost" onClick={() => act(`/api/admin/copyright-complaints/${c.id}/resolve`, { outcome: "dismissed" })}>Dismiss</button></div>}</li>)}</ul></section>
      {d.reviews && <ReviewsPanel rows={d.reviews} act={act} />}</div>}
    {tab === "System" && d && <SystemTab d={d} reload={load} say={setMsg} />}
    {tab === "Business" && d && <BusinessTab d={d} reload={load} say={setMsg} />}
    {tab === "Ledger" && d && <LedgerTab d={d} say={setMsg} />}
    {tab === "Audit" && d && <div className="overflow-x-auto"><table className="w-full text-sm card"><tbody>{d.map((a: any) => <tr key={a.id} className="border-t"><td className="p-2">{new Date(a.created_at).toLocaleString()}</td><td>{a.action}</td><td>{a.target}</td><td>user {a.actor_id ?? "—"}</td></tr>)}</tbody></table></div>}
  </div>);
}
