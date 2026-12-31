"use client";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { LANGS } from "@/lib/i18n";
import { useLang } from "./LangProvider";

export default function Header() {
  const [user, setUser] = useState<{ email: string; role: string } | null>(null);
  const [q, setQ] = useState("");
  const router = useRouter();
  const path = usePathname();
  const onAuthPage = !path || path === "/" || /^\/(login|register|forgot)/.test(path);
  const { t, lang, setLang, dashboard } = useLang();
  useEffect(() => { api("/api/auth/me").then(setUser).catch(() => setUser(null)); }, []);
  const logout = async () => { await api("/api/auth/logout", { method: "POST" }); setUser(null); router.push("/"); router.refresh(); };
  const staff = user && !["customer", "seller"].includes(user.role);
  return (
    <header className="bg-white border-b border-[#e6e1d8] sticky top-0 z-20">
      <div className="mx-auto max-w-6xl px-4 py-3 flex flex-wrap items-center gap-3">
        <Link href="/" className="font-extrabold text-xl text-brand">AMW<span className="text-ink"> Digital</span></Link>
        <form onSubmit={(e) => { e.preventDefault(); router.push(`/search?q=${encodeURIComponent(q)}`); }} className="order-3 sm:order-none flex-1 min-w-full sm:min-w-[240px]" role="search">
          <input type="search" className="input" value={q} onChange={(e) => setQ(e.target.value)} placeholder={t("search_ph")} aria-label="Search products" />
        </form>
        <nav className="flex flex-wrap items-center gap-x-4 gap-y-2 text-sm font-medium ml-auto [&_a]:whitespace-nowrap [&_button]:whitespace-nowrap" aria-label="Main">
          <Link href="/search">{t("browse")}</Link>
          {user ? <>
            <Link href="/library">{t("library")}</Link>
            <Link href="/wishlist" aria-label="Wishlist">♡</Link>
            <Link href="/account">{t("account")}</Link>
            {user.role === "seller" || user.role === "customer" ? <Link href="/seller">{t("sell")}</Link> : null}
            {staff && <Link href="/admin">{t("admin")}</Link>}
            <button onClick={logout} className="underline">{t("logout")}</button>
          </> : <><Link href={onAuthPage ? "/login" : `/login?next=${encodeURIComponent(path ?? "/")}`}>{t("login")}</Link><Link href="/register" className="btn">{t("signup")}</Link></>}
          <Link href="/cart" className="btn btn-ghost">{t("cart")}</Link>
          {!dashboard && <select aria-label="Language" className="input !min-h-[44px] !w-auto" value={lang} onChange={(e) => setLang(e.target.value)}>{LANGS.map((l) => <option key={l.code} value={l.code}>{l.label}</option>)}</select>}
        </nav>
      </div>
    </header>
  );
}
