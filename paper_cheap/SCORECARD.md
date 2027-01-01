# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T22:00Z. Minutes without a good read: 293 of 12665. Signals: 203.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $918.81 | $918.0 | -16% | 101 | 98 | -0.8 | -5.2 to +6.2 | -2.3 | -6.7 to +3.1 |
| Main | $740.25 | $739.23 | -34% | 101 | 97 | -8.2 | -14.3 to -0.1 | -4.3 | -9.1 to +3.3 |
| Strong | $503.19 | $502.47 | -54% | 96 | 94 | -10.2 | -16.2 to -5.2 | -6.0 | -10.7 to +0.0 |
| Experiment | $772.87 | $771.78 | -31% | 115 | 111 | -5.5 | -10.4 to +1.0 | -1.5 | -6.9 to +5.3 |

## Questions

- Smart exit against 24 hours, same buys (97): -7.6 cents a share, 95% range -12.0 to -3.9.
- Extra signal alone against random buys (20): +15.2 cents a share, 95% range +7.2 to +22.3.
- Random buys finished: 1448 pairs; 24 hours -1.2, smart exit -2.5 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 122 | +0.6 | 50 | +0.7 | +0.1 |
| sell | 364 | +0.4 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
