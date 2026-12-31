"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { api, ApiError, fileSize, loginUrl, money } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { OrderBadge, Skeleton, Thumb, useFeedback } from "@/components/ui";
import { fill } from "@/lib/i18n_ux";

const ext = (n: string) => (n.includes(".") ? n.split(".").pop()! : "file").toLowerCase();
const ORDER = ["pdf", "epub", "zip", "docx", "xlsx", "pptx"];
const rank = (n: string) => { const i = ORDER.indexOf(ext(n)); return i < 0 ? 99 : i; };

export default function Library() {
  const [lib, setLib] = useState<any[] | null>(null);
  const [orders, setOrders] = useState<any[]>([]);
  const [err, setErr] = useState("");
  const [q, setQ] = useState("");
  const [paid, setPaid] = useState("");
  const { toast } = useFeedback();
  const router = useRouter();
  const { t, locale } = useLang();
  const load = () => Promise.all([api("/api/library"), api("/api/orders")]).then(([l, o]) => { setLib(l); setOrders(o); })
    .catch((e) => e instanceof ApiError && e.status === 401 ? router.push(loginUrl()) : setErr(e.message));
  useEffect(() => { setPaid(new URLSearchParams(window.location.search).get("paid") ?? ""); load(); }, []);
  const download = async (e: any, f: any) => {
    try { const { url } = await api(`/api/library/${e.entitlement_id}/files/${f.id}/link`, { method: "POST" }); window.location.href = url; setTimeout(load, 1500); }
    catch (x) { toast((x as Error).message, "bad"); }
  };
  const resend = async (n: string) => { try { await api(`/api/orders/${n}/resend-email`, { method: "POST" }); toast(t("receipt_sent")); } catch (x) { toast((x as Error).message, "bad"); } };
  const File = ({ e, f }: { e: any; f: any }) => <button className="flex w-full items-center gap-3 rounded-lg border p-2 text-start text-sm hover:bg-paper disabled:opacity-60" disabled={f.downloads_remaining === 0} onClick={() => download(e, f)}>
    <span className="badge badge-info uppercase w-14 text-center shrink-0">{ext(f.filename)}</span>
    <span className="min-w-0 grow"><span className="block break-all font-medium">{f.filename}</span><span className={`text-xs ${f.downloads_remaining === 0 ? "text-bad" : "text-ink/80"}`}>{fileSize(f.size_bytes)} · {fill(t("n_left"), f.downloads_remaining)}</span></span>
    <span className="shrink-0 text-brand font-semibold">{t("download")}</span></button>;
  const justPaid = orders.find((o) => o.number === paid && o.status === "paid"); // the address alone never claims a payment: the order must really be paid
  const shown = lib?.filter((e) => e.product.title.toLowerCase().includes(q.trim().toLowerCase())).sort((a, b) => Number(b.product.kind === "bundle") - Number(a.product.kind === "bundle"));
  return (<div>
    {justPaid && <div role="status" className="mb-4 rounded-xl bg-[#dcf5e4] text-[#11602f] p-4 flex flex-wrap items-center justify-between gap-2"><b>✓ {t("paid_title")}</b><Link href={`/orders/${justPaid.number}`} className="link">{t("view_receipt")}</Link></div>}
    <div className="flex flex-wrap items-center justify-between gap-3 mb-3"><h1 className="text-2xl font-bold">{t("my_library")}{lib && lib.length > 0 && <span className="ms-2 text-base font-normal text-ink/80">{fill(t("n_products"), lib.length)}</span>}</h1>
      {lib && lib.length > 5 && <input type="search" className="input sm:!w-72" placeholder={t("find_library")} aria-label={t("find_library")} value={q} onChange={(e) => setQ(e.target.value)} />}</div>
    {err && <p role="alert" className="text-bad">{err}</p>}
    {!lib && !err && <Skeleton n={3} className="h-32" />}
    {lib?.length === 0 && <div className="card p-8 text-center"><p>{t("no_purchases")}</p><Link href="/search" className="btn mt-4">{t("browse_all")}</Link></div>}
    {shown?.length === 0 && lib!.length > 0 && <p className="card p-6">{t("no_match")}</p>}
    <ul className="grid gap-3 lg:grid-cols-2 items-start">{shown?.map((e) => { const files = [...e.files].sort((a: any, b: any) => rank(a.filename) - rank(b.filename) || b.size_bytes - a.size_bytes); /* the main book first: PDF, then the largest */ const set = e.product.kind === "bundle" && files.length === 0;
      return <li key={e.entitlement_id} className={`card p-3 min-w-0 ${set ? "lg:col-span-2" : ""}`}><div className="flex gap-3"><Thumb p={e.product} className={set ? "w-12" : "w-16"} /><div className="min-w-0">
        <b className="block leading-snug">{e.product.title}</b>
        <p className="text-sm text-ink/80">{set ? t("set_note") : <>{t(e.license_kind === "commercial" ? "lic_commercial" : "lic_personal")} · {fill(t("n_files"), files.length)}</>}</p>
        {e.license_key && <p className="text-xs text-ink/80 break-all">{t("lic_key")}: <code>{e.license_key}</code></p>}</div></div>
        {files.length > 0 && <div className="mt-3 flex flex-col gap-2">{files.slice(0, 1).map((f: any) => <File key={f.id} e={e} f={f} />)}
          {files.length > 1 && <details><summary className="link text-sm">+ {fill(t("n_files"), files.length - 1)}</summary><div className="mt-2 flex flex-col gap-2">{files.slice(1).map((f: any) => <File key={f.id} e={e} f={f} />)}</div></details>}</div>}</li>; })}</ul>
    {lib && lib.length > 0 && <details className="card p-3 mt-3 text-sm"><summary className="font-semibold">{t("trouble_title")}</summary><p className="mt-2 text-ink/85">{t("trouble_text")}</p></details>}
    {orders.length > 0 && <><h2 className="text-xl font-bold mt-8 mb-2">{t("purchase_history")}</h2>
      <ul className="card divide-y">{orders.map((o) => <li key={o.id} className="p-3 flex flex-wrap items-center gap-x-3 gap-y-1"><Link className="link font-medium" href={`/orders/${o.number}`}>{o.number}</Link><span className="text-sm text-ink/80">{new Date(o.created_at).toLocaleDateString(locale)}</span><OrderBadge s={o.status} />
        <b className="ms-auto">{money(o.total_minor, o.currency, locale)}</b>{["paid", "partially_refunded"].includes(o.status) && <button className="link text-sm" onClick={() => resend(o.number)}>{t("email_me_receipt")}</button>}</li>)}</ul></>}</div>);
}
