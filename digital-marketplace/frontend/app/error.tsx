"use client";
import Link from "next/link";

export default function ErrorPage({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (<div role="alert" className="card p-8 max-w-xl mx-auto text-center"><h1 className="text-2xl font-bold">Something went wrong</h1>
    <p className="mt-2 text-ink/85">The page could not be loaded. Please try again in a moment.</p>
    <div className="mt-5 flex flex-wrap justify-center gap-2"><button className="btn" onClick={() => { reset(); window.location.reload(); }}>Try again</button><Link href="/help" className="btn btn-ghost">Help</Link></div></div>);
}
