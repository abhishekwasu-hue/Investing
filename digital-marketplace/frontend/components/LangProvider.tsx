"use client";
import { createContext, useContext, useEffect } from "react";
import { usePathname, useRouter } from "next/navigation";
import { Key, Lang, langDir, localeTag, t as tr } from "@/lib/i18n";

// Staff/seller dashboards are English-only (global product); only the customer storefront is translated.
export const isDashboardPath = (p: string | null) => !!p && /^\/(admin|seller)(\/|$)/.test(p);

const Ctx = createContext<{ lang: Lang; setLang: (l: Lang) => void; dashboard: boolean }>({ lang: "en", setLang: () => {}, dashboard: false });
export function LangProvider({ lang, children }: { lang: Lang; children: React.ReactNode }) {
  const router = useRouter();
  const dashboard = isDashboardPath(usePathname());
  const effective: Lang = dashboard ? "en" : lang;
  useEffect(() => { document.documentElement.lang = effective; document.documentElement.dir = langDir(effective); }, [effective]);
  const setLang = (l: Lang) => { document.cookie = `amw_lang=${l}; path=/; max-age=31536000; samesite=lax`; router.refresh(); };
  return <Ctx.Provider value={{ lang: effective, setLang, dashboard }}>{children}</Ctx.Provider>;
}
export function useLang() {
  const { lang, setLang, dashboard } = useContext(Ctx);
  return { lang, setLang, dashboard, t: (k: Key) => tr(lang, k), locale: `${localeTag(lang)}-u-nu-latn` }; // one digit style (0-9) for prices, counts and dates
}
