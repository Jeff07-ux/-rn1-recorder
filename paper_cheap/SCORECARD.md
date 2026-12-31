# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T17:00Z. Minutes without a good read: 290 of 10919. Signals: 190.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $871.39 | $869.25 | -15% | 94 | 77 | -1.0 | -5.6 to +4.1 | -3.1 | -8.8 to +3.0 |
| Main | $704.81 | $701.79 | -31% | 94 | 71 | -7.8 | -14.4 to -0.2 | -4.3 | -13.8 to +4.0 |
| Strong | $520.22 | $515.88 | -50% | 94 | 71 | -7.8 | -14.4 to -0.2 | -4.3 | -13.8 to +4.0 |
| Experiment | $732.93 | $729.91 | -28% | 108 | 85 | -4.4 | -9.2 to +1.6 | -0.4 | -9.8 to +5.9 |

## Questions

- Smart exit against 24 hours, same buys (71): -5.2 cents a share, 95% range -7.1 to -1.9.
- Extra signal alone against random buys (20): +16.6 cents a share, 95% range +7.4 to +24.6.
- Random buys finished: 1213 pairs; 24 hours -1.1, smart exit -2.0 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 114 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 288 | +0.5 | 24 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
