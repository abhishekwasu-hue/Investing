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

## Hypothetical example

*A hypothetical events-hire business ("Stage Crew", a fictional name) completed the 90-day rollout with two live automations: enquiry intake and availability confirmation. The first portfolio review found that the availability confirmation had a higher exception rate than the intake, because one calendar field used free text. The owner changed the field to a fixed list, re-ran the matrix, and kept the automation.*

## Where to go next

Chapters 11 to 22 add working tools for each stage: choosing what to automate (Chapter 11), mapping a process (12), trigger and action patterns (13), validation rules (14), errors and alerts (15), test plans (16), permissions and secrets (17), rollback and logs (18), the weekly review (19), cost and payback (20), four worked designs (21) and exercises (22). Appendix C holds blank templates.

## Closing note

No-code automation is a set of ordinary business disciplines applied to workflows: clear purpose, clean data, tests, controls, costs and review. The tools will change. The method in this book is designed to outlast any single product.
