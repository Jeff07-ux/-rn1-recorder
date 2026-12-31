# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T15:30Z. Minutes without a good read: 290 of 10829. Signals: 189.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $893.91 | $891.79 | -15% | 93 | 75 | -0.2 | -5.6 to +7.5 | -2.2 | -7.4 to +3.8 |
| Main | $728.52 | $725.64 | -29% | 93 | 68 | -6.3 | -13.9 to +3.1 | -3.3 | -10.9 to +4.6 |
| Strong | $546.2 | $542.26 | -48% | 93 | 68 | -6.3 | -14.0 to +3.1 | -3.3 | -10.9 to +4.6 |
| Experiment | $756.65 | $753.77 | -25% | 107 | 82 | -3.0 | -8.3 to +4.7 | +0.5 | -6.7 to +6.5 |

## Questions

- Smart exit against 24 hours, same buys (68): -4.5 cents a share, 95% range -5.9 to -1.7.
- Extra signal alone against random buys (20): +16.7 cents a share, 95% range +7.3 to +24.8.
- Random buys finished: 1198 pairs; 24 hours -1.1, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 113 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 274 | +0.5 | 16 | -0.0 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
