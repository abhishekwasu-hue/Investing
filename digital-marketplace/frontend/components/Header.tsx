"use client";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { LANGS } from "@/lib/i18n";
import { useLang } from "./LangProvider";

/** Tell the header that the number of items in the cart changed. */
export const cartChanged = () => window.dispatchEvent(new Event("amw:cart"));

export default function Header() {
  const [user, setUser] = useState<{ email: string; role: string } | null>(null);
  const [count, setCount] = useState(0);
  const [open, setOpen] = useState(false);
  const [q, setQ] = useState("");
  const router = useRouter();
  const path = usePathname() ?? "/";
  const onAuthPage = path === "/" || /^\/(login|register|forgot)/.test(path);
  const { t, lang, setLang, dashboard } = useLang();
  useEffect(() => {
    const cart = () => api("/api/cart").then((c) => setCount(c.items.length)).catch(() => {});
    api("/api/auth/me").then((u) => { setUser(u); cart(); }).catch(() => setUser(null));
    window.addEventListener("amw:cart", cart); return () => window.removeEventListener("amw:cart", cart);
  }, []);
  useEffect(() => { setOpen(false); setQ(path === "/search" ? new URLSearchParams(window.location.search).get("q") ?? "" : ""); }, [path]);
  const logout = async () => { await api("/api/auth/logout", { method: "POST" }); setUser(null); setCount(0); setOpen(false); router.push("/"); router.refresh(); };
  const staff = user && !["customer", "seller"].includes(user.role);
  const links: [string, string][] = user ? [["/search", t("browse")], ["/library", t("library")], ["/wishlist", t("wishlist")], ["/account", t("account")], staff ? ["/admin", t("admin")] : ["/seller", t("sell")]] : [["/search", t("browse")]];
  const here = (h: string) => (path === h || path.startsWith(h + "/") ? "page" as const : undefined);
  const login = onAuthPage ? "/login" : `/login?next=${encodeURIComponent(path)}`;
  return (
    <header className="bg-white border-b sticky top-0 z-20">
      <div className="mx-auto max-w-6xl px-4 py-2 md:py-3 flex flex-wrap items-center gap-2 md:gap-3">
        <Link href="/" className="font-extrabold text-xl text-brand whitespace-nowrap me-auto md:me-0">AMW<span className="text-ink"> Digital</span></Link>
        <form onSubmit={(e) => { e.preventDefault(); router.push(`/search?q=${encodeURIComponent(q.trim())}`); }} className="order-last md:order-none basis-full md:basis-0 grow relative" role="search">
          <input type="search" className="input pe-12" value={q} onChange={(e) => setQ(e.target.value)} placeholder={t("search_ph")} aria-label="Search products" />
          <button aria-label="Search" className="absolute inset-y-0 end-0 w-11 flex items-center justify-center"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.4" aria-hidden="true"><circle cx="11" cy="11" r="7" /><path d="m20 20-4-4" /></svg></button>
        </form>
        <nav className="hidden lg:flex items-center gap-4 text-sm font-medium whitespace-nowrap" aria-label="Main">
          {links.map(([h, l]) => <Link key={h} href={h} aria-current={here(h)} className="link !no-underline hover:!underline aria-[current=page]:text-brand aria-[current=page]:font-bold">{l}</Link>)}
          {user ? <button onClick={logout} className="link">{t("logout")}</button> : <><Link href={login} className="link !no-underline">{t("login")}</Link><Link href="/register" className="btn">{t("signup")}</Link></>}
        </nav>
        {!dashboard && <select aria-label="Language" className="input !w-auto max-w-[6.5rem] !px-2 text-sm" value={lang} onChange={(e) => setLang(e.target.value)}>{LANGS.map((l) => <option key={l.code} value={l.code}>{l.label}</option>)}</select>}
        <Link href="/cart" className="btn btn-ghost relative !px-3" aria-label={count ? `${t("cart")} (${count})` : t("cart")}>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><path d="M3 4h2l2.4 11h10.2L20 7H6.2" /><circle cx="9" cy="19.5" r="1.4" /><circle cx="16.5" cy="19.5" r="1.4" /></svg><span className="hidden lg:inline">{t("cart")}</span>
          {count > 0 && <span className="absolute -top-1.5 -end-1.5 rounded-full bg-brand text-white text-xs font-bold min-w-5 h-5 px-1 flex items-center justify-center" aria-hidden="true">{count}</span>}</Link>
        <button className="btn btn-ghost !px-3 lg:hidden" aria-expanded={open} aria-controls="menu" onClick={() => setOpen(!open)}><span className="sr-only sm:not-sr-only">{t("menu")}</span><span aria-hidden="true" className="text-lg leading-none">{open ? "×" : "☰"}</span></button>
      </div>
      {open && <nav id="menu" aria-label="Menu" className="lg:hidden border-t bg-white px-4 py-2 grid text-base font-medium">
        {links.map(([h, l]) => <Link key={h} href={h} aria-current={here(h)} onClick={() => setOpen(false)} className="py-3 border-b aria-[current=page]:text-brand">{l}</Link>)}
        {user ? <button onClick={logout} className="py-3 text-start">{t("logout")}</button> : <div className="flex gap-2 py-3"><Link href={login} className="btn btn-ghost flex-1">{t("login")}</Link><Link href="/register" className="btn flex-1">{t("signup")}</Link></div>}
      </nav>}
    </header>
  );
}
