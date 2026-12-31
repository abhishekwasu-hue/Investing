"use client";
import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import Link from "next/link";
import { api, ApiError, loginUrl, money } from "@/lib/api";

export default function OrderPage() {
  const { number } = useParams<{ number: string }>();
  const router = useRouter();
  const [o, setO] = useState<any>(null);
  const [err, setErr] = useState("");
  useEffect(() => { api(`/api/orders/${number}`).then(setO).catch((e) => e instanceof ApiError && e.status === 401 ? router.push(loginUrl()) : setErr(e.status === 404 ? "Order not found." : e.message)); }, [number]);
  if (err) return <p role="alert" className="text-bad">{err}</p>;
  if (!o) return <p>Loading…</p>;
  return (<div className="max-w-2xl"><h1 className="text-2xl font-bold">Order {o.number}</h1>
    <p className="mt-1 text-sm text-ink/85">Placed {new Date(o.created_at).toLocaleString()} · Status: <b>{o.status}</b>{o.payment ? ` · Payment: ${o.payment.provider}${o.payment.sandbox ? " (sandbox)" : ""}` : ""}</p>
    <div className="card mt-4 overflow-x-auto"><table className="w-full text-sm"><thead><tr className="text-left"><th className="p-3">Item</th><th>Licence</th><th className="text-right p-3">Amount</th></tr></thead>
      <tbody>{o.items.map((i: any) => <tr key={i.id} className="border-t"><td className="p-3">{i.title}</td><td>{i.license_kind}</td><td className="p-3 text-right">{money(i.net_minor, o.currency)}{i.refunded_minor ? <span className="text-bad"> (refunded {money(i.refunded_minor, o.currency)})</span> : null}</td></tr>)}</tbody>
      <tfoot><tr className="border-t"><td className="p-3" colSpan={2}>Subtotal</td><td className="p-3 text-right">{money(o.subtotal_minor, o.currency)}</td></tr>
        {o.discount_minor > 0 && <tr><td className="p-3" colSpan={2}>Discount</td><td className="p-3 text-right text-ok">−{money(o.discount_minor, o.currency)}</td></tr>}
        <tr><td className="p-3" colSpan={2}>Tax</td><td className="p-3 text-right">{money(o.tax_minor, o.currency)}</td></tr>
        <tr className="font-bold border-t"><td className="p-3" colSpan={2}>Total</td><td className="p-3 text-right">{money(o.total_minor, o.currency)}</td></tr></tfoot></table></div>
    {o.invoice && <p className="mt-3 text-sm">Invoice record <b>{o.invoice.number}</b> — <span className="rounded bg-[#fff4d6] px-2 py-0.5">{o.invoice.legal_review_status === "not_reviewed" ? "not a tax invoice: tax format pending legal review" : o.invoice.legal_review_status}</span></p>}
    <div className="mt-4 flex gap-2">{["paid", "partially_refunded"].includes(o.status) && <Link href="/library" className="btn">Download my files</Link>}<Link href="/help" className="btn btn-ghost">Need help with this order?</Link></div></div>);
}
