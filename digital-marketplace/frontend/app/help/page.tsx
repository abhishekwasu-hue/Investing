"use client";
import { useState } from "react";
import { api } from "@/lib/api";

export default function Help() {
  const [f, setF] = useState({ email: "", subject: "", body: "", order_number: "" });
  const [msg, setMsg] = useState("");
  const send = async (e: React.FormEvent) => { e.preventDefault(); try { await api("/api/support", { method: "POST", body: { ...f, order_number: f.order_number || null } }); setMsg("Thanks — we received your message."); } catch (x) { setMsg((x as Error).message); } };
  return (<div className="max-w-2xl"><h1 className="text-2xl font-bold">Help centre</h1>
    <div className="mt-3 flex flex-col gap-2">{[["How do I download my purchase?", "Open Library, choose a file and press Download. Links are private and expire in minutes."], ["Can I get a refund?", "Refund handling follows the published refund policy; contact support with your order number."], ["Personal vs commercial licence?", "Each product states what each licence allows. Commercial use needs the commercial licence."]].map(([q, a]) => <details key={q} className="card p-3"><summary className="font-semibold cursor-pointer">{q}</summary><p className="mt-1 text-ink/80">{a}</p></details>)}</div>
    <form onSubmit={send} className="card p-4 mt-6 flex flex-col gap-3"><h2 className="font-bold">Contact support</h2>
      {(["email", "subject", "order_number"] as const).map((k) => <label key={k} className="text-sm font-semibold">{({ email: "Email", subject: "Subject", order_number: "Order number (optional)" })[k]}<input className="input mt-1" required={k !== "order_number"} value={f[k]} onChange={(e) => setF({ ...f, [k]: e.target.value })} /></label>)}
      <label className="text-sm font-semibold">Message<textarea className="input py-2 mt-1" rows={5} required value={f.body} onChange={(e) => setF({ ...f, body: e.target.value })} /></label>
      <button className="btn">Send</button><p role="status">{msg}</p></form></div>);
}
