"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function Help() {
  const [f, setF] = useState({ email: "", subject: "", body: "", order_number: "" });
  const [msg, setMsg] = useState("");
  useEffect(() => { api("/api/auth/me").then((u) => { setF((x) => ({ ...x, email: x.email || u.email })); }).catch(() => {}); }, []);
  const send = async (e: React.FormEvent) => { e.preventDefault(); setMsg(""); try { await api("/api/support", { method: "POST", body: { ...f, order_number: f.order_number || null } }); setMsg("Thanks — we received your message."); setF({ ...f, subject: "", body: "", order_number: "" }); } catch (x) { setMsg((x as Error).message); } };
  return (<div className="max-w-2xl"><h1 className="text-2xl font-bold">Help centre</h1>
    <div className="mt-3 flex flex-col gap-2">{[["How do I download my purchase?", "Open Library, choose a file and press Download. Links are private and expire in minutes."], ["Can I get a refund?", "Refund handling follows the published refund policy; contact support with your order number."], ["Personal vs commercial licence?", "Each product states what each licence allows. Commercial use needs the commercial licence."]].map(([q, a]) => <details key={q} className="card p-3"><summary className="font-semibold cursor-pointer">{q}</summary><p className="mt-1 text-ink/80">{a}</p></details>)}</div>
    <form onSubmit={send} id="contact" className="card p-4 mt-6 flex flex-col gap-3"><h2 className="font-bold">Contact support</h2>
      {(["email", "subject", "order_number"] as const).map((k) => <label key={k} className="text-sm font-semibold">{({ email: "Email", subject: "Subject", order_number: "Order number (optional)" })[k]}<input className="input mt-1" type={k === "email" ? "email" : "text"} maxLength={k === "subject" ? 200 : 320} required={k !== "order_number"} value={f[k]} onChange={(e) => setF({ ...f, [k]: e.target.value })} /></label>)}
      <label className="text-sm font-semibold">Message<textarea className="input py-2 mt-1" rows={5} required value={f.body} onChange={(e) => setF({ ...f, body: e.target.value })} /></label>
      <button className="btn">Send</button><p role="status">{msg}</p></form>
    <CopyrightForm /></div>);
}

function CopyrightForm() {
  const [msg, setMsg] = useState("");
  const send = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault(); setMsg("");
    const form = e.currentTarget, f = new FormData(form), v = (k: string) => String(f.get(k) ?? "").trim();
    const slug = v("url").replace(/[?#].*$/, "").replace(/\/+$/, "").split("/").pop() ?? "";  // accepts the full product link or just its last part
    try { await api("/api/copyright-complaints", { method: "POST", body: { product_slug: slug, name: v("name"), email: v("email"), details: `Work: ${v("work")}\nRight claimed: ${v("right")}\n${v("details")}` } });
      form.reset(); setMsg("Your complaint was received and will be reviewed."); }
    catch (x) { setMsg((x as Error).message === "Product not found" ? "No product was found at that link. Copy the address of the product page." : (x as Error).message); }
  };
  return (<form onSubmit={send} id="copyright" className="card p-4 mt-6 flex flex-col gap-3 scroll-mt-24"><h2 className="font-bold">Report copyright infringement</h2>
    <p className="text-sm text-ink/85">For the owner of the work or an authorised representative. See the <a className="underline" href="/legal/copyright">copyright policy</a>.</p>
    <label className="text-sm font-semibold">Link of the product page<input name="url" className="input mt-1" required maxLength={400} /></label>
    <label className="text-sm font-semibold">Your name<input name="name" className="input mt-1" required maxLength={200} autoComplete="name" /></label>
    <label className="text-sm font-semibold">Your email<input name="email" type="email" className="input mt-1" required autoComplete="email" /></label>
    <label className="text-sm font-semibold">The original work (title, where it was published)<input name="work" className="input mt-1" required maxLength={500} /></label>
    <label className="text-sm font-semibold">Your right in it<select name="right" className="input mt-1"><option>I am the copyright owner</option><option>I represent the owner</option></select></label>
    <label className="text-sm font-semibold">What was copied<textarea name="details" className="input py-2 mt-1" rows={4} required maxLength={3500} /></label>
    <button className="btn">Submit complaint</button><p role="status">{msg}</p></form>);
}
