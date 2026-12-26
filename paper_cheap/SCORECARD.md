# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-26T01:00Z. Minutes without a good read: 9 of 2755. Signals: 73.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $957.56 | $954.33 | -8% | 35 | 24 | -0.6 | too few days | -1.2 | too few days |
| Main | $968.16 | $961.08 | -7% | 35 | 9 | +10.3 | too few days | +13.8 | too few days |
| Strong | $949.86 | $937.65 | -12% | 35 | 9 | +10.3 | too few days | +13.8 | too few days |
| Experiment | $975.88 | $968.08 | -5% | 46 | 16 | +11.1 | too few days | +18.1 | too few days |

## Questions

- Smart exit against 24 hours, same buys (9): +0.0 cents a share, 95% range too few days.
- Extra signal alone against random buys (10): +22.2 cents a share, 95% range too few days.
- Random buys finished: 143 pairs; 24 hours -0.9, smart exit -1.3 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 49 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 50 | +0.4 | 3 | +0.3 | +0.2 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
