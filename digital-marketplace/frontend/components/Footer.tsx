"use client";
import Link from "next/link";
import { useLang } from "./LangProvider";

export default function Footer() {
  const { t } = useLang();
  return (
    <footer className="border-t border-[#e6e1d8] bg-white mt-10"><div className="mx-auto max-w-6xl px-4 py-8 grid gap-6 sm:grid-cols-3 text-sm">
      <div><b>AMW Digital Marketplace</b><p className="text-ink/85 mt-1">{t("footer_tag")}</p></div>
      <div className="flex flex-col items-start [&_a]:py-1.5"><b>{t("help_h")}</b><Link href="/help">{t("help")}</Link><Link href="/legal/refunds">{t("refunds")}</Link><Link href="/help#copyright">{t("copyright")}</Link></div>
      <div className="flex flex-col items-start [&_a]:py-1.5"><b>{t("legal_h")}</b><Link href="/legal/terms">{t("terms")}</Link><Link href="/legal/privacy">{t("privacy")}</Link><Link href="/legal/licenses">{t("licences")}</Link><Link href="/legal/seller-agreement">Seller agreement</Link><Link href="/legal/support-and-ai-content">Support &amp; AI-content policy</Link></div>
    </div></footer>
  );
}
