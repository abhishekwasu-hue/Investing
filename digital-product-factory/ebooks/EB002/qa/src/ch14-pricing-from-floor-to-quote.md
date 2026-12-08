# Chapter 14: Pricing in Depth: From Floor Rate to Quote

Chapter 7 gave the principle: price from your cost and capacity, and treat your required hourly rate as the floor. This chapter turns that principle into a quote you can write, then tests the quote against the things that erode it: extra hours, discounts and fixed prices on uncertain work. All figures are fictional and use no currency. Tax, registration and the rules on what you may charge are outside this book; ask a qualified adviser in your jurisdiction.

## Step 1: the floor rate

Use the capacity calculation from Chapter 2: 46 working weeks x 22 sellable hours = 1,012 billable hours a year. A target of 40,000 divided by 1,012 gives a floor of {{N:floor}} per billable hour. Because the capacity calculation already removes admin, planning and reserve time, this rate pays for them. Do not add them again on top of every quote.

## Step 2: hours from your own record

List the parts of the package and use the time you actually recorded (Chapter 15 shows how to measure). Include the checking step. Checking is part of delivery.

{{T:pkg_parts}}

Direct costs for this package (software, materials, a stock image licence) are 25.

## Step 3: the price build-up

- Hours x floor rate: {{N:pkg_hours}} x {{N:floor}} = about 672
- Plus direct costs: 25
- Floor price for the package: {{N:pkg_floor_price}}

The owner chooses a price of {{N:pkg_price}}. That is {{N:pkg_margin}}% above the floor price. The margin is her choice and pays for the risk that the job takes longer than recorded.

## Step 4: test the quote against extra hours

Suppose some of the work is not billed: an extra revision here, an extra question there. The effective rate falls with every unbilled hour.

{{T:creep}}

At three extra hours (a total of 20) the owner earns less than her floor. The package tips below the floor when it takes more than {{N:tip_hours}} hours, which is only {{N:tip_over}} hours or {{N:tip_pct}}% over the record. The margin is thin protection. Written scope and a change-order step (Chapter 16) are the real protection.

## Step 5: test the quote against a discount

{{T:discount}}

A 10% discount keeps the package above the floor. A 15% discount does not. Before agreeing a discount, calculate the effective rate and decide whether you accept it as a conscious reduction in income. If a discount is for a repeat client who needs less intake time, reduce the hours in the calculation and test again; do not discount for free.

## Step 6: fixed price or hourly

A fixed price moves the risk of overrun to you. An hourly rate moves it to the client. Compare:

{{T:fixed_hourly}}

A fixed price of 800 beats hourly billing at the floor when the job is quicker than about {{N:tip_hours}} hours (the same tipping point as above) and loses to it when the job takes longer. That is the reason to use fixed prices only for work you have done several times and measured, and hourly or capped-hours pricing for work you have not.

## Pricing an extra round

If a package includes two revision rounds and each round averages one hour, an additional round at the floor rate costs two hours of your time in practice (the round itself and the re-checking). Priced at the floor rate that is {{N:round_price}}. Put the price of an extra round in the proposal before it is needed.

## Prompt: Build a quote table from my hours

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
My floor rate per hour: [amount]. Parts of the package and recorded hours: [paste list]. Direct costs: [amount]. Margin I chose: [percentage].
Return a table with columns: part, hours, cost at the floor rate, then lines for subtotal, direct costs, floor price and quoted price.
Show the arithmetic for each line. Do not change my hours or add parts. If any input is missing, write NO INPUT and stop.
```

Recalculate the table on a calculator before using the price.

## Worked example

*A fictional copywriter ("Ines Duarte") compared two quoting habits on the same package. From memory she estimated 15 hours and quoted 620 (15 x 39.53 + 25 is 618, rounded). The job took 20 hours, so she earned (620 - 25) / 20 = {{N:ines_a}} per hour, below her floor of 39.53. Quoting from her record at 17 hours she would have quoted 800; the same 20-hour job would then have earned (800 - 25) / 20 = {{N:ines_b}} per hour, still just below the floor, which is why she added a written revision limit and a change-order step (Chapter 16). Both rates are computed in this chapter's method; the people and job are fictional.*

## Checklist

- [ ] My floor rate comes from my own capacity numbers.
- [ ] Package hours come from a record and include checking.
- [ ] I have calculated the hours at which the package falls below the floor.
- [ ] Discounts are tested against the floor before I agree them.
- [ ] The proposal states the price of an extra round.

## Common mistakes

- **Adding admin time on top of a floor rate that already includes it.**
- **Quoting a fixed price on work you have never measured.**
- **Giving a discount and a free extra at the same time.**
