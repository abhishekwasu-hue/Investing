"use client";
import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import Link from "next/link";
import { api, ApiError, loginUrl, money } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { OrderBadge, Skeleton } from "@/components/ui";

export default function OrderPage() {
  const { number } = useParams<{ number: string }>();
  const router = useRouter();
  const { t, locale } = useLang();
  const [o, setO] = useState<any>(null);
  const [err, setErr] = useState("");
  useEffect(() => { api(`/api/orders/${number}`).then(setO).catch((e) => e instanceof ApiError && e.status === 401 ? router.push(loginUrl()) : setErr(e.status === 404 ? t("nf_title") : e.message)); }, [number]);
  if (err) return <p role="alert" className="text-bad">{err}</p>;
  if (!o) return <Skeleton />;
  const m = (n: number) => money(n, o.currency, locale);
  return (<div className="max-w-2xl"><Link href="/account" className="link text-sm">{t("my_account")}</Link><h1 className="text-2xl font-bold break-words">{t("order")} {o.number}</h1>
    <p className="mt-1 text-sm text-ink/85 flex flex-wrap items-center gap-2"><OrderBadge s={o.status} />{new Date(o.created_at).toLocaleString(locale, { dateStyle: "medium", timeStyle: "short" })}{o.payment && <span className="capitalize">· {o.payment.provider}{o.payment.sandbox ? " (test mode)" : ""}</span>}</p>
    <div className="card mt-4 p-4"><table className="w-full text-sm"><thead><tr className="text-start"><th className="text-start pb-2">{t("item")}</th><th className="text-end pb-2">{t("amount")}</th></tr></thead>
      <tbody>{o.items.map((i: any) => <tr key={i.id} className="border-t align-top"><td className="py-2 pe-3">{i.title}<span className="block text-xs text-ink/80">{t(i.license_kind === "commercial" ? "lic_commercial" : "lic_personal")}</span></td><td className="py-2 text-end whitespace-nowrap">{m(i.net_minor)}{i.refunded_minor ? <span className="block text-xs text-bad">{t("st_refunded")} {m(i.refunded_minor)}</span> : null}</td></tr>)}</tbody>
      <tfoot><tr className="border-t"><td className="pt-2">{t("subtotal")}</td><td className="pt-2 text-end">{m(o.subtotal_minor)}</td></tr>
        {o.discount_minor > 0 && <tr className="text-ok"><td className="pt-1">{t("discount")}</td><td className="pt-1 text-end">−{m(o.discount_minor)}</td></tr>}
        <tr><td className="py-1">{t("tax")}</td><td className="py-1 text-end">{m(o.tax_minor)}</td></tr>
        <tr className="font-bold border-t text-base"><td className="pt-2">{t("total")}</td><td className="pt-2 text-end">{m(o.total_minor)}</td></tr></tfoot></table></div>
    {o.invoice && <p className="mt-3 text-sm">Invoice record <b>{o.invoice.number}</b> — <span className="rounded bg-[#fff4d6] px-2 py-0.5">{o.invoice.legal_review_status === "not_reviewed" ? "not a tax invoice: tax format pending legal review" : o.invoice.legal_review_status}</span></p>}
    <div className="mt-4 flex flex-wrap gap-2">{["paid", "partially_refunded"].includes(o.status) && <Link href="/library" className="btn">{t("open_library")}</Link>}<Link href={`/help?order=${encodeURIComponent(o.number)}#contact`} className="btn btn-ghost">{t("order_help")}</Link></div></div>);
}
