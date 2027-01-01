# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T21:30Z. Minutes without a good read: 293 of 12629. Signals: 202.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $906.9 | $876.99 | -16% | 101 | 97 | -0.5 | -4.9 to +6.3 | -2.2 | -6.7 to +3.1 |
| Main | $726.42 | $696.24 | -34% | 101 | 95 | -7.7 | -14.1 to +0.8 | -3.9 | -8.4 to +3.4 |
| Strong | $497.17 | $496.33 | -54% | 96 | 92 | -9.7 | -16.0 to -4.1 | -5.6 | -10.1 to +0.2 |
| Experiment | $754.54 | $724.37 | -31% | 115 | 109 | -5.0 | -10.1 to +1.7 | -1.1 | -6.1 to +5.4 |

## Questions

- Smart exit against 24 hours, same buys (95): -7.5 cents a share, 95% range -12.0 to -3.8.
- Extra signal alone against random buys (20): +15.2 cents a share, 95% range +7.2 to +22.2.
- Random buys finished: 1442 pairs; 24 hours -1.2, smart exit -2.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 120 | +0.6 | 49 | +0.6 | +0.1 |
| sell | 364 | +0.4 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
