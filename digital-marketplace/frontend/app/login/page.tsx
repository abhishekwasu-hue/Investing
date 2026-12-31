"use client";
import { useState } from "react";
import Link from "next/link";
import { api, safeNext } from "@/lib/api";
import { useLang } from "@/components/LangProvider";

export default function Login() {
  const [f, setF] = useState({ email: "", password: "", otp: "" });
  const [err, setErr] = useState("");
  const [needOtp, setNeedOtp] = useState(false);
  const { t } = useLang();
  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setErr("");
    try { await api("/api/auth/login", { method: "POST", body: { email: f.email, password: f.password, otp: f.otp || null } }); window.location.href = safeNext(new URLSearchParams(window.location.search).get("next")); }
    catch (x) { const m = (x as Error).message; if (m.includes("one-time")) setNeedOtp(true); setErr(m); }
  };
  return (<form onSubmit={submit} className="card max-w-sm mx-auto p-6 flex flex-col gap-3"><h1 className="text-2xl font-bold">{t("login")}</h1>
    <label className="text-sm font-semibold">{t("email")}<input className="input mt-1" type="email" required autoComplete="email" value={f.email} onChange={(e) => setF({ ...f, email: e.target.value })} /></label>
    <label className="text-sm font-semibold">{t("password")}<input className="input mt-1" type="password" required autoComplete="current-password" value={f.password} onChange={(e) => setF({ ...f, password: e.target.value })} /></label>
    {needOtp && <label className="text-sm font-semibold">One-time code<input className="input mt-1" inputMode="numeric" autoComplete="one-time-code" value={f.otp} onChange={(e) => setF({ ...f, otp: e.target.value })} /></label>}
    <button className="btn">{t("login")}</button><p role="alert" className="text-bad text-sm">{err}</p><p className="text-sm"><Link className="underline" href="/forgot">{t("forgot_password")}</Link></p><p className="text-sm">{t("new_here")} <a className="underline" href="/register" onClick={(e) => { e.preventDefault(); window.location.href = "/register" + window.location.search; }}>{t("create_account")}</a></p></form>);
}
