# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T18:30Z. Minutes without a good read: 290 of 11004. Signals: 190.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $870.23 | $868.76 | -15% | 94 | 78 | -1.2 | -5.7 to +3.5 | -2.8 | -8.2 to +3.0 |
| Main | $700.31 | $698.45 | -32% | 94 | 72 | -8.1 | -15.2 to -0.5 | -4.1 | -12.8 to +4.1 |
| Strong | $513.14 | $510.57 | -51% | 94 | 72 | -8.2 | -15.2 to -0.5 | -4.1 | -12.8 to +4.1 |
| Experiment | $728.44 | $726.57 | -28% | 108 | 86 | -4.7 | -9.6 to +1.1 | -0.3 | -9.1 to +5.9 |

## Questions

- Smart exit against 24 hours, same buys (72): -5.9 cents a share, 95% range -8.3 to -2.8.
- Extra signal alone against random buys (20): +16.5 cents a share, 95% range +7.3 to +24.6.
- Random buys finished: 1229 pairs; 24 hours -1.2, smart exit -2.0 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 114 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 289 | +0.5 | 24 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
