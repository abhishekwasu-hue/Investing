import type { Metadata } from "next";
import Link from "next/link";
import { cookies } from "next/headers";
import { isLang, t } from "@/lib/i18n";

export const metadata: Metadata = { title: "Page not found", robots: { index: false } };
export default async function NotFound() {
  const ck = (await cookies()).get("amw_lang")?.value; const L = isLang(ck) ? ck : "en";
  return (<div className="card p-8 max-w-xl mx-auto text-center"><p className="text-5xl font-extrabold text-brand" aria-hidden="true">404</p><h1 className="text-2xl font-bold mt-2">{t(L, "nf_title")}</h1>
    <p className="mt-2 text-ink/85">{t(L, "nf_text")}</p>
    <div className="mt-5 flex flex-wrap justify-center gap-2"><Link href="/search" className="btn">{t(L, "browse_products")}</Link><Link href="/library" className="btn btn-ghost">{t(L, "my_library")}</Link><Link href="/help" className="btn btn-ghost">{t(L, "help_h")}</Link></div></div>);
}
