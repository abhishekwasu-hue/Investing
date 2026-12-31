"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import ProductCard from "@/components/ProductCard";
import { api, ApiError, loginUrl, Product } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { Skeleton, useFeedback } from "@/components/ui";

export default function Wishlist() {
  const [items, setItems] = useState<Product[] | null>(null);
  const [err, setErr] = useState("");
  const router = useRouter();
  const { t } = useLang();
  const { toast } = useFeedback();
  const load = () => api<Product[]>("/api/wishlist").then(setItems).catch((e) => e instanceof ApiError && e.status === 401 ? router.push(loginUrl()) : setErr(e.message));
  useEffect(() => { load(); }, []);
  const remove = async (id: number) => { try { await api(`/api/wishlist/${id}`, { method: "DELETE" }); toast(t("wish_del")); load(); } catch (e) { toast((e as Error).message, "bad"); } };
  return (<div><h1 className="text-2xl font-bold mb-3">{t("wishlist")}</h1>
    {err && <p role="alert" className="text-bad">{err}</p>}{!items && !err && <Skeleton />}
    {items?.length === 0 && <div className="card p-8 text-center"><p>{t("wish_empty")}</p><Link href="/search" className="btn mt-4">{t("browse_all")}</Link></div>}
    <div className="grid grid-cols-2 md:grid-cols-4 gap-3">{items?.map((p) => <div key={p.id} className="flex flex-col gap-1"><div className="grid grow"><ProductCard p={p} /></div>
      <button className="link text-sm self-start" onClick={() => remove(p.id)}>{t("remove")}</button></div>)}</div></div>);
}
