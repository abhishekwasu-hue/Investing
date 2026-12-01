import "./globals.css";
import Link from "next/link";
import type { Metadata } from "next";
import Header from "@/components/Header";

export const metadata: Metadata = { title: { default: "AMW Digital Marketplace", template: "%s · AMW Digital Marketplace" },
  description: "Digital products — ebooks, templates, planners and more." };
export const viewport = { width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en"><body>
      <a href="#main" className="sr-only focus:not-sr-only">Skip to content</a>
      <Header />
      <main id="main" className="mx-auto max-w-6xl px-4 py-6 min-h-[70vh]">{children}</main>
      <footer className="border-t border-[#e6e1d8] bg-white mt-10"><div className="mx-auto max-w-6xl px-4 py-8 grid gap-6 sm:grid-cols-3 text-sm">
        <div><b>AMW Digital Marketplace</b><p className="text-ink/70 mt-1">Digital products only. Instant, secure downloads after purchase.</p></div>
        <div className="flex flex-col gap-1"><b>Help</b><Link href="/help">Help centre &amp; contact</Link><Link href="/legal/refunds">Refund policy</Link><Link href="/legal/copyright">Copyright complaints</Link></div>
        <div className="flex flex-col gap-1"><b>Legal</b><Link href="/legal/terms">Terms of service</Link><Link href="/legal/privacy">Privacy policy</Link><Link href="/legal/licenses">Licences</Link></div>
      </div></footer>
    </body></html>
  );
}
