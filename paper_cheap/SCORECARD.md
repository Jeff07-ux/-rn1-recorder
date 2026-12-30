# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T02:00Z. Minutes without a good read: 287 of 8576. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $893.15 | $892.66 | -15% | 70 | 66 | -2.5 | -6.9 to +2.8 | -1.1 | -5.4 to +5.4 |
| Main | $822.96 | $819.75 | -20% | 70 | 51 | -8.0 | -14.3 to -0.8 | +0.8 | -5.2 to +12.1 |
| Strong | $697.37 | $692.06 | -34% | 70 | 51 | -8.0 | -14.4 to -0.8 | +0.7 | -5.3 to +12.1 |
| Experiment | $850.58 | $847.71 | -17% | 84 | 66 | -3.5 | -7.4 to +1.7 | +3.1 | -1.7 to +12.0 |

## Questions

- Smart exit against 24 hours, same buys (51): -3.8 cents a share, 95% range -5.2 to -0.4.
- Extra signal alone against random buys (19): +11.4 cents a share, 95% range +8.7 to +20.0.
- Random buys finished: 858 pairs; 24 hours -1.0, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 226 | +0.6 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
