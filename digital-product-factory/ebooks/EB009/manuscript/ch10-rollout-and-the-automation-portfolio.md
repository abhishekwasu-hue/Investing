# Chapter 10: Rollout and the Automation Portfolio

Automation is most useful as a portfolio: a set of automations, each with a design card, a test record and an owner, managed together. This final chapter sets out a 90-day rollout that adds automations one at a time, and a portfolio review that decides what to keep, change or retire.

## The 90-day rollout

- **Days 1–20:** map three to five processes (Chapter 1). Choose the first project (Chapter 4). Write the data map and design card (Chapters 2–3).
- **Days 21–45:** build the first automation on a test copy. Run the matrix (Chapter 6). Go live with a manual check of every output for the first week.
- **Days 46–75:** add the AI step to one automation if the process needs it, following Chapter 5. Set up the error routes and alerts (Chapter 7). Start the weekly log check.
- **Days 76–90:** complete the first portfolio review. Choose the second automation from the map, and repeat the method.

Exit check at day 90: at least one automation is live with a passing matrix, its log is checked weekly, its running cost is calculated, and its design card has a review date.

## The portfolio register

Keep one register with a line per automation: name, purpose, owner, status (testing, live, paused, retired), design card location, last matrix date, last log check, monthly running cost, and the decision for the next review.

## The portfolio review

Review the register each quarter with four questions:

1. Is the automation still used by the process it serves?
2. Is its error rate within the limit on its card?
3. Is its running cost justified by the time saved, measured against the baseline?
4. Are its credentials and owner still correct?

Each automation receives one decision: keep, change, pause or retire. Record the decision and its reason.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
From this portfolio register (below), produce a one-page review table: automation, status, error rate (from the log totals), monthly running cost, measured time saved per month, and a suggested decision category (keep, change, pause, retire) with the reason from the data given. The owner decides. Register: [paste]
Mark any statement you cannot match to the input above as NOT IN INPUT.
```

## A portfolio register, filled in

*Hypothetical example.* A business with four automations at its quarterly review:

| Automation | Status | Exception rate | Monthly cost | Net time saved per month | Decision |
|---|---|---|---|---|---|
| Enquiry intake | Live | 5.0% | Within plan | 19.2 h | Keep |
| Availability confirmation | Live | 11.7% | Within plan | 6 h | Change: fix free-text calendar field |
| Invoice reminder drafts | Testing | — | — | Not yet measured | Continue testing; approval point stays |
| Weekly sales summary | Live | 0% | Within plan | 1.5 h | Keep; check totals monthly |

Each decision has a reason taken from the data in the row, and one owner. Decisions are revisited at the next review; nothing stays "under review" indefinitely.

## Choosing the next automation

After the first review, return to the scoring table in Chapter 1. Rescore the remaining candidates with what you have learned: data quality scores often fall once you look closely, and error-cost scores rise when customers are involved. Add one automation at a time, each with the full method.

## Hypothetical example

*A hypothetical events-hire business ("Stage Crew", a fictional name) completed the 90-day rollout with two live automations: enquiry intake and availability confirmation. The first portfolio review found that the availability confirmation had a higher exception rate than the intake, because one calendar field used free text. The owner changed the field to a fixed list, re-ran the matrix, and kept the automation.*
