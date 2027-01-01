# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T08:30Z. Minutes without a good read: 291 of 11867. Signals: 193.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $866.19 | $865.74 | -16% | 96 | 93 | -2.4 | -6.5 to +1.5 | -3.1 | -7.8 to +1.8 |
| Main | $685.83 | $684.93 | -33% | 96 | 90 | -9.9 | -16.2 to -4.1 | -4.4 | -9.3 to +1.9 |
| Strong | $493.47 | $492.36 | -53% | 96 | 90 | -9.9 | -16.2 to -4.1 | -4.4 | -9.3 to +1.9 |
| Experiment | $713.95 | $713.06 | -30% | 110 | 104 | -6.8 | -11.6 to -2.5 | -1.5 | -6.8 to +3.5 |

## Questions

- Smart exit against 24 hours, same buys (90): -7.4 cents a share, 95% range -12.2 to -3.3.
- Extra signal alone against random buys (20): +14.4 cents a share, 95% range +5.7 to +21.2.
- Random buys finished: 1342 pairs; 24 hours -1.2, smart exit -2.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 116 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 357 | +0.4 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
