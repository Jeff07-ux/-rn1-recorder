# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T16:00Z. Minutes without a good read: 292 of 12302. Signals: 195.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $865.72 | $865.14 | -16% | 97 | 94 | -2.3 | -6.1 to +1.5 | -2.5 | -6.9 to +2.2 |
| Main | $681.32 | $680.47 | -34% | 97 | 92 | -9.7 | -15.9 to -4.0 | -3.9 | -8.6 to +2.0 |
| Strong | $484.96 | $484.09 | -54% | 96 | 92 | -9.7 | -16.0 to -4.1 | -3.9 | -8.6 to +2.0 |
| Experiment | $709.44 | $708.59 | -30% | 111 | 106 | -6.7 | -11.2 to -2.6 | -1.2 | -5.8 to +3.5 |

## Questions

- Smart exit against 24 hours, same buys (92): -7.7 cents a share, 95% range -12.5 to -4.0.
- Extra signal alone against random buys (20): +14.1 cents a share, 95% range +5.4 to +21.1.
- Random buys finished: 1388 pairs; 24 hours -1.2, smart exit -2.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 117 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 364 | +0.4 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
