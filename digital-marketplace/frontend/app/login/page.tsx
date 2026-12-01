"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";

export default function Login() {
  const [f, setF] = useState({ email: "", password: "", otp: "" });
  const [err, setErr] = useState("");
  const [needOtp, setNeedOtp] = useState(false);
  const router = useRouter();
  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setErr("");
    try { await api("/api/auth/login", { method: "POST", body: { email: f.email, password: f.password, otp: f.otp || null } }); window.location.href = "/"; }
    catch (x) { const m = (x as Error).message; if (m.includes("one-time")) setNeedOtp(true); setErr(m); }
  };
  return (<form onSubmit={submit} className="card max-w-sm mx-auto p-6 flex flex-col gap-3"><h1 className="text-2xl font-bold">Log in</h1>
    <label className="text-sm font-semibold">Email<input className="input mt-1" type="email" required autoComplete="email" value={f.email} onChange={(e) => setF({ ...f, email: e.target.value })} /></label>
    <label className="text-sm font-semibold">Password<input className="input mt-1" type="password" required autoComplete="current-password" value={f.password} onChange={(e) => setF({ ...f, password: e.target.value })} /></label>
    {needOtp && <label className="text-sm font-semibold">One-time code<input className="input mt-1" inputMode="numeric" autoComplete="one-time-code" value={f.otp} onChange={(e) => setF({ ...f, otp: e.target.value })} /></label>}
    <button className="btn">Log in</button><p role="alert" className="text-bad text-sm">{err}</p><p className="text-sm"><Link className="underline" href="/forgot">Forgot password?</Link></p><p className="text-sm">New here? <Link className="underline" href="/register">Create an account</Link></p></form>);
}
