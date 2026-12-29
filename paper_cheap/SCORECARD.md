# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T07:30Z. Minutes without a good read: 287 of 7477. Signals: 146.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $877.22 | $872.01 | -15% | 67 | 49 | -5.3 | -11.0 to -1.7 | -3.6 | -7.2 to -0.7 |
| Main | $819.84 | $811.47 | -20% | 67 | 28 | -6.6 | -15.7 to -1.4 | -2.1 | -5.5 to +0.9 |
| Strong | $694.56 | $680.89 | -34% | 67 | 28 | -6.6 | -15.7 to -1.4 | -2.1 | -5.5 to +0.9 |
| Experiment | $840.58 | $832.54 | -17% | 81 | 43 | -0.4 | -7.7 to +3.8 | +2.1 | -0.7 to +5.5 |

## Questions

- Smart exit against 24 hours, same buys (28): -1.2 cents a share, 95% range -1.7 to +0.6.
- Extra signal alone against random buys (18): +9.0 cents a share, 95% range too few days.
- Random buys finished: 685 pairs; 24 hours -0.9, smart exit -0.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 87 | +0.6 | 33 | +0.6 | +0.1 |
| sell | 133 | +0.5 | 9 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
