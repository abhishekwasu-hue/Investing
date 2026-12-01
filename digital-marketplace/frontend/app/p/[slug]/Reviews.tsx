"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { useLang } from "@/components/LangProvider";

type Review = { rating: number; body: string; seller_reply: string | null; created_at: string; verified_purchase: boolean };
export default function Reviews({ slug, productId }: { slug: string; productId: number }) {
  const { t } = useLang();
  const [list, setList] = useState<Review[]>([]);
  const [f, setF] = useState({ rating: 5, body: "" });
  const [msg, setMsg] = useState("");
  const load = () => api<Review[]>(`/api/products/${slug}/reviews`).then(setList).catch(() => {});
  useEffect(() => { load(); }, [slug]);
  const submit = async (e: React.FormEvent) => { e.preventDefault(); setMsg("");
    try { await api(`/api/products/${productId}/reviews`, { method: "POST", body: f }); setMsg("Thanks for your review."); setF({ rating: 5, body: "" }); load(); }
    catch (x) { setMsg((x as Error).message.includes("verified") ? "Only customers who bought this product can review it." : (x as Error).message); } };
  return (<section className="mt-8 max-w-3xl" aria-label="Reviews"><h2 className="text-xl font-bold mb-2">{t("reviews")}</h2>
    {list.length === 0 && <p className="text-ink/85">{t("no_reviews")}.</p>}
    <ul className="flex flex-col gap-2">{list.map((r, i) => <li key={i} className="card p-3"><span aria-label={`${r.rating} out of 5`}>{"★".repeat(r.rating)}{"☆".repeat(5 - r.rating)}</span> <span className="text-xs text-ink/80">Verified purchase</span>
      <p className="mt-1">{r.body}</p>{r.seller_reply && <p className="mt-1 text-sm text-ink/85">Seller reply: {r.seller_reply}</p>}</li>)}</ul>
    <form onSubmit={submit} className="card p-3 mt-3 flex flex-col gap-2"><h3 className="font-semibold">Write a review (purchasers only)</h3>
      <label className="text-sm">Rating<select className="input mt-1" value={f.rating} onChange={(e) => setF({ ...f, rating: Number(e.target.value) })}>{[5, 4, 3, 2, 1].map((n) => <option key={n} value={n}>{n}</option>)}</select></label>
      <textarea className="input py-2" rows={3} maxLength={4000} value={f.body} onChange={(e) => setF({ ...f, body: e.target.value })} aria-label="Review text" /><button className="btn w-fit">Submit review</button><p role="status" className="text-sm">{msg}</p></form></section>);
}
