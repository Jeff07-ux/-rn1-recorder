# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T16:00Z. Minutes without a good read: 290 of 9434. Signals: 161.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $895.16 | $894.58 | -15% | 74 | 70 | -2.1 | -6.8 to +3.1 | +0.1 | -5.2 to +5.7 |
| Main | $772.67 | $771.27 | -25% | 74 | 57 | -8.4 | -15.3 to -2.3 | +0.1 | -6.1 to +7.7 |
| Strong | $613.05 | $610.86 | -42% | 74 | 57 | -8.5 | -15.3 to -2.3 | +0.1 | -6.1 to +7.7 |
| Experiment | $800.79 | $799.39 | -21% | 88 | 71 | -4.2 | -8.9 to +0.2 | +2.6 | -3.0 to +9.1 |

## Questions

- Smart exit against 24 hours, same buys (57): -4.2 cents a share, 95% range -6.0 to -1.0.
- Extra signal alone against random buys (20): +11.2 cents a share, 95% range +7.5 to +18.8.
- Random buys finished: 970 pairs; 24 hours -1.0, smart exit -1.7 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 94 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 247 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
