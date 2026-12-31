# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T22:30Z. Minutes without a good read: 290 of 11245. Signals: 192.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $875.2 | $873.47 | -15% | 95 | 80 | -1.2 | -5.6 to +3.3 | -2.6 | -7.4 to +3.0 |
| Main | $702.9 | $700.35 | -32% | 95 | 75 | -8.7 | -16.8 to -0.4 | -4.2 | -12.0 to +4.1 |
| Strong | $514.82 | $511.51 | -52% | 95 | 75 | -8.7 | -16.8 to -0.4 | -4.2 | -12.0 to +4.1 |
| Experiment | $731.02 | $728.47 | -28% | 109 | 89 | -5.3 | -10.9 to +0.8 | -0.7 | -8.1 to +5.4 |

## Questions

- Smart exit against 24 hours, same buys (75): -7.3 cents a share, 95% range -13.0 to -2.9.
- Extra signal alone against random buys (20): +15.7 cents a share, 95% range +7.1 to +23.0.
- Random buys finished: 1258 pairs; 24 hours -1.2, smart exit -2.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 115 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 299 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
