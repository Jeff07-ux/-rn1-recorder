# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-25T15:30Z. Minutes without a good read: 8 of 2187. Signals: 65.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $956.17 | $953.48 | -7% | 33 | 12 | -3.4 | too few days | -11.6 | too few days |
| Main | $961.44 | $957.45 | -7% | 33 | 2 | +19.2 | too few days | -2.0 | too few days |
| Strong | $936.51 | $929.23 | -11% | 33 | 2 | +19.2 | too few days | -2.0 | too few days |
| Experiment | $975.9 | $970.54 | -4% | 44 | 4 | +14.6 | too few days | +16.3 | too few days |

## Questions

- Smart exit against 24 hours, same buys (2): +0.0 cents a share, 95% range too few days.
- Extra signal alone against random buys (2): +34.6 cents a share, 95% range too few days.
- Random buys finished: 89 pairs; 24 hours -0.9, smart exit -1.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 47 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 11 | +0.5 | 1 | +1.0 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
