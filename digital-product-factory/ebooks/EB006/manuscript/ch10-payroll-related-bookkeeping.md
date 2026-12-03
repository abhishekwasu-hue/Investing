# Chapter 10: Payroll-Related Bookkeeping

Wages are usually the largest cost in a service business, and the area where mistakes are most costly and most personal. This chapter does not explain how to run payroll. Calculating pay, deductions, contributions, leave entitlements and filings is governed by the law of your jurisdiction and is done by a payroll provider, your accountant or a qualified professional. What a small business owner does need is to understand how payroll figures enter the books, to check that the books agree with the payroll provider's summary, and to keep payroll data away from tools that should not see it. All amounts in this chapter are fictional and no rate or threshold is stated or implied; the deduction and employer cost amounts are given as if copied from a provider's summary.

## The three groups of amounts

A payroll summary for a period contains amounts of three kinds:

1. **Gross pay:** what the employees earned before deductions.
2. **Deductions withheld from gross pay:** amounts the business holds back on behalf of authorities or other parties, as the rules in your jurisdiction require. The business does not keep this money; it owes it to someone else.
3. **Employer costs:** amounts the business itself must pay on top of gross pay, as the rules require.

Net pay is gross pay less the deductions withheld. It is what reaches the employees' bank accounts. The total cost of employing someone is gross pay plus employer costs.

Take a fictional month: gross pay 5,200, deductions withheld 780 and employer costs 400, all as stated by the payroll provider.

| Check | Working | Result |
|--------------------------------------|---------------------------------|------------------------------:|
| Net pay | 5,200 - 780 | 4,420 |
| Liability to be paid over | 780 + 400 | 1,180 |
| Total cost to the business | 5,200 + 400 | 5,600 |
| Cash paid to staff plus liability | 4,420 + 1,180 | 5,600 |

## How it is recorded

The payroll entry shows three things: the expense, the money paid to staff, and the amount now owed to others.

| Account | Debit | Credit |
|------------------------------------------------|--------------------------:|------------------------------:|
| Wages (gross pay) | 5,200 |  |
| Employer payroll costs | 400 |  |
| Bank (net pay to staff) |  | 4,420 |
| Payroll liabilities (deductions withheld 780 plus employer costs 400) |  | 1,180 |
| **Totals** | **5,600** | **5,600** |

The debits (5,600) equal the credits (4,420 + 1,180 = 5,600). The payroll liabilities line is a liability, not an expense: the business owes the 1,180 to the parties the rules name, and it is not a cost of the month beyond the 400 of employer costs already debited.

When the business pays over the 1,180 (on the dates the rules require, which your accountant or provider tells you), the entry is:

| Later event | Debit | Credit | Amount |
|-------------------------------------------|---------------------------------------|------------------------------|------------------------------:|
| Pay the authority the amount due | Payroll liabilities | Bank | 1,180 |

After this payment the Payroll liabilities account returns to zero (for this month's payroll). A payroll liabilities balance that does not fall back to zero after the due payments is a warning: something was withheld and not paid over, or paid but not recorded.

## Reconciling the books to the payroll summary

Do this check every period before the close:

| Check | Source A | Source B | Must agree |
|---------------------------------|---------------------------------|--------------------------------------------------|--------------------------|
| Wages expense | Ledger | Provider's gross pay total | Yes |
| Employer costs | Ledger | Provider's employer cost total | Yes |
| Net pay paid | Bank statement | Provider's net pay total | Yes |
| Liability account closing balance | Ledger | Amounts the provider says are due and unpaid | Yes |
| Number of staff paid | Payroll summary | Your own staff list | Yes |

The last row guards against someone being paid who does not work for you, or someone being left out. The owner (or someone independent of the person who processes pay) compares the names on the summary with the current staff list each month. Where a person has left, check that their pay stopped.

## Accruals that belong to payroll

Some payroll-related costs belong to a month although they are paid later: pay for days worked but not yet paid, and leave that employees have earned but not yet taken. The amount and the right treatment depend on the rules and employment terms in your jurisdiction. Ask your accountant to give you a written method for these accruals, and then apply it each month. Do not estimate them from your own memory of the rules.

## Employees, contractors and reimbursements

A person who works for you might be an employee or a self-employed contractor. The difference determines what you must withhold, report and pay. This is a legal question; the label you put on the arrangement does not decide it. Ask a professional before you set up an arrangement, and keep the contract and invoices as evidence.

Reimbursed expenses are not wages. Keep claims and reimbursements in the expense routine (Chapter 7) and out of the payroll summary, unless your professional says otherwise.

## Controls specific to payroll

| Control | What it prevents | Evidence |
|----------------------------------------------------|----------------------------------------------------|------------------------------------------|
| Staff list reviewed against the payroll summary each period | Payment to a person who does not work for you | Dated initials |
| Changes to pay rates or bank details confirmed with the employee through a separate channel | Redirected pay | Confirmation record |
| Payroll prepared by one person, approved by another | Unauthorised pay changes | Approval with date |
| Access to payroll records limited to named roles | Disclosure of personal information | Access list reviewed quarterly |
| Payments to authorities scheduled and checked | Late payment of amounts withheld | Payment confirmation against due list |

## Payroll data and AI tools

Payroll files hold names, identifiers, bank details and salaries. Do not paste them into a general AI tool, even to make a task faster. If a tool must help, give it figures with no names, no identifiers and no bank details, and use totals rather than a line per person.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted totals only. No names, no staff numbers, no payment details, no identifiers.
From these payroll totals for [month], calculate: net pay (gross minus deductions withheld); total cost to the business (gross plus employer costs); and the amount to be paid over (deductions withheld plus employer costs). Show each calculation. Then compare with these ledger figures and state any difference. Do not comment on whether any amount is correct under any law. Totals: gross [amount], deductions withheld [amount], employer costs [amount]. Ledger: wages [amount], employer costs [amount], payroll liabilities [amount]. Net pay paid per bank: [amount]
Mark any statement you cannot match to the input above as NOT IN INPUT.
Return the answer as short labelled sections, in plain text.
```

Verify each calculation against the payroll provider's summary, and take any difference to the provider or your accountant.

## Worked example

*A hypothetical bakery ("Corner Loaf", fictional) paid staff on time but the owner noticed the payroll liabilities account never returned to zero. Comparing the ledger with the provider's summary showed that the amount paid over each month was recorded as a payment to a supplier, so the liability stayed open and an expense account was overstated by the same amount. The entries were corrected with a dated adjustment, and the payment to the authority is now coded to Payroll liabilities.*

## Checklist

- [ ] Payroll is calculated by a qualified provider or professional, not by this routine.
- [ ] The ledger agrees to the provider's summary for gross, employer costs, net pay and liabilities.
- [ ] The payroll liabilities account returns to zero after each payment to the authorities.
- [ ] Staff on the summary are compared with the current staff list each period.
- [ ] No payroll file with personal details goes into a general AI tool.

## Common mistakes

- **Booking the amounts paid to authorities as a supplier expense.**
- **Estimating payroll accruals from memory.**
- **Treating a contractor like an employee, or the reverse, without advice.**
- **Pasting payroll lists into an AI tool.**
