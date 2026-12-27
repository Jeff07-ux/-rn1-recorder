# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-27T19:30Z. Minutes without a good read: 284 of 5314. Signals: 87.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $933.53 | $932.51 | -10% | 40 | 36 | -4.4 | too few days | -3.6 | too few days |
| Main | $939.2 | $935.19 | -12% | 40 | 20 | -3.2 | too few days | -1.6 | too few days |
| Strong | $905.77 | $898.48 | -20% | 40 | 20 | -3.2 | too few days | -1.6 | too few days |
| Experiment | $948.14 | $943.94 | -10% | 54 | 31 | +1.5 | too few days | +2.1 | too few days |

## Questions

- Smart exit against 24 hours, same buys (20): -1.8 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +8.2 cents a share, 95% range too few days.
- Random buys finished: 433 pairs; 24 hours -1.0, smart exit -0.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 57 | +0.6 | 27 | +0.7 | +0.0 |
| sell | 99 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
