// UI strings only. Product content translations live in the product record (separate concern).
// NOTE: hi/mr strings were machine-drafted and need native-speaker review before launch (see QUESTIONS.md).
export type Lang = string; // language code, e.g. "en", "hi", "mr", "es", "ar"
export type LangMeta = { code: Lang; label: string; tag: string; dir?: "ltr" | "rtl"; reviewed?: boolean };  // reviewed = checked by a native speaker
// ADD A LANGUAGE: (1) add an entry here, (2) add a dictionary below and register it in DICT (partial is fine — missing keys fall back
// to English), (3) optionally add category/product translations in the admin (stored per language code in the database).
export const LANGS: LangMeta[] = [
  { code: "en", label: "English", tag: "en-IN", reviewed: true }, { code: "hi", label: "हिन्दी", tag: "hi-IN" }, { code: "mr", label: "मराठी", tag: "mr-IN" },
  { code: "es", label: "Español", tag: "es-ES" }, { code: "fr", label: "Français", tag: "fr-FR" }, { code: "de", label: "Deutsch", tag: "de-DE" },
  { code: "pt", label: "Português", tag: "pt-BR" }, { code: "ar", label: "العربية", tag: "ar-AE", dir: "rtl" }, { code: "zh", label: "中文", tag: "zh-CN" },
  { code: "ja", label: "日本語", tag: "ja-JP" },
];
const en = {
  browse: "Browse", login: "Log in", signup: "Sign up", logout: "Log out", cart: "Cart", library: "Library", sell: "Sell", admin: "Admin",
  search_ph: "Search ebooks, templates, planners…", hero_kicker: "Digital products, delivered instantly",
  hero_title: "Ebooks, templates and tools — made to use today.", hero_sub: "Buy once, download securely from your library. Personal and commercial licences, clearly stated on every product.",
  browse_all: "Browse all products", become_seller: "Become a seller", by_category: "Shop by category", featured: "Featured", new_releases: "New releases", bundles: "Bundles",
  add_to_cart: "Add to cart", free: "Free", filters_category: "Category", sort: "Sort", newest: "Newest", price_asc: "Price: low to high", price_desc: "Price: high to low",
  bestsellers: "Best sellers", trending: "Trending", currency: "Currency", language: "Language", format: "File format", free_samples: "Free samples only",
  all_categories: "All categories", any: "Any", no_match: "No products match these filters.", your_cart: "Your cart", checkout: "Checkout", empty_cart: "Your cart is empty.",
  coupon: "Coupon code", subtotal: "Subtotal", remove: "Remove", my_library: "My library", purchase_history: "Purchase history", download: "Download",
  no_purchases: "You have no purchased products yet.", help: "Help centre & contact", refunds: "Refund policy", terms: "Terms of service", privacy: "Privacy policy",
  licences: "Licences", copyright: "Copyright complaints", footer_tag: "Digital products only. Instant, secure downloads after purchase.", skip: "Skip to content", help_h: "Help", legal_h: "Legal", off: "off",
  results_for: "Results for", browse_products: "Browse products",
  description: "Description", after_purchase: "After purchase", after_purchase_text: "Your files appear in your Library immediately after payment. Download links are private and expire after a few minutes; you can generate a fresh link any time (within the download limit).", reviews: "Reviews", no_reviews: "No reviews yet", whats_included: "What's included", free_sample: "Free sample (PDF)", view_pdf_sample: "View PDF sample", by: "by", version: "Version", email: "Email", password: "Password", name: "Name", create_account: "Create account", forgot_password: "Forgot password?", new_here: "New here?", account: "Account", total: "Total", trust_1: "Instant, secure download", trust_2: "Personal & commercial licences", trust_3: "Private links that expire",
  top_rated: "Top rated", min_price: "Min price", max_price: "Max price", email_me_receipt: "Email me this receipt", trouble_title: "Download trouble?", trouble_text: "Links expire after a few minutes by design — press Download again for a fresh link. If a file will not open, compare its SHA-256 with the one in your library, try another browser, or contact support with your order number.", verify_notice: "Please verify your email address — we sent you a link.", resend: "Resend link",
  load_more: "Show more", apply: "Apply",
};
export type BaseKey = keyof typeof en;
export type Key = BaseKey | keyof typeof UX;
const hi: Partial<Record<BaseKey, string>> = {
  browse: "ब्राउज़ करें", login: "लॉग इन", signup: "साइन अप", logout: "लॉग आउट", cart: "कार्ट", library: "लाइब्रेरी", sell: "बेचें", admin: "एडमिन",
  search_ph: "ई-बुक्स, टेम्पलेट, प्लानर खोजें…", hero_kicker: "डिजिटल उत्पाद, तुरंत डिलीवरी",
  hero_title: "ई-बुक्स, टेम्पलेट और टूल्स — आज ही इस्तेमाल के लिए तैयार।", hero_sub: "एक बार खरीदें, अपनी लाइब्रेरी से सुरक्षित डाउनलोड करें। हर उत्पाद पर व्यक्तिगत और व्यावसायिक लाइसेंस स्पष्ट रूप से बताए गए हैं।",
  browse_all: "सभी उत्पाद देखें", become_seller: "विक्रेता बनें", by_category: "श्रेणी के अनुसार खरीदारी करें", featured: "चुनिंदा", new_releases: "नए उत्पाद", bundles: "बंडल",
  add_to_cart: "कार्ट में जोड़ें", free: "मुफ़्त", filters_category: "श्रेणी", sort: "क्रमबद्ध करें", newest: "नवीनतम", price_asc: "कीमत: कम से ज़्यादा", price_desc: "कीमत: ज़्यादा से कम",
  bestsellers: "सर्वाधिक बिकने वाले", trending: "ट्रेंडिंग", currency: "मुद्रा", language: "भाषा", format: "फ़ाइल फ़ॉर्मेट", free_samples: "केवल मुफ़्त सैंपल",
  all_categories: "सभी श्रेणियाँ", any: "कोई भी", no_match: "इन फ़िल्टर से मेल खाता कोई उत्पाद नहीं मिला।", your_cart: "आपका कार्ट", checkout: "चेकआउट", empty_cart: "आपका कार्ट खाली है।",
  coupon: "कूपन कोड", subtotal: "उप-योग", remove: "हटाएँ", my_library: "मेरी लाइब्रेरी", purchase_history: "खरीद का इतिहास", download: "डाउनलोड",
  no_purchases: "आपने अभी तक कोई उत्पाद नहीं खरीदा है।", help: "सहायता केंद्र और संपर्क", refunds: "रिफ़ंड नीति", terms: "सेवा की शर्तें", privacy: "गोपनीयता नीति",
  licences: "लाइसेंस", copyright: "कॉपीराइट शिकायतें", footer_tag: "केवल डिजिटल उत्पाद। खरीद के बाद तुरंत, सुरक्षित डाउनलोड।", skip: "मुख्य सामग्री पर जाएँ", help_h: "सहायता", legal_h: "कानूनी", off: "की छूट",
  results_for: "खोज परिणाम:", browse_products: "उत्पाद ब्राउज़ करें",
  description: "विवरण", after_purchase: "खरीद के बाद", after_purchase_text: "भुगतान के तुरंत बाद आपकी फ़ाइलें लाइब्रेरी में दिखेंगी। डाउनलोड लिंक निजी होते हैं और कुछ मिनटों में समाप्त हो जाते हैं; आप (डाउनलोड सीमा के भीतर) कभी भी नया लिंक बना सकते हैं।", reviews: "समीक्षाएँ", no_reviews: "अभी कोई समीक्षा नहीं", whats_included: "इसमें शामिल है", free_sample: "मुफ़्त सैंपल (PDF)", view_pdf_sample: "PDF सैंपल देखें", by: "विक्रेता:", version: "संस्करण", email: "ईमेल", password: "पासवर्ड", name: "नाम", create_account: "खाता बनाएँ", forgot_password: "पासवर्ड भूल गए?", new_here: "नए हैं?", account: "खाता", total: "कुल", trust_1: "तुरंत, सुरक्षित डाउनलोड", trust_2: "व्यक्तिगत और व्यावसायिक लाइसेंस", trust_3: "समय-सीमा वाले निजी लिंक",
  top_rated: "सर्वोच्च रेटिंग", min_price: "न्यूनतम कीमत", max_price: "अधिकतम कीमत", email_me_receipt: "यह रसीद मुझे ईमेल करें", trouble_title: "डाउनलोड में समस्या?", trouble_text: "लिंक जानबूझकर कुछ मिनटों में समाप्त हो जाते हैं — नया लिंक पाने के लिए फिर से “डाउनलोड” दबाएँ। फ़ाइल न खुले तो उसका SHA-256 अपनी लाइब्रेरी वाले से मिलाएँ, दूसरा ब्राउज़र आज़माएँ, या ऑर्डर नंबर के साथ सहायता से संपर्क करें।", verify_notice: "कृपया अपना ईमेल सत्यापित करें — हमने आपको एक लिंक भेजा है।", resend: "लिंक दोबारा भेजें",
  load_more: "और दिखाएँ", apply: "लागू करें",
};
const mr: Partial<Record<BaseKey, string>> = {
  browse: "ब्राउझ करा", login: "लॉग इन", signup: "साइन अप", logout: "लॉग आउट", cart: "कार्ट", library: "लायब्ररी", sell: "विक्री करा", admin: "अ‍ॅडमिन",
  search_ph: "ई-पुस्तके, टेम्पलेट, प्लॅनर शोधा…", hero_kicker: "डिजिटल उत्पादने, तात्काळ डिलिव्हरी",
  hero_title: "ई-पुस्तके, टेम्पलेट आणि टूल्स — आजच वापरण्यासाठी तयार.", hero_sub: "एकदा खरेदी करा, तुमच्या लायब्ररीतून सुरक्षित डाउनलोड करा. प्रत्येक उत्पादनावर वैयक्तिक आणि व्यावसायिक परवाने स्पष्टपणे नमूद केले आहेत.",
  browse_all: "सर्व उत्पादने पहा", become_seller: "विक्रेता व्हा", by_category: "श्रेणीनुसार खरेदी करा", featured: "निवडक", new_releases: "नवीन उत्पादने", bundles: "बंडल",
  add_to_cart: "कार्टमध्ये टाका", free: "मोफत", filters_category: "श्रेणी", sort: "क्रमवारी", newest: "सर्वात नवीन", price_asc: "किंमत: कमी ते जास्त", price_desc: "किंमत: जास्त ते कमी",
  bestsellers: "सर्वाधिक विकली जाणारी", trending: "ट्रेंडिंग", currency: "चलन", language: "भाषा", format: "फाइल फॉरमॅट", free_samples: "फक्त मोफत नमुने",
  all_categories: "सर्व श्रेणी", any: "कोणतेही", no_match: "या फिल्टरसाठी कोणतेही उत्पादन सापडले नाही.", your_cart: "तुमची कार्ट", checkout: "चेकआउट", empty_cart: "तुमची कार्ट रिकामी आहे.",
  coupon: "कूपन कोड", subtotal: "उप-बेरीज", remove: "काढा", my_library: "माझी लायब्ररी", purchase_history: "खरेदीचा इतिहास", download: "डाउनलोड",
  no_purchases: "तुम्ही अजून कोणतेही उत्पादन खरेदी केलेले नाही.", help: "मदत केंद्र आणि संपर्क", refunds: "परतावा धोरण", terms: "सेवा अटी", privacy: "गोपनीयता धोरण",
  licences: "परवाने", copyright: "कॉपीराइट तक्रारी", footer_tag: "फक्त डिजिटल उत्पादने. खरेदीनंतर तात्काळ, सुरक्षित डाउनलोड.", skip: "मुख्य मजकुराकडे जा", help_h: "मदत", legal_h: "कायदेशीर", off: "सूट",
  results_for: "शोध निकाल:", browse_products: "उत्पादने ब्राउझ करा",
  description: "वर्णन", after_purchase: "खरेदीनंतर", after_purchase_text: "पैसे भरल्यानंतर तुमच्या फाइल्स लगेच लायब्ररीत दिसतात. डाउनलोड लिंक खासगी असतात आणि काही मिनिटांत संपतात; (डाउनलोड मर्यादेत) तुम्ही कधीही नवीन लिंक तयार करू शकता.", reviews: "रिव्ह्यू", no_reviews: "अजून रिव्ह्यू नाहीत", whats_included: "यात काय समाविष्ट आहे", free_sample: "मोफत नमुना (PDF)", view_pdf_sample: "PDF नमुना पहा", by: "विक्रेता:", version: "आवृत्ती", email: "ईमेल", password: "पासवर्ड", name: "नाव", create_account: "खाते तयार करा", forgot_password: "पासवर्ड विसरलात?", new_here: "नवीन आहात?", account: "खाते", total: "एकूण", trust_1: "तात्काळ, सुरक्षित डाउनलोड", trust_2: "वैयक्तिक आणि व्यावसायिक परवाने", trust_3: "मुदत असलेल्या खासगी लिंक",
  top_rated: "सर्वाधिक रेटिंग", min_price: "किमान किंमत", max_price: "कमाल किंमत", email_me_receipt: "ही पावती मला ईमेल करा", trouble_title: "डाउनलोडमध्ये अडचण?", trouble_text: "लिंक मुद्दाम काही मिनिटांत संपतात — नवीन लिंकसाठी पुन्हा डाउनलोड दाबा. फाइल उघडत नसल्यास तिचा SHA-256 तुमच्या लायब्ररीतील मूल्याशी जुळवा, दुसरा ब्राउझर वापरा किंवा ऑर्डर क्रमांकासह मदत केंद्राशी संपर्क साधा.", verify_notice: "कृपया तुमच्या ईमेलची पडताळणी करा — आम्ही तुम्हाला लिंक पाठवली आहे.", resend: "लिंक पुन्हा पाठवा",
  load_more: "आणखी दाखवा", apply: "लागू करा",
};
import * as world from "./i18n_world";
import { UX, uxFor } from "./i18n_ux";
const EN: Record<Key, string> = { ...en, ...uxFor("en") };
export const DICT: Record<Lang, Partial<Record<Key, string>>> = Object.fromEntries(Object.entries({ en, hi, mr, ...world }).map(([k, v]) => [k, { ...v, ...uxFor(k) }]));
export const t = (lang: Lang, k: Key): string => DICT[lang]?.[k] ?? EN[k]; // per-key fallback to English
export const localeTag = (lang: Lang) => LANGS.find((l) => l.code === lang)?.tag ?? "en-IN";
export const langDir = (lang: Lang): "ltr" | "rtl" => LANGS.find((l) => l.code === lang)?.dir ?? "ltr";
export const isLang = (v: unknown): v is Lang => typeof v === "string" && LANGS.some((l) => l.code === v);
