"use client";
import Link from "next/link";
import { useLang } from "@/components/LangProvider";

export default function ErrorPage({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  const { t } = useLang();
  return (<div role="alert" className="card p-8 max-w-xl mx-auto text-center"><h1 className="text-2xl font-bold">{t("err_title")}</h1>
    <p className="mt-2 text-ink/85">{t("err_text")}</p>
    <div className="mt-5 flex flex-wrap justify-center gap-2"><button className="btn" onClick={() => { reset(); window.location.reload(); }}>{t("try_again")}</button><Link href="/help" className="btn btn-ghost">{t("help_h")}</Link></div></div>);
}
