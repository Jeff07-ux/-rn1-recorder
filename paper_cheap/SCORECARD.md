# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T20:00Z. Minutes without a good read: 290 of 9675. Signals: 165.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $902.74 | $901.57 | -15% | 77 | 70 | -2.1 | -6.8 to +3.1 | +0.2 | -5.2 to +6.0 |
| Main | $805.09 | $803.17 | -25% | 77 | 59 | -7.9 | -14.8 to -1.8 | +0.4 | -5.6 to +7.5 |
| Strong | $665.34 | $662.42 | -42% | 77 | 59 | -7.9 | -14.8 to -1.8 | +0.4 | -5.7 to +7.5 |
| Experiment | $833.21 | $831.29 | -21% | 91 | 73 | -3.9 | -8.7 to +0.5 | +2.7 | -2.6 to +8.8 |

## Questions

- Smart exit against 24 hours, same buys (59): -4.0 cents a share, 95% range -6.0 to -0.8.
- Extra signal alone against random buys (20): +11.1 cents a share, 95% range +7.4 to +19.2.
- Random buys finished: 998 pairs; 24 hours -0.9, smart exit -1.6 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 97 | +0.6 | 36 | +0.5 | +0.1 |
| sell | 253 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
