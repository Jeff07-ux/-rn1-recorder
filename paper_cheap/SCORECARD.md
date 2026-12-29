# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T16:00Z. Minutes without a good read: 287 of 7984. Signals: 149.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $890.06 | $888.71 | -15% | 70 | 57 | -4.6 | -8.9 to -1.7 | -2.9 | -6.1 to +0.8 |
| Main | $821.32 | $816.51 | -20% | 70 | 40 | -9.3 | -15.2 to -5.4 | -3.3 | -8.2 to -0.1 |
| Strong | $694.99 | $686.93 | -34% | 70 | 40 | -9.4 | -15.2 to -5.4 | -3.3 | -8.2 to -0.1 |
| Experiment | $847.44 | $842.96 | -17% | 84 | 55 | -3.7 | -9.6 to +0.7 | +0.3 | -4.1 to +3.6 |

## Questions

- Smart exit against 24 hours, same buys (40): -3.2 cents a share, 95% range -4.4 to +0.4.
- Extra signal alone against random buys (18): +9.0 cents a share, 95% range too few days.
- Random buys finished: 760 pairs; 24 hours -0.9, smart exit -1.3 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 184 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
