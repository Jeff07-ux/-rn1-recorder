# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-28T11:30Z. Minutes without a good read: 284 of 6263. Signals: 108.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $916.57 | $912.21 | -11% | 53 | 38 | -5.1 | too few days | -3.6 | too few days |
| Main | $875.82 | $869.06 | -15% | 53 | 22 | -4.1 | too few days | -1.8 | too few days |
| Strong | $787.11 | $775.66 | -26% | 53 | 22 | -4.2 | too few days | -1.8 | too few days |
| Experiment | $897.9 | $890.98 | -12% | 67 | 34 | +1.3 | too few days | +2.9 | too few days |

## Questions

- Smart exit against 24 hours, same buys (22): -1.8 cents a share, 95% range too few days.
- Extra signal alone against random buys (15): +10.4 cents a share, 95% range too few days.
- Random buys finished: 554 pairs; 24 hours -1.0, smart exit -1.0 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 72 | +0.6 | 31 | +0.6 | +0.1 |
| sell | 108 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
