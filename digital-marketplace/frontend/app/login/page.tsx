"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { api, safeNext } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { Password } from "@/components/ui";

export default function Login() {
  const [f, setF] = useState({ email: "", password: "", otp: "" });
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);
  const [changed, setChanged] = useState(false);
  const [needOtp, setNeedOtp] = useState(false);
  const { t } = useLang();
  useEffect(() => setChanged(new URLSearchParams(window.location.search).has("changed")), []);
  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setErr(""); setBusy(true);
    try { await api("/api/auth/login", { method: "POST", body: { email: f.email, password: f.password, otp: f.otp || null } }); window.location.href = safeNext(new URLSearchParams(window.location.search).get("next")); }
    catch (x) { const m = (x as Error).message; if (m.includes("one-time")) setNeedOtp(true); setErr(m); setBusy(false); }
  };
  return (<form onSubmit={submit} className="card max-w-sm mx-auto p-6 flex flex-col gap-3"><h1 className="text-2xl font-bold">{t("login")}</h1>
    {changed && <p role="status" className="rounded-lg bg-[#dcf5e4] text-[#11602f] p-3 text-sm">{t("pw_updated")}</p>}
    <label className="text-sm font-semibold">{t("email")}<input className="input mt-1" type="email" required autoComplete="email" value={f.email} onChange={(e) => setF({ ...f, email: e.target.value })} /></label>
    <Password label={t("password")} required autoComplete="current-password" value={f.password} onChange={(e) => setF({ ...f, password: e.target.value })} />
    {needOtp && <label className="text-sm font-semibold">{t("otp")}<input className="input mt-1" autoFocus inputMode="numeric" autoComplete="one-time-code" value={f.otp} onChange={(e) => setF({ ...f, otp: e.target.value })} /></label>}
    {err && <p role="alert" className="text-bad text-sm">{err}</p>}<button className="btn" disabled={busy}>{t("login")}</button>
    <Link className="link text-sm w-fit" href="/forgot">{t("forgot_password")}</Link><p className="text-sm">{t("new_here")} <a className="link" href="/register" onClick={(e) => { e.preventDefault(); window.location.href = "/register" + window.location.search; }}>{t("create_account")}</a></p></form>);
}
