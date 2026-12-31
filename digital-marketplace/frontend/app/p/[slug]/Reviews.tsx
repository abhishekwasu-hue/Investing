"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { useFeedback } from "@/components/ui";

type Review = { rating: number; body: string; seller_reply: string | null; created_at: string; verified_purchase: boolean };
export default function Reviews({ slug, productId }: { slug: string; productId: number }) {
  const { t, locale } = useLang();
  const { toast } = useFeedback();
  const [list, setList] = useState<Review[]>([]);
  const [owned, setOwned] = useState(false);
  const [f, setF] = useState({ rating: 5, body: "" });
  const load = () => api<Review[]>(`/api/products/${slug}/reviews`).then(setList).catch(() => {});
  useEffect(() => { load(); api("/api/auth/me").then(() => api(`/api/library/owns/${productId}`)).then((r) => setOwned(r.owned)).catch(() => {}); }, [slug, productId]);
  const submit = async (e: React.FormEvent) => { e.preventDefault();
    try { await api(`/api/products/${productId}/reviews`, { method: "POST", body: f }); toast(t("review_thanks")); setF({ rating: 5, body: "" }); load(); }
    catch (x) { toast((x as Error).message, "bad"); } };
  return (<section className="mt-8 max-w-3xl" aria-label="Reviews"><h2 className="text-xl font-bold mb-2">{t("reviews")}</h2>
    {list.length === 0 && <p className="text-ink/85">{t("no_reviews")}.</p>}
    <ul className="flex flex-col gap-2">{list.map((r, i) => <li key={i} className="card p-3"><div className="flex flex-wrap items-center gap-2 text-sm"><span role="img" aria-label={`${r.rating} out of 5`} className="text-[#8a5a00]">{"★".repeat(r.rating)}{"☆".repeat(5 - r.rating)}</span><span className="badge badge-ok">{t("verified")}</span><span className="text-ink/80">{new Date(r.created_at).toLocaleDateString(locale)}</span></div>
      <p className="mt-1">{r.body}</p>{r.seller_reply && <p className="mt-2 border-s-4 ps-3 text-sm text-ink/85"><b>{t("seller_reply")}:</b> {r.seller_reply}</p>}</li>)}</ul>
    {owned ? <form onSubmit={submit} className="card p-4 mt-3 flex flex-col gap-3"><h3 className="font-semibold">{t("write_review")}</h3>
      <label className="text-sm font-semibold">{t("rating")}<select className="input mt-1" value={f.rating} onChange={(e) => setF({ ...f, rating: Number(e.target.value) })}>{[5, 4, 3, 2, 1].map((n) => <option key={n} value={n}>{"★".repeat(n)} {n}</option>)}</select></label>
      <label className="text-sm font-semibold">{t("your_review")}<textarea className="input py-2 mt-1" rows={3} maxLength={4000} value={f.body} onChange={(e) => setF({ ...f, body: e.target.value })} /></label><button className="btn w-fit">{t("submit_review")}</button></form>
      : <p className="mt-3 text-sm text-ink/85">{t("buyers_only")}</p>}</section>);
}
