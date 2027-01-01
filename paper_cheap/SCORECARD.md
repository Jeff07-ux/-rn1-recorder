# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T00:30Z. Minutes without a good read: 290 of 11360. Signals: 192.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $871.07 | $870.17 | -15% | 95 | 83 | -1.6 | -5.7 to +2.5 | -2.8 | -7.9 to +2.7 |
| Main | $695.98 | $694.63 | -33% | 95 | 79 | -9.4 | -17.1 to -2.9 | -4.9 | -11.8 to +2.4 |
| Strong | $506.31 | $504.53 | -52% | 95 | 79 | -9.4 | -17.1 to -2.9 | -4.9 | -11.9 to +2.4 |
| Experiment | $724.1 | $722.75 | -29% | 109 | 93 | -6.0 | -11.5 to -1.4 | -1.5 | -8.0 to +3.9 |

## Questions

- Smart exit against 24 hours, same buys (79): -7.8 cents a share, 95% range -13.2 to -4.1.
- Extra signal alone against random buys (20): +15.3 cents a share, 95% range +6.5 to +22.2.
- Random buys finished: 1274 pairs; 24 hours -1.1, smart exit -2.0 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 115 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 318 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
