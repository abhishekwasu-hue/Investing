"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { api, ApiError, loginUrl, money, regionName } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { OrderBadge, Password, Skeleton, useFeedback } from "@/components/ui";

const COUNTRIES = ["IN", "US", "GB", "AE", "SG", "AU", "CA", "DE", "FR", "ES", "BR", "JP", "CN", "SA"];
export default function Account() {
  const router = useRouter();
  const { t, locale } = useLang();
  const { toast } = useFeedback();
  const [me, setMe] = useState<any>(null);
  const [orders, setOrders] = useState<any[]>([]);
  const [err, setErr] = useState("");
  const [pw, setPw] = useState({ current_password: "", new_password: "" });
  useEffect(() => { Promise.all([api("/api/auth/me"), api("/api/orders")]).then(([m, o]) => { setMe(m); setOrders(o); }).catch((e) => e instanceof ApiError && e.status === 401 ? router.push(loginUrl()) : setErr(e.message)); }, []);
  const save = async (e: React.FormEvent) => { e.preventDefault(); try { setMe(await api("/api/auth/me", { method: "PATCH", body: { display_name: me.display_name, country: me.country } })); toast(t("saved")); } catch (x) { toast((x as Error).message, "bad"); } };
  const change = async (e: React.FormEvent) => { e.preventDefault(); try { await api("/api/auth/change-password", { method: "POST", body: pw }); window.location.href = "/login?changed=1"; } catch (x) { toast((x as Error).message, "bad"); } };
  if (!me) return err ? <p role="alert" className="text-bad">{err}</p> : <Skeleton />;
  return (<div className="grid gap-5 md:grid-cols-2 items-start"><h1 className="text-2xl font-bold md:col-span-2">{t("my_account")}</h1>
    {!me.email_verified && <p className="md:col-span-2 text-sm rounded-xl bg-[#fff4d6] p-3">{t("verify_notice")} <button type="button" className="link font-semibold" onClick={async () => { try { await api("/api/auth/resend-verification", { method: "POST" }); toast(t("mail_sent")); } catch (x) { toast((x as Error).message, "bad"); } }}>{t("resend")}</button></p>}
    <section className="md:col-span-2"><div className="flex items-center justify-between mb-2"><h2 className="font-bold">{t("orders")}</h2><Link href="/library" className="link text-sm">{t("open_library")}</Link></div>
      {orders.length === 0 ? <p className="card p-4 text-ink/85">{t("no_orders")}</p>
        : <ul className="card divide-y">{orders.map((o) => <li key={o.id}><Link href={`/orders/${o.number}`} className="p-3 flex flex-wrap items-center gap-x-3 gap-y-1 hover:bg-paper"><span className="font-medium underline">{o.number}</span><span className="text-sm text-ink/80">{new Date(o.created_at).toLocaleDateString(locale)}</span><OrderBadge s={o.status} /><b className="ms-auto">{money(o.total_minor, o.currency, locale)}</b></Link></li>)}</ul>}</section>
    <form onSubmit={save} className="card p-4 flex flex-col gap-3"><h2 className="font-bold">{t("profile")}</h2>
      <p className="text-sm text-ink/85 break-all">{t("email")}: <b>{me.email}</b></p>
      <label className="text-sm font-semibold">{t("name")}<input className="input mt-1" value={me.display_name} onChange={(e) => setMe({ ...me, display_name: e.target.value })} autoComplete="name" /></label>
      <label className="text-sm font-semibold">{t("country")}<select className="input mt-1" value={me.country} onChange={(e) => setMe({ ...me, country: e.target.value })}>{[...new Set([me.country, ...COUNTRIES])].map((c) => <option key={c} value={c}>{regionName(c, "region", locale)}</option>)}</select></label>
      <button className="btn w-fit">{t("save")}</button></form>
    <form onSubmit={change} className="card p-4 flex flex-col gap-3"><h2 className="font-bold">{t("change_password")}</h2>
      <Password label={t("current_password")} required autoComplete="current-password" value={pw.current_password} onChange={(e) => setPw({ ...pw, current_password: e.target.value })} />
      <Password label={t("new_password")} hint={t("pw_hint")} minLength={10} required autoComplete="new-password" value={pw.new_password} onChange={(e) => setPw({ ...pw, new_password: e.target.value })} />
      <button className="btn w-fit">{t("change_password")}</button></form></div>);
}
