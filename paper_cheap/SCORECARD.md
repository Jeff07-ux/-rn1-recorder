# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T21:30Z. Minutes without a good read: 287 of 8311. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $899.0 | $897.86 | -15% | 70 | 61 | -3.8 | -8.5 to -1.5 | -2.4 | -6.1 to +1.1 |
| Main | $839.27 | $835.83 | -20% | 70 | 45 | -9.2 | -17.1 to -5.2 | -1.1 | -6.6 to +5.1 |
| Strong | $724.22 | $718.52 | -34% | 70 | 45 | -9.2 | -17.1 to -5.2 | -1.1 | -6.6 to +5.1 |
| Experiment | $866.07 | $862.96 | -17% | 84 | 60 | -4.1 | -8.5 to -1.7 | +1.8 | -2.7 to +6.0 |

## Questions

- Smart exit against 24 hours, same buys (45): -3.4 cents a share, 95% range -4.6 to -0.4.
- Extra signal alone against random buys (18): +9.6 cents a share, 95% range too few days.
- Random buys finished: 816 pairs; 24 hours -0.9, smart exit -1.7 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 203 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
