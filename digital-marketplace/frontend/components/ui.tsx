"use client";
import { createContext, useCallback, useContext, useEffect, useId, useRef, useState } from "react";
import { useLang } from "./LangProvider";

type Tone = "ok" | "bad";
type Ask = { title: string; text?: string; confirm: string; danger?: boolean; input?: { label: string; required?: boolean; minLength?: number } };
const Ctx = createContext<{ toast: (m: string, tone?: Tone) => void; ask: (a: Ask) => Promise<string | null> }>({ toast: () => {}, ask: async () => null });
/** toast(message) = short result shown on top of the page wherever the user has scrolled. ask({...}) = our own dialog instead of the browser's confirm()/prompt(): null when cancelled, else the typed text. */
export const useFeedback = () => useContext(Ctx);

export function Feedback({ children }: { children: React.ReactNode }) {
  const [msg, setMsg] = useState<{ text: string; tone: Tone; n: number } | null>(null);
  const [q, setQ] = useState<(Ask & { done: (v: string | null) => void }) | null>(null);
  const [val, setVal] = useState("");
  const dlg = useRef<HTMLDialogElement>(null);
  const id = useId();
  const toast = useCallback((text: string, tone: Tone = "ok") => setMsg(text ? (p) => ({ text, tone, n: (p?.n ?? 0) + 1 }) : null), []);
  const ask = useCallback((a: Ask) => new Promise<string | null>((done) => { setVal(""); setQ({ ...a, done }); }), []);
  useEffect(() => { if (!msg || msg.tone === "bad") return; const h = setTimeout(() => setMsg(null), 6000); return () => clearTimeout(h); }, [msg]); // errors stay until closed
  useEffect(() => { if (q && !dlg.current?.open) dlg.current?.showModal(); }, [q]);
  const close = (v: string | null) => { q?.done(v); setQ(null); dlg.current?.close(); };
  return (<Ctx.Provider value={{ toast, ask }}>{children}
    <div className="fixed inset-x-0 bottom-4 z-50 flex justify-center px-4 pointer-events-none">
      <div role="status" aria-live="polite" className="pointer-events-auto">{msg && <div key={msg.n} className={`flex items-center gap-3 rounded-xl px-4 py-3 text-white shadow-xl max-w-xl ${msg.tone === "bad" ? "bg-bad" : "bg-ink"}`}>
        <span aria-hidden="true">{msg.tone === "bad" ? "✕" : "✓"}</span><span className="text-sm">{msg.text}</span><button className="min-h-8 min-w-8 text-lg" aria-label="Dismiss" onClick={() => setMsg(null)}>×</button></div>}</div></div>
    <dialog ref={dlg} aria-labelledby={id} onCancel={(e) => { e.preventDefault(); close(null); }} className="m-auto w-[min(28rem,calc(100vw-2rem))] rounded-2xl p-0">
      {q && <form className="p-5 flex flex-col gap-3" onSubmit={(e) => { e.preventDefault(); close(val.trim()); }}>
        <h2 id={id} className="text-lg font-bold">{q.title}</h2>{q.text && <p className="text-sm text-ink/85">{q.text}</p>}
        {q.input && <label className="text-sm font-semibold">{q.input.label}<textarea autoFocus className="input mt-1 py-2" rows={3} required={q.input.required} minLength={q.input.minLength} value={val} onChange={(e) => setVal(e.target.value)} /></label>}
        <div className="flex justify-end gap-2"><button type="button" className="btn btn-ghost" onClick={() => close(null)}>Cancel</button><button className={`btn ${q.danger ? "btn-danger" : ""}`} disabled={!!q.input?.required && !val.trim()}>{q.confirm}</button></div></form>}
    </dialog></Ctx.Provider>);
}

const LABEL: Record<string, string> = { pending_review: "Waiting for review", not_submitted: "Not submitted", submitted: "Waiting for check", partially_refunded: "Partly refunded", in_progress: "In progress", pending: "Pending", upheld: "Upheld", unscanned: "Unscanned" };
const TONE: Record<string, string> = { paid: "ok", published: "ok", active: "ok", verified: "ok", resolved: "ok", clean: "ok", visible: "ok", approved: "info", in_progress: "info", pending: "warn", pending_review: "warn", submitted: "warn", open: "warn", not_submitted: "warn", unscanned: "warn", partially_refunded: "warn", failed: "bad", rejected: "bad", suspended: "bad", infected: "bad", hidden: "bad" };
/** Status word in plain language and in one colour per meaning (green done, blue ready, amber waiting, red problem). */
export function Badge({ s, label }: { s: string; label?: string }) {
  return <span className={`badge ${TONE[s] ? `badge-${TONE[s]}` : ""}`}>{label ?? LABEL[s] ?? s.charAt(0).toUpperCase() + s.slice(1).replace(/_/g, " ")}</span>;
}

export function Password({ label, hint, ...rest }: { label: string; hint?: string } & React.InputHTMLAttributes<HTMLInputElement>) {
  const [show, setShow] = useState(false); const id = useId(); const { t } = useLang();
  return (<div><label htmlFor={id} className="text-sm font-semibold">{label}</label>
    <div className="relative mt-1"><input id={id} className="input pe-20" type={show ? "text" : "password"} aria-describedby={hint ? id + "h" : undefined} {...rest} />
      <button type="button" className="absolute inset-y-0 end-0 px-3 text-sm underline" aria-pressed={show} onClick={() => setShow(!show)}>{show ? t("hide") : t("show")}</button></div>
    {hint && <p id={id + "h"} className="text-xs text-ink/80 mt-1">{hint}</p>}</div>);
}

export const Skeleton = ({ n = 3, className = "h-20" }: { n?: number; className?: string }) => <div role="status" aria-label="Loading" className="flex flex-col gap-3">{Array.from({ length: n }, (_, i) => <div key={i} className={`skeleton ${className}`} />)}</div>;

/** Order status in the visitor's language. */
export function OrderBadge({ s }: { s: string }) {
  const { t } = useLang();
  const k = `st_${s}`;
  return <Badge s={s} label={["st_paid", "st_pending", "st_failed", "st_refunded", "st_partially_refunded"].includes(k) ? t(k as "st_paid") : undefined} />;
}

/** Small cover for lists (cart, library, orders). Decorative: the title always stands next to it. */
export function Thumb({ p, className = "w-14" }: { p: { slug: string; has_cover: boolean; cover_slugs?: string[] }; className?: string }) {
  const s = p.has_cover ? p.slug : p.cover_slugs?.[0];
  return s ? <img src={`/api/products/${s}/cover`} alt="" loading="lazy" className={`${className} shrink-0 aspect-[3/4] object-cover rounded-md border`} />
    : <span aria-hidden="true" className={`${className} shrink-0 aspect-[3/4] rounded-md border bg-[#ece7dc]`} />;
}

/** One number with its name; two per row on phones. */
export const Stat = ({ label, value, tone }: { label: string; value: React.ReactNode; tone?: "ok" | "bad" }) => <div className="card p-3 text-sm min-w-0">{label}<b className={`block text-lg break-words ${tone === "ok" ? "text-ok" : tone === "bad" ? "text-bad" : ""}`}>{value}</b></div>;

/** Form field with a visible name (placeholders alone disappear while typing). */
export const Field = ({ label, hint, className = "", ...p }: { label: string; hint?: string } & React.InputHTMLAttributes<HTMLInputElement>) => <label className={`text-sm font-semibold ${className}`}>{label}<input {...p} className={`input mt-1 ${p.type === "file" ? "py-2" : ""}`} />{hint && <span className="block text-xs font-normal text-ink/80 mt-1">{hint}</span>}</label>;
export const Pick = ({ label, className = "", children, ...p }: { label: string } & React.SelectHTMLAttributes<HTMLSelectElement>) => <label className={`text-sm font-semibold ${className}`}>{label}<select {...p} className="input mt-1">{children}</select></label>;
