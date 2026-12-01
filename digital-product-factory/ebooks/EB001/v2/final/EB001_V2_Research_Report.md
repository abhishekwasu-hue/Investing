# EB001 V2.0 — Research Report (28 November 2026)

## 1. Scope
Verification of every statistic, vendor setting and software function used in EB001 V2.0, plus India/Global competitor notes. Access date for all items: 28 November 2026.

## 2. Primary-source statistics (used in the book)
| Figure | Source | Status | Limits stated in the book |
|---|---|---|---|
| "Nearly 40%" of respondents use or plan to use AI | FRBSF, Community Development Research Brief 2026-01 (July 2026), read in HTML | VERIFIED (primary HTML) | Qualitative; respondents to the 2024 SBCS; no sample size or weighting on the page; not a population estimate |
| Function use: marketing 36.2%, customer service 36.1%, finance 16.4%, inventory 10.9%, HR 6.4% | Bookipi, "The 2026 AI Adoption Report" (bookipi.com/ai-adoption), read in HTML | VERIFIED (primary HTML) | n=2,121; 17 industries; self-reported; collected October 2025; multiple-selection status not stated |
| Biggest barrier: cost/unclear ROI 22.9%, integration 18.2%, data/privacy 12.1% | Same Bookipi page | VERIFIED, subset only | Asked of 280 responses (web, tech/media, retail, transport); one answer each |
| Spend: 48% plan to increase AI budget; 11.8% plan a 30–50% increase | Same Bookipi page | VERIFIED | Self-reported; chart shows 47.7% increasing |

## 3. Statistics excluded (not verified at primary level)
- OECD SME AI figures (61%, 76% "novices", 16.5% support): primary page returned HTTP 403.
- CII–ISB MSME figures (65.8%, 21% ERP): Business Standard page returned HTTP 403.
- Bookipi "68.9% target 30–50%" (archived secondary claim): contradicted by the primary page (11.8%).
- Archived barrier figures 23.1 / 18.4 / 12.3: corrected to 22.9 / 18.2 / 12.1.
- Solopreneur survey figures (FreshBooks 86%, Lettuce 89%, Clarify 63%, LegalZoom 77%): vendor-commissioned or unreadable; not used.
- US Census BTOS AI-use rate: page returned an empty stub; not used.

## 4. Vendor settings and features (official pages read, 28 Nov 2026)
| Item | Source | Result | Verification |
|---|---|---|---|
| ChatGPT training setting | OpenAI Help Center "Data controls in ChatGPT" | Setting "Improve the model for everyone" under Settings > Data controls. Personal Free/Plus/Pro: data sharing enabled by default. Business/Enterprise/Edu workspaces: not used for training by default. | VERIFIED (page read; no absolute date shown, "Updated 2 days ago") |
| Claude training setting | Anthropic privacy page (privacy.claude.com/en/articles/10023548) | Consumer setting "Model Improvement" under Privacy Settings; up to five years' de-identified retention when enabled. | PARTIAL: Team/Enterprise not covered in the page read; two support-host URLs returned 404 |
| Gemini history and training | Google Gemini Apps privacy page | Setting "Gemini History"; history may be used to train generative AI models depending on settings. Work/school accounts may have different terms. | PARTIAL: the second half of the page was read only as a summary; no workspace default stated verbatim |
| Microsoft 365 Copilot | Microsoft Learn privacy page | Prompts, responses and Graph data are not used to train foundation LLMs. | VERIFIED (full page read) |
| Google Sheets IF and COUNTIF syntax | Google Sheets function list | IF(logical_expression, value_if_true, value_if_false); COUNTIF(range, criterion) | VERIFIED verbatim |
| Google Sheets SUM, AVERAGE, MAX, MEDIAN | Function list sidebar and summary | Listed | PARTIAL (sidebar verbatim for AVERAGE, MAX, MEDIAN) |
| Google Sheets ROUNDUP, SUMIF syntax | Not verified verbatim | — | NOT VERIFIED; the toolkit uses them and was checked only in LibreOffice |

## 5. Regulatory context (India, Appendix/EB010 only)
The Digital Personal Data Protection Rules were reported as notified in November 2025 by secondary coverage. The PIB PDF returned by the search could not be read as text (only the first portion was extractable and it contained no commencement or small-business terms). Dates are NOT stated in EB001 V2.0; EB001 V2.0 does not discuss Indian law.

## 6. Competitor research (separate)
- Global (USD): see ebooks/EB001/research/COMPETITOR_SCAN.md. Snippet-level only; listings not opened. Example: Phil Pallen paperback list $17.99; Payhip/Gumroad playbooks $2–$39.
- India (INR): see the EB010 competitor scan. Pothi "AI for Entrepreneurs" ₹299 + shipping; Flipkart ₹583 for a Global-author title. No Kindle INR price found. No market price is set in V2.0.

## 7. Open research items
1. Read the OECD and CII–ISB primary documents from an accessible copy, if one becomes available.
2. Verify the Google Sheets ROUNDUP and SUMIF syntax on Google's own page.
3. Read the Claude Team/Enterprise data-use article and the Gemini workspace-terms section verbatim.
4. Obtain an accessible competitor price sample on Amazon (INR and USD) for a price decision.
