"use client";
import { Suspense, useEffect, useState } from "react";
import { useSearchParams } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";

function Inner() {
  const token = useSearchParams().get("token");
  const [state, setState] = useState<"working" | "ok" | "bad">("working");
  useEffect(() => { if (!token) { setState("bad"); return; } api("/api/auth/verify-email", { method: "POST", body: { token } }).then(() => setState("ok")).catch(() => setState("bad")); }, [token]);
  return (<div className="card max-w-md mx-auto p-6"><h1 className="text-2xl font-bold">Email verification</h1>
    {state === "working" && <p className="mt-2">Verifying…</p>}
    {state === "ok" && <p className="mt-2 text-ok" role="status">Your email address is verified. <Link className="underline" href="/account">Go to your account</Link></p>}
    {state === "bad" && <p className="mt-2 text-bad" role="alert">This link is invalid or has expired. Sign in and use “Resend link” on your account page.</p>}</div>);
}
export default function VerifyEmail() { return <Suspense fallback={<p>Loading…</p>}><Inner /></Suspense>; }
