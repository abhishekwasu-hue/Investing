"use client";
import { useEffect, useState } from "react";
import { api, money } from "@/lib/api";

type Setting = { key: string; group: string; description: string; default: unknown; value: unknown; is_default: boolean; locked_reason: string | null; editable: boolean };

function ConfigRow({ s, onSaved, say }: { s: Setting; onSaved: () => void | Promise<void>; say: (m: string) => void }) {
  const isBool = typeof s.default === "boolean";
  const isObj = typeof s.default === "object" && s.default !== null;
  const [draft, setDraft] = useState<string>(isObj ? JSON.stringify(s.value) : s.value === null ? "" : String(s.value));
  const save = async (raw?: boolean) => {
    let value: unknown;
    try {
      if (isBool) value = raw;
      else if (isObj) value = JSON.parse(draft);
      else if (typeof s.default === "number" || s.default === null) value = draft.trim() === "" ? null : Number(draft);
      else value = draft;
      await api(`/api/admin/business-config/${s.key}`, { method: "PUT", body: { value } });
      await onSaved(); say(`Saved ${s.key}`);
    } catch (e) { say((e as Error).message); }
  };
  const label = `${s.key}`;
  return (<li className="card p-3 flex flex-col gap-1 sm:flex-row sm:items-center sm:justify-between">
    <div className="sm:max-w-[60%]"><b className="block text-sm">{label}</b><span className="text-xs text-ink/85">{s.description}</span>
      {s.locked_reason && <span className="block text-xs rounded bg-[#fff4d6] p-1 mt-1">Locked: {s.locked_reason}</span>}
      {!s.is_default && <span className="text-xs ml-1 rounded bg-[#eee8dc] px-1">changed from default</span>}</div>
    <div className="flex items-center gap-2">
      {isBool ? <label className="flex items-center gap-2 text-sm"><input type="checkbox" aria-label={label} checked={Boolean(s.value)} disabled={!s.editable || !!s.locked_reason} onChange={(e) => save(e.target.checked)} />{s.value ? "On" : "Off"}</label>
        : <><input aria-label={label} className="input !w-56" value={draft} disabled={!s.editable} onChange={(e) => setDraft(e.target.value)} />
          <button className="btn btn-ghost" disabled={!s.editable} onClick={() => save()}>Save</button></>}
    </div></li>);
}

export function BusinessTab({ d, reload, say }: { d: any; reload: () => void | Promise<void>; say: (m: string) => void }) {
  const groups: Record<string, Setting[]> = {};
  for (const s of d.settings as Setting[]) (groups[s.group] ??= []).push(s);
  const owner = d.settings.some((s: Setting) => s.editable);
  return (<div className="flex flex-col gap-5">
    <p className="card p-3 text-sm bg-[#fff4d6]">{owner ? "You can edit these settings (owner role). Every change is audit-logged." : "View only: editing commercial settings needs the owner role."} Features marked Locked cannot be switched on until they are approved and built.</p>
    {Object.entries(groups).map(([g, rows]) => <section key={g}><h2 className="font-bold mb-2">{g}</h2><ul className="flex flex-col gap-2">{rows.map((s) => <ConfigRow key={s.key + JSON.stringify(s.value)} s={s} onSaved={reload} say={say} />)}</ul></section>)}
    <section><h2 className="font-bold mb-2">Commission and affiliate terms</h2><ul className="flex flex-col gap-1 text-sm">{d.commission_rules.length === 0 && <li className="card p-3">No rules yet — seller checkout is blocked and affiliates are inactive. Propose and approve rates under the Commission tab.</li>}
      {d.commission_rules.map((r: any, i: number) => <li key={i} className="card p-2">{r.scope} · {(r.rate_bps / 100).toFixed(2)}% · {r.approved ? "approved" : "proposed (inactive)"}</li>)}</ul></section>
    <section><h2 className="font-bold mb-2">Subscription plans</h2>
      <form className="card p-3 grid sm:grid-cols-5 gap-2 mb-2" onSubmit={async (e) => { e.preventDefault(); const f = new FormData(e.currentTarget);
        try { await api("/api/admin/subscription-plans", { method: "POST", body: { code: f.get("code"), audience: f.get("aud"), prices: { INR: Math.round(parseFloat(String(f.get("inr") || "0")) * 100) } } }); (e.target as HTMLFormElement).reset(); say("Plan proposed (inactive until the owner approves)"); reload(); } catch (x) { say((x as Error).message); } }}>
        <input name="code" className="input" placeholder="plan-code" required aria-label="Plan code" /><select name="aud" className="input" aria-label="Plan audience"><option value="customer">Customer</option><option value="seller">Seller</option></select>
        <input name="inr" className="input" placeholder="Price INR / period" inputMode="decimal" aria-label="Plan price INR" /><button className="btn sm:col-span-2">Propose plan</button></form>
      <ul className="flex flex-col gap-1 text-sm">{d.subscription_plans.map((p: any) => <li key={p.code} className="card p-2 flex justify-between"><span>{p.code} · {p.audience} · {Object.entries(p.prices).map(([c, v]) => money(v as number, c)).join(", ") || "free"} · {p.approved ? "approved" : "proposed"}</span>
        {!p.approved && <button className="underline" onClick={async () => { try { await api(`/api/admin/subscription-plans/${p.code}/approve`, { method: "POST" }); reload(); } catch (x) { say((x as Error).message); } }}>Approve (owner)</button>}</li>)}</ul>
      <p className="text-xs text-ink/85 mt-1">Paid recurring billing is locked; approved zero-price plans can be subscribed.</p></section>
    <p className="card p-3 text-xs">{d.gates.note} (live payments: {String(d.gates.live_payments_enabled)}, live settlements: {String(d.gates.live_settlements_enabled)}, AI provider: {d.gates.ai_provider})</p></div>);
}

export function PriceEditor({ p, onDone, say }: { p: any; onDone: () => void; say: (m: string) => void }) {
  const toRows = () => p.prices.map((x: any) => ({ currency: x.currency, license_kind: x.license_kind, country: x.country ?? "", amount: (x.amount_minor / 100).toString(), compare: x.compare_at_minor != null ? (x.compare_at_minor / 100).toString() : "" }));
  const [rows, setRows] = useState<any[]>(toRows());
  const upd = (i: number, k: string, v: string) => setRows(rows.map((r, j) => (j === i ? { ...r, [k]: v } : r)));
  const save = async () => {
    try {
      const prices = rows.filter((r) => r.amount !== "").map((r) => ({ currency: r.currency, license_kind: r.license_kind, country: r.country ? r.country.toUpperCase() : null, amount_minor: Math.round(parseFloat(r.amount) * 100), compare_at_minor: r.compare ? Math.round(parseFloat(r.compare) * 100) : null }));
      await api(`/api/admin/products/${p.id}`, { method: "PATCH", body: { prices } }); say("Prices saved (published products return to review)"); onDone();
    } catch (e) { say((e as Error).message); }
  };
  if (p.price_locked) return <p className="text-sm rounded bg-[#fff4d6] p-2 mt-2">Prices of this product are locked (owner-approved): {p.prices.map((x: any) => `${money(x.amount_minor, x.currency)}${x.compare_at_minor ? ` (was ${money(x.compare_at_minor, x.currency)})` : ""}`).join(", ")}</p>;
  return (<div className="mt-2 flex flex-col gap-2"><div className="overflow-x-auto"><table className="w-full text-sm"><thead><tr className="text-left"><th>Currency</th><th>Licence</th><th>Country (optional)</th><th>Price</th><th>Original price</th></tr></thead><tbody>
    {rows.map((r, i) => <tr key={i}><td><select aria-label="Currency" className="input" value={r.currency} onChange={(e) => upd(i, "currency", e.target.value)}><option>INR</option><option>USD</option></select></td>
      <td><select aria-label="Licence" className="input" value={r.license_kind} onChange={(e) => upd(i, "license_kind", e.target.value)}><option value="personal">personal</option><option value="commercial">commercial</option></select></td>
      <td><input aria-label="Country" className="input" maxLength={2} placeholder="IN" value={r.country} onChange={(e) => upd(i, "country", e.target.value)} /></td>
      <td><input aria-label="Price" className="input" inputMode="decimal" value={r.amount} onChange={(e) => upd(i, "amount", e.target.value)} /></td>
      <td><input aria-label="Original price" className="input" inputMode="decimal" value={r.compare} onChange={(e) => upd(i, "compare", e.target.value)} /></td></tr>)}</tbody></table></div>
    <div className="flex gap-2"><button className="btn btn-ghost" onClick={() => setRows([...rows, { currency: "INR", license_kind: "personal", country: "", amount: "", compare: "" }])}>Add price row</button><button className="btn" onClick={save}>Save prices</button></div></div>);
}

export function SystemTab({ d, reload, say }: { d: any; reload: () => void; say: (m: string) => void }) {
  const act = async (path: string, body?: unknown) => { try { await api(path, { method: "POST", body }); reload(); } catch (e) { say((e as Error).message); } };
  return (<div className="flex flex-col gap-4">
    <div className="grid sm:grid-cols-4 gap-3 text-sm"><div className="card p-3">Database<b className="block text-lg">{d.health.database}</b></div><div className="card p-3">Stored files<b className="block text-lg">{d.health.storage_files}</b></div>
      <div className="card p-3">Storage used<b className="block text-lg">{(d.health.storage_bytes / 1048576).toFixed(1)} MB</b></div><div className="card p-3">Files not scanned clean<b className="block text-lg">{d.health.quarantined_files}</b></div></div>
    <section><h2 className="font-bold mb-2">Malware scanner</h2>
      <p className={`card p-3 text-sm ${d.scanner.configured && d.scanner.reachable ? "" : "bg-[#fff4d6]"}`}>{d.scanner.configured ? (d.scanner.reachable ? `Connected — ${d.scanner.version}` : `Configured but unreachable. ${d.scanner.note}`) : d.scanner.note}</p></section>
    <section><h2 className="font-bold mb-2">Quarantine and scan review</h2><ul className="flex flex-col gap-2">{d.quarantine.length === 0 && <li className="card p-3 text-sm">Every stored file is scanned clean.</li>}
      {d.quarantine.map((f: any) => <li key={f.id} className="card p-3 text-sm flex flex-wrap justify-between gap-2"><span><b>{f.filename}</b> · {f.product} v{f.version} · <span className="rounded bg-[#eee8dc] px-1">{f.scan_status}</span>{f.scan_detail ? ` · ${f.scan_detail}` : ""}</span>
        <span className="flex gap-2"><button className="btn btn-ghost" onClick={() => act(`/api/admin/files/${f.id}/rescan`)}>Rescan</button>
          {f.scan_status !== "infected" && <button className="btn btn-ghost" onClick={() => { const r = prompt("Owner release — reason (min 10 characters)"); if (r) act(`/api/admin/files/${f.id}/release`, { reason: r }); }}>Release (owner)</button>}
          {f.scan_status === "infected" && <button className="btn" onClick={() => confirm("Delete this infected file permanently?") && act(`/api/admin/files/${f.id}/purge`)}>Purge</button>}</span></li>)}</ul></section>
    <section><h2 className="font-bold mb-2">AI jobs</h2><p className="text-sm text-ink/85">{d.jobs.length} job(s). AI is disabled unless a provider is configured; every output needs human approval.</p></section>
    {d.users && <section><h2 className="font-bold mb-2">Accounts ({d.users.length})</h2><div className="overflow-x-auto"><table className="w-full text-sm card"><tbody>{d.users.map((u: any) => <tr key={u.id} className="border-t"><td className="p-2">{u.email}</td><td>{u.role}</td><td>{u.mfa_enabled ? "MFA on" : "MFA off"}</td><td className="p-2 text-right"><button className="underline" onClick={() => confirm(u.is_active ? `Suspend ${u.email}? They are signed out at once and cannot sign in.` : `Restore ${u.email}?`) && act(`/api/admin/users/${u.id}/active`, { active: !u.is_active })}>{u.is_active ? "Suspend" : "Restore"}</button></td></tr>)}</tbody></table></div></section>}</div>);
}

const ACCOUNT: Record<string, string> = { gateway_clearing: "Payment gateway", platform_commission: "Platform commission", direct_revenue: "Direct revenue", seller_payable: "Owed to sellers", affiliate_payable: "Owed to affiliates", tax_payable: "Tax payable", settlement_cash: "Paid to sellers" };

export function LedgerTab({ d, say }: { d: any; say: (m: string) => void }) {
  const [rows, setRows] = useState<{ total: number; items: any[] } | null>(null);
  const [order, setOrder] = useState("");
  const load = async (offset = 0, no = order) => { try { const r = await api(`/api/admin/ledger/entries?limit=50&offset=${offset}${no.trim() ? `&order=${encodeURIComponent(no.trim())}` : ""}`); setRows((p) => (offset && p ? { total: r.total, items: [...p.items, ...r.items] } : r)); } catch (e) { say((e as Error).message); } };
  useEffect(() => { load(); }, []);
  return (<div className="flex flex-col gap-3">
    <p className={`card p-4 ${d.ok ? "text-ok" : "text-bad"}`}>{d.ok ? "✔ Ledger balanced: every transaction nets to zero and every paid order reconciles." : `✖ Discrepancies — transactions: ${d.unbalanced_txns.join(", ") || "none"}; orders: ${d.mismatched_orders.join(", ") || "none"}`}</p>
    <form className="flex gap-2 max-w-md" onSubmit={(e) => { e.preventDefault(); load(); }}><input className="input" placeholder="Order number (AMW-…)" aria-label="Filter by order number" value={order} onChange={(e) => setOrder(e.target.value)} /><button className="btn btn-ghost">Filter</button></form>
    <div className="overflow-x-auto" tabIndex={0} role="region" aria-label="Ledger entries"><table className="w-full text-sm card"><thead><tr className="text-left"><th className="p-2">Date</th><th className="p-2">Type</th><th className="p-2">Account</th><th className="p-2">Order</th><th className="p-2 text-right">Debit</th><th className="p-2 text-right">Credit</th></tr></thead>
      <tbody>{rows?.items.length === 0 && <tr><td className="p-3" colSpan={6}>No entries.</td></tr>}
        {rows?.items.map((e) => <tr key={e.id} className="border-t"><td className="p-2 whitespace-nowrap">{new Date(e.created_at).toLocaleString()}</td><td className="p-2">{e.type}</td><td className="p-2">{ACCOUNT[e.account] ?? e.account}</td><td className="p-2 whitespace-nowrap">{e.order ?? "—"}</td>
          <td className="p-2 text-right tabular-nums">{e.amount_minor > 0 ? money(e.amount_minor, e.currency) : ""}</td><td className="p-2 text-right tabular-nums">{e.amount_minor < 0 ? money(-e.amount_minor, e.currency) : ""}</td></tr>)}</tbody></table></div>
    {rows && rows.items.length < rows.total && <button className="btn btn-ghost w-fit" onClick={() => load(rows.items.length)}>Show more ({rows.items.length} / {rows.total})</button>}</div>);
}

export function ReviewsPanel({ rows, act }: { rows: any[]; act: (path: string, body?: unknown) => Promise<void> }) {
  return (<section><h2 className="font-bold mb-2">Customer reviews</h2><ul className="flex flex-col gap-2">{rows.length === 0 && <li className="card p-4">No reviews.</li>}
    {rows.map((r) => <li key={r.id} className="card p-3 flex flex-wrap justify-between gap-2"><span className="min-w-0"><b>{r.product}</b> · ★ {r.rating} · <span className={r.status === "hidden" ? "text-bad" : ""}>{r.status}</span><span className="block text-sm break-words">{r.body || "(no text)"}</span></span>
      {r.status === "visible" ? <button className="btn btn-ghost" onClick={() => { const x = prompt("Reason for hiding (abusive, unlawful, spam…). It is recorded in the audit log."); if (x?.trim()) act(`/api/admin/reviews/${r.id}/status`, { status: "hidden", reason: x.trim() }); }}>Hide</button>
        : <button className="btn btn-ghost" onClick={() => act(`/api/admin/reviews/${r.id}/status`, { status: "visible" })}>Show again</button>}</li>)}</ul></section>);
}
