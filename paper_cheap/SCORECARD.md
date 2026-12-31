# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T21:30Z. Minutes without a good read: 290 of 11185. Signals: 191.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $874.38 | $872.84 | -15% | 94 | 78 | -1.2 | -5.7 to +3.5 | -2.4 | -7.4 to +3.0 |
| Main | $701.37 | $699.39 | -32% | 94 | 74 | -8.9 | -17.1 to -0.9 | -4.5 | -12.9 to +4.0 |
| Strong | $512.86 | $510.31 | -52% | 94 | 74 | -9.0 | -17.2 to -0.9 | -4.5 | -12.9 to +4.0 |
| Experiment | $729.49 | $727.51 | -28% | 108 | 88 | -5.4 | -11.0 to +0.5 | -0.9 | -8.7 to +5.3 |

## Questions

- Smart exit against 24 hours, same buys (74): -7.4 cents a share, 95% range -13.1 to -3.0.
- Extra signal alone against random buys (20): +15.9 cents a share, 95% range +7.1 to +23.5.
- Random buys finished: 1249 pairs; 24 hours -1.2, smart exit -2.0 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 114 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 298 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
