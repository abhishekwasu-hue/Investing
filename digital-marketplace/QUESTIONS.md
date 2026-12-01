# Questions for owner (provisional defaults in brackets; work continues meanwhile)
1. Commission rate(s) for sellers [none active; seller checkout blocked until you approve a rate].
2. Refund policy for digital goods [no automatic refunds; admin-initiated only].
3. GST/TCS/TDS treatment and invoice format [tax = 0, invoices flagged "not_reviewed"; needs CA/legal review].
4. Razorpay account/Route eligibility and international payments [sandbox only].
5. Which factory ebooks (EB001–EB010) are owner-approved and where do exports live? [none exist in repo yet; integration tested with a labelled synthetic fixture].
6. VPS audit access for deployment [not touched].
7. Default download limit per purchase [5] and link lifetime [5 min].
8. Hosted ClamAV / object storage (paid services) [local disk, unscanned].
9. Native-speaker review of Hindi/Marathi UI strings (lib/i18n.ts) [machine-drafted, in use].
10. AI provider choice + API key and monthly budget (paid service) [adapters ready, provider "none"].
11. Email provider (SMTP/SES) for password reset and notifications [console mailer in dev; production refuses to start mailing without SMTP]. Email verification at signup not implemented.
