# EB007 reorder-point boundary and policy options, 2026-11-29

**Status: the one-unit minimum is a workbook choice, NOT an approved business rule. The owner must confirm.**

## Superseded (29 Nov 2026): the rule described below was replaced by the order-up-to rule. See REORDER_POLICY_RESEARCH_2026-11-29.md.

## Former workbook rule (kept for history)
- Reorder point N = lead-time demand + safety stock; lead-time demand = four-week average × lead time (weeks).
- Order flag R = YES when position Q (on hand + on order) is at or below N.
- Order quantity S = MAX(1, ROUNDUP(N − Q, 0)) when R = YES; otherwise 0.
- Boundary: at Q = N, the flag is YES and the quantity is 1. Before the 29 Nov 2026 correction the quantity was 0 at equality, which contradicted the flag.

## Options for the owner to choose between
| Option | Rule | Effect at Q = N | Trade-off |
|---|---|---|---|
| A (current) | flag at or below N; quantity at least 1 | order 1 unit | simple; may create tiny orders |
| B | flag strictly below N (Q < N) | no order at Q = N | fewer tiny orders; risk of reaching zero stock earlier |
| C | flag at or below N; quantity raises position to N + order cycle | order to a target, not to N | needs an order-cycle input the workbook lacks |

## Alternative inventory policies (for comparison; not implemented)
- Periodic review (order up to a target at each review): described on the Safety stock page; the safety stock it needs covers review period plus lead time.
- Continuous review with fixed order quantity (economic order quantity): needs demand, ordering cost and holding cost; not verified for this book.
- Service-level safety stock based on demand variability: needs an agreed service level and a demand history long enough to estimate variability (the length is not fixed by any source read here).

## Decision needed
Owner to confirm option A, B or C, or another rule. Until confirmed, the workbook and tutorial state that the rule is a choice in this book, not a verified business rule.
