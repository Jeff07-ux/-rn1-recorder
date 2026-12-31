# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T16:00Z. Minutes without a good read: 290 of 10859. Signals: 190.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $881.63 | $879.87 | -15% | 94 | 75 | -0.2 | -5.6 to +7.5 | -2.1 | -7.2 to +3.8 |
| Main | $714.23 | $711.83 | -31% | 94 | 69 | -7.1 | -14.4 to +2.6 | -3.9 | -11.7 to +4.4 |
| Strong | $530.15 | $526.9 | -50% | 94 | 69 | -7.2 | -14.4 to +2.6 | -3.9 | -11.7 to +4.4 |
| Experiment | $742.35 | $739.95 | -27% | 108 | 83 | -3.7 | -9.0 to +4.4 | -0.0 | -7.8 to +6.2 |

## Questions

- Smart exit against 24 hours, same buys (69): -5.4 cents a share, 95% range -7.3 to -2.1.
- Extra signal alone against random buys (20): +16.6 cents a share, 95% range +7.4 to +24.6.
- Random buys finished: 1205 pairs; 24 hours -1.1, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 114 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 280 | +0.5 | 16 | -0.0 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
