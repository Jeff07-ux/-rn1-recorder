# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T23:30Z. Minutes without a good read: 290 of 11324. Signals: 192.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $870.85 | $868.58 | -15% | 95 | 82 | -1.4 | -5.7 to +2.7 | -2.7 | -7.4 to +2.9 |
| Main | $694.41 | $691.68 | -33% | 95 | 77 | -8.7 | -16.7 to -1.1 | -4.2 | -11.4 to +3.8 |
| Strong | $504.12 | $500.87 | -52% | 95 | 77 | -8.7 | -16.7 to -1.1 | -4.2 | -11.4 to +3.8 |
| Experiment | $722.53 | $719.8 | -29% | 109 | 91 | -5.4 | -10.9 to +0.3 | -0.8 | -8.1 to +5.3 |

## Questions

- Smart exit against 24 hours, same buys (77): -7.1 cents a share, 95% range -12.7 to -2.7.
- Extra signal alone against random buys (20): +15.5 cents a share, 95% range +7.1 to +22.3.
- Random buys finished: 1269 pairs; 24 hours -1.2, smart exit -2.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 115 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 311 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
