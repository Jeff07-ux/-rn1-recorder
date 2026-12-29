# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T15:30Z. Minutes without a good read: 287 of 7954. Signals: 149.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $892.62 | $888.28 | -15% | 70 | 56 | -4.7 | -8.9 to -1.7 | -2.9 | -6.1 to -0.0 |
| Main | $828.85 | $820.82 | -20% | 70 | 39 | -8.8 | -15.2 to -4.1 | -3.0 | -8.2 to +0.4 |
| Strong | $707.54 | $694.14 | -34% | 70 | 39 | -8.8 | -15.2 to -4.2 | -3.0 | -8.3 to +0.4 |
| Experiment | $854.97 | $847.26 | -17% | 84 | 54 | -3.2 | -9.6 to +1.5 | +0.6 | -4.1 to +4.2 |

## Questions

- Smart exit against 24 hours, same buys (39): -2.7 cents a share, 95% range -4.3 to +0.4.
- Extra signal alone against random buys (18): +9.1 cents a share, 95% range too few days.
- Random buys finished: 755 pairs; 24 hours -0.9, smart exit -1.2 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 89 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 177 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
