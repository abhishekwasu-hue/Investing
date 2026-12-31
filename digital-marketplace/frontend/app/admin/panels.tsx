"use client";
import { useEffect, useState } from "react";
import { api, money } from "@/lib/api";
import { FORM, fromField, toField } from "@/lib/settings";
import { Badge, Field, Pick, Stat, useFeedback } from "@/components/ui";

type Setting = { key: string; group: string; description: string; default: unknown; value: unknown; is_default: boolean; locked_reason: string | null; editable: boolean };
type Say = (m: string, tone?: "ok" | "bad") => void;
type Act = (path: string, body?: unknown, ok?: string) => Promise<void>;

function ConfigRow({ s, onSaved, say }: { s: Setting; onSaved: () => void | Promise<void>; say: Say }) {
  const f = FORM[s.key] ?? { label: s.key };
  const kind = f.kind ?? "plain";
  const isBool = typeof s.default === "boolean";
  const [draft, setDraft] = useState(isBool ? "" : toField(s.value, kind));
  const save = async (raw?: boolean) => {
    try {
      const value = isBool ? raw : fromField(draft, kind, typeof s.default === "number" || s.default === null);
      await api(`/api/admin/business-config/${s.key}`, { method: "PUT", body: { value } });
      await onSaved(); say(`Saved: ${f.label}`);
    } catch (e) { say((e as Error).message, "bad"); }
  };
  return (<li className="p-3 flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
    <div className="sm:max-w-[55%]"><b className="text-sm">{f.label}</b>{!s.is_default && <span className="badge badge-info ms-2">Changed</span>}<span className="block text-xs text-ink/85">{f.text ?? s.description}</span>
      {s.locked_reason && <span className="block text-xs rounded bg-[#fff4d6] p-1.5 mt-1">Locked: {s.locked_reason}</span>}</div>
    {isBool ? <label className="flex items-center gap-2 text-sm min-h-11"><input type="checkbox" className="h-5 w-5" aria-label={f.label} checked={Boolean(s.value)} disabled={!s.editable || !!s.locked_reason} onChange={(e) => save(e.target.checked)} />{s.value ? "On" : "Off"}</label>
      : <form className="flex items-center gap-2" onSubmit={(e) => { e.preventDefault(); save(); }}><input aria-label={f.label} className={`input ${f.unit ? "!w-24" : "sm:!w-56"}`} value={draft} disabled={!s.editable} onChange={(e) => setDraft(e.target.value)} />{f.unit && <span className="text-sm text-ink/80 w-16">{f.unit}</span>}
          <button className="btn btn-sm btn-ghost" disabled={!s.editable || draft === toField(s.value, kind)}>Save</button></form>}</li>);
}

export function BusinessTab({ d, reload, say }: { d: any; reload: () => void | Promise<void>; say: Say }) {
  const groups: Record<string, Setting[]> = {};
  for (const s of d.settings as Setting[]) (groups[s.group] ??= []).push(s);
  const owner = d.settings.some((s: Setting) => s.editable);
  return (<div className="flex flex-col gap-5">
    <p className="card p-3 text-sm bg-[#fff4d6]">{owner ? "You can edit these settings (owner role). Every change is recorded in the audit log." : "View only: editing commercial settings needs the owner role."} Features marked Locked cannot be switched on until they are approved and built.</p>
    {Object.entries(groups).map(([g, rows]) => <section key={g}><h2 className="font-bold mb-2">{g}</h2><ul className="card divide-y">{rows.map((s) => <ConfigRow key={s.key + JSON.stringify(s.value)} s={s} onSaved={reload} say={say} />)}</ul></section>)}
    <section><h2 className="font-bold mb-2">Commission and affiliate terms</h2><ul className="flex flex-col gap-1 text-sm">{d.commission_rules.length === 0 && <li className="card p-3">No rules yet — seller checkout is blocked and affiliates are inactive. Propose and approve rates under the Commission tab.</li>}
      {d.commission_rules.map((r: any, i: number) => <li key={i} className="card p-2">{r.scope === "global" ? "Marketplace commission" : r.scope === "affiliate" ? "Affiliate commission" : r.scope} · {(r.rate_bps / 100).toFixed(2)}% · {r.approved ? "approved" : "proposed (inactive)"}</li>)}</ul></section>
    <section><h2 className="font-bold mb-2">Subscription plans</h2>
      <form className="card p-3 grid grid-cols-2 gap-3 mb-2 items-end" onSubmit={async (e) => { e.preventDefault(); const form = e.currentTarget, f = new FormData(form);
        try { await api("/api/admin/subscription-plans", { method: "POST", body: { code: f.get("code"), audience: f.get("aud"), prices: { INR: Math.round(parseFloat(String(f.get("inr") || "0")) * 100) } } }); form.reset(); say("Plan proposed (inactive until the owner approves)"); reload(); } catch (x) { say((x as Error).message, "bad"); } }}>
        <Field label="Plan code" name="code" required /><Pick label="Plan audience" name="aud"><option value="customer">Customer</option><option value="seller">Seller</option></Pick>
        <Field label="Plan price INR" name="inr" inputMode="decimal" /><button className="btn">Propose plan</button></form>
      <ul className="flex flex-col gap-1 text-sm">{d.subscription_plans.map((p: any) => <li key={p.code} className="card p-2 flex justify-between"><span>{p.code} · {p.audience} · {Object.entries(p.prices).map(([c, v]) => money(v as number, c)).join(", ") || "free"} · {p.approved ? "approved" : "proposed"}</span>
        {!p.approved && <button className="underline" onClick={async () => { try { await api(`/api/admin/subscription-plans/${p.code}/approve`, { method: "POST" }); reload(); } catch (x) { say((x as Error).message, "bad"); } }}>Approve (owner)</button>}</li>)}</ul>
      <p className="text-xs text-ink/85 mt-1">Paid recurring billing is locked; approved zero-price plans can be subscribed.</p></section>
    <p className="card p-3 text-xs">{d.gates.note} Live payments: <b>{d.gates.live_payments_enabled ? "on" : "off"}</b> · live settlements: <b>{d.gates.live_settlements_enabled ? "on" : "off"}</b> · AI provider: <b>{d.gates.ai_provider}</b></p></div>);
}

export function PriceEditor({ p, onDone, say }: { p: any; onDone: () => void; say: Say }) {
  const toRows = () => p.prices.map((x: any) => ({ currency: x.currency, license_kind: x.license_kind, country: x.country ?? "", amount: (x.amount_minor / 100).toString(), compare: x.compare_at_minor != null ? (x.compare_at_minor / 100).toString() : "" }));
  const [rows, setRows] = useState<any[]>(toRows());
  const upd = (i: number, k: string, v: string) => setRows(rows.map((r, j) => (j === i ? { ...r, [k]: v } : r)));
  const save = async () => {
    try {
      const prices = rows.filter((r) => r.amount !== "").map((r) => ({ currency: r.currency, license_kind: r.license_kind, country: r.country ? r.country.toUpperCase() : null, amount_minor: Math.round(parseFloat(r.amount) * 100), compare_at_minor: r.compare ? Math.round(parseFloat(r.compare) * 100) : null }));
      await api(`/api/admin/products/${p.id}`, { method: "PATCH", body: { prices } }); say("Prices saved (published products return to review)"); onDone();
    } catch (e) { say((e as Error).message, "bad"); }
  };
  if (p.price_locked) return <p className="text-sm rounded bg-[#fff4d6] p-2 mt-2">Prices of this product are locked (owner-approved): {p.prices.map((x: any) => `${money(x.amount_minor, x.currency)}${x.compare_at_minor ? ` (was ${money(x.compare_at_minor, x.currency)})` : ""}`).join(", ")}</p>;
  return (<div className="mt-3 flex flex-col gap-2"><div className="overflow-x-auto" tabIndex={0} role="region" aria-label="Price rows"><table className="w-full min-w-[36rem] text-sm"><thead><tr className="text-start"><th>Currency</th><th>Licence</th><th>Country (optional)</th><th>Price</th><th>Original price</th></tr></thead><tbody>
    {rows.map((r, i) => <tr key={i}><td><select aria-label="Currency" className="input" value={r.currency} onChange={(e) => upd(i, "currency", e.target.value)}><option>INR</option><option>USD</option></select></td>
      <td><select aria-label="Licence" className="input" value={r.license_kind} onChange={(e) => upd(i, "license_kind", e.target.value)}><option value="personal">personal</option><option value="commercial">commercial</option></select></td>
      <td><input aria-label="Country" className="input" maxLength={2} placeholder="IN" value={r.country} onChange={(e) => upd(i, "country", e.target.value)} /></td>
      <td><input aria-label="Price" className="input" inputMode="decimal" value={r.amount} onChange={(e) => upd(i, "amount", e.target.value)} /></td>
      <td><input aria-label="Original price" className="input" inputMode="decimal" value={r.compare} onChange={(e) => upd(i, "compare", e.target.value)} /></td></tr>)}</tbody></table></div>
    <div className="flex gap-2"><button className="btn btn-ghost" onClick={() => setRows([...rows, { currency: "INR", license_kind: "personal", country: "", amount: "", compare: "" }])}>Add price row</button><button className="btn" onClick={save}>Save prices</button></div></div>);
}

function FileRow({ f, act }: { f: any; act: Act }) {
  const { ask } = useFeedback();
  return (<li className="p-3 text-sm flex flex-wrap items-center justify-between gap-2"><div className="min-w-0"><b className="break-all">{f.filename}</b><div className="text-ink/80">{f.product} v{f.version} <Badge s={f.scan_status} />{f.scan_detail ? ` ${f.scan_detail}` : ""}</div></div>
    <span className="flex flex-wrap gap-2"><button className="btn btn-sm btn-ghost" onClick={() => act(`/api/admin/files/${f.id}/rescan`, undefined, "Scan finished")}>Rescan</button>
      {f.scan_status !== "infected" && <button className="btn btn-sm btn-ghost" onClick={async () => { const r = await ask({ title: "Release without a clean scan?", text: f.filename, input: { label: "Owner's reason (at least 10 characters)", required: true, minLength: 10 }, confirm: "Release file", danger: true }); if (r) act(`/api/admin/files/${f.id}/release`, { reason: r }, "File released"); }}>Release (owner)</button>}
      {f.scan_status === "infected" && <button className="btn btn-sm btn-danger" onClick={async () => (await ask({ title: "Delete this infected file permanently?", text: f.filename, confirm: "Delete file", danger: true })) !== null && act(`/api/admin/files/${f.id}/purge`, undefined, "File deleted")}>Purge</button>}</span></li>);
}

export function SystemTab({ d, act }: { d: any; act: Act }) {
  const { ask } = useFeedback();
  const [q, setQ] = useState("");
  const waiting = d.quarantine.filter((f: any) => f.scan_status === "unscanned"), urgent = d.quarantine.filter((f: any) => f.scan_status !== "unscanned");
  const users = (d.users ?? []).filter((u: any) => `${u.email} ${u.role}`.toLowerCase().includes(q.trim().toLowerCase()));
  const toggle = async (u: any) => { if ((await ask({ title: u.is_active ? `Suspend ${u.email}?` : `Restore ${u.email}?`, text: u.is_active ? "They are signed out at once and cannot sign in." : "They can sign in again.", confirm: u.is_active ? "Suspend account" : "Restore account", danger: u.is_active })) !== null) act(`/api/admin/users/${u.id}/active`, { active: !u.is_active }, u.is_active ? "Account suspended" : "Account restored"); };
  return (<div className="flex flex-col gap-5">
    <div className="stats lg:grid-cols-4"><Stat label="Database" value={d.health.database} tone={d.health.database === "ok" ? "ok" : undefined} /><Stat label="Stored files" value={d.health.storage_files} /><Stat label="Storage used" value={`${(d.health.storage_bytes / 1048576).toFixed(1)} MB`} /><Stat label="Files not scanned clean" value={d.health.quarantined_files} tone={d.health.quarantined_files ? "bad" : "ok"} /></div>
    <section><h2 className="font-bold mb-2">Malware scanner</h2>
      <p className={`card p-3 text-sm ${d.scanner.configured && d.scanner.reachable ? "" : "bg-[#fff4d6]"}`}>{d.scanner.configured ? (d.scanner.reachable ? `Connected — ${d.scanner.version}` : `Configured but unreachable. ${d.scanner.note}`) : d.scanner.note}</p></section>
    <section><h2 className="font-bold mb-2">Quarantine and scan review</h2>{d.quarantine.length === 0 && <p className="card p-3 text-sm text-ok">✓ Every stored file is scanned clean.</p>}
      {urgent.length > 0 && <ul className="card divide-y mb-2">{urgent.map((f: any) => <FileRow key={f.id} f={f} act={act} />)}</ul>}
      {waiting.length > 0 && <details className="card"><summary className="p-3 text-sm font-semibold">Unscanned files ({waiting.length})</summary><ul className="divide-y border-t">{waiting.map((f: any) => <FileRow key={f.id} f={f} act={act} />)}</ul></details>}</section>
    <section><h2 className="font-bold mb-2">AI jobs</h2><p className="text-sm text-ink/85">{d.jobs.length} job(s). AI is disabled unless a provider is configured; every output needs human approval.</p></section>
    {d.users && <section><h2 className="font-bold mb-2">Accounts ({d.users.length})</h2>{d.users.length > 8 && <input type="search" className="input mb-2 sm:!w-72" aria-label="Find an account" placeholder="Find by email or role" value={q} onChange={(e) => setQ(e.target.value)} />}
      <ul className="card divide-y text-sm">{users.length === 0 && <li className="p-3">No account matches.</li>}{users.map((u: any) => <li key={u.id} className="p-3 flex flex-wrap items-center gap-2"><span className="break-all font-medium">{u.email}</span><span className="badge capitalize">{u.role.replace(/_/g, " ")}</span>{!u.is_active && <Badge s="suspended" />}{!["customer", "seller"].includes(u.role) && <span className={`badge ${u.mfa_enabled ? "badge-ok" : "badge-bad"}`}>{u.mfa_enabled ? "MFA on" : "MFA off"}</span>}
        <button className="btn btn-sm btn-ghost ms-auto" onClick={() => toggle(u)}>{u.is_active ? "Suspend" : "Restore"}</button></li>)}</ul></section>}</div>);
}

export function OrdersTab({ d, act }: { d: any[]; act: Act }) {
  const { ask } = useFeedback();
  const [q, setQ] = useState(""); const [st, setSt] = useState("");
  const rows = d.filter((o) => (!st || o.status === st) && `${o.number} ${o.customer} ${o.items.join(" ")}`.toLowerCase().includes(q.trim().toLowerCase()));
  const refund = async (o: any) => { const left = money(o.total_minor - o.refunded_minor, o.currency);
    const r = await ask({ title: `Refund ${left}?`, text: `Order ${o.number}, ${o.customer}. The full remaining amount goes back and the buyer loses access to the files.`, input: { label: "Refund reason (kept with the refund)" }, confirm: `Refund ${left}`, danger: true });
    if (r !== null) act(`/api/admin/orders/${o.number}/refund`, { reason: r }, `${left} refunded`); };
  return (<div className="flex flex-col gap-3"><div className="grid grid-cols-[1fr_auto] gap-2"><input type="search" className="input" aria-label="Find an order" placeholder="Find an order" value={q} onChange={(e) => setQ(e.target.value)} />
      <select className="input !w-auto max-w-[9.5rem]" aria-label="Order status" value={st} onChange={(e) => setSt(e.target.value)}><option value="">All ({d.length})</option>{[...new Set(d.map((o) => o.status as string))].map((s) => <option key={s} value={s}>{s.replace(/_/g, " ")} ({d.filter((o) => o.status === s).length})</option>)}</select></div>
    <ul className="card divide-y text-sm">{rows.length === 0 && <li className="p-4">{d.length ? "No order matches." : "No orders yet."}</li>}
      {rows.map((o) => <li key={o.number} className="p-3 flex items-start justify-between gap-3"><div className="min-w-0"><div className="flex flex-wrap items-center gap-2"><b>{o.number}</b><Badge s={o.status} /></div><p className="text-ink/85 break-all">{o.customer}</p><p>{o.items.join(", ")}</p><p className="text-xs text-ink/80">{new Date(o.created_at).toLocaleString()}</p></div>
        <div className="text-end whitespace-nowrap"><b className="block text-base">{money(o.total_minor, o.currency)}</b>{o.refunded_minor > 0 && <span className="block text-xs text-bad">−{money(o.refunded_minor, o.currency)}</span>}{["paid", "partially_refunded"].includes(o.status) && o.total_minor > o.refunded_minor && <button className="btn btn-sm btn-ghost mt-1" onClick={() => refund(o)}>Refund</button>}</div></li>)}</ul>
    {d.length >= 200 && <p className="text-xs text-ink/80">Latest 200 orders.</p>}</div>);
}

const words = (a: string) => { const [x, ...y] = a.split("."); const c = x.replace(/_/g, " "); return `${c.charAt(0).toUpperCase()}${c.slice(1)}${y.length ? `: ${y.join(" ").replace(/_/g, " ")}` : ""}`; };
export function AuditTab({ rows }: { rows: any[] }) {
  const [q, setQ] = useState(""); const [area, setArea] = useState(""); const [max, setMax] = useState(40);
  const areas = [...new Set(rows.map((a) => a.action.split(".")[0] as string))].sort();
  const shown = rows.filter((a) => (!area || a.action.split(".")[0] === area) && `${words(a.action)} ${a.target} ${a.actor ?? ""}`.toLowerCase().includes(q.trim().toLowerCase()));
  return (<div className="flex flex-col gap-3"><div className="grid grid-cols-[1fr_auto] gap-2"><input type="search" className="input" aria-label="Find an entry" placeholder="Find an entry" value={q} onChange={(e) => setQ(e.target.value)} />
      <select className="input !w-auto max-w-[9.5rem]" aria-label="Area" value={area} onChange={(e) => setArea(e.target.value)}><option value="">All areas</option>{areas.map((a) => <option key={a} value={a}>{words(a)}</option>)}</select></div>
    <ul className="card divide-y text-sm">{shown.length === 0 && <li className="p-3">No entry matches.</li>}{shown.slice(0, max).map((a) => <li key={a.id} className="px-3 py-2 flex flex-wrap sm:grid sm:grid-cols-[1.2fr_1fr_1.3fr_auto] gap-x-3"><b>{words(a.action)}</b><span>{a.target.startsWith("None") || a.target === `user:${a.actor_id}` ? "" : a.target.replace(/_/g, " ").replace(":", " #")}</span><span className="text-ink/85 break-all">{a.actor ?? (a.actor_id ? `user ${a.actor_id}` : "System or visitor")}</span><span className="text-xs text-ink/80">{new Date(a.created_at).toLocaleString()}</span></li>)}</ul>
    {shown.length > max && <button className="btn btn-ghost w-fit" onClick={() => setMax(max + 100)}>Show more ({max} / {shown.length})</button>}
    <p className="text-xs text-ink/80">Latest {rows.length} entries.</p></div>);
}

const ACCOUNT: Record<string, string> = { gateway_clearing: "Payment gateway", platform_commission: "Platform commission", direct_revenue: "Direct revenue", seller_payable: "Owed to sellers", affiliate_payable: "Owed to affiliates", tax_payable: "Tax payable", settlement_cash: "Paid to sellers" };

export function LedgerTab({ d, say }: { d: any; say: Say }) {
  const [rows, setRows] = useState<{ total: number; items: any[] } | null>(null);
  const [order, setOrder] = useState("");
  const load = async (offset = 0, no = order) => { try { const r = await api(`/api/admin/ledger/entries?limit=50&offset=${offset}${no.trim() ? `&order=${encodeURIComponent(no.trim())}` : ""}`); setRows((p) => (offset && p ? { total: r.total, items: [...p.items, ...r.items] } : r)); } catch (e) { say((e as Error).message, "bad"); } };
  useEffect(() => { load(); }, []);
  return (<div className="flex flex-col gap-3">
    <p className={`card p-4 ${d.ok ? "text-ok" : "text-bad"}`}>{d.ok ? "✔ Ledger balanced: every transaction nets to zero and every paid order reconciles." : `✖ Discrepancies — transactions: ${d.unbalanced_txns.join(", ") || "none"}; orders: ${d.mismatched_orders.join(", ") || "none"}`}</p>
    <form className="flex gap-2 max-w-md" onSubmit={(e) => { e.preventDefault(); load(); }}><input className="input" placeholder="Order number (AMW-…)" aria-label="Filter by order number" value={order} onChange={(e) => setOrder(e.target.value)} /><button className="btn btn-ghost">Filter</button></form>
    <div className="overflow-x-auto" tabIndex={0} role="region" aria-label="Ledger entries"><table className="w-full text-sm card"><thead><tr className="text-start"><th className="p-2">Date</th><th className="p-2">Type</th><th className="p-2">Account</th><th className="p-2">Order</th><th className="p-2 text-right">Debit</th><th className="p-2 text-right">Credit</th></tr></thead>
      <tbody>{rows?.items.length === 0 && <tr><td className="p-3" colSpan={6}>No entries.</td></tr>}
        {rows?.items.map((e) => <tr key={e.id} className="border-t"><td className="p-2 whitespace-nowrap">{new Date(e.created_at).toLocaleString()}</td><td className="p-2">{e.type}</td><td className="p-2">{ACCOUNT[e.account] ?? e.account}</td><td className="p-2 whitespace-nowrap">{e.order ?? "—"}</td>
          <td className="p-2 text-right tabular-nums">{e.amount_minor > 0 ? money(e.amount_minor, e.currency) : ""}</td><td className="p-2 text-right tabular-nums">{e.amount_minor < 0 ? money(-e.amount_minor, e.currency) : ""}</td></tr>)}</tbody></table></div>
    {rows && rows.items.length < rows.total && <button className="btn btn-ghost w-fit" onClick={() => load(rows.items.length)}>Show more ({rows.items.length} / {rows.total})</button>}</div>);
}

export function ReviewsPanel({ rows, act }: { rows: any[]; act: Act }) {
  const { ask } = useFeedback();
  return (<section><h2 className="font-bold mb-2">Customer reviews</h2><ul className="flex flex-col gap-2">{rows.length === 0 && <li className="card p-4">No reviews.</li>}
    {rows.map((r) => <li key={r.id} className="card p-3 flex flex-wrap justify-between gap-2"><span className="min-w-0"><b>{r.product}</b> · ★ {r.rating} <Badge s={r.status} /><span className="block text-sm break-words">{r.body || "(no text)"}</span></span>
      {r.status === "visible" ? <button className="btn btn-ghost" onClick={async () => { const x = await ask({ title: "Hide this review?", text: r.body, input: { label: "Reason (abusive, unlawful, spam…), kept in the audit log", required: true }, confirm: "Hide review", danger: true }); if (x) act(`/api/admin/reviews/${r.id}/status`, { status: "hidden", reason: x }, "Review hidden"); }}>Hide</button>
        : <button className="btn btn-ghost" onClick={() => act(`/api/admin/reviews/${r.id}/status`, { status: "visible" }, "Review shown again")}>Show again</button>}</li>)}</ul></section>);
}
