# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T04:00Z. Minutes without a good read: 290 of 11572. Signals: 193.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $869.54 | $868.96 | -16% | 96 | 91 | -2.2 | -6.4 to +1.7 | -3.2 | -7.9 to +1.9 |
| Main | $692.45 | $691.42 | -33% | 96 | 88 | -9.9 | -16.4 to -3.9 | -4.7 | -10.1 to +1.8 |
| Strong | $501.56 | $500.29 | -52% | 96 | 88 | -9.9 | -16.4 to -3.9 | -4.7 | -10.1 to +1.8 |
| Experiment | $720.57 | $719.55 | -29% | 110 | 102 | -6.7 | -11.6 to -2.3 | -1.7 | -7.4 to +3.5 |

## Questions

- Smart exit against 24 hours, same buys (88): -7.6 cents a share, 95% range -12.6 to -3.4.
- Extra signal alone against random buys (20): +14.8 cents a share, 95% range +6.1 to +21.4.
- Random buys finished: 1309 pairs; 24 hours -1.2, smart exit -2.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 116 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 353 | +0.4 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
