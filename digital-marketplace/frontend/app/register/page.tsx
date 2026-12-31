"use client";
import { useState } from "react";
import { api, safeNext } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { Password } from "@/components/ui";

export default function Register() {
  const [f, setF] = useState({ email: "", password: "", display_name: "" });
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);
  const { t } = useLang();
  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setErr(""); setBusy(true);
    try { await api("/api/auth/register", { method: "POST", body: f }); await api("/api/auth/login", { method: "POST", body: { email: f.email, password: f.password } }); window.location.href = safeNext(new URLSearchParams(window.location.search).get("next")); }
    catch (x) { setErr((x as Error).message); setBusy(false); }
  };
  return (<form onSubmit={submit} className="card max-w-sm mx-auto p-6 flex flex-col gap-3"><h1 className="text-2xl font-bold">{t("create_account")}</h1>
    <label className="text-sm font-semibold">{t("name")}<input className="input mt-1" autoComplete="name" value={f.display_name} onChange={(e) => setF({ ...f, display_name: e.target.value })} /></label>
    <label className="text-sm font-semibold">{t("email")}<input className="input mt-1" type="email" required autoComplete="email" value={f.email} onChange={(e) => setF({ ...f, email: e.target.value })} /></label>
    <Password label={t("password")} hint={t("pw_hint")} required minLength={10} autoComplete="new-password" value={f.password} onChange={(e) => setF({ ...f, password: e.target.value })} />
    {err && <p role="alert" className="text-bad text-sm">{err}</p>}<button className="btn" disabled={busy}>{t("signup")}</button>
    <p className="text-sm">{t("have_account")} <a className="link" href="/login" onClick={(e) => { e.preventDefault(); window.location.href = "/login" + window.location.search; }}>{t("login")}</a></p></form>);
}
