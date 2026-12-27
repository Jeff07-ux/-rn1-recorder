# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-27T17:00Z. Minutes without a good read: 284 of 5164. Signals: 85.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $927.25 | $926.24 | -10% | 38 | 35 | -4.6 | too few days | -3.9 | too few days |
| Main | $922.46 | $919.25 | -12% | 38 | 19 | -3.4 | too few days | -1.9 | too few days |
| Strong | $877.4 | $871.98 | -20% | 38 | 19 | -3.4 | too few days | -2.0 | too few days |
| Experiment | $933.37 | $929.97 | -10% | 52 | 30 | +1.5 | too few days | +2.1 | too few days |

## Questions

- Smart exit against 24 hours, same buys (19): -1.9 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +8.6 cents a share, 95% range too few days.
- Random buys finished: 418 pairs; 24 hours -1.0, smart exit -0.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 55 | +0.6 | 26 | +0.7 | +0.1 |
| sell | 95 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
