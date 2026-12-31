"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, ApiError, loginUrl, money } from "@/lib/api";
import { useLang } from "@/components/LangProvider";

export default function Library() {
  const [lib, setLib] = useState<any[] | null>(null);
  const [orders, setOrders] = useState<any[]>([]);
  const [msg, setMsg] = useState("");
  const router = useRouter();
  const { t, locale } = useLang();
  const load = () => Promise.all([api("/api/library"), api("/api/orders")]).then(([l, o]) => { setLib(l); setOrders(o); })
    .catch((e) => e instanceof ApiError && e.status === 401 ? router.push(loginUrl()) : setMsg(e.message));
  useEffect(() => { load(); }, []);
  const download = async (e: any, f: any) => {
    setMsg("");
    try { const { url } = await api(`/api/library/${e.entitlement_id}/files/${f.id}/link`, { method: "POST" }); window.location.href = url; setTimeout(load, 1500); }
    catch (x) { setMsg((x as Error).message); }
  };
  return (<div><h1 className="text-2xl font-bold mb-3">{t("my_library")}</h1>
    {lib?.length === 0 && <p className="card p-6">{t("no_purchases")}</p>}
    <ul className="grid gap-3 sm:grid-cols-2">{lib?.map((e) => <li key={e.entitlement_id} className="card p-4 min-w-0"><b>{e.product.title}</b>
      <div className="text-sm text-ink/80">{e.license_kind} licence · up to {e.max_downloads_per_file} downloads per file{e.license_key ? ` · key ${e.license_key}` : ""}</div>
      {e.product.kind === "bundle" && e.files.length === 0 && <p className="mt-2 text-sm text-ink/85">Set — every title in this bundle is listed in your library.</p>}
      <div className="mt-2 flex flex-col gap-2">{e.files.map((f: any) => <button key={f.id} className="btn btn-ghost justify-between gap-3 text-left max-w-full" onClick={() => download(e, f)}><span className="min-w-0 break-all">{f.filename}</span><span className="shrink-0">{t("download")}</span></button>)}</div></li>)}</ul>
    <details className="card p-3 mt-3 text-sm"><summary className="font-semibold cursor-pointer">{t("trouble_title")}</summary><p className="mt-2 text-ink/85">{t("trouble_text")}</p></details>
    <p role="alert" className="text-bad mt-2">{msg}</p>
    <h2 className="text-xl font-bold mt-8 mb-2">{t("purchase_history")}</h2>
    <ul className="flex flex-col gap-2">{orders.map((o) => <li key={o.id} className="card p-3 flex justify-between flex-wrap gap-2"><a className="underline" href={`/orders/${o.number}`}>{o.number} · {new Date(o.created_at).toLocaleDateString()}</a><span>{money(o.total_minor, o.currency, locale)} · <b>{o.status}</b>{["paid", "partially_refunded"].includes(o.status) && <> · <button className="underline" onClick={async () => { try { await api(`/api/orders/${o.number}/resend-email`, { method: "POST" }); setMsg("Receipt sent to your email."); } catch (x) { setMsg((x as Error).message); } }}>{t("email_me_receipt")}</button></>}</span></li>)}</ul></div>);
}
