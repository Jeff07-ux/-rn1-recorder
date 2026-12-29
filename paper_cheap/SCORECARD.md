# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T08:00Z. Minutes without a good read: 287 of 7507. Signals: 146.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $881.79 | $874.62 | -15% | 67 | 50 | -5.2 | -10.6 to -1.7 | -3.5 | -7.0 to -0.7 |
| Main | $827.88 | $817.5 | -20% | 67 | 29 | -6.2 | -15.7 to -1.0 | -1.9 | -5.4 to +1.1 |
| Strong | $706.59 | $689.69 | -34% | 67 | 29 | -6.2 | -15.7 to -1.0 | -1.9 | -5.4 to +1.1 |
| Experiment | $851.3 | $841.26 | -17% | 81 | 44 | -0.2 | -7.7 to +3.9 | +2.1 | -0.7 to +5.5 |

## Questions

- Smart exit against 24 hours, same buys (29): -1.1 cents a share, 95% range -1.6 to +0.6.
- Extra signal alone against random buys (18): +9.0 cents a share, 95% range too few days.
- Random buys finished: 691 pairs; 24 hours -0.9, smart exit -0.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 87 | +0.6 | 33 | +0.6 | +0.1 |
| sell | 141 | +0.5 | 9 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
