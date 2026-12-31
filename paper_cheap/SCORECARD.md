# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T14:00Z. Minutes without a good read: 290 of 10738. Signals: 189.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $919.55 | $915.03 | -15% | 93 | 73 | -0.2 | -5.6 to +8.2 | -2.4 | -7.5 to +4.2 |
| Main | $754.7 | $749.92 | -27% | 93 | 65 | -6.6 | -14.2 to +4.0 | -3.6 | -10.6 to +4.3 |
| Strong | $577.9 | $571.51 | -46% | 93 | 65 | -6.6 | -14.2 to +4.0 | -3.6 | -10.6 to +4.3 |
| Experiment | $782.82 | $778.04 | -24% | 107 | 79 | -3.1 | -8.4 to +5.5 | +0.4 | -6.1 to +6.4 |

## Questions

- Smart exit against 24 hours, same buys (65): -4.8 cents a share, 95% range -5.9 to -2.4.
- Extra signal alone against random buys (20): +16.7 cents a share, 95% range +7.6 to +24.6.
- Random buys finished: 1188 pairs; 24 hours -1.1, smart exit -1.7 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 113 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 266 | +0.5 | 15 | +0.1 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
