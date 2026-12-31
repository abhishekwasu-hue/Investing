import type { Metadata } from "next";
import { notFound } from "next/navigation";

// Legal texts. Prepared with AI assistance (2 December 2026); not reviewed by a lawyer. Plain-text copy and source table:
// docs/LEGAL_TEXTS_AI_PREPARED.md. Fields written as [[FIELD_NAME]] are facts only the owner can supply and are rendered highlighted.
type Item = string | string[]; // string = numbered clause, string[] = bullet list
type Section = { h: string; items: Item[] };
type Doc = { title: string; summary: string; sections: Section[] };

const PREPARED_ON = "2 December 2026";
const DOCS: Record<string, Doc> = {
  "terms": {
    "title": "Terms of service",
    "summary": "The agreement between you and the Marketplace when you create an account or buy a digital product.",
    "sections": [
      {
        "h": "Status of this text",
        "items": [
          "Prepared with AI assistance on 2 December 2026; not reviewed by a lawyer. It is a good-faith statement of how the Marketplace works and of the commitments we make. It is not a certificate of compliance with any law, and it does not replace legal advice.",
          "Version 1.0. In force from [[GO_LIVE_DATE]] (the date the Marketplace first accepts live payments). Until then the Marketplace runs in test (sandbox) mode and no real money moves."
        ]
      },
      {
        "h": "Who we are",
        "items": [
          "These terms are between you and Northbound Technologies Private Limited (\"we\", \"us\"), the operator of AMW Digital Marketplace, a website that sells digital products such as ebooks and other downloadable files from India.",
          "Today the products on the Marketplace are owned by us and we are the seller. We may later allow independent sellers to list products (see the Seller agreement). For a product sold by an independent seller, the product page names the seller, and we act as the platform that hosts the listing and processes the order.",
          "Our registered address, customer-care contacts and Grievance Officer are listed at the end of this page."
        ]
      },
      {
        "h": "Eligibility and your account",
        "items": [
          "You must be at least 18 years old, or the age of majority that applies to you, to buy on the Marketplace. Under the Indian Contract Act, 1872 a minor is not competent to enter into a contract. If you are younger, a parent or guardian must make the purchase and use the account.",
          "Give accurate details when you register, keep your password (and any two-factor code) secret, and tell us promptly if you think your account is misused. You are responsible for activity under your account.",
          "We may suspend or close an account for fraud, abuse, payment chargeback abuse, breach of these terms or where the law requires. We will tell you why unless the law or an investigation prevents us."
        ]
      },
      {
        "h": "Products and prices",
        "items": [
          "Each product page states the title, author or seller, file formats, version, language, price, licence type and, where AI assistance was used, an AI-assistance note. Samples are provided for some products. Product pages describe digital files only; no physical item is shipped.",
          "The price you pay is shown in the cart and at checkout in the currency you select from those offered. If tax applies it is shown separately at checkout. Charges other than the price, if any, are shown before you pay.",
          "We may change prices at any time; a change does not affect an order you have already paid for."
        ]
      },
      {
        "h": "Orders and payment",
        "items": [
          "When you press the pay button you make an offer to buy. The order is confirmed when our payment provider tells us the payment succeeded. You must take an explicit action to place an order.",
          "Payments are processed by Razorpay or another provider we name at checkout. Card, bank and UPI details are entered with the provider; we never receive or store your card number. The provider's own terms and privacy notice also apply to the payment.",
          "If a payment fails or is not confirmed, no files are released. If money was debited but the order is not confirmed, contact support with the payment reference; the amount is returned to your original payment method if the order cannot be completed.",
          "We do not charge a cancellation fee. Because files are available immediately after payment, see the Refund policy for what happens once you have paid."
        ]
      },
      {
        "h": "Delivery and downloads",
        "items": [
          "After payment the files appear in your Library. There is no postage. Delivery is complete when the files are available to download.",
          "Download links are private, tied to your account and expire after a short time (currently 5 minutes unless the product page or your Library says otherwise). You can generate a fresh link at any time while you still have downloads left.",
          "Each file may be downloaded a limited number of times per purchase (currently 5 per file unless stated otherwise). A download attempt that fails because the file is unavailable on our side is not counted. We may adjust these limits for future purchases.",
          "You must be signed in to download. If you lose access, or the limit is used up through no fault of yours, contact support and we will help.",
          "Some PDFs are personalised with a small footer line showing the licensee's e-mail and the order number. This is for traceability and is not a technical lock on your own use.",
          "Files are scanned for malware before they are released. If a file has not passed scanning it is withheld until it does."
        ]
      },
      {
        "h": "Licence",
        "items": [
          "Buying a product gives you a licence to use it, not ownership of the copyright. The scope (personal or commercial) is stated on the product page and explained in the Licences page, which forms part of these terms."
        ]
      },
      {
        "h": "Refunds",
        "items": [
          "Refunds are governed by the Refund policy. Where a refund is made, access to the refunded files is withdrawn."
        ]
      },
      {
        "h": "Acceptable use",
        "items": [
          "You must not: resell, share, upload or publicly post the files or download links except as your licence allows; use bots or scrapers on the Marketplace; try to bypass download limits, watermarks, licence checks or security controls; upload or submit unlawful, infringing, harmful or misleading material; use the Marketplace for money laundering, fraud or any unlawful purpose; or interfere with the service or other users.",
          "Sellers and users must not host, upload or share content that infringes copyright, trademark or other rights, that is unlawful or that harms children, consistent with the user rules required of intermediaries under the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021.",
          "If you breach these rules we may withdraw access to purchased files, suspend your account and, where appropriate, report the matter to the authorities."
        ]
      },
      {
        "h": "Sellers, AI-assisted content and copyright complaints",
        "items": [
          "Independent sellers are bound by the Seller agreement.",
          "How we label and handle AI-assisted products is in the Support and AI-content policy.",
          "Copyright complaints are handled under the Copyright complaints policy."
        ]
      },
      {
        "h": "Our content and your content",
        "items": [
          "The Marketplace design, software, text and branding belong to us or our licensors. These terms do not transfer any of that to you.",
          "If you submit a review, support message or complaint, you confirm it is yours to give and you allow us to use it to operate the service. We may remove reviews that are unlawful, abusive or fake."
        ]
      },
      {
        "h": "General information, not professional advice",
        "items": [
          "Products such as finance, legal, tax or health titles give general information. They are not personal advice and do not replace a qualified professional. Check that a product suits your situation before relying on it."
        ]
      },
      {
        "h": "Our responsibility",
        "items": [
          "We provide the Marketplace and products with reasonable care. We do not promise that the service will always be uninterrupted or error-free.",
          "Nothing in these terms limits any right you have under the Consumer Protection Act, 2019 or other law that cannot be excluded, including your right to a remedy where a product is defective, deficient or not as advertised.",
          "Subject to the above, our total liability to you for any claim about a product is limited to the price you paid for that product, and we are not liable for indirect or consequential loss, to the extent the law allows.",
          "We are not responsible for events beyond our reasonable control, including failures of the internet, payment networks or hosting providers."
        ]
      },
      {
        "h": "Changes to these terms and the service",
        "items": [
          "We may update these terms, for example when the law or the service changes. The current version and its date are always on this page. For material changes we will notify account holders by e-mail or an on-site notice before they apply to new purchases. Purchases already made keep the licence they were sold with."
        ]
      },
      {
        "h": "Governing law and disputes",
        "items": [
          "These terms are governed by the laws of India.",
          "Please contact support or the Grievance Officer first; most issues can be solved quickly.",
          "Subject to the next clause, the courts at [[GOVERNING_LAW_CITY]] have jurisdiction over disputes arising from these terms.",
          "This does not take away any right you have as a consumer to approach a Consumer Disputes Redressal Commission or to file a complaint with the authorities, which you may do wherever the Consumer Protection Act, 2019 allows you to file it."
        ]
      },
      {
        "h": "Other terms",
        "items": [
          "If any part of these terms is found unenforceable the rest stays in force. Our failure to enforce a term at once is not a waiver. You may not transfer your account or licence to anyone else. These terms, together with the policies they refer to, are the whole agreement between you and us about the Marketplace."
        ]
      },
      {
        "h": "Contact and grievance officer",
        "items": [
          "Operator: Northbound Technologies Private Limited, registered office [[REGISTERED_ADDRESS]]. CIN: U62013ME2026PTC477968. GSTIN (if registered): [[GSTIN]]. Website: AMW Digital Marketplace (the \"Marketplace\").",
          "Customer care: e-mail [[SUPPORT_EMAIL]], telephone [[SUPPORT_PHONE]], or the contact form in the Help centre (/help).",
          "Grievance Officer: [[GRIEVANCE_OFFICER_NAME]], [[GRIEVANCE_OFFICER_DESIGNATION]], e-mail [[GRIEVANCE_OFFICER_EMAIL]], address [[GRIEVANCE_OFFICER_ADDRESS]]. See the Support and AI-content policy for how complaints are handled and the time limits we follow."
        ]
      }
    ]
  },
  "privacy": {
    "title": "Privacy policy",
    "summary": "What personal data the Marketplace collects, why, who receives it and what choices you have.",
    "sections": [
      {
        "h": "Status of this text",
        "items": [
          "Prepared with AI assistance on 2 December 2026; not reviewed by a lawyer. It is a good-faith statement of how the Marketplace works and of the commitments we make. It is not a certificate of compliance with any law, and it does not replace legal advice.",
          "Version 1.0. In force from [[GO_LIVE_DATE]] (the date the Marketplace first accepts live payments). Until then the Marketplace runs in test (sandbox) mode and no real money moves."
        ]
      },
      {
        "h": "Who is responsible for your data",
        "items": [
          "Northbound Technologies Private Limited (registered office [[REGISTERED_ADDRESS]]) decides why and how your personal data is processed on the Marketplace. In the language of the Digital Personal Data Protection Act, 2023 (DPDP Act) we are the data fiduciary. Contacts are at the end of this page.",
          "We will comply with the DPDP Act and the rules made under it as and when their provisions apply to us, and we aim to follow its principles (clear notice, purpose limitation, data minimisation, accuracy, storage limitation and security) from the start."
        ]
      },
      {
        "h": "What we collect",
        "items": [
          "Account data you give us: e-mail address, name, country, language preference and password. The password is stored only as a salted hash, never in readable form. If you turn on two-factor sign-in, the secret needed to check your codes is stored.",
          [
            "Orders and licences: items bought, amounts, currency, tax shown, coupon used, order number, time, refund records and the licence type or licence key issued.",
            "Payment references: a payment or order reference and the status returned by our payment provider. We never receive or store your card number, CVV, UPI PIN or net-banking password."
          ],
          [
            "Download records: which file you downloaded, when, the result and the IP address, to enforce download limits, prevent sharing and investigate misuse.",
            "Security records: sign-in events, password or two-factor changes and administrator actions, with IP address."
          ],
          "Messages you send: support tickets, dispute messages and copyright complaints, including the name and e-mail address you give.",
          "E-mail log: the type of e-mail we sent you (for example order receipt), a masked address and delivery status.",
          "Seller data (only if you apply to sell): legal name, tax and identity verification details and identity-verification reference details and payout details as the Seller agreement requires.",
          "Technical data: like any website, our servers and hosting providers may keep request logs (for example IP address and time) for security and fault-finding."
        ]
      },
      {
        "h": "Why we use it",
        "items": [
          "To provide the service you asked for: create your account, take payment, deliver files, issue receipts, handle refunds and support.",
          "To keep the service safe: detect fraud, limit abuse, enforce download limits and licences, act on copyright complaints.",
          "To meet legal duties: accounting, tax and reply to lawful requests from authorities.",
          "To send service e-mails: verification, password reset, order and refund confirmations and notices about your account or purchases. We do not send marketing e-mail unless you separately agree to it.",
          "We do not sell your personal data. We do not use your purchases, messages or personal data to train AI models."
        ]
      },
      {
        "h": "Cookies",
        "items": [
          "We set only cookies needed to run the Marketplace; we set no advertising or analytics cookies.",
          [
            "amw_session: keeps you signed in. HttpOnly, SameSite=Lax, marked Secure on the live site, and expires after 60 minutes by default.",
            "amw_csrf: protects your session against forged requests. It lasts as long as the session.",
            "amw_lang: remembers your language choice for one year."
          ],
          "You can delete cookies in your browser; you will then need to sign in again and choose your language again."
        ]
      },
      {
        "h": "Who receives your data",
        "items": [
          "Our payment provider (Razorpay or the provider named at checkout) receives the information needed to process your payment and refund.",
          "Service providers acting for us under contract, such as cloud hosting and storage and an e-mail delivery service, process data only to provide their service to us.",
          "Professional advisers (for example accountants and lawyers), and government or law-enforcement bodies where the law requires or a court orders it.",
          "If sellers are enabled and you buy from one, the seller sees the order and what is needed to deliver and support the product, and, if you contact them, the details you give. We do not give sellers your payment details.",
          "Our servers are located in [[HOSTING_REGION]]. If personal data is processed outside India we will do so only as the law allows."
        ]
      },
      {
        "h": "How long we keep data",
        "items": [
          "We keep data only as long as needed for the purposes above and to meet accounting, tax and legal duties. Order and invoice records: [[RETENTION_PERIOD_ORDER_RECORDS]]. Download and security logs: [[RETENTION_PERIOD_LOGS]]. Support messages: [[RETENTION_PERIOD_SUPPORT]].",
          "Our software does not yet delete logs automatically; deletion is done on request or by periodic clean-up. Until a period above is filled in by us, the safest reading is that logs are kept until we delete them."
        ]
      },
      {
        "h": "Your rights",
        "items": [
          "Under the DPDP Act you have, when its provisions apply, the right to obtain a summary of your personal data and processing, to ask for correction, completion, updating or erasure, to nominate a person to act for you if you die or cannot act, and to grievance redressal.",
          "To use a right, write to the contact below with your registered e-mail address. We will answer promptly. The Government has described the period for responses under the DPDP Rules as up to 90 days; we aim to be quicker.",
          "Erasure is subject to what we must keep by law, for example tax and accounting records. Closing your account removes your access to purchased files.",
          "You may complain to us first. You may also approach the Data Protection Board of India when that Board is operating and the law allows.",
          "You can withdraw consent to optional processing at any time; this does not affect processing already done. Withdrawing consent to processing that is needed to run your account may mean we cannot continue the account."
        ]
      },
      {
        "h": "Children",
        "items": [
          "The Marketplace is for adults. We do not knowingly collect personal data of a child (under 18) without the verifiable consent of a parent or lawful guardian as the DPDP Act requires. If you think a child has given us data, write to us and we will delete it."
        ]
      },
      {
        "h": "Security",
        "items": [
          "We use encrypted connections, hashed passwords, private file storage with signed expiring links, access controls by role, rate limiting, audit logs and backups. No system is perfectly secure.",
          "If a personal data breach affects you, we will tell you and the authorities as the law requires."
        ]
      },
      {
        "h": "Changes",
        "items": [
          "We will update this policy when our data practices or the law change. The date of the current version is at the top of the page. For significant changes we will tell account holders by e-mail or notice."
        ]
      },
      {
        "h": "Contact and grievance officer",
        "items": [
          "Operator: Northbound Technologies Private Limited, registered office [[REGISTERED_ADDRESS]]. CIN: U62013ME2026PTC477968. GSTIN (if registered): [[GSTIN]]. Website: AMW Digital Marketplace (the \"Marketplace\").",
          "Customer care: e-mail [[SUPPORT_EMAIL]], telephone [[SUPPORT_PHONE]], or the contact form in the Help centre (/help).",
          "Grievance Officer: [[GRIEVANCE_OFFICER_NAME]], [[GRIEVANCE_OFFICER_DESIGNATION]], e-mail [[GRIEVANCE_OFFICER_EMAIL]], address [[GRIEVANCE_OFFICER_ADDRESS]]. See the Support and AI-content policy for how complaints are handled and the time limits we follow."
        ]
      }
    ]
  },
  "refunds": {
    "title": "Refund policy",
    "summary": "When you can get your money back for a digital product, how, and how fast.",
    "sections": [
      {
        "h": "Status of this text",
        "items": [
          "Prepared with AI assistance on 2 December 2026; not reviewed by a lawyer. It is a good-faith statement of how the Marketplace works and of the commitments we make. It is not a certificate of compliance with any law, and it does not replace legal advice.",
          "Version 1.0. In force from [[GO_LIVE_DATE]] (the date the Marketplace first accepts live payments). Until then the Marketplace runs in test (sandbox) mode and no real money moves."
        ]
      },
      {
        "h": "The basic position",
        "items": [
          "A digital file cannot be returned once downloaded, so this policy explains refunds rather than returns. It does not take away any right you have under the Consumer Protection Act, 2019 or the Consumer Protection (E-Commerce) Rules, 2020.",
          "The Consumer Protection (E-Commerce) Rules, 2020 apply to goods and services bought or sold over a digital network, including digital products."
        ]
      },
      {
        "h": "When we will refund",
        "items": [
          "We will refund the amount paid for a product (or the affected part of an order) in these cases:",
          [
            "The file is defective, corrupted or cannot be opened, and we cannot supply a working copy.",
            "The product is not as described or advertised on the product page (for example the wrong file, missing content, wrong format or language).",
            "You paid but the files were not delivered, or the product was not available to you.",
            "You were charged twice or charged an amount different from the amount shown at checkout."
          ],
          "These cases follow the duty on e-commerce entities and sellers not to refuse a refund where goods or services are defective, deficient, spurious or not as advertised."
        ]
      },
      {
        "h": "Other requests",
        "items": [
          "For any other reason, for example you changed your mind, please contact support. Requests are reviewed one by one. The refund window and a one-sentence summary that currently apply are shown at checkout and on the product page and are the ones that bind us. If no deadline is shown, we do not apply a fixed deadline, but we may decline if the files have been downloaded and used and the product matched its description.",
          "We may decline a request where the product was delivered, matches its description and works."
        ]
      },
      {
        "h": "How to ask for a refund",
        "items": [
          "Use the contact form in the Help centre (/help) or write to [[SUPPORT_EMAIL]]. Give the order number, the product and what went wrong. A screenshot helps for a defective file.",
          "We acknowledge refund requests and complaints within 48 hours and resolve them within one month, and usually much sooner. If you are unhappy with the answer, write to the Grievance Officer below."
        ]
      },
      {
        "h": "How and when you are paid",
        "items": [
          "Refunds are made to the original payment method unless you ask us to use another method, as payment rules require. We refund the price you paid for the product; if tax was charged on it, the tax is refunded in proportion.",
          "We start the refund promptly after approval. The time it takes to show in your account depends on your bank, card network or UPI app; we cannot control it, and the payment provider's timelines apply. Under the E-Commerce Rules we must make payments for accepted refund requests within a reasonable period of time.",
          "Partial refunds are possible, for example where only one product in an order is affected."
        ]
      },
      {
        "h": "After a refund",
        "items": [
          "The refunded licence ends. Download access and any licence key for the refunded product are withdrawn, and you must stop using the files and delete your copies.",
          "A refund does not affect other products you bought."
        ]
      },
      {
        "h": "Bundles, coupons and free products",
        "items": [
          "If a file in a bundle is defective we will replace that file or, if we cannot, refund the affected part of the order. Refunds never exceed the amount you actually paid, after any coupon.",
          "Free products carry no price and so no refund."
        ]
      },
      {
        "h": "Disputes with your bank",
        "items": [
          "Please contact us before raising a dispute (chargeback) with your bank or card issuer. We can often fix the problem faster. If a chargeback is raised, we may withdraw access to the product while it is decided."
        ]
      },
      {
        "h": "Contact and grievance officer",
        "items": [
          "Operator: Northbound Technologies Private Limited, registered office [[REGISTERED_ADDRESS]]. CIN: U62013ME2026PTC477968. GSTIN (if registered): [[GSTIN]]. Website: AMW Digital Marketplace (the \"Marketplace\").",
          "Customer care: e-mail [[SUPPORT_EMAIL]], telephone [[SUPPORT_PHONE]], or the contact form in the Help centre (/help).",
          "Grievance Officer: [[GRIEVANCE_OFFICER_NAME]], [[GRIEVANCE_OFFICER_DESIGNATION]], e-mail [[GRIEVANCE_OFFICER_EMAIL]], address [[GRIEVANCE_OFFICER_ADDRESS]]. See the Support and AI-content policy for how complaints are handled and the time limits we follow."
        ]
      }
    ]
  },
  "licenses": {
    "title": "Licences",
    "summary": "What you may and may not do with a product after you buy it, for personal and commercial licences.",
    "sections": [
      {
        "h": "Status of this text",
        "items": [
          "Prepared with AI assistance on 2 December 2026; not reviewed by a lawyer. It is a good-faith statement of how the Marketplace works and of the commitments we make. It is not a certificate of compliance with any law, and it does not replace legal advice.",
          "Version 1.0. In force from [[GO_LIVE_DATE]] (the date the Marketplace first accepts live payments). Until then the Marketplace runs in test (sandbox) mode and no real money moves."
        ]
      },
      {
        "h": "How licences work",
        "items": [
          "When you buy a product we grant you a non-exclusive, non-transferable licence to use it as described here and on the product page. You do not buy the copyright. The author or the Marketplace keeps all rights not expressly granted.",
          "Each product page states which licence applies. If a product page grants more or less than this page, the product page prevails for that product.",
          "The licence belongs to the account that bought it and is personal to the purchaser (or the one business that bought a commercial licence)."
        ]
      },
      {
        "h": "Personal licence",
        "items": [
          "One named purchaser may use the product for personal learning, reference and their own internal work. For example: read the ebook, print it for your own use, and use a worksheet or template in your own business or home.",
          "You may not give copies to others."
        ]
      },
      {
        "h": "Commercial licence",
        "items": [
          "Where a product offers a commercial licence, the product page lists the exact uses it allows (for example use in client work, or use in your own business products). If a use is not listed, you do not have it.",
          "A commercial licence covers the purchaser or the single business named on the order, not its group companies, clients or agencies, unless the product page says so.",
          "Even under a commercial licence you may not resell, redistribute or re-license the product as it is, or use it to build a competing product that offers the same files."
        ]
      },
      {
        "h": "What you may not do under any licence",
        "items": [
          [
            "Resell, rent, lend, give away, upload or publicly post the files, or share them or the download links with others.",
            "Put the content, in whole or in large part, into a competing product, a template library, a marketplace or a data set.",
            "Use the content to train, fine-tune or evaluate AI or machine-learning models, or feed it into a public AI tool that retains it, unless the product page expressly allows it.",
            "Claim authorship of the product or remove author credits, copyright notices or watermarks.",
            "Break, bypass or tamper with download limits, watermarks, licence checks or protections."
          ],
          "Nothing in this licence removes any right the law gives you that cannot be excluded by contract."
        ]
      },
      {
        "h": "Watermarks, licence keys and traceability",
        "items": [
          "Some PDFs carry a footer line with the purchaser's e-mail address and order number. Do not remove it. It helps us trace unauthorised sharing. It is not a security guarantee and does not limit your lawful use.",
          "Software or tool products may come with a licence key issued per purchase. Keep it private. Do not share it. We may reject a key that has been shared or whose purchase was refunded."
        ]
      },
      {
        "h": "Updates and versions",
        "items": [
          "Your Library always delivers the current published version of a product you bought. If a new version is published it replaces the earlier one in your Library. Download limits apply per file."
        ]
      },
      {
        "h": "Bundles",
        "items": [
          "A bundle gives you the licence for each product in it. Each item keeps its own licence type, which the bundle page lists."
        ]
      },
      {
        "h": "Author credit and ownership",
        "items": [
          "The author named on the product page is the author of the product. Where AI was used in preparing a product the product page says so."
        ]
      },
      {
        "h": "Ending a licence",
        "items": [
          "Your licence ends if you breach it, if you are refunded, or if a court or authority orders it. When it ends you must stop using and delete the files. We may withdraw access to downloads and licence keys.",
          "Your rights under law that cannot be removed by contract are not affected."
        ]
      },
      {
        "h": "Contact and grievance officer",
        "items": [
          "Operator: Northbound Technologies Private Limited, registered office [[REGISTERED_ADDRESS]]. CIN: U62013ME2026PTC477968. GSTIN (if registered): [[GSTIN]]. Website: AMW Digital Marketplace (the \"Marketplace\").",
          "Customer care: e-mail [[SUPPORT_EMAIL]], telephone [[SUPPORT_PHONE]], or the contact form in the Help centre (/help).",
          "Grievance Officer: [[GRIEVANCE_OFFICER_NAME]], [[GRIEVANCE_OFFICER_DESIGNATION]], e-mail [[GRIEVANCE_OFFICER_EMAIL]], address [[GRIEVANCE_OFFICER_ADDRESS]]. See the Support and AI-content policy for how complaints are handled and the time limits we follow."
        ]
      }
    ]
  },
  "copyright": {
    "title": "Copyright complaints",
    "summary": "How to tell us a listing infringes your copyright, what happens next, and how a seller can respond.",
    "sections": [
      {
        "h": "Status of this text",
        "items": [
          "Prepared with AI assistance on 2 December 2026; not reviewed by a lawyer. It is a good-faith statement of how the Marketplace works and of the commitments we make. It is not a certificate of compliance with any law, and it does not replace legal advice.",
          "Version 1.0. In force from [[GO_LIVE_DATE]] (the date the Marketplace first accepts live payments). Until then the Marketplace runs in test (sandbox) mode and no real money moves."
        ]
      },
      {
        "h": "Our approach",
        "items": [
          "We respect the rights of authors and publishers and expect sellers and users to do the same. Under the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021, users must not host, upload or share content that infringes any patent, trademark, copyright or other proprietary rights, and we tell users so.",
          "We act on valid notices and, where required, on orders of a court or authority."
        ]
      },
      {
        "h": "How to file a complaint",
        "items": [
          "E-mail the Grievance Officer at [[GRIEVANCE_OFFICER_EMAIL]] or use the copyright form in the Help centre (/help#copyright), or write with the subject \"Copyright complaint\". Give us:",
          [
            "Your name, address, e-mail and telephone number, and, if you act for the owner, proof of authority.",
            "A description of the copyrighted work, enough to identify it, and where it is lawfully available or registered, if you wish.",
            "The link (URL) of the Marketplace listing and the exact file or content concerned.",
            "Why you say the listing infringes your copyright.",
            "A statement that you believe in good faith that the use is not authorised by the owner, its agent or the law, and that your information is correct.",
            "Your signature (typed name is enough for an e-mailed complaint)."
          ],
          "Incomplete notices may take longer. Do not file a false complaint; a false notice can harm a seller and may expose you to legal consequences."
        ]
      },
      {
        "h": "What we do",
        "items": [
          "We acknowledge your complaint within 24 hours of receiving it and give you a reference number.",
          "A human moderator reviews it. While we review we may disable the listing or the downloads. Where the law gives a specific procedure for a written complaint from the owner of copyright, for example section 52(1)(c) of the Copyright Act, 1957 and the Copyright Rules, 2013, we follow it.",
          "As we read section 52(1)(c), when a person who stores a work for the purpose of providing electronic links, access or integration receives a written complaint from the owner of the copyright that the storage infringes, that person must refrain from facilitating access for twenty-one days or until a competent court orders otherwise; if no court order arrives within twenty-one days, the access may continue. Because this is a legal rule and not our own promise, you should take your own advice on how it applies to your case.",
          "We tell the seller about the complaint and give them a chance to respond, unless the law bars us from doing so.",
          "If we conclude the listing infringes, we remove it and the seller's access for that product may be ended. If we conclude it does not, we restore the listing and tell you. We record the outcome, and the decision is logged for audit.",
          "We resolve copyright complaints within 7 days of receipt where we can, and always within the time the law allows. You will be told the result."
        ]
      },
      {
        "h": "Seller response (counter-notice)",
        "items": [
          "A seller whose listing is disabled can send a response explaining why the content is authorised (for example a licence or their own authorship) with evidence. A moderator reads it and we may restore the listing. This procedure is our own and does not replace any right to go to court.",
          "Repeat infringers: we keep a record of sellers who repeatedly offer content that has been removed for infringement, and may end their access to the Marketplace."
        ]
      },
      {
        "h": "Other legal requests",
        "items": [
          "We act on court orders and on written, reasoned notices from authorised government officers, within the time the law prescribes.",
          "Complaints about other unlawful content go to the Grievance Officer too. We aim to acknowledge within 24 hours and resolve within 7 days. For complaints that the Information Technology Rules require to be acted on faster, for example about intimate or impersonating images, we act within the shorter time the Rules set."
        ]
      },
      {
        "h": "Contact and grievance officer",
        "items": [
          "Operator: Northbound Technologies Private Limited, registered office [[REGISTERED_ADDRESS]]. CIN: U62013ME2026PTC477968. GSTIN (if registered): [[GSTIN]]. Website: AMW Digital Marketplace (the \"Marketplace\").",
          "Customer care: e-mail [[SUPPORT_EMAIL]], telephone [[SUPPORT_PHONE]], or the contact form in the Help centre (/help).",
          "Grievance Officer: [[GRIEVANCE_OFFICER_NAME]], [[GRIEVANCE_OFFICER_DESIGNATION]], e-mail [[GRIEVANCE_OFFICER_EMAIL]], address [[GRIEVANCE_OFFICER_ADDRESS]]. See the Support and AI-content policy for how complaints are handled and the time limits we follow."
        ]
      }
    ]
  },
  "seller-agreement": {
    "title": "Seller agreement",
    "summary": "The terms for independent sellers. The seller programme is not open yet: you cannot list products or receive payouts today.",
    "sections": [
      {
        "h": "Status of this text",
        "items": [
          "Prepared with AI assistance on 2 December 2026; not reviewed by a lawyer. It is a good-faith statement of how the Marketplace works and of the commitments we make. It is not a certificate of compliance with any law, and it does not replace legal advice.",
          "Version 1.0. In force from [[GO_LIVE_DATE]] (the date the Marketplace first accepts live payments). Until then the Marketplace runs in test (sandbox) mode and no real money moves."
        ]
      },
      {
        "h": "Scope and status",
        "items": [
          "This agreement will apply between Northbound Technologies Private Limited (\"we\") and any person or business that registers as a seller (\"you\") once the seller programme opens. Today only products owned by us are sold. Applications may be received but no listing goes live and no real-money payout is made until we announce that the programme is open.",
          "No commission rate has been approved yet. Until it is, no sale of a seller's product can be completed. The rate that will apply is [[SELLER_COMMISSION_RATE]] (applied to the sale price after discounts), and it will be shown to you before you accept any listing.",
          "You must be at least 18 years old and legally able to contract, or a registered business. You must have a written contract with us before selling, and this agreement is that contract, as the Consumer Protection (E-Commerce) Rules, 2020 require of marketplace sellers."
        ]
      },
      {
        "h": "Your account and verification",
        "items": [
          "You must give your legal name, address, contact details, e-mail, customer-care contact and, where applicable, GSTIN and PAN, and keep them current. We use them for verification, tax reporting and so that buyers can be shown the seller's details.",
          "We may ask for identity and bank verification before you list or are paid, and may refuse or end an application. Each seller has a grievance officer for consumer complaints; you must name one, and acknowledge a consumer complaint within 48 hours and redress it within one month."
        ]
      },
      {
        "h": "What you may list",
        "items": [
          "You must own or be licensed to sell every file you list and the licence you grant to buyers. You promise that the content does not infringe anyone's rights, is not unlawful, harmful, deceptive or malicious software, and does not contain personal data of others without lawful grounds.",
          "Your title, description, images, price, format and licence type must be accurate and match the files. Do not use misleading claims or fake reviews. Do not offer unlawful goods.",
          "You must tell us whether AI generated or helped to prepare the product. The Marketplace shows that to buyers. See the Support and AI-content policy.",
          "You must give buyers the information needed to decide before buying, including the details of return, refund and delivery of your product, which our product page shows."
        ]
      },
      {
        "h": "Review, scanning and removal",
        "items": [
          "Every product is reviewed before it goes live and files are scanned for malware. We may reject, hide or remove a product or file at any time, for example after a copyright complaint, a legal order, a safety issue or repeated buyer complaints. We keep a record of sellers whose listings were repeatedly removed for infringement.",
          "Copyright complaints against your listings are handled under the Copyright complaints policy. You may respond as that policy describes."
        ]
      },
      {
        "h": "Fees and payouts",
        "items": [
          "We keep a commission on each sale, as stated above. Payment-processing charges are [[SELLER_PAYMENT_FEE_BORNE_BY]]. Any other charge is shown to you before you agree.",
          "Your earnings are the sale price less commission, and less refunds. A hold period and minimum balance may apply before a settlement is made; they are shown in your seller account.",
          "Payouts are real only once we have enabled live payouts. Until then settlement records you see are test records, not payments. International payouts are not available until we announce them.",
          "We may deduct or withhold tax as the law requires, such as tax collected or deducted at source on sales through an e-commerce operator, and report your sales to the authorities. You are responsible for your own taxes, including GST registration if required. We do not advise on your tax position."
        ]
      },
      {
        "h": "Refunds, chargebacks and support",
        "items": [
          "Buyers are refunded under the Refund policy. A refund reduces your earnings by the refunded amount and the commission on it is returned to you in proportion. Chargebacks and fees of the payment provider caused by a sale of your product: [[SELLER_CHARGEBACK_BORNE_BY]].",
          "You must support your buyers (answer questions, fix defective files) and reply to support tickets we pass on. A buyer may be refunded even if you disagree, where the law or the Refund policy requires."
        ]
      },
      {
        "h": "Licence you give us",
        "items": [
          "You give us a non-exclusive licence to host, copy, scan, watermark, display, promote and deliver your product, samples and images on the Marketplace, so far as needed to run the service. You keep your copyright. The licence ends when the listing is removed, except for copies buyers already hold and records we must keep."
        ]
      },
      {
        "h": "Data protection",
        "items": [
          "You will use buyer data you receive only to fulfil and support the order and as the law allows. Both of us will comply with the DPDP Act and the rules as and when they apply. You must not send marketing to buyers without their consent."
        ]
      },
      {
        "h": "Suspension and ending",
        "items": [
          "We may suspend listings or your account at once for a breach, fraud or legal reason. You may close your account at any time; products already sold remain licensed to buyers and you must continue to meet support duties for them for a reasonable period.",
          "Earnings owed at the end are paid after any holds, refunds and deductions that apply."
        ]
      },
      {
        "h": "Responsibility",
        "items": [
          "You are responsible for your products and will compensate us for loss, claims and costs we suffer because of your breach of this agreement or an infringement claim about your product, to the extent the law allows.",
          "We do not guarantee sales. We are not liable for indirect loss. Nothing here limits liability that cannot be limited by law."
        ]
      },
      {
        "h": "Governing law",
        "items": [
          "Indian law governs. The courts at [[GOVERNING_LAW_CITY]] have jurisdiction, without removing any statutory right of a consumer.",
          "We may change this agreement by notice to you. If you do not accept a change you may end your seller account before it applies."
        ]
      },
      {
        "h": "Contact and grievance officer",
        "items": [
          "Operator: Northbound Technologies Private Limited, registered office [[REGISTERED_ADDRESS]]. CIN: U62013ME2026PTC477968. GSTIN (if registered): [[GSTIN]]. Website: AMW Digital Marketplace (the \"Marketplace\").",
          "Customer care: e-mail [[SUPPORT_EMAIL]], telephone [[SUPPORT_PHONE]], or the contact form in the Help centre (/help).",
          "Grievance Officer: [[GRIEVANCE_OFFICER_NAME]], [[GRIEVANCE_OFFICER_DESIGNATION]], e-mail [[GRIEVANCE_OFFICER_EMAIL]], address [[GRIEVANCE_OFFICER_ADDRESS]]. See the Support and AI-content policy for how complaints are handled and the time limits we follow."
        ]
      }
    ]
  },
  "support-and-ai-content": {
    "title": "Support and AI-content policy",
    "summary": "How to get help, how complaints are handled and how we label AI-assisted products.",
    "sections": [
      {
        "h": "Status of this text",
        "items": [
          "Prepared with AI assistance on 2 December 2026; not reviewed by a lawyer. It is a good-faith statement of how the Marketplace works and of the commitments we make. It is not a certificate of compliance with any law, and it does not replace legal advice.",
          "Version 1.0. In force from [[GO_LIVE_DATE]] (the date the Marketplace first accepts live payments). Until then the Marketplace runs in test (sandbox) mode and no real money moves."
        ]
      },
      {
        "h": "Getting help",
        "items": [
          "Use the contact form in the Help centre (/help) or write to [[SUPPORT_EMAIL]]. Telephone: [[SUPPORT_PHONE]]. Include your order number and, for a download problem, the product name.",
          "Every message becomes a support ticket with a number, so that you can track it. Disputes about an order are flagged as disputes and also alert our staff.",
          "We aim to give a first reply within [[SUPPORT_FIRST_RESPONSE_TIME]]."
        ]
      },
      {
        "h": "Download problems",
        "items": [
          "Sign in, open your Library and generate a new link; links expire after a few minutes by design. Each file has a download limit per purchase; the Library shows how many downloads remain.",
          "A download that failed because the file is unavailable on our side does not use up your limit. If the limit is used up or a file is corrupted, contact support and we will help, which may include resetting your limit or replacing the file.",
          "If a file has not yet passed malware scanning it is held back. Tell us if a product you bought does not appear."
        ]
      },
      {
        "h": "Grievances and time limits",
        "items": [
          "Our Grievance Officer's name, designation and contact details are at the end of this page, as the Consumer Protection (E-Commerce) Rules, 2020 and the Information Technology Rules, 2021 require us to display them.",
          "We acknowledge every complaint within 24 hours and aim to resolve it within 7 days. These are the shorter of the two sets of limits: the IT Rules require acknowledgement within twenty-four hours and resolution within seven days for complaints to an intermediary, and the E-Commerce Rules require acknowledgement within forty-eight hours and redress within one month for consumer complaints. In every case we will not exceed the legal limit.",
          "For requests that the IT Rules require to be handled faster (for example removal of certain content within thirty-six hours, or within two hours for intimate-image or impersonation complaints) we act within that time.",
          "On request we will give you a copy of your complaint as we recorded it, and the ticket number lets you follow its status.",
          "If you remain unhappy, you may approach the Consumer Disputes Redressal Commission, contact the National Consumer Helpline, or use any other remedy the law gives you."
        ]
      },
      {
        "h": "AI-assisted content: what we do",
        "items": [
          "Some products, including company-owned business ebooks, are prepared with AI assistance under human editorial control. Where AI was used the product page says so (this is the AI declaration on the product). We label it even where no law requires a label.",
          "We do not claim AI-assisted content is free of mistakes. Formulas and templates are tested; factual claims are checked against sources where we can; finance, legal and tax titles state that they are general information, not advice.",
          "AI use does not change your licence. The Licences page applies in the same way.",
          "Sellers must declare AI use for their products. A seller who gives a false declaration may have the product removed."
        ]
      },
      {
        "h": "AI-assisted content: what we do not do",
        "items": [
          "We do not use your purchases, messages or personal data to train AI models.",
          "We make no statement about whether copyright subsists in AI-generated material or who its author is; the law on this is still developing in India. Where a product has a named human author, that author is credited on the product page.",
          "Under the IT Rules, 2021 platforms must label synthetically generated audio, visual or audio-visual information (content made to look real). We do not allow such content to be passed off as real. Ebooks and templates are mostly text, but we label AI use on all products."
        ]
      },
      {
        "h": "Reporting a problem with AI content",
        "items": [
          "If you find a factual error, harmful text, or a suspected copied passage in a product, write to support or the Grievance Officer with the product link. We will review it, correct or withdraw the product where needed, and refund if the Refund policy applies."
        ]
      },
      {
        "h": "Contact and grievance officer",
        "items": [
          "Operator: Northbound Technologies Private Limited, registered office [[REGISTERED_ADDRESS]]. CIN: U62013ME2026PTC477968. GSTIN (if registered): [[GSTIN]]. Website: AMW Digital Marketplace (the \"Marketplace\").",
          "Customer care: e-mail [[SUPPORT_EMAIL]], telephone [[SUPPORT_PHONE]], or the contact form in the Help centre (/help).",
          "Grievance Officer: [[GRIEVANCE_OFFICER_NAME]], [[GRIEVANCE_OFFICER_DESIGNATION]], e-mail [[GRIEVANCE_OFFICER_EMAIL]], address [[GRIEVANCE_OFFICER_ADDRESS]]. See the Support and AI-content policy for how complaints are handled and the time limits we follow."
        ]
      }
    ]
  }
};

const FIELD = /(\[\[[A-Z0-9_]+\]\])/g;
function Text({ s }: { s: string }) {
  return <>{s.split(FIELD).map((part, i) => (/^\[\[[A-Z0-9_]+\]\]$/.test(part)
    ? <mark key={i} className="rounded bg-[#ffe066] px-1 font-mono text-[0.85em] font-semibold text-black ring-1 ring-[#b38f00]" title="Owner must fill in this value">{part}</mark>
    : <span key={i}>{part}</span>))}</>;
}

export function generateStaticParams() { return Object.keys(DOCS).map((page) => ({ page })); }
export async function generateMetadata({ params }: { params: Promise<{ page: string }> }): Promise<Metadata> {
  const d = DOCS[(await params).page];
  return d ? { title: d.title, description: d.summary } : {};
}

export default async function Legal({ params }: { params: Promise<{ page: string }> }) {
  const { page } = await params;
  const d = Object.hasOwn(DOCS, page) ? DOCS[page] : undefined;
  if (!d) notFound();
  return (
    <article className="max-w-2xl leading-relaxed">
      <h1 className="text-2xl font-bold">{d.title}</h1>
      <p className="mt-1 text-ink/85">{d.summary}</p>
      <p role="note" className="mt-3 rounded-lg bg-[#fff4d6] p-3 text-sm">Prepared with AI assistance on {PREPARED_ON}; not reviewed by a lawyer. Highlighted <mark className="rounded bg-[#ffe066] px-1 font-mono text-xs">[[FIELDS]]</mark> are details the operator must still fill in.</p>
      <nav aria-label="Contents" className="mt-4 text-sm"><ol className="list-decimal pl-5 space-y-0.5">{d.sections.map((s, i) => <li key={i}><a className="underline" href={`#s${i + 1}`}>{s.h}</a></li>)}</ol></nav>
      {d.sections.map((s, i) => {
        let n = 0;
        return (
          <section key={i} id={`s${i + 1}`} className="mt-6 scroll-mt-4">
            <h2 className="text-lg font-bold">{i + 1}. {s.h}</h2>
            {s.items.map((it, j) => Array.isArray(it)
              ? <ul key={j} className="mt-2 list-disc space-y-1 pl-10">{it.map((b, k) => <li key={k}><Text s={b} /></li>)}</ul>
              : <p key={j} className="mt-2"><span className="font-semibold tabular-nums">{i + 1}.{++n}</span> <Text s={it} /></p>)}
          </section>
        );
      })}
      <p className="mt-8 text-sm text-ink/85">Related: {Object.entries(DOCS).filter(([k]) => k !== page).map(([k, v], i) => <span key={k}>{i > 0 && " · "}<a className="underline" href={`/legal/${k}`}>{v.title}</a></span>)}</p>
    </article>
  );
}
