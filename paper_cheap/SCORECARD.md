# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T21:00Z. Minutes without a good read: 287 of 8281. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $903.42 | $901.68 | -15% | 70 | 60 | -4.1 | -8.7 to -1.7 | -2.4 | -6.1 to +1.1 |
| Main | $844.17 | $840.14 | -20% | 70 | 44 | -9.7 | -17.1 to -5.8 | -1.7 | -6.7 to +2.0 |
| Strong | $731.96 | $725.32 | -34% | 70 | 44 | -9.7 | -17.1 to -5.8 | -1.7 | -6.7 to +2.0 |
| Experiment | $871.65 | $867.94 | -17% | 84 | 59 | -4.4 | -9.1 to -1.7 | +1.3 | -2.9 to +4.5 |

## Questions

- Smart exit against 24 hours, same buys (44): -3.5 cents a share, 95% range -4.6 to -0.4.
- Extra signal alone against random buys (18): +9.3 cents a share, 95% range too few days.
- Random buys finished: 811 pairs; 24 hours -0.9, smart exit -1.7 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 199 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
