# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-27T08:00Z. Minutes without a good read: 12 of 4620. Signals: 79.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $924.7 | $922.1 | -10% | 38 | 35 | -4.6 | too few days | -3.4 | too few days |
| Main | $917.02 | $909.99 | -12% | 38 | 15 | +0.7 | too few days | -0.8 | too few days |
| Strong | $867.17 | $855.63 | -20% | 38 | 15 | +0.7 | too few days | -0.8 | too few days |
| Experiment | $928.15 | $921.13 | -10% | 49 | 26 | +4.7 | too few days | +4.9 | too few days |

## Questions

- Smart exit against 24 hours, same buys (15): -1.4 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +12.1 cents a share, 95% range too few days.
- Random buys finished: 347 pairs; 24 hours -1.3, smart exit -1.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 52 | +0.7 | 25 | +0.7 | +0.1 |
| sell | 83 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
