# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-02T02:30Z. Minutes without a good read: 293 of 12941. Signals: 207.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $953.96 | $952.89 | -16% | 102 | 99 | -0.2 | -5.2 to +8.2 | -1.7 | -6.4 to +4.7 |
| Main | $771.05 | $769.16 | -34% | 102 | 97 | -8.2 | -14.3 to -0.1 | -4.1 | -8.9 to +3.3 |
| Strong | $520.26 | $519.32 | -54% | 96 | 94 | -10.2 | -16.2 to -5.2 | -5.9 | -10.5 to +0.0 |
| Experiment | $806.16 | $804.14 | -31% | 116 | 111 | -5.5 | -10.4 to +1.0 | -1.4 | -6.7 to +5.3 |

## Questions

- Smart exit against 24 hours, same buys (97): -7.6 cents a share, 95% range -12.0 to -3.9.
- Extra signal alone against random buys (20): +15.3 cents a share, 95% range +7.2 to +22.5.
- Random buys finished: 1461 pairs; 24 hours -1.1, smart exit -2.5 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 123 | +0.6 | 50 | +0.7 | +0.1 |
| sell | 372 | +0.4 | 34 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
