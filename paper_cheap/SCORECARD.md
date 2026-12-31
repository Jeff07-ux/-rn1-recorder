# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T06:30Z. Minutes without a good read: 290 of 10298. Signals: 188.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $952.49 | $949.25 | -15% | 92 | 72 | -0.9 | -5.7 to +6.1 | -3.5 | -9.8 to +3.7 |
| Main | $790.06 | $786.21 | -26% | 92 | 62 | -6.9 | -14.5 to +1.8 | -7.5 | -16.4 to +1.7 |
| Strong | $623.69 | $618.53 | -44% | 92 | 62 | -6.9 | -14.5 to +1.8 | -7.5 | -16.5 to +1.7 |
| Experiment | $818.19 | $814.33 | -22% | 106 | 76 | -3.2 | -8.3 to +3.8 | -2.2 | -10.1 to +3.8 |

## Questions

- Smart exit against 24 hours, same buys (62): -4.0 cents a share, 95% range -5.9 to -1.0.
- Extra signal alone against random buys (20): +18.6 cents a share, 95% range +7.9 to +28.6.
- Random buys finished: 1133 pairs; 24 hours -1.2, smart exit -1.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 112 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 256 | +0.5 | 15 | +0.1 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
