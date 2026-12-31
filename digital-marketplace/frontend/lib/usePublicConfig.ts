"use client";
import { useEffect, useState } from "react";
import { api } from "./api";

export type PublicConfig = { refund_summary: string; currencies: string[]; default_currency: string; tax: { enabled: boolean; label: string } };
/** Storefront settings managed in Admin → Business (currencies, refund summary, tax display). */
export function usePublicConfig(): PublicConfig | null {
  const [c, setC] = useState<PublicConfig | null>(null);
  useEffect(() => { api<PublicConfig>("/api/public-config").then(setC).catch(() => {}); }, []);
  return c;
}
