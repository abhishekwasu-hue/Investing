# Chapter 13: Stock, Orders and Dispatch

For businesses that sell goods, the link between an order and a delivered product is where promises are kept or broken. Stock that the records say exists but the shelf does not, a parcel sent to an old address, or a delivery date promised without checking capacity all lead to disputes. *AI Automation for Retail Businesses* covers stock control for retail in depth. This chapter sets out a lighter routine suited to a small Indian MSME taking orders by phone, WhatsApp and in person.

## One order sheet, one status

Every order, whatever the channel, goes on one order sheet with: order ID, customer ID (Chapter 11), date, items and quantities, rate from the rate card, promised delivery date, delivery address as confirmed, payment status, and order status. Use a short, fixed list of statuses: Received, Confirmed, In production or Picked, Dispatched, Delivered, Closed, Cancelled.

## Checking stock before confirming

Before confirming an order, check the stock register or, for made-to-order goods, the production plan. Promise only dates you can meet, and say so plainly when you cannot.

## A simple stock register

For each item: opening quantity, received, sold or used, closing quantity, and a physical count at a set interval. *Hypothetical example:* an item shows opening 240, received 500, sold 610, so the records say 240 + 500 − 610 = 130 should remain. The weekly count finds 124. The difference of 6 is investigated (an unrecorded sample, damage or a counting error) and the cause recorded before the register is adjusted. Tell your accountant about stock that is lost, damaged, written off or given as samples, because it can change your tax records.

## Reorder levels

Set a reorder level for each regular item: the quantity at which you order again, based on how much you sell while waiting for delivery plus a safety margin. *Hypothetical example:* you sell about 40 units a day, the supplier takes 5 days to deliver, and you keep 2 extra days as a margin: 40 × (5 + 2) = 280 units. When the register falls to 280, the order is placed. Review the level when sales or delivery times change.

## Dispatch checklist

Before any parcel leaves:

1. Items and quantities match the order.
2. The delivery address was confirmed with the customer for this order.
3. The invoice, bill of supply or delivery challan that must travel with the goods goes with them, and any e-way bill needed for this movement has been generated before the goods leave. Your accountant tells you which document to use and when an e-way bill is needed.
4. The tracking or vehicle reference is recorded on the order sheet.
5. The customer is told, in their language, with the reference and expected date.

## Delivery confirmation messages

An AI tool can draft dispatch and delivery messages from the order sheet, in the customer's language, using a checked template. Give it only the order ID, item names, date and reference, not the address or phone number. A person checks the first messages of each template, then samples.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Using the template and the order fields below, write a dispatch message in [language] under 60 words. Copy the order ID, item names, quantities, dispatch date and tracking reference exactly. Do not add promises or dates not given. Template: [paste] Fields: [paste]
```

## Hypothetical example

*A hypothetical kitchenware wholesaler sent several parcels a month to old addresses taken from earlier orders. It added address confirmation to the order routine and the dispatch checklist, and recorded the confirmation on the order sheet. Returned parcels fell over the following quarter, by its own log. The details are invented for illustration.*

## Checklist

- [ ] All orders, from every channel, are on one order sheet with a fixed status list.
- [ ] Stock or capacity is checked before confirming a date.
- [ ] The stock register is counted at a set interval and differences are explained.
- [ ] Reorder levels are written and reviewed.
- [ ] The dispatch checklist is used for every parcel.

## Common mistakes

- **Confirming dates without checking stock or capacity.**
- **Adjusting the register without finding the cause.**
- **Using old addresses without confirming them.**
