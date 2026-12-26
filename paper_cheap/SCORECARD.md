# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-26T15:00Z. Minutes without a good read: 12 of 3612. Signals: 74.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $932.18 | $931.21 | -10% | 35 | 33 | -4.1 | too few days | -4.2 | too few days |
| Main | $923.47 | $919.05 | -11% | 35 | 12 | +7.8 | too few days | -2.2 | too few days |
| Strong | $872.96 | $865.1 | -18% | 35 | 12 | +7.8 | too few days | -2.2 | too few days |
| Experiment | $935.52 | $930.35 | -8% | 46 | 23 | +8.9 | too few days | +5.7 | too few days |

## Questions

- Smart exit against 24 hours, same buys (12): +0.1 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +13.7 cents a share, 95% range too few days.
- Random buys finished: 234 pairs; 24 hours -1.0, smart exit -1.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 49 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 68 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
