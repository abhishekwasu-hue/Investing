"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { api, ApiError, loginUrl, money } from "@/lib/api";
import { useLang } from "@/components/LangProvider";

const COUNTRIES = ["IN", "US", "GB", "AE", "SG", "AU", "CA", "DE", "FR", "ES", "BR", "JP", "CN", "SA"];
export default function Account() {
  const router = useRouter();
  const { t } = useLang();
  const [me, setMe] = useState<any>(null);
  const [orders, setOrders] = useState<any[]>([]);
  const [msg, setMsg] = useState("");
  const [pw, setPw] = useState({ current_password: "", new_password: "" });
  useEffect(() => { Promise.all([api("/api/auth/me"), api("/api/orders")]).then(([m, o]) => { setMe(m); setOrders(o); }).catch((e) => e instanceof ApiError && e.status === 401 ? router.push(loginUrl()) : setMsg(e.message)); }, []);
  const save = async (e: React.FormEvent) => { e.preventDefault(); setMsg(""); try { setMe(await api("/api/auth/me", { method: "PATCH", body: { display_name: me.display_name, country: me.country } })); setMsg("Profile saved."); } catch (x) { setMsg((x as Error).message); } };
  const change = async (e: React.FormEvent) => { e.preventDefault(); setMsg(""); try { await api("/api/auth/change-password", { method: "POST", body: pw }); window.location.href = "/login"; } catch (x) { setMsg((x as Error).message); } };
  if (!me) return <p>{msg || "Loading…"}</p>;
  return (<div className="grid gap-6 md:grid-cols-2"><h1 className="text-2xl font-bold md:col-span-2">My account</h1>
    <form onSubmit={save} className="card p-4 flex flex-col gap-3"><h2 className="font-bold">Profile</h2>
      <p className="text-sm text-ink/85">Email: <b>{me.email}</b></p>
      {!me.email_verified && <p role="status" className="text-sm rounded-lg bg-[#fff4d6] p-2">{t("verify_notice")} <button type="button" className="underline" onClick={async () => { await api("/api/auth/resend-verification", { method: "POST" }).catch(() => {}); setMsg("Verification email sent."); }}>{t("resend")}</button></p>}
      <label className="text-sm font-semibold">Name<input className="input mt-1" value={me.display_name} onChange={(e) => setMe({ ...me, display_name: e.target.value })} autoComplete="name" /></label>
      <label className="text-sm font-semibold">Country (used for regional pricing)<select className="input mt-1" value={me.country} onChange={(e) => setMe({ ...me, country: e.target.value })}>{[...new Set([me.country, ...COUNTRIES])].map((c) => <option key={c}>{c}</option>)}</select></label>
      <button className="btn w-fit">Save profile</button></form>
    <form onSubmit={change} className="card p-4 flex flex-col gap-3"><h2 className="font-bold">Change password</h2>
      <label className="text-sm font-semibold">Current password<input className="input mt-1" type="password" required autoComplete="current-password" value={pw.current_password} onChange={(e) => setPw({ ...pw, current_password: e.target.value })} /></label>
      <label className="text-sm font-semibold">New password (10+ characters)<input className="input mt-1" type="password" minLength={10} required autoComplete="new-password" value={pw.new_password} onChange={(e) => setPw({ ...pw, new_password: e.target.value })} /></label>
      <button className="btn w-fit">Change password</button></form>
    <section className="md:col-span-2"><h2 className="font-bold mb-2">Orders</h2>{orders.length === 0 && <p className="card p-4 text-ink/85">No orders yet.</p>}
      <ul className="flex flex-col gap-2">{orders.map((o) => <li key={o.id}><Link href={`/orders/${o.number}`} className="card p-3 flex flex-wrap justify-between gap-2"><span>{o.number} · {new Date(o.created_at).toLocaleDateString()}</span><span>{money(o.total_minor, o.currency)} · <b>{o.status}</b></span></Link></li>)}</ul>
      <Link href="/library" className="btn mt-3 w-fit">Go to my library</Link></section>
    <p role="status" className="md:col-span-2 text-sm">{msg}</p></div>);
}
