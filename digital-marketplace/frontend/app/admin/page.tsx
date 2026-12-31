"use client";
import { Suspense, useEffect, useRef, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { api, ApiError, loginUrl, money } from "@/lib/api";
import { DICT, LANGS } from "@/lib/i18n";
import { Badge, Field, Pick, Skeleton, Stat, useFeedback } from "@/components/ui";
import { AuditTab, BusinessTab, LedgerTab, OrdersTab, PriceEditor, ReviewsPanel, SystemTab } from "./panels";

const GROUPS = [["Daily work", ["Overview", "Orders", "Moderation", "Support"]], ["Catalogue", ["Products", "Categories", "Homepage", "Coupons"]], ["Sellers and money", ["Sellers", "Commission", "Ledger"]], ["Set-up", ["Business", "System", "Audit"]]] as const;
type Tab = (typeof GROUPS)[number][1][number];
const TABS = GROUPS.flatMap(([, t]) => t as readonly Tab[]);
const sum = (o: Record<string, number>) => Object.values(o).reduce((a, b) => a + b, 0);
const SCOPE: Record<string, string> = { global: "Marketplace commission (all seller sales)", affiliate: "Affiliate commission (referred orders)" };

function Inner() {
  const router = useRouter();
  const sp = useSearchParams();
  const tab: Tab = TABS.find((x) => x.toLowerCase() === sp.get("tab")) ?? "Overview"; // kept in the address: reload, back and bookmarks work
  const current = useRef<Tab>(tab); current.current = tab;
  const [raw, setRaw] = useState<{ tab: string; data: any } | null>(null);
  const d = raw && raw.tab === tab ? raw.data : null; // never render another tab's data
  const [todo, setTodo] = useState<Record<string, number>>({});
  const [mfa, setMfa] = useState<{ secret?: string; need?: boolean }>({});
  const [err, setErr] = useState("");
  const [denied, setDenied] = useState(false);
  const [otp, setOtp] = useState("");
  const [openPrice, setOpenPrice] = useState<number | null>(null);
  const [find, setFind] = useState("");
  const [status, setStatus] = useState("");
  const [fixed, setFixed] = useState(false);
  const { toast, ask } = useFeedback();
  const sure = async (title: string, text: string, confirm: string, danger = false) => (await ask({ title, text, confirm, danger })) !== null;
  const load = async () => {
    setErr("");
    const setD = (data: any) => { if (current.current === tab) setRaw({ tab, data }); }; // a late answer of the section just left must not wipe the open one
    api("/api/admin/overview").then((o) => setTodo(o.attention)).catch(() => {});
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
      if (current.current !== tab) return;
      if (e instanceof ApiError && e.status === 401) router.push(loginUrl());
      else if (e instanceof ApiError && e.message.includes("MFA")) setMfa({ need: true });
      else if (e instanceof ApiError && e.status === 403) { // a support or finance role may not open every section: that must not lock them out of their own
        const role = (await api("/api/auth/me").catch(() => null))?.role;
        if (!role || ["customer", "seller"].includes(role)) setDenied(true); else setErr("Your staff role does not include this section. Choose another one.");
      } else setErr((e as Error).message);
    }
  };
  useEffect(() => { setFind(""); setStatus(""); setOpenPrice(null); load(); }, [tab]);
  const say = (m: string, tone?: "ok" | "bad") => toast(m, tone);
  const act = async (path: string, body?: unknown, ok = "Saved") => { try { await api(path, { method: "POST", body }); await load(); toast(ok); } catch (e) { toast((e as Error).message, "bad"); } };
  const count: Partial<Record<Tab, number>> = { Moderation: (todo.to_review ?? 0) + (todo.to_publish ?? 0), Support: (todo.tickets ?? 0) + (todo.complaints ?? 0), Sellers: todo.sellers ?? 0, System: todo.infected_files ?? 0 };
  if (denied) return <div className="card p-6 max-w-md"><h1 className="text-xl font-bold">No access</h1><p className="mt-2 text-sm">This area is for staff accounts only. <a className="underline" href="/">Back to the shop</a></p></div>;
  if (mfa.need) return (<div className="card p-6 max-w-md"><h1 className="text-xl font-bold">Multi-factor authentication required</h1><p className="text-sm mt-2">Privileged accounts must use an authenticator app.</p>
    {!mfa.secret ? <button className="btn mt-3" onClick={async () => { try { setMfa({ need: true, secret: (await api("/api/auth/mfa/setup", { method: "POST" })).secret }); } catch (e) { setErr((e as Error).message); } }}>Set up MFA</button> :
      <form className="mt-3 flex flex-col gap-3" onSubmit={async (ev) => { ev.preventDefault(); try { await api("/api/auth/mfa/confirm", { method: "POST", body: { otp } }); window.location.href = "/login?next=/admin"; } catch (e) { setErr((e as Error).message); } }}><p className="text-sm">Add this key to your authenticator app: <code className="break-all">{mfa.secret}</code></p><Field label="6-digit code" inputMode="numeric" autoComplete="one-time-code" required value={otp} onChange={(e) => setOtp(e.target.value)} />
        <button className="btn">Confirm &amp; re-login</button></form>}
    {err && <p role="alert" className="text-bad mt-2">{err}</p>}</div>);
  const products = tab === "Products" && d ? d.products.filter((x: any) => (!status || x.status === status) && `${x.title} ${x.factory_product_id ?? ""} ${x.author ?? ""}`.toLowerCase().includes(find.trim().toLowerCase())) : [];
  const TODO: [string, string, Tab][] = [["to_review", "Products to review", "Moderation"], ["to_publish", "Approved, ready to publish", "Moderation"], ["sellers", "Seller identity checks", "Sellers"], ["tickets", "Open support tickets", "Support"], ["complaints", "Copyright complaints", "Support"], ["infected_files", "Infected files", "System"]];
  const go = (t: Tab) => router.push(`/admin?tab=${t.toLowerCase()}`, { scroll: false });
  return (<div className="md:grid md:grid-cols-[190px_1fr] md:gap-6 items-start"><h1 className="text-2xl font-bold mb-3 md:col-span-2">Admin control centre</h1>
    <label className="md:hidden block mb-4 text-sm font-semibold">Section<select aria-label="Section" className="input mt-1" value={tab} onChange={(e) => go(e.target.value as Tab)}>{GROUPS.map(([g, tabs]) => <optgroup key={g} label={g}>{tabs.map((x) => <option key={x} value={x}>{x}{(count[x] ?? 0) > 0 ? ` (${count[x]} waiting)` : ""}</option>)}</optgroup>)}</select></label>
    <div className="hidden md:flex flex-col gap-4">{GROUPS.map(([g, tabs]) => <div key={g}><p className="text-xs font-bold uppercase tracking-wide text-ink/80 mb-1">{g}</p>
      <div role="tablist" aria-label={g} className="flex flex-col gap-1">{tabs.map((x) => <button key={x} role="tab" aria-selected={tab === x} className={`btn btn-sm !justify-between w-full ${tab === x ? "" : "btn-ghost !border-transparent !bg-transparent hover:!bg-[#f1ede6]"}`} onClick={() => go(x)}>{x}{(count[x] ?? 0) > 0 && <span className="badge badge-warn">{count[x]}</span>}</button>)}</div></div>)}</div>
    <div className="min-w-0">
    {err && <p role="alert" className="text-bad mb-3">{err}</p>}{!d && !err && <Skeleton />}
    {tab === "Overview" && d && <div className="flex flex-col gap-5">
      <section><h2 className="font-bold mb-2">Needs attention</h2>{TODO.every(([k]) => !d.attention[k]) ? <p className="card p-3 text-sm text-ok">✓ Nothing is waiting.</p>
        : <div className="stats lg:grid-cols-3">{TODO.filter(([k]) => d.attention[k] > 0).map(([k, l, x]) => <button key={k} className={`rounded-xl p-3 text-start text-sm ${k === "infected_files" || k === "complaints" ? "bg-[#fde2e2] text-[#8f1616]" : "bg-[#ffefc2] text-[#6b4a00]"}`} onClick={() => go(x)}><b className="block text-2xl">{d.attention[k]}</b>{l}</button>)}</div>}</section>
      <section><h2 className="font-bold mb-2">Totals</h2><div className="stats lg:grid-cols-4"><Stat label="Customers" value={d.customers} /><Stat label="Sellers" value={d.sellers} /><Stat label="Orders" value={sum(d.orders_by_status)} /><Stat label="Products" value={sum(d.products_by_status)} /></div></section>
      {Object.keys(d.by_currency).length === 0 && <p className="card p-4 text-ink/85">No transactions yet. Financial figures are computed from real ledger entries only.</p>}
      {Object.entries<any>(d.by_currency).map(([c, v]) => <section key={c}><h2 className="font-bold mb-2">Money ({c})</h2><div className="stats lg:grid-cols-3">
        <Stat label="Total sales" value={money(v.gmv_minor, c)} /><Stat label="Platform commission" value={money(v.platform_commission_minor, c)} tone="ok" /><Stat label="Direct revenue" value={money(v.direct_revenue_minor, c)} tone="ok" /><Stat label="Refunds" value={money(v.refunds_minor, c)} tone={v.refunds_minor ? "bad" : undefined} /><Stat label="Owed to sellers" value={money(v.seller_payable_unsettled_minor, c)} /></div></section>)}</div>}
    {tab === "Products" && d && <div className="flex flex-col gap-3">
      <details className="card p-4"><summary className="font-bold">New first-party product (draft)</summary><form className="mt-3 grid sm:grid-cols-2 gap-3" onSubmit={async (e) => { e.preventDefault(); const form = e.currentTarget, f = new FormData(form);
        const prices = [["INR", "inr"], ["USD", "usd"]].filter(([, k]) => f.get(k)).map(([cur, k]) => ({ currency: cur, amount_minor: Math.round(parseFloat(String(f.get(k))) * 100) }));
        try { const p = await api("/api/admin/products", { method: "POST", body: { title: f.get("title"), author: f.get("author") || "", description: f.get("description") || "", category_id: Number(f.get("cat")) || null, language: f.get("lang") || "en", prices } });
          const file = (f.get("file") as File); if (file && file.size) { const fd = new FormData(); fd.append("file", file); fd.append("version", "1.0"); await api(`/api/admin/products/${p.id}/files`, { method: "POST", form: fd }); }
          const cover = (f.get("cover") as File); if (cover && cover.size) { const fd = new FormData(); fd.append("file", cover); await api(`/api/admin/products/${p.id}/cover`, { method: "POST", form: fd }); }
          form.reset(); form.closest("details")!.open = false; await load(); toast("Draft created. Next: submit it for review under Moderation."); } catch (x) { toast((x as Error).message, "bad"); } }}>
        <Field label="Product title" name="title" required /><Field label="Author" name="author" />
        <Pick label="Product category" name="cat" required><option value="">Choose…</option>{d.cats.map((c: any) => <option key={c.id} value={c.id}>{c.names.en}</option>)}</Pick>
        <Pick label="Product language" name="lang">{LANGS.map((l) => <option key={l.code} value={l.code}>{l.label}</option>)}</Pick>
        <Field label="Price INR" name="inr" inputMode="decimal" placeholder="499" /><Field label="Price USD" name="usd" inputMode="decimal" placeholder="5.99" />
        <label className="text-sm font-semibold sm:col-span-2">Description<textarea name="description" className="input py-2 mt-1" rows={4} /></label>
        <Field label="Product file" name="file" type="file" /><Field label="Cover image" name="cover" type="file" accept="image/*" />
        <button className="btn sm:col-span-2">Create draft</button></form></details>
      <div className="grid grid-cols-[1fr_auto] gap-2"><input type="search" className="input" aria-label="Find a product" placeholder="Find a product" value={find} onChange={(e) => setFind(e.target.value)} />
        <select className="input !w-auto max-w-[9.5rem]" aria-label="Product status" value={status} onChange={(e) => setStatus(e.target.value)}><option value="">All ({d.products.length})</option>{[...new Set<string>(d.products.map((x: any) => x.status))].map((s) => <option key={s} value={s}>{s.replace(/_/g, " ")} ({d.products.filter((x: any) => x.status === s).length})</option>)}</select></div>
      <ul className="flex flex-col gap-2">{products.length === 0 && <li className="card p-4">No product matches.</li>}{products.map((x: any) => <li key={x.id} className="card p-3"><div className="flex flex-wrap justify-between items-center gap-2"><div className="min-w-0"><b>{x.title}</b><div className="mt-1 flex flex-wrap items-center gap-1.5"><Badge s={x.status} />{x.kind === "bundle" && <span className="badge badge-info">bundle</span>}{x.files_not_clean > 0 && <span className="badge badge-warn">{x.files_not_clean} file(s) not scanned clean</span>}{x.factory_product_id && <span className="text-xs text-ink/80">factory {x.factory_product_id}{x.version ? ` v${x.version}` : ""}</span>}</div></div>
        <span className="flex flex-wrap gap-2"><button className="btn btn-sm btn-ghost" onClick={() => setOpenPrice(openPrice === x.id ? null : x.id)} aria-expanded={openPrice === x.id}>Prices</button>
          {x.blockers.length > 0 && <button className="btn btn-sm btn-ghost" onClick={async () => (await sure("Clear all publication blockers?", `${x.blockers.length} open item(s) for “${x.title}” will be marked as settled. This is the owner's approval decision and is recorded in the audit log.`, "Clear blockers", true)) && act(`/api/admin/products/${x.id}/blockers/clear`, { clear: x.blockers }, "Blockers cleared")}>Clear blockers (owner)</button>}
          {x.status === "published" && <button className="btn btn-sm btn-ghost" onClick={() => act(`/api/admin/products/${x.id}/featured`, { featured: !x.is_featured }, x.is_featured ? "No longer featured" : "Featured on the homepage")}>{x.is_featured ? "Unfeature" : "Feature"}</button>}
          {x.status === "published" && <button className="btn btn-sm btn-ghost" onClick={async () => (await sure("Take off sale?", `“${x.title}” leaves the store at once. Buyers keep their downloads.`, "Archive", true)) && act(`/api/admin/products/${x.id}/archive`, undefined, "Taken off sale")}>Archive</button>}</span></div>
        {x.blockers.length > 0 && <details className="mt-2 text-sm"><summary>Publication blocked by {x.blockers.length} item(s)</summary><ul className="list-disc ms-5 mt-1">{x.blockers.map((b: string) => <li key={b}>{b}</li>)}</ul></details>}
        {openPrice === x.id && <PriceEditor p={x} onDone={() => { setOpenPrice(null); load(); }} say={say} />}</li>)}</ul></div>}
    {tab === "Orders" && d && <OrdersTab d={d} act={act} />}
    {tab === "Moderation" && d && <ul className="flex flex-col gap-2">{d.length === 0 && <li className="card p-4">Nothing awaiting action.</li>}{d.map((x: any) => <li key={x.id} className="card p-3 flex flex-wrap justify-between items-center gap-2"><div className="min-w-0"><b>{x.title}</b><div className="mt-1 flex flex-wrap items-center gap-1.5 text-xs text-ink/80"><Badge s={x.status} />{x.shop?.name ?? "First-party"}{x.author ? ` · ${x.author}` : ""}</div></div>
      <div className="flex gap-2">{x.status === "pending_review" && <><button className="btn btn-sm" onClick={() => act(`/api/admin/products/${x.id}/approve`, undefined, "Approved. Next: publish")}>Approve</button><button className="btn btn-sm btn-ghost" onClick={async () => { const r = await ask({ title: `Reject “${x.title}”?`, input: { label: "Reason (the seller sees this)", required: true }, confirm: "Reject product", danger: true }); if (r) act(`/api/admin/products/${x.id}/reject`, { reason: r }, "Rejected"); }}>Reject</button></>}
        {x.status === "approved" && <button className="btn btn-sm" onClick={async () => (await sure("Publish to the public store?", `“${x.title}” becomes visible and can be bought.`, "Publish now")) && act(`/api/admin/products/${x.id}/publish`, undefined, "Published")}>Publish</button>}
        {x.status === "draft" && <button className="btn btn-sm btn-ghost" onClick={() => act(`/api/admin/products/${x.id}/submit`, undefined, "Sent to review")}>Submit for review</button>}</div></li>)}</ul>}
    {tab === "Sellers" && d && <ul className="flex flex-col gap-2">{d.length === 0 && <li className="card p-4">No sellers yet.</li>}{d.map((s: any) => <li key={s.id} className="card p-3 flex flex-wrap justify-between gap-2"><div className="min-w-0"><b>{s.legal_name}</b><div className="mt-1 flex flex-wrap items-center gap-1.5 text-xs">Account <Badge s={s.status} /> Identity <Badge s={s.kyc_status} /></div>{s.kyc_data && <p className="mt-1 text-sm text-ink/85">{Object.entries(s.kyc_data).map(([k, v]) => `${({ pan_last4: "PAN ends with", gstin: "GSTIN", address: "Address" } as Record<string, string>)[k] ?? k.replace(/_/g, " ")}: ${v || "—"}`).join(" · ")}</p>}</div>
      <span className="flex flex-wrap gap-2 items-center">{!(s.status === "active" && s.kyc_status === "verified") && <button className="btn btn-sm" disabled={!["submitted", "verified"].includes(s.kyc_status)} title={s.kyc_status === "not_submitted" ? "Waiting for the seller's identity details" : undefined} onClick={() => act(`/api/admin/sellers/${s.id}/decision`, { decision: "approve" }, "Seller verified and active")}>Verify &amp; activate</button>}{s.status === "pending" && <button className="btn btn-sm btn-ghost" onClick={async () => (await sure("Reject this application?", s.legal_name, "Reject application", true)) && act(`/api/admin/sellers/${s.id}/decision`, { decision: "reject" }, "Application rejected")}>Reject</button>}
          {s.status === "active" && <button className="btn btn-sm btn-ghost" onClick={async () => (await sure(`Suspend ${s.legal_name}?`, "All their products leave the store at once; buyers keep their downloads.", "Suspend seller", true)) && act(`/api/admin/sellers/${s.id}/decision`, { decision: "suspend" }, "Seller suspended")}>Suspend</button>}</span></li>)}</ul>}
    {tab === "Commission" && d && <div className="flex flex-col gap-2"><p className="card p-3 text-sm bg-[#fff4d6]">Commission terms are inactive until approved by the owner role. No default rate is applied.</p>{d.map((r: any) => <div key={r.id} className="card p-3 flex flex-wrap items-center justify-between gap-2"><span>{SCOPE[r.scope] ?? r.scope} · <b>{(r.rate_bps / 100).toFixed(2)}%</b></span>{r.approved ? <Badge s="approved" label="Approved" /> : <button className="btn btn-sm" onClick={() => act(`/api/admin/commission-rules/${r.id}/approve`, undefined, "Rate approved")}>Approve (owner)</button>}</div>)}
      <form className="card p-4 flex flex-wrap gap-3 items-end" onSubmit={async (e) => { e.preventDefault(); const form = e.currentTarget, f = new FormData(form); await act("/api/admin/commission-rules", { scope: f.get("scope"), rate_bps: Math.round(parseFloat(String(f.get("pct"))) * 100) }, "Rate proposed"); form.reset(); }}>
        <Pick label="Applies to" name="scope">{Object.entries(SCOPE).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</Pick>
        <Field label="Rate %" name="pct" className="w-28" required inputMode="decimal" /><button className="btn">Propose (inactive until approved)</button></form></div>}
    {tab === "Categories" && d && <div className="flex flex-col gap-3">
      <form className="card p-4 grid grid-cols-2 lg:grid-cols-4 gap-3 items-end" onSubmit={async (e) => { e.preventDefault(); const form = e.currentTarget, f = new FormData(form);
        try { await api("/api/admin/categories", { method: "POST", body: { slug: f.get("slug"), names: { en: f.get("en"), hi: f.get("hi") || undefined, mr: f.get("mr") || undefined },
          parent_id: f.get("parent") ? Number(f.get("parent")) : null, supported_formats: String(f.get("fmts") || "").split(",").map((x) => x.trim()).filter(Boolean) } }); form.reset(); await load(); toast("Category added"); } catch (x) { toast((x as Error).message, "bad"); } }}>
        <Field label="English name" name="en" required /><Field label="Slug" name="slug" placeholder="web-address" required /><Field label="Hindi name" name="hi" /><Field label="Marathi name" name="mr" />
        <Pick label="Parent" name="parent"><option value="">None (top level)</option>{d.map((c: any) => <option key={c.id} value={c.id}>{c.names.en}</option>)}</Pick>
        <Field label="Formats" name="fmts" placeholder="pdf, epub" /><button className="btn col-span-2">Add category</button></form>
      <ul className="grid sm:grid-cols-2 gap-2">{d.map((c: any) => <li key={c.id} className="card p-3 text-sm"><b>{c.names.en}</b> <span className="text-ink/80">/{c.slug}</span><div className="text-ink/80">{c.supported_formats.join(", ") || "any format"}{c.attributes.length ? ` · ${c.attributes.length} attributes` : ""}{c.parent_id ? ` · in ${d.find((x: any) => x.id === c.parent_id)?.names.en ?? "parent"}` : ""}</div></li>)}</ul></div>}
    {tab === "Homepage" && d && <form className="card p-4 flex flex-col gap-4 max-w-xl" onSubmit={async (e) => { e.preventDefault(); const f = new FormData(e.currentTarget); const hero: any = {};
      Object.assign(hero, d.hero ?? {});  // keep wording saved for other languages
      for (const l of ["en", "hi", "mr"]) { delete hero[l]; const v = { kicker: f.get(l + "_k"), title: f.get(l + "_t"), sub: f.get(l + "_s") }; if (v.kicker || v.title || v.sub) hero[l] = Object.fromEntries(Object.entries(v).filter(([, x]) => x)); }
      try { await api("/api/admin/settings/home", { method: "PUT", body: { hero } }); toast("Homepage saved"); } catch (x) { toast((x as Error).message, "bad"); } }}>
      <p className="text-sm text-ink/85">Grey text is what visitors see now; type only what you want to replace.</p>
      {["en", "hi", "mr"].map((l) => <fieldset key={l} className="flex flex-col gap-2 border-t pt-3"><legend className="font-bold">{LANGS.find((x) => x.code === l)?.label}</legend>
        <Field label="Small line above" aria-label={l + " small line above"} name={l + "_k"} placeholder={DICT[l].hero_kicker} defaultValue={d.hero?.[l]?.kicker} /><Field label="Headline" aria-label={l + " headline"} name={l + "_t"} placeholder={DICT[l].hero_title} defaultValue={d.hero?.[l]?.title} />
        <Field label="Text below" aria-label={l + " text below"} name={l + "_s"} placeholder={DICT[l].hero_sub} defaultValue={d.hero?.[l]?.sub} /></fieldset>)}
      <button className="btn">Save homepage</button></form>}
    {tab === "Coupons" && d && <div className="flex flex-col gap-3">
      <form className="card p-4 grid grid-cols-2 lg:grid-cols-4 gap-3 items-end" onSubmit={async (e) => { e.preventDefault(); const form = e.currentTarget, f = new FormData(form); const kind = fixed ? "fixed" : "percent";
        try { await api("/api/admin/coupons", { method: "POST", body: { code: f.get("code"), kind, value: Math.round(parseFloat(String(f.get("value"))) * 100), currency: fixed ? f.get("cur") : null, max_uses: f.get("max") ? Number(f.get("max")) : null } }); form.reset(); setFixed(false); await load(); toast("Coupon created"); } catch (x) { toast((x as Error).message, "bad"); } }}>
        <Field label="Coupon code" name="code" required autoComplete="off" /><Pick label="Coupon type" value={fixed ? "fixed" : "percent"} onChange={(e) => setFixed(e.target.value === "fixed")}><option value="percent">Percent off</option><option value="fixed">Fixed amount</option></Pick>
        <Field label={fixed ? "Coupon value (amount)" : "Coupon value (%)"} name="value" required inputMode="decimal" placeholder={fixed ? "50.00" : "10"} />{fixed && <Pick label="Currency" name="cur"><option>INR</option><option>USD</option></Pick>}
        <Field label="Max uses (optional)" name="max" inputMode="numeric" /><button className="btn col-span-2 lg:col-span-4">Create coupon</button></form>
      <ul className="flex flex-col gap-2">{d.length === 0 && <li className="card p-4">No coupons yet.</li>}{d.map((c: any) => <li key={c.id} className="card p-3 flex flex-wrap items-center gap-2"><b>{c.code}</b><Badge s={c.active ? "active" : "off"} /><span className="text-sm">{c.kind === "percent" ? `${c.value / 100}% off` : `${money(c.value, c.currency)} off`} · used {c.used}{c.max_uses ? ` of ${c.max_uses}` : ""}{c.shop_id ? " · seller coupon" : ""}</span>
        <button className="btn btn-sm btn-ghost ms-auto" onClick={() => act(`/api/admin/coupons/${c.id}/toggle`, undefined, c.active ? "Coupon switched off" : "Coupon switched on")}>{c.active ? "Deactivate" : "Activate"}</button></li>)}</ul></div>}
    {tab === "Support" && d && <div className="flex flex-col gap-5"><section><h2 className="font-bold mb-2">Customer tickets</h2><ul className="flex flex-col gap-2">{d.tickets.length === 0 && <li className="card p-4">No tickets.</li>}
      {d.tickets.map((t: any) => <li key={t.id} className="card p-3"><div className="flex flex-wrap items-center gap-2"><b>{t.subject}</b><Badge s={t.status} />{t.kind === "dispute" && <span className="badge badge-bad">Dispute</span>}<span className="ms-auto text-xs text-ink/80">{new Date(t.created_at).toLocaleString()}</span></div><a className="link text-sm break-all" href={`mailto:${t.email}?subject=${encodeURIComponent("Re: " + t.subject)}`}>{t.email}</a><p className="mt-1 whitespace-pre-line break-words">{t.body}</p>
        <div className="mt-2 flex gap-2">{["in_progress", "resolved"].filter((s) => s !== t.status).map((s) => <button key={s} className="btn btn-sm btn-ghost" onClick={() => act(`/api/admin/tickets/${t.id}/status`, { status: s }, "Ticket updated")}>{s === "resolved" ? "Mark resolved" : t.status === "resolved" ? "Reopen" : "Start work"}</button>)}</div></li>)}</ul></section>
      <section><h2 className="font-bold mb-2">Copyright complaints</h2><ul className="flex flex-col gap-2">{d.complaints.length === 0 && <li className="card p-4">No complaints.</li>}
      {d.complaints.map((c: any) => <li key={c.id} className="card p-3"><div className="flex flex-wrap items-center gap-2"><b>{c.product}</b><Badge s={c.status} /><span className="ms-auto text-xs text-ink/80">{new Date(c.created_at).toLocaleString()}</span></div><p className="text-sm">{c.name} · <a className="link break-all" href={`mailto:${c.email}`}>{c.email}</a></p><p className="mt-1 whitespace-pre-line break-words">{c.details}</p>{c.status === "open" && <div className="mt-2 flex flex-wrap gap-2"><button className="btn btn-sm btn-danger" onClick={async () => (await sure("Uphold the complaint?", `“${c.product}” is taken out of the store.`, "Take product down", true)) && act(`/api/admin/copyright-complaints/${c.id}/resolve`, { outcome: "upheld" }, "Product taken down")}>Uphold (take down)</button><button className="btn btn-sm btn-ghost" onClick={() => act(`/api/admin/copyright-complaints/${c.id}/resolve`, { outcome: "dismissed" }, "Complaint dismissed")}>Dismiss complaint</button></div>}</li>)}</ul></section>
      {d.reviews && <ReviewsPanel rows={d.reviews} act={act} />}</div>}
    {tab === "System" && d && <SystemTab d={d} act={act} />}
    {tab === "Business" && d && <BusinessTab d={d} reload={load} say={say} />}
    {tab === "Ledger" && d && <LedgerTab d={d} say={say} />}
    {tab === "Audit" && d && <AuditTab rows={d} />}
  </div></div>);
}
export default function Admin() { return <Suspense fallback={<Skeleton />}><Inner /></Suspense>; }
