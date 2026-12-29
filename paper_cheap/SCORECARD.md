# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T15:00Z. Minutes without a good read: 287 of 7924. Signals: 148.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $884.95 | $882.38 | -15% | 69 | 55 | -4.7 | -8.9 to -1.7 | -2.9 | -6.1 to +0.0 |
| Main | $821.85 | $815.88 | -20% | 69 | 37 | -8.1 | -15.4 to -2.5 | -2.3 | -8.5 to +2.1 |
| Strong | $696.62 | $686.71 | -34% | 69 | 37 | -8.1 | -15.4 to -2.6 | -2.3 | -8.5 to +2.1 |
| Experiment | $846.62 | $840.98 | -17% | 83 | 52 | -2.5 | -9.7 to +2.5 | +1.2 | -4.2 to +5.4 |

## Questions

- Smart exit against 24 hours, same buys (37): -2.2 cents a share, 95% range -4.4 to +0.4.
- Extra signal alone against random buys (18): +9.0 cents a share, 95% range too few days.
- Random buys finished: 751 pairs; 24 hours -0.9, smart exit -1.3 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 89 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 169 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
