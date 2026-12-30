# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T01:00Z. Minutes without a good read: 287 of 8516. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $892.33 | $891.24 | -15% | 70 | 65 | -2.7 | -7.1 to +1.9 | -1.2 | -5.4 to +4.8 |
| Main | $822.79 | $819.66 | -20% | 70 | 50 | -8.4 | -14.6 to -2.2 | +0.6 | -5.2 to +11.6 |
| Strong | $697.2 | $692.09 | -34% | 70 | 50 | -8.4 | -14.7 to -2.2 | +0.6 | -5.3 to +11.6 |
| Experiment | $850.41 | $847.62 | -17% | 84 | 65 | -3.8 | -7.7 to +0.7 | +3.0 | -1.6 to +11.7 |

## Questions

- Smart exit against 24 hours, same buys (50): -3.9 cents a share, 95% range -5.3 to -0.4.
- Extra signal alone against random buys (19): +11.5 cents a share, 95% range +8.7 to +21.8.
- Random buys finished: 849 pairs; 24 hours -1.0, smart exit -1.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 218 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
