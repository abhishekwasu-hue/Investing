import "./globals.css";
import Link from "next/link";
import type { Metadata } from "next";
import { cookies } from "next/headers";
import Header from "@/components/Header";
import { LangProvider } from "@/components/LangProvider";
import { isLang, t } from "@/lib/i18n";

export const metadata: Metadata = { title: { default: "AMW Digital Marketplace", template: "%s · AMW Digital Marketplace" },
  description: "Digital products — ebooks, templates, planners and more." };
export const viewport = { width: "device-width", initialScale: 1 };

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  const c = (await cookies()).get("amw_lang")?.value;
  const lang = isLang(c) ? c : "en";
  return (
    <html lang={lang}><body><LangProvider lang={lang}>
      <a href="#main" className="sr-only focus:not-sr-only">{t(lang, "skip")}</a>
      <Header />
      <main id="main" className="mx-auto max-w-6xl px-4 py-6 min-h-[70vh]">{children}</main>
      <footer className="border-t border-[#e6e1d8] bg-white mt-10"><div className="mx-auto max-w-6xl px-4 py-8 grid gap-6 sm:grid-cols-3 text-sm">
        <div><b>AMW Digital Marketplace</b><p className="text-ink/70 mt-1">{t(lang, "footer_tag")}</p></div>
        <div className="flex flex-col gap-1"><b>{t(lang, "help_h")}</b><Link href="/help">{t(lang, "help")}</Link><Link href="/legal/refunds">{t(lang, "refunds")}</Link><Link href="/legal/copyright">{t(lang, "copyright")}</Link></div>
        <div className="flex flex-col gap-1"><b>{t(lang, "legal_h")}</b><Link href="/legal/terms">{t(lang, "terms")}</Link><Link href="/legal/privacy">{t(lang, "privacy")}</Link><Link href="/legal/licenses">{t(lang, "licences")}</Link></div>
      </div></footer>
    </LangProvider></body></html>
  );
}
