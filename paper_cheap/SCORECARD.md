# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T14:30Z. Minutes without a good read: 287 of 7894. Signals: 148.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $888.29 | $885.76 | -15% | 69 | 54 | -4.9 | -9.4 to -1.7 | -3.0 | -6.1 to -0.1 |
| Main | $828.32 | $822.37 | -20% | 69 | 35 | -8.2 | -15.4 to -2.2 | -2.5 | -8.5 to +2.0 |
| Strong | $707.27 | $697.38 | -34% | 69 | 35 | -8.3 | -15.4 to -2.2 | -2.6 | -8.5 to +2.0 |
| Experiment | $853.1 | $847.47 | -17% | 83 | 50 | -2.4 | -9.7 to +3.0 | +1.2 | -4.2 to +5.6 |

## Questions

- Smart exit against 24 hours, same buys (35): -2.2 cents a share, 95% range -4.4 to +0.4.
- Extra signal alone against random buys (18): +9.0 cents a share, 95% range too few days.
- Random buys finished: 749 pairs; 24 hours -1.0, smart exit -1.3 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 89 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 166 | +0.5 | 9 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
