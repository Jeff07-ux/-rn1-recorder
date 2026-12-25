# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-25T21:30Z. Minutes without a good read: 9 of 2544. Signals: 70.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $958.81 | $956.57 | -8% | 33 | 23 | -1.1 | too few days | -2.0 | too few days |
| Main | $968.51 | $963.63 | -7% | 33 | 9 | +10.3 | too few days | +14.9 | too few days |
| Strong | $949.07 | $940.68 | -12% | 33 | 9 | +10.3 | too few days | +14.9 | too few days |
| Experiment | $978.04 | $971.98 | -5% | 44 | 16 | +11.1 | too few days | +19.2 | too few days |

## Questions

- Smart exit against 24 hours, same buys (9): +0.0 cents a share, 95% range too few days.
- Extra signal alone against random buys (10): +23.4 cents a share, 95% range too few days.
- Random buys finished: 124 pairs; 24 hours -1.0, smart exit -1.2 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 47 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 49 | +0.4 | 3 | +0.3 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
