"use client";
import { useState } from "react";
import { api } from "@/lib/api";

export default function Forgot() {
  const [step, setStep] = useState<"ask" | "reset" | "done">("ask");
  const [f, setF] = useState({ email: "", token: "", pw: "" });
  const [msg, setMsg] = useState("");
  const ask = async (e: React.FormEvent) => { e.preventDefault(); setMsg(""); try { await api("/api/auth/forgot", { method: "POST", body: { email: f.email } }); setStep("reset"); setMsg("If that email has an account, a reset code was sent."); } catch (x) { setMsg((x as Error).message); } };
  const reset = async (e: React.FormEvent) => { e.preventDefault(); setMsg(""); try { await api("/api/auth/reset", { method: "POST", body: { token: f.token.trim(), new_password: f.pw } }); setStep("done"); } catch (x) { setMsg((x as Error).message); } };
  if (step === "done") return <div className="card max-w-sm mx-auto p-6"><h1 className="text-2xl font-bold">Password updated</h1><p className="mt-2">All sessions were signed out. <a className="underline" href="/login">Log in</a></p></div>;
  return (<form onSubmit={step === "ask" ? ask : reset} className="card max-w-sm mx-auto p-6 flex flex-col gap-3"><h1 className="text-2xl font-bold">Reset password</h1>
    {step === "ask" ? <label className="text-sm font-semibold">Email<input className="input mt-1" type="email" required value={f.email} onChange={(e) => setF({ ...f, email: e.target.value })} /></label> : <>
      <label className="text-sm font-semibold">Reset code from email<input className="input mt-1" required value={f.token} onChange={(e) => setF({ ...f, token: e.target.value })} autoComplete="one-time-code" /></label>
      <label className="text-sm font-semibold">New password (10+ characters)<input className="input mt-1" type="password" minLength={10} required value={f.pw} onChange={(e) => setF({ ...f, pw: e.target.value })} autoComplete="new-password" /></label></>}
    <button className="btn">{step === "ask" ? "Send reset code" : "Set new password"}</button><p role="status" className="text-sm">{msg}</p></form>);
}
