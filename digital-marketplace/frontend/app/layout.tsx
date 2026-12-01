import "./globals.css";
import type { Metadata } from "next";
import { cookies } from "next/headers";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import { LangProvider } from "@/components/LangProvider";
import { isLang, t } from "@/lib/i18n";

export const dynamic = "force-dynamic";
export const metadata: Metadata = { title: { default: "AMW Digital Marketplace", template: "%s · AMW Digital Marketplace" },
  description: "Digital products — ebooks, templates, planners and more.", ...(process.env.NOINDEX === "true" ? { robots: { index: false, follow: false } } : {}) };
export const viewport = { width: "device-width", initialScale: 1 };

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  const c = (await cookies()).get("amw_lang")?.value;
  const lang = isLang(c) ? c : "en";
  return (
    <html lang={lang}><body><LangProvider lang={lang}>
      <a href="#main" className="sr-only focus:not-sr-only">{t(lang, "skip")}</a>
      <Header />
      <main id="main" className="mx-auto max-w-6xl px-4 py-6 min-h-[70vh]">{children}</main>
      <Footer />
    </LangProvider></body></html>
  );
}
