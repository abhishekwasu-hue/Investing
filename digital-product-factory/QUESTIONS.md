# Open questions for Abhi (logged 2026-11-28)
Each question has a provisional default. Work continues on the default until answered.

| # | Question | Provisional default (in use now) | Status |
|---|---|---|---|
| Q1 | Should EB001 go to a human editor before any publication? | Yes. Required before publication. | Open |
| Q2 | Which selling price for EB001 (India INR and global USD)? | No price set. Research first; no price until verified. | Open |
| Q3 | Should someone run the 16 EB001 prompts on a live ChatGPT/Claude account and send results? | Not run. Marked "untested" in the book. | Open |
| Q4 | Author name and imprint for the books? | None printed. Placeholder left blank. | Open |
| Q5 | Are diagrams/illustrations required in every book, or only where useful? | Answered by owner instruction 29 Nov 2026: 'where educationally useful'. Diagrams now in EB001 V2.1 and three per business book (EB002-EB010). | Answered (owner instruction) |
| Q6 | Is the EPUB to be validated with epubcheck/Kindle Previewer before release? | EPUBCheck 5.4.0 run on all ten EPUBs: 0 errors, 0 warnings (29 Nov 2026). Kindle Previewer not available here: pending. | Partly answered; Kindle Previewer pending |
| Q7 | Is EB010 (India MSME) to use the Indian survey sources, which were unreadable (HTTP 403) in this run? | Use only sources that can be read on the day; re-attempt then. | Open |
| Q8 | Should the Bookipi figures (self-reported, 2,121 owners, collected Oct 2025) be cited as is? | Yes, with the caveats in the book. | Open |

Answers should be recorded in the table above; the defaults stay in force until changed.

| Q9 | Reviewer handoff (prompts/AUTOMATED_REVIEW_AND_CLAUDE_HANDOFF.md) asks for an EB001 V2 premium multicolour handbook with original diagrams, tutorials, assignments, a separate workbook and planner, and genuine screenshots. | Done: EB001 V2.1 built and QA-recorded (ebooks/EB001/v2/final). | Resolved
| Q10 | DPDP Act commencement dates and small-business exemption (EB010) could not be verified from primary text (PIB PDF text not extractable; secondary dates conflict). | Dates and exemption statements excluded from EB010; owner to check the Gazette and a lawyer before publication. | Open |
| Q11 | Selling prices for all ten books. | Not set, per owner instruction; pending independent India and Global research. Kindle INR prices were not found. | Open |
| Q12 | Human editorial review of all ten books, plus accountant review (EB006) and lawyer review (EB010). | Scheduled after manufacturing, per owner decision. | Open |

| Q13 | AI model testing for EB001 V2.0 prompts: the Hugging Face router rejects requests with 401 "Invalid username or password". Testing requires a working model credential. | Prompts remain untested. Owner to decide whether to supply a credential (this may incur model-usage costs; not requested yet). | Open |
| Q14 | Author name and publishing imprint for all books. | Not printed. Owner decision pending. | Open |
| Q15 | Core text rewrite depth for V2: structural upgrades were applied; a full chapter-by-chapter rewrite was not done. | Accept V2.0 structural upgrade for review, or commission a deeper rewrite. | Open |
| Q16 | Visual review on phones and tablets, and genuine screenshots of tools. | Not possible here. Owner to supply a device check or approve screenshot capture if software access is provided. | Open |

## Reviewer decisions and new questions — producer report ac6acc5 (reported, not independently verified)
| ID | Question | Reviewer decision / next action | Status |
|---|---|---|---|
| Q17 | Chapter starts and sparse pages | Prefer new chapter pages where visually justified; allow flow with clear chapter heading if it removes stranded boxes or excessive whitespace. Compare rendered pages and retain better readable layout. | REVIEWER_DECIDED |
| Q18 | EB007 order cycle and safety stock | Use editable per-SKU inputs with explicitly synthetic examples, validate nonnegative values and zero demand, source the policy from reliable inventory references; do not prescribe universal values. | REVIEWER_DECIDED |
| Q19 | INR/USD pricing | Continue fetched comparable research; propose evidence-supported bands, leave unsupported INR pending. Final selling prices require owner approval only at launch. | REVIEWER_DECIDED |
| Q20 | Specialist approvals | Prepare exact review packages; external qualified reviews remain blocked. Continue all other work. | EXTERNAL_BLOCKED |
| Q21 | Fact-check and visual QA | Verify claim registers against sources or remove unsupported claims; update EB001 V2.1 report and inspect every page at readable size. | REVIEWER_DECIDED |
