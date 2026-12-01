import { notFound } from "next/navigation";

const PAGES: Record<string, { title: string; body: string[] }> = {
  terms: { title: "Terms of service", body: ["Draft placeholder pending professional legal review. These terms are not yet in force.", "Final text must cover purchase, licence, acceptable use, seller agreement and dispute resolution."] },
  privacy: { title: "Privacy policy", body: ["Draft pending legal review against applicable Indian and international data-protection law.", "We store account details, orders and download logs needed to deliver purchases. We never store card numbers; payments are handled by the payment provider."] },
  refunds: { title: "Refund policy", body: ["Draft pending legal review. Refund terms for digital goods are not yet approved by the owner."] },
  licenses: { title: "Licences", body: ["Each product lists its personal and commercial licence. Draft pending legal review; per-product licence text prevails once approved."] },
  copyright: { title: "Copyright complaints", body: ["If you believe a listing infringes your copyright, report it with your name, contact details, the product link and details of the work. Reports are reviewed by a human moderator."] },
};
export default async function Legal({ params }: { params: Promise<{ page: string }> }) {
  const p = PAGES[(await params).page];
  if (!p) notFound();
  return <article className="max-w-2xl"><h1 className="text-2xl font-bold">{p.title}</h1><p className="mt-2 rounded-lg bg-[#fff4d6] p-3 text-sm">Not legally reviewed — this page is a draft and must be approved by qualified counsel before launch.</p>{p.body.map((t) => <p key={t} className="mt-3">{t}</p>)}</article>;
}
