# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-27T11:00Z. Minutes without a good read: 12 of 4790. Signals: 79.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $927.88 | $926.57 | -10% | 38 | 35 | -4.6 | too few days | -3.7 | too few days |
| Main | $924.31 | $919.13 | -12% | 38 | 17 | -2.0 | too few days | -2.1 | too few days |
| Strong | $879.77 | $871.45 | -20% | 38 | 17 | -2.0 | too few days | -2.1 | too few days |
| Experiment | $935.45 | $930.27 | -10% | 49 | 28 | +2.7 | too few days | +3.7 | too few days |

## Questions

- Smart exit against 24 hours, same buys (17): -1.5 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +12.3 cents a share, 95% range too few days.
- Random buys finished: 375 pairs; 24 hours -1.2, smart exit -1.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 52 | +0.7 | 25 | +0.7 | +0.1 |
| sell | 89 | +0.4 | 7 | +0.4 | +0.2 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
