"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function Header() {
  const [user, setUser] = useState<{ email: string; role: string } | null>(null);
  const [q, setQ] = useState("");
  const router = useRouter();
  useEffect(() => { api("/api/auth/me").then(setUser).catch(() => setUser(null)); }, []);
  const logout = async () => { await api("/api/auth/logout", { method: "POST" }); setUser(null); router.push("/"); router.refresh(); };
  const staff = user && !["customer", "seller"].includes(user.role);
  return (
    <header className="bg-white border-b border-[#e6e1d8] sticky top-0 z-20">
      <div className="mx-auto max-w-6xl px-4 py-3 flex flex-wrap items-center gap-3">
        <Link href="/" className="font-extrabold text-xl text-brand">AMW<span className="text-ink"> Digital</span></Link>
        <form onSubmit={(e) => { e.preventDefault(); router.push(`/search?q=${encodeURIComponent(q)}`); }} className="order-3 sm:order-none flex-1 min-w-full sm:min-w-[240px]" role="search">
          <input type="search" className="input" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search ebooks, templates, planners…" aria-label="Search products" />
        </form>
        <nav className="flex items-center gap-4 text-sm font-medium ml-auto" aria-label="Main">
          <Link href="/search">Browse</Link>
          {user ? <>
            <Link href="/library">Library</Link>
            {user.role === "seller" || user.role === "customer" ? <Link href="/seller">Sell</Link> : null}
            {staff && <Link href="/admin">Admin</Link>}
            <button onClick={logout} className="underline">Log out</button>
          </> : <><Link href="/login">Log in</Link><Link href="/register" className="btn">Sign up</Link></>}
          <Link href="/cart" className="btn btn-ghost">Cart</Link>
        </nav>
      </div>
    </header>
  );
}
