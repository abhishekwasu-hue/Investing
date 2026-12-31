"use client";
import { Suspense, useEffect, useState } from "react";
import { useSearchParams } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";
import { useLang } from "@/components/LangProvider";
import { Skeleton } from "@/components/ui";

function Inner() {
  const { t } = useLang();
  const token = useSearchParams().get("token");
  const [state, setState] = useState<"working" | "ok" | "bad">("working");
  useEffect(() => { if (!token) { setState("bad"); return; } api("/api/auth/verify-email", { method: "POST", body: { token } }).then(() => setState("ok")).catch(() => setState("bad")); }, [token]);
  return (<div className="card max-w-md mx-auto p-6"><h1 className="text-2xl font-bold">{t("mail_title")}</h1>
    {state === "working" && <div className="mt-3"><Skeleton n={1} className="h-6" /></div>}
    {state === "ok" && <p className="mt-2 text-ok" role="status">{t("mail_ok")} <Link className="underline" href="/account">{t("my_account")}</Link></p>}
    {state === "bad" && <p className="mt-2 text-bad" role="alert">{t("mail_bad")} <Link className="underline" href="/login?next=/account">{t("login")}</Link></p>}</div>);
}
export default function VerifyEmail() { return <Suspense fallback={<Skeleton />}><Inner /></Suspense>; }
