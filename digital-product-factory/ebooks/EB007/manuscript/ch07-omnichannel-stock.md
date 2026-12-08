# Chapter 7: Omnichannel Stock

Omnichannel retail means the same product may be sold in the shop, on your website and on one or more marketplaces. Each channel that sells stock it cannot see creates a risk of overselling: a customer buys the last item online while it is being sold at the till. This chapter sets out a single stock source, sync rules, buffer rules for each channel, and a routine that catches mismatches.

## One stock source

Choose one system or one sheet as the single source of stock truth. Every sale, return, receipt and adjustment is recorded there first. Channels receive updates from it; they do not hold their own counts.

If a channel cannot update automatically, use a fixed update routine (for example, twice a day) and set a buffer for that channel.

## Buffer rules

A buffer is stock held back from a channel to avoid overselling during updates. Set buffers by channel and by product type, in writing. For example: "Online buffer: two units for items above a set value; zero for items under it." Review buffers monthly against the number of oversell incidents.

## Mismatch routine

Each week, compare the stock on each channel with the source for a sample of items, and for all items above the value threshold. Record each mismatch with its cause (sync delay, manual edit, unrecorded sale, return not recorded). Fix the cause, then correct the count.

**Prompt (untested in this environment):**

```
Input safety: use synthetic or redacted text only. Remove names, contact details and account or card numbers before pasting.
Compare these stock counts by SKU: source count, shop channel, online channel, marketplace channel. For each SKU where any channel differs from the source, list the difference by channel and the value difference using unit cost (show arithmetic). Do not change any count. Data: [paste]
```

## Oversell handling

When a customer buys an item that is not in stock, the order is held, not cancelled automatically. The owner decides: find the item, offer a substitute the customer accepts in writing, or refund. Log the incident and its cause. A pattern of oversells in one channel points to a sync or buffer problem.

Chapter 18 shows how to size a channel buffer from the update gap and the other channels' peak sales.

## Hypothetical example

*A hypothetical outdoor-gear shop ("Trailhead Supply", a fictional name) sold through its shop, website and one marketplace. Over a month, the weekly mismatch routine found three oversell incidents, all on the marketplace, all caused by the marketplace's update running once a day. The owner increased the marketplace buffer for the three fastest-moving items and changed the update time. No oversells were recorded in the following month.*

## Checklist

- [ ] One stock source is named.
- [ ] Buffers are written by channel and product type.
- [ ] The weekly mismatch routine is in place with causes recorded.
- [ ] Oversell handling is decided by the owner.

## Common mistakes

- **Each channel holding its own count.**
- **Automatic order cancellation for oversells.**
- **Buffers never reviewed.**
