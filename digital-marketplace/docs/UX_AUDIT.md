# UX audit (v0.9.0)
Method: 23 screens captured at 390 px and 1280 px in a real browser with seeded sandbox data, all page code read, fixes made, the same screens captured again. Evidence: `screenshots/ux-audit/`. Automated guard: `frontend/e2e/ux.spec.ts`.

| Measured on a 390 px phone | Before | After |
|---|---|---|
| Fixed header height | 217 px (193 signed in) | 113 px |
| First product on the search page | below the first screen | first screen |
| Library page (13 products) | 5420 px | 4202 px |
| Admin System page | 9859 px | 1860 px |
| Admin Audit page | 5982 px | 3091 px (40 entries, then "Show more") |

## Found and fixed
| Area | Problem | Now |
|---|---|---|
| Base styles | Yellow warning boxes showed white; buttons ignored their colours and alignment | Styles live in CSS layers; warnings are visible |
| Header | Five rows on phones, no cart count, no current page | Two rows, menu, cart count, current page marked |
| Search | Filters filled the phone screen; no way out of an empty result | Filters fold with a count; "Clear filters"; loading placeholders |
| Product | One-currency button, no breadcrumb, review form for everyone | Breadcrumb, licence stated, "Already in your library", form only for buyers |
| Cart | No cover or link; coupon effect seen only after ordering | Covers, links, coupon "Apply" with the exact discount the order will charge, summary |
| After payment | No confirmation | "Payment successful" with receipt link, shown only if the order is really paid |
| Library | Long raw file lists | Covers, main book first, size, downloads left, search |
| Languages | Author labelled "seller" in Hindi/Marathi/Japanese; many English-only texts | Separate author wording; all new texts in 10 languages |
| Accounts | No show-password, no way back, country codes | Fixed; order number is prefilled in the help form |
| Messages | Results appeared off-screen; browser pop-ups for refunds and rejections | One message bar; own dialogs that name the amount and effect; Cancel does nothing |
| Seller | Rejection reason invisible; refunded sale looked like income | Reason shown; refunded share struck through |
| Admin | 14 cut-off tabs, lost on reload; no to-do list; orders without customer, date or items; settings as raw keys, seconds and JSON | Grouped menu, section in the address, "Needs attention", searchable orders/products/audit, settings in minutes, percent and amounts |
| Admin (bug) | A slow answer from the previous section left the page loading for ever | Late answers are ignored (tested) |
| Admin (bug) | A staff role without finance rights was locked out of the whole area | Told to choose another section |

## Known limits
- Translations are machine-drafted and need native-speaker review. The copyright complaint form, sandbox payment texts, the invoice note and server error messages are English only.
- Accessibility was checked automatically (axe, WCAG 2 A/AA serious and critical) on the main screens, not with screen-reader users.
- No usability test with real customers has been done.
