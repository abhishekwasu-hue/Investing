"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import ProductCard from "@/components/ProductCard";
import { api, ApiError, loginUrl, Product } from "@/lib/api";

export default function Wishlist() {
  const [items, setItems] = useState<Product[] | null>(null);
  const router = useRouter();
  const load = () => api<Product[]>("/api/wishlist").then(setItems).catch((e) => e instanceof ApiError && e.status === 401 ? router.push(loginUrl()) : setItems([]));
  useEffect(() => { load(); }, []);
  return (<div><h1 className="text-2xl font-bold mb-3">Wishlist</h1>
    {items?.length === 0 && <p className="card p-6">Nothing saved yet. Use the ♡ button on a product page.</p>}
    <div className="grid grid-cols-2 md:grid-cols-4 gap-3">{items?.map((p) => <div key={p.id} className="flex flex-col gap-1"><ProductCard p={p} />
      <button className="underline text-sm self-start" onClick={async () => { await api(`/api/wishlist/${p.id}`, { method: "DELETE" }); load(); }}>Remove</button></div>)}</div></div>);
}
