# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T21:30Z. Minutes without a good read: 290 of 9760. Signals: 166.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $894.29 | $892.51 | -15% | 77 | 70 | -2.1 | -6.8 to +3.1 | +0.3 | -5.2 to +6.1 |
| Main | $774.51 | $771.19 | -25% | 77 | 60 | -8.5 | -17.0 to -2.2 | -0.1 | -6.0 to +6.8 |
| Strong | $616.26 | $611.19 | -42% | 77 | 60 | -8.6 | -17.0 to -2.3 | -0.1 | -6.0 to +6.8 |
| Experiment | $802.63 | $799.31 | -21% | 91 | 74 | -4.5 | -9.4 to -0.2 | +2.3 | -2.5 to +8.0 |

## Questions

- Smart exit against 24 hours, same buys (60): -4.1 cents a share, 95% range -6.1 to -1.1.
- Extra signal alone against random buys (20): +11.3 cents a share, 95% range +7.5 to +19.5.
- Random buys finished: 1009 pairs; 24 hours -0.9, smart exit -1.6 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 97 | +0.6 | 36 | +0.5 | +0.1 |
| sell | 256 | +0.5 | 15 | +0.1 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
