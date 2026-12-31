import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = { title: "Page not found", robots: { index: false } };
export default function NotFound() {
  return (<div className="card p-8 max-w-xl mx-auto text-center"><p className="text-5xl font-extrabold text-brand" aria-hidden="true">404</p><h1 className="text-2xl font-bold mt-2">Page not found</h1>
    <p className="mt-2 text-ink/85">This page does not exist or the product is no longer on sale. Products you already bought stay in your library.</p>
    <div className="mt-5 flex flex-wrap justify-center gap-2"><Link href="/search" className="btn">Browse products</Link><Link href="/library" className="btn btn-ghost">My library</Link><Link href="/help" className="btn btn-ghost">Help</Link></div></div>);
}
