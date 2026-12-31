"use client";
import { useState } from "react";
import Link from "next/link";
import { api } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { Password } from "@/components/ui";

export default function Forgot() {
  const [step, setStep] = useState<"ask" | "reset">("ask");
  const [f, setF] = useState({ email: "", token: "", pw: "" });
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);
  const { t } = useLang();
  const run = async (e: React.FormEvent, fn: () => Promise<unknown>) => { e.preventDefault(); setErr(""); setBusy(true); try { await fn(); } catch (x) { setErr((x as Error).message); } setBusy(false); };
  const ask = (e: React.FormEvent) => run(e, async () => { await api("/api/auth/forgot", { method: "POST", body: { email: f.email } }); setStep("reset"); });
  const reset = (e: React.FormEvent) => run(e, async () => { await api("/api/auth/reset", { method: "POST", body: { token: f.token.trim(), new_password: f.pw } }); window.location.href = "/login?changed=1"; });
  return (<form onSubmit={step === "ask" ? ask : reset} className="card max-w-sm mx-auto p-6 flex flex-col gap-3"><h1 className="text-2xl font-bold">{t("reset_title")}</h1>
    {step === "ask" ? <label className="text-sm font-semibold">{t("email")}<input className="input mt-1" type="email" required autoComplete="email" value={f.email} onChange={(e) => setF({ ...f, email: e.target.value })} /></label> : <>
      <p role="status" className="rounded-lg bg-[#fff4d6] p-3 text-sm">{t("code_sent")}</p>
      <label className="text-sm font-semibold">{t("code_label")}<input className="input mt-1" required value={f.token} onChange={(e) => setF({ ...f, token: e.target.value })} autoComplete="one-time-code" /></label>
      <Password label={t("new_password")} hint={t("pw_hint")} minLength={10} required value={f.pw} onChange={(e) => setF({ ...f, pw: e.target.value })} autoComplete="new-password" /></>}
    {err && <p role="alert" className="text-sm text-bad">{err}</p>}<button className="btn" disabled={busy}>{t(step === "ask" ? "send_code" : "change_password")}</button>
    <Link href="/login" className="link text-sm w-fit">{t("back_login")}</Link></form>);
}
