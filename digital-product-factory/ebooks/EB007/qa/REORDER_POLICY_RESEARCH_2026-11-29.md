# EB007 replenishment policy research, 2026-11-29

## Sources read in this pass
1. Reorder point (en.wikipedia.org/wiki/Reorder_point): "It is normally calculated as the forecast usage during the replenishment lead time plus safety stock." Also "Reorder Point = Normal consumption during lead-time + Safety Stock" and "Reorder level = Average daily usage rate x lead-time in days". The page notes a stochastic formula with a stock-out acceptance factor; its rendered text was partly garbled and is NOT relied on.
2. Safety stock (en.wikipedia.org/wiki/Safety_stock): "Safety stock is an additional quantity of an item held in the inventory to reduce the risk that the item will be out of stock." The page gives ROP = E(L)E(D) + SS and describes a periodic versus continuous review distinction; it names an "order point-order up to policy" as one continuous-review policy. Its safety-stock formula layout was not reliably extracted and is NOT relied on.
3. Economic order quantity (en.wikipedia.org/wiki/Economic_order_quantity): Q* = sqrt(2DK/h), where D is annual demand, K the fixed cost per order and h the annual holding cost per unit; EOQ assumes constant demand.
4. Base-stock policy (en.wikipedia.org/wiki/Base-stock_policy): HTTP 404. NOT read. Order-up-to behaviour is therefore supported only by the Safety stock page's brief naming of the policy.

## What the sources support
- Trigger (reorder point) = lead-time demand + safety stock. This matches the workbook: N = (average weekly demand x lead time) + safety stock.
- Order quantity is a separate decision. EOQ gives a quantity from annual cost inputs; an order-up-to rule gives a quantity from the target level. The workbook uses the order-up-to rule: T = N + average weekly demand x order cycle, and order T minus position when the position is at or below N.
- EOQ needs ordering and holding costs that the workbook does not hold, so it is documented as an alternative, not implemented.

## Decision in the workbook (documented; owner may change)
- Trigger flag: YES when position Q is at or below N AND T is above Q.
- Quantity: ROUNDUP(T - Q) when YES; otherwise 0.
- No minimum order quantity. No arbitrary minimum is applied.
- Boundaries (fixture-tested, 29 Nov 2026): at Q = N, YES and quantity = ROUNDUP(average weekly demand x cycle); above N, NO; at Q = T, NO (no repeat order); zero demand with Q = N, NO and quantity 0.
- The previous rule (order to N, with a minimum of one unit) left the position at the trigger, so it re-triggered on the next check. This was a defect, corrected in this pass.

## Not verified
- Service-level and safety-stock sizing methods (the workbook takes safety stock as an input).
- Supplier lead-time variability (the workbook takes lead time as a fixed input).
- Seasonal or promotional demand (not modelled).

## Owner decisions
- Confirm the order cycle (weeks) for each item.
- Confirm the safety stock for each item.
- Confirm whether EOQ should be added (requires ordering and holding cost inputs).
