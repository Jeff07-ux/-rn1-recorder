# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T11:00Z. Minutes without a good read: 287 of 7688. Signals: 147.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $896.64 | $893.78 | -15% | 68 | 53 | -5.0 | -9.5 to -1.7 | -3.1 | -6.2 to -0.6 |
| Main | $844.12 | $838.13 | -20% | 68 | 34 | -8.1 | -15.4 to -1.7 | -2.9 | -8.4 to +1.6 |
| Strong | $733.51 | $723.55 | -34% | 68 | 34 | -8.2 | -15.4 to -1.7 | -2.9 | -8.4 to +1.6 |
| Experiment | $868.24 | $862.58 | -17% | 82 | 49 | -2.2 | -9.7 to +3.4 | +1.0 | -4.1 to +5.5 |

## Questions

- Smart exit against 24 hours, same buys (34): -2.2 cents a share, 95% range -4.4 to +0.4.
- Extra signal alone against random buys (18): +9.0 cents a share, 95% range too few days.
- Random buys finished: 722 pairs; 24 hours -0.9, smart exit -1.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 88 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 162 | +0.5 | 9 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
