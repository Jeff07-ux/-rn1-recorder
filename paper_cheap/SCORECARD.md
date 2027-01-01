# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T21:00Z. Minutes without a good read: 293 of 12611. Signals: 199.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $871.28 | $870.52 | -16% | 100 | 94 | -2.3 | -6.1 to +1.5 | -2.3 | -6.8 to +2.3 |
| Main | $686.34 | $685.31 | -34% | 100 | 92 | -9.7 | -15.9 to -4.0 | -3.9 | -8.6 to +1.9 |
| Strong | $483.2 | $482.36 | -54% | 96 | 92 | -9.7 | -16.0 to -4.1 | -3.9 | -8.6 to +1.9 |
| Experiment | $714.46 | $713.43 | -31% | 114 | 106 | -6.7 | -11.2 to -2.6 | -1.3 | -5.8 to +3.5 |

## Questions

- Smart exit against 24 hours, same buys (92): -7.7 cents a share, 95% range -12.5 to -4.0.
- Extra signal alone against random buys (20): +13.9 cents a share, 95% range +5.2 to +21.0.
- Random buys finished: 1420 pairs; 24 hours -1.1, smart exit -2.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 119 | +0.6 | 48 | +0.6 | +0.1 |
| sell | 364 | +0.4 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
