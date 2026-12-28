# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-28T01:30Z. Minutes without a good read: 284 of 5671. Signals: 95.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $923.42 | $921.94 | -10% | 45 | 36 | -4.4 | too few days | -2.9 | too few days |
| Main | $894.0 | $890.57 | -13% | 45 | 22 | -4.1 | too few days | -1.8 | too few days |
| Strong | $821.83 | $815.68 | -22% | 45 | 22 | -4.2 | too few days | -1.8 | too few days |
| Experiment | $910.75 | $907.11 | -10% | 59 | 33 | +0.6 | too few days | +1.7 | too few days |

## Questions

- Smart exit against 24 hours, same buys (22): -1.8 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +8.2 cents a share, 95% range too few days.
- Random buys finished: 490 pairs; 24 hours -1.1, smart exit -1.0 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 62 | +0.6 | 29 | +0.7 | +0.1 |
| sell | 105 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
