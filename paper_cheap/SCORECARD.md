# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T17:30Z. Minutes without a good read: 287 of 8069. Signals: 151.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $890.62 | $887.96 | -15% | 70 | 58 | -4.4 | -8.8 to -1.7 | -2.7 | -6.1 to +0.8 |
| Main | $823.74 | $816.41 | -20% | 70 | 42 | -9.5 | -15.2 to -6.0 | -2.9 | -7.9 to -0.1 |
| Strong | $698.84 | $685.97 | -34% | 70 | 42 | -9.5 | -15.2 to -6.0 | -2.9 | -7.9 to -0.1 |
| Experiment | $849.86 | $843.43 | -17% | 84 | 57 | -4.0 | -9.6 to +0.1 | +0.5 | -3.7 to +3.5 |

## Questions

- Smart exit against 24 hours, same buys (42): -3.4 cents a share, 95% range -4.5 to +0.4.
- Extra signal alone against random buys (18): +9.1 cents a share, 95% range too few days.
- Random buys finished: 773 pairs; 24 hours -0.9, smart exit -1.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 191 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
