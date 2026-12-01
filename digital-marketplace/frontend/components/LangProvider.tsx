"use client";
import { createContext, useContext } from "react";
import { useRouter } from "next/navigation";
import { Key, Lang, localeTag, t as tr } from "@/lib/i18n";

const Ctx = createContext<{ lang: Lang; setLang: (l: Lang) => void }>({ lang: "en", setLang: () => {} });
export function LangProvider({ lang, children }: { lang: Lang; children: React.ReactNode }) {
  const router = useRouter();
  const setLang = (l: Lang) => { document.cookie = `amw_lang=${l}; path=/; max-age=31536000; samesite=lax`; router.refresh(); };
  return <Ctx.Provider value={{ lang, setLang }}>{children}</Ctx.Provider>;
}
export function useLang() {
  const { lang, setLang } = useContext(Ctx);
  return { lang, setLang, t: (k: Key) => tr(lang, k), locale: localeTag(lang) };
}
