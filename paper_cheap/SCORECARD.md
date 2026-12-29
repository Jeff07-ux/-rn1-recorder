# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T07:00Z. Minutes without a good read: 287 of 7447. Signals: 146.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $878.56 | $874.1 | -15% | 67 | 46 | -4.8 | -10.6 to -1.7 | -3.4 | -7.4 to -0.3 |
| Main | $822.73 | $814.66 | -20% | 67 | 25 | -5.0 | -11.5 to -0.7 | -1.8 | -5.0 to +1.2 |
| Strong | $699.25 | $685.7 | -33% | 67 | 25 | -5.0 | -11.5 to -0.7 | -1.8 | -5.0 to +1.2 |
| Experiment | $844.68 | $836.56 | -17% | 81 | 40 | +1.1 | -5.4 to +6.4 | +2.6 | -0.5 to +6.8 |

## Questions

- Smart exit against 24 hours, same buys (25): -1.5 cents a share, 95% range -1.7 to +0.4.
- Extra signal alone against random buys (18): +9.0 cents a share, 95% range too few days.
- Random buys finished: 681 pairs; 24 hours -0.9, smart exit -0.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 87 | +0.6 | 33 | +0.6 | +0.1 |
| sell | 124 | +0.5 | 8 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
