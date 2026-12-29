# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T08:30Z. Minutes without a good read: 287 of 7537. Signals: 147.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $877.75 | $873.26 | -15% | 68 | 52 | -5.1 | -9.7 to -1.7 | -3.2 | -6.4 to -0.7 |
| Main | $821.99 | $814.12 | -20% | 68 | 30 | -6.0 | -13.1 to -1.0 | -1.7 | -4.9 to +1.2 |
| Strong | $697.19 | $684.31 | -34% | 68 | 30 | -6.0 | -13.1 to -1.0 | -1.7 | -4.9 to +1.2 |
| Experiment | $844.75 | $837.21 | -17% | 82 | 45 | -0.2 | -7.0 to +3.9 | +2.1 | -0.5 to +5.4 |

## Questions

- Smart exit against 24 hours, same buys (30): -1.0 cents a share, 95% range -1.6 to +0.5.
- Extra signal alone against random buys (18): +9.0 cents a share, 95% range too few days.
- Random buys finished: 695 pairs; 24 hours -0.9, smart exit -0.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 88 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 145 | +0.5 | 9 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
