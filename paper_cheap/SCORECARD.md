# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T15:00Z. Minutes without a good read: 290 of 9374. Signals: 160.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $897.86 | $897.43 | -15% | 73 | 69 | -2.3 | -6.9 to +2.6 | -0.3 | -5.2 to +5.3 |
| Main | $770.14 | $768.95 | -25% | 73 | 57 | -8.4 | -15.3 to -2.3 | +0.1 | -6.1 to +7.7 |
| Strong | $608.19 | $606.31 | -42% | 73 | 57 | -8.5 | -15.3 to -2.3 | +0.1 | -6.1 to +7.7 |
| Experiment | $798.27 | $797.07 | -21% | 87 | 71 | -4.2 | -8.9 to +0.2 | +2.6 | -3.0 to +9.1 |

## Questions

- Smart exit against 24 hours, same buys (57): -4.2 cents a share, 95% range -6.0 to -1.0.
- Extra signal alone against random buys (20): +11.2 cents a share, 95% range +7.4 to +18.6.
- Random buys finished: 964 pairs; 24 hours -0.9, smart exit -1.7 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 93 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 246 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
