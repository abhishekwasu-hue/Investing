"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/lib/api";

export default function Register() {
  const [f, setF] = useState({ email: "", password: "", display_name: "" });
  const [err, setErr] = useState("");
  const router = useRouter();
  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setErr("");
    try { await api("/api/auth/register", { method: "POST", body: f }); await api("/api/auth/login", { method: "POST", body: { email: f.email, password: f.password } }); window.location.href = "/"; }
    catch (x) { setErr((x as Error).message); }
  };
  return (<form onSubmit={submit} className="card max-w-sm mx-auto p-6 flex flex-col gap-3"><h1 className="text-2xl font-bold">Create account</h1>
    <label className="text-sm font-semibold">Name<input className="input mt-1" autoComplete="name" value={f.display_name} onChange={(e) => setF({ ...f, display_name: e.target.value })} /></label>
    <label className="text-sm font-semibold">Email<input className="input mt-1" type="email" required autoComplete="email" value={f.email} onChange={(e) => setF({ ...f, email: e.target.value })} /></label>
    <label className="text-sm font-semibold">Password (10+ characters)<input className="input mt-1" type="password" required minLength={10} autoComplete="new-password" value={f.password} onChange={(e) => setF({ ...f, password: e.target.value })} /></label>
    <button className="btn">Sign up</button><p role="alert" className="text-bad text-sm">{err}</p></form>);
}
