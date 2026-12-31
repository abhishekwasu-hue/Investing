"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { useFeedback } from "@/components/ui";

export default function Help() {
  const { t } = useLang();
  const { toast } = useFeedback();
  const [f, setF] = useState({ email: "", subject: "", body: "", order_number: "" });
  const [sent, setSent] = useState(false);
  useEffect(() => { const o = new URLSearchParams(window.location.search).get("order"); if (o) setF((x) => ({ ...x, order_number: o.slice(0, 40) }));
    api("/api/auth/me").then((u) => { setF((x) => ({ ...x, email: x.email || u.email })); }).catch(() => {}); }, []);
  const send = async (e: React.FormEvent) => { e.preventDefault(); setSent(false); try { await api("/api/support", { method: "POST", body: { ...f, order_number: f.order_number || null } }); setSent(true); setF({ ...f, subject: "", body: "", order_number: "" }); } catch (x) { toast((x as Error).message, "bad"); } };
  return (<div className="max-w-2xl"><h1 className="text-2xl font-bold">{t("help_title")}</h1>
    <div className="mt-3 card divide-y">{([["q1", "a1"], ["q2", "a2"], ["q3", "a3"]] as const).map(([q, a]) => <details key={q} className="p-3"><summary className="font-semibold">{t(q)}</summary><p className="mt-1 text-ink/85">{t(a)}</p></details>)}</div>
    <form onSubmit={send} id="contact" className="card p-4 mt-6 flex flex-col gap-3 scroll-mt-32"><h2 className="font-bold">{t("contact")}</h2>
      {([["email", "email"], ["subject", "subject"], ["order_number", "order_no"]] as const).map(([k, l]) => <label key={k} className="text-sm font-semibold">{t(l)}<input className="input mt-1" type={k === "email" ? "email" : "text"} autoComplete={k === "email" ? "email" : "off"} maxLength={k === "subject" ? 200 : 320} required={k !== "order_number"} value={f[k]} onChange={(e) => setF({ ...f, [k]: e.target.value })} /></label>)}
      <label className="text-sm font-semibold">{t("message")}<textarea className="input py-2 mt-1" rows={5} required value={f.body} onChange={(e) => setF({ ...f, body: e.target.value })} /></label>
      <button className="btn sm:w-fit">{t("send")}</button>{sent && <p role="status" className="rounded-lg bg-[#dcf5e4] text-[#11602f] p-3 text-sm">{t("msg_sent")}</p>}</form>
    <CopyrightForm /></div>);
}

function CopyrightForm() {
  const { t } = useLang();
  const [msg, setMsg] = useState("");
  const [open, setOpen] = useState(false);
  useEffect(() => { const h = () => { if (window.location.hash === "#copyright") setOpen(true); }; h(); window.addEventListener("hashchange", h); return () => window.removeEventListener("hashchange", h); }, []);
  const send = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault(); setMsg("");
    const form = e.currentTarget, f = new FormData(form), v = (k: string) => String(f.get(k) ?? "").trim();
    const slug = v("url").replace(/[?#].*$/, "").replace(/\/+$/, "").split("/").pop() ?? "";  // accepts the full product link or just its last part
    try { await api("/api/copyright-complaints", { method: "POST", body: { product_slug: slug, name: v("name"), email: v("email"), details: `Work: ${v("work")}\nRight claimed: ${v("right")}\n${v("details")}` } });
      form.reset(); setMsg("Your complaint was received and will be reviewed."); }
    catch (x) { setMsg((x as Error).message === "Product not found" ? "No product was found at that link. Copy the address of the product page." : (x as Error).message); }
  };
  return (<details id="copyright" open={open} onToggle={(e) => setOpen(e.currentTarget.open)} className="card p-4 mt-6 scroll-mt-32"><summary className="font-bold">{t("copyright")}</summary><form onSubmit={send} className="mt-3 flex flex-col gap-3">
    <p className="text-sm text-ink/85">For the owner of the work or an authorised representative. See the <a className="underline" href="/legal/copyright">copyright policy</a>.</p>
    <label className="text-sm font-semibold">Link of the product page<input name="url" className="input mt-1" required maxLength={400} /></label>
    <label className="text-sm font-semibold">Your name<input name="name" className="input mt-1" required maxLength={200} autoComplete="name" /></label>
    <label className="text-sm font-semibold">Your email<input name="email" type="email" className="input mt-1" required autoComplete="email" /></label>
    <label className="text-sm font-semibold">The original work (title, where it was published)<input name="work" className="input mt-1" required maxLength={500} /></label>
    <label className="text-sm font-semibold">Your right in it<select name="right" className="input mt-1"><option>I am the copyright owner</option><option>I represent the owner</option></select></label>
    <label className="text-sm font-semibold">What was copied<textarea name="details" className="input py-2 mt-1" rows={4} required maxLength={3500} /></label>
    <button className="btn sm:w-fit">Submit complaint</button><p role="status">{msg}</p></form></details>);
}
