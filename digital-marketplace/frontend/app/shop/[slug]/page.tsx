import type { Metadata } from "next";
import { notFound } from "next/navigation";
import ProductCard from "@/components/ProductCard";
import { cookies } from "next/headers";
import { isLang, t } from "@/lib/i18n";
import { fill } from "@/lib/i18n_ux";
import { api, ApiError, Product } from "@/lib/api";

export const dynamic = "force-dynamic";
type Shop = { slug: string; name: string; description: string; has_logo: boolean; has_banner: boolean };
const get = (slug: string) => api<Shop>(`/api/shops/${slug}`).catch((e) => { if (e instanceof ApiError && e.status === 404) return null; throw e; });
export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> { const s = await get((await params).slug).catch(() => null); return s ? { title: s.name, description: s.description.slice(0, 155) } : {}; }
export default async function ShopPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params; const s = await get(slug); if (!s) notFound();
  const { items, total } = await api<{ items: Product[]; total: number }>(`/api/products?shop=${slug}&limit=48`);
  const ck = (await cookies()).get("amw_lang")?.value; const L = isLang(ck) ? ck : "en";
  return (<div>{s.has_banner && <img src={`/api/shops/${slug}/banner`} alt="" className="w-full max-h-56 object-cover rounded-2xl" />}
    <div className="flex items-center gap-3 mt-4">{s.has_logo && <img src={`/api/shops/${slug}/logo`} alt={`${s.name} logo`} className="h-16 w-16 rounded-full object-cover border" />}<div><h1 className="text-3xl font-extrabold">{s.name}</h1><p className="text-ink/85 max-w-2xl">{s.description}</p></div></div>
    <p className="text-sm text-ink/85 mt-4">{fill(t(L, "n_products"), total)}</p>
    {items.length === 0 ? <p className="card p-6 mt-2">{t(L, "none_yet")}</p> : <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mt-2">{items.map((p) => <ProductCard key={p.id} p={p} />)}</div>}</div>);
}
