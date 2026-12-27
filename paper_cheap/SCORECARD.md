# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-27T11:30Z. Minutes without a good read: 12 of 4826. Signals: 81.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $928.07 | $926.36 | -10% | 38 | 35 | -4.6 | too few days | -3.7 | too few days |
| Main | $924.61 | $919.73 | -12% | 38 | 17 | -2.0 | too few days | -1.7 | too few days |
| Strong | $880.31 | $872.64 | -20% | 38 | 17 | -2.0 | too few days | -1.7 | too few days |
| Experiment | $935.78 | $930.82 | -10% | 50 | 28 | +2.7 | too few days | +4.0 | too few days |

## Questions

- Smart exit against 24 hours, same buys (17): -1.5 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +12.3 cents a share, 95% range too few days.
- Random buys finished: 376 pairs; 24 hours -1.2, smart exit -1.2 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 53 | +0.7 | 26 | +0.7 | +0.1 |
| sell | 89 | +0.4 | 7 | +0.4 | +0.2 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
