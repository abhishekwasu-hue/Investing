# Chapter 8: Credentials and Running Cost

Two things are easy to overlook when building no-code automations: the access the automation has to your accounts, and the cost it adds every month. This chapter sets out the rules for connecting accounts safely, and a method for calculating running cost from the number of runs and steps, using the price page of the platform you use.

## Credentials rules

- Connect each app using the account type and permissions the automation needs, not your administrator login.
- Use a dedicated service account where the platform and your policy allow it, so that the automation's access can be reviewed and removed separately.
- Store passwords and keys only in the platform's secure connection store. Never paste them into a sheet, a design card, a prompt or a chat with an AI tool.
- Review the list of connected accounts each quarter, and remove any that are no longer used.
- When a person who set up an automation leaves, reassign ownership and rotate the connections they created.

## Running cost arithmetic

Many platforms charge by runs, tasks, operations or executions. The unit differs, so read your platform's current definition on its price page and record the date. Then calculate:

**Monthly units = runs per month × billable steps per run**

**Monthly cost = plan price + (monthly units − units included in the plan) × overage rate**

The second part applies only when monthly units exceed the included units; otherwise the cost is the plan price. If your plan is priced differently, for example in fixed tiers with no overage rate, use the rule stated on its price page instead.

Keep the calculation with the design card. Recalculate when the plan, the volume or the number of steps changes.

The cost and test log workbook supplied with this book (EB009_cost_and_test_log.xlsx) includes a cost calculator with the formulas. Enter your platform's own figures; the book does not provide any.

**Prompt (untested in this environment):**

```
For this automation: runs per day [number], days per month [number], billable steps per run [number, as the platform defines a billable step]. Included units in my plan [number], plan price [amount], overage rate per unit [amount]. Calculate monthly units, units above the included amount, and monthly cost. Show arithmetic. Do not assume any figure not given.
Return the answer as short labelled sections, in plain text.
```

## Cost and value

Compare the monthly cost with the time saved, using the measured time from before and after, net of the checking time. An automation that costs more in platform fees than it saves in time is a decision to review, not automatically to switch off, because it may reduce errors. Record the reason in the decision log.

## Running cost, worked from the worksheet

The worksheet's cost calculator uses synthetic plan figures (example values only, not any platform's prices):

| Item | Normal volume | High volume |
|---|---|---|
| Runs per day | 20 | 120 |
| Days per month | 22 | 22 |
| Billable steps per run | 4 | 4 |
| Monthly units | 20 × 22 × 4 = 1,760 | 120 × 22 × 4 = 10,560 |
| Included units | 2,000 | 2,000 |
| Units over the plan | 0 | 10,560 − 2,000 = 8,560 |
| Overage at 0.01 per unit | 0.00 | 85.60 |
| Plan price | 20.00 | 20.00 |
| **Monthly cost** | **20.00** | **105.60** |

Volume growth, not the plan price, drives the cost. If the business expects growth, recalculate at the expected volume before committing, and compare with the next plan up on the platform's current price page.

## Cost against value, worked

*Hypothetical example.* The enquiry intake replaced about 3 minutes of hand copying for each of 440 enquiries a month: 1,320 minutes, or 22 hours. After go-live, the owner logs 22 exceptions in the month at about 5 minutes each (110 minutes) and four weekly log checks at 15 minutes each (60 minutes): 170 minutes in all. The net time saved is 1,320 − 170 = 1,150 minutes, about 19.2 hours a month, against a monthly platform cost from the calculation above. Record both figures with the date, and repeat the comparison at each portfolio review (Chapter 10).

## Hypothetical example

*A hypothetical accountancy-admin service ("Ledger Lane", a fictional name) calculated the monthly units for its document-filing automation: 20 documents a day, 22 working days, 4 billable steps per document, giving 1,760 units a month. The owner read the plan's included units and overage rate on the vendor's page on the day of the calculation and recorded both with the date. The calculation showed the plan's included units were enough for the current volume.*

The volume figures belong to the example only.

## Checklist

- [ ] Each connection uses the minimum access needed.
- [ ] No credentials appear in documents, sheets, prompts or chats.
- [ ] Connected accounts are reviewed quarterly.
- [ ] Running cost is calculated from the platform's current definitions, with the date.

## Common mistakes

- **Using an administrator login for every connection.**
- **Pasting keys into a sheet to share a design.**
- **Guessing a platform's billing unit.**
