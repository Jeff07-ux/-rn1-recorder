# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T20:00Z. Minutes without a good read: 287 of 8220. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $907.15 | $905.91 | -15% | 70 | 59 | -4.3 | -8.7 to -1.7 | -2.6 | -6.1 to +0.9 |
| Main | $852.37 | $848.93 | -20% | 70 | 43 | -10.2 | -17.2 to -6.1 | -2.5 | -6.8 to -0.1 |
| Strong | $745.58 | $739.87 | -34% | 70 | 43 | -10.2 | -17.3 to -6.1 | -2.5 | -6.9 to -0.1 |
| Experiment | $879.86 | $876.74 | -17% | 84 | 58 | -4.6 | -9.6 to -1.7 | +0.8 | -3.4 to +3.2 |

## Questions

- Smart exit against 24 hours, same buys (43): -3.6 cents a share, 95% range -4.6 to -0.5.
- Extra signal alone against random buys (18): +9.4 cents a share, 95% range too few days.
- Random buys finished: 799 pairs; 24 hours -0.9, smart exit -1.6 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 195 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
