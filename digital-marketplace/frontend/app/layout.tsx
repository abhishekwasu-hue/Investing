import "./globals.css";
import type { Metadata } from "next";
import { cookies } from "next/headers";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import { Feedback } from "@/components/ui";
import { LangProvider } from "@/components/LangProvider";
import { isLang, langDir, t } from "@/lib/i18n";

export const dynamic = "force-dynamic";
export const metadata: Metadata = { title: { default: "AMW Digital Marketplace", template: "%s · AMW Digital Marketplace" },
  description: "Digital products — ebooks, templates, planners and more.", ...(process.env.NOINDEX === "true" ? { robots: { index: false, follow: false } } : {}) };
export const viewport = { width: "device-width", initialScale: 1 };

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  const c = (await cookies()).get("amw_lang")?.value;
  const lang = isLang(c) ? c : "en";
  return (
    <html lang={lang} dir={langDir(lang)}><body><LangProvider lang={lang}><Feedback>
      <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:z-50 focus:bg-white focus:p-3">{t(lang, "skip")}</a>
      <Header />
      <main id="main" className="mx-auto max-w-6xl px-4 py-6 min-h-[70vh]" tabIndex={-1}>{children}</main>
      <Footer />
    </Feedback></LangProvider></body></html>
  );
}
