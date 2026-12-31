# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T09:00Z. Minutes without a good read: 290 of 10442. Signals: 189.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $929.43 | $925.8 | -15% | 93 | 72 | -0.9 | -5.7 to +6.1 | -3.1 | -9.1 to +3.8 |
| Main | $765.95 | $761.96 | -26% | 93 | 63 | -6.6 | -14.1 to +2.7 | -5.7 | -13.6 to +3.3 |
| Strong | $592.87 | $587.65 | -44% | 93 | 63 | -6.6 | -14.1 to +2.6 | -5.7 | -13.6 to +3.3 |
| Experiment | $794.07 | $790.08 | -22% | 107 | 77 | -3.0 | -8.1 to +4.4 | -1.1 | -8.4 to +5.0 |

## Questions

- Smart exit against 24 hours, same buys (63): -3.9 cents a share, 95% range -5.8 to -0.6.
- Extra signal alone against random buys (20): +17.1 cents a share, 95% range +7.8 to +25.9.
- Random buys finished: 1150 pairs; 24 hours -1.1, smart exit -1.3 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 113 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 259 | +0.5 | 15 | +0.1 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
