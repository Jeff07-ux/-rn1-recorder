# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-26T08:30Z. Minutes without a good read: 11 of 3226. Signals: 73.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $935.54 | $932.02 | -10% | 35 | 29 | -3.0 | too few days | -4.2 | too few days |
| Main | $926.25 | $919.3 | -11% | 35 | 10 | +9.7 | too few days | +11.6 | too few days |
| Strong | $877.26 | $864.86 | -18% | 35 | 10 | +9.7 | too few days | +11.6 | too few days |
| Experiment | $937.67 | $929.54 | -8% | 46 | 20 | +10.7 | too few days | +16.3 | too few days |

## Questions

- Smart exit against 24 hours, same buys (10): +0.0 cents a share, 95% range too few days.
- Extra signal alone against random buys (13): +20.1 cents a share, 95% range too few days.
- Random buys finished: 185 pairs; 24 hours -0.8, smart exit -1.2 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 49 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 61 | +0.4 | 5 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
