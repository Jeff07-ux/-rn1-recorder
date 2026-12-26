# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-26T18:00Z. Minutes without a good read: 12 of 3793. Signals: 77.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $929.81 | $928.36 | -10% | 36 | 33 | -4.1 | too few days | -4.4 | too few days |
| Main | $920.33 | $915.52 | -11% | 36 | 13 | +4.8 | too few days | -8.7 | too few days |
| Strong | $868.41 | $860.27 | -18% | 36 | 13 | +4.8 | too few days | -8.7 | too few days |
| Experiment | $931.46 | $926.66 | -8% | 47 | 24 | +7.2 | too few days | +1.8 | too few days |

## Questions

- Smart exit against 24 hours, same buys (13): -0.8 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +13.6 cents a share, 95% range too few days.
- Random buys finished: 252 pairs; 24 hours -1.1, smart exit -1.2 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 50 | +0.7 | 25 | +0.7 | +0.1 |
| sell | 75 | +0.4 | 7 | +0.4 | +0.2 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
