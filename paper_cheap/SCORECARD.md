# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T01:00Z. Minutes without a good read: 290 of 11391. Signals: 193.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $869.09 | $868.24 | -16% | 96 | 84 | -1.9 | -6.4 to +1.9 | -2.9 | -7.9 to +2.5 |
| Main | $691.71 | $690.37 | -33% | 96 | 80 | -9.6 | -17.3 to -3.3 | -4.6 | -11.3 to +2.6 |
| Strong | $500.82 | $499.04 | -52% | 96 | 80 | -9.6 | -17.3 to -3.3 | -4.6 | -11.3 to +2.5 |
| Experiment | $719.83 | $718.49 | -29% | 110 | 94 | -6.2 | -12.0 to -1.8 | -1.3 | -7.7 to +4.1 |

## Questions

- Smart exit against 24 hours, same buys (80): -7.7 cents a share, 95% range -13.0 to -3.9.
- Extra signal alone against random buys (20): +15.3 cents a share, 95% range +6.6 to +22.4.
- Random buys finished: 1280 pairs; 24 hours -1.2, smart exit -2.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 116 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 318 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
