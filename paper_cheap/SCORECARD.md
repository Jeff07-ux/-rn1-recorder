# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T23:00Z. Minutes without a good read: 290 of 11275. Signals: 192.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $875.42 | $873.71 | -15% | 95 | 81 | -1.3 | -5.6 to +3.0 | -2.6 | -7.4 to +3.0 |
| Main | $702.69 | $700.29 | -32% | 95 | 76 | -8.7 | -16.7 to -0.7 | -4.1 | -11.6 to +4.1 |
| Strong | $514.51 | $511.46 | -52% | 95 | 76 | -8.7 | -16.7 to -0.7 | -4.1 | -11.6 to +4.1 |
| Experiment | $730.81 | $728.41 | -28% | 109 | 90 | -5.3 | -10.9 to +0.6 | -0.7 | -8.0 to +5.4 |

## Questions

- Smart exit against 24 hours, same buys (76): -7.2 cents a share, 95% range -13.0 to -2.8.
- Extra signal alone against random buys (20): +15.6 cents a share, 95% range +7.1 to +22.7.
- Random buys finished: 1263 pairs; 24 hours -1.2, smart exit -2.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 115 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 307 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
