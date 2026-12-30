# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T17:30Z. Minutes without a good read: 290 of 9524. Signals: 162.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $896.13 | $894.88 | -15% | 75 | 70 | -2.1 | -6.8 to +3.1 | +0.1 | -5.2 to +5.7 |
| Main | $783.31 | $780.58 | -25% | 75 | 58 | -8.2 | -15.1 to -2.1 | +0.2 | -6.1 to +7.6 |
| Strong | $630.61 | $626.31 | -42% | 75 | 58 | -8.2 | -15.1 to -2.1 | +0.2 | -6.1 to +7.6 |
| Experiment | $811.44 | $808.71 | -21% | 89 | 72 | -4.0 | -8.7 to +0.4 | +2.6 | -2.8 to +8.9 |

## Questions

- Smart exit against 24 hours, same buys (58): -4.1 cents a share, 95% range -6.0 to -0.9.
- Extra signal alone against random buys (20): +11.2 cents a share, 95% range +7.5 to +18.8.
- Random buys finished: 977 pairs; 24 hours -1.0, smart exit -1.7 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 95 | +0.6 | 35 | +0.6 | +0.1 |
| sell | 250 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
