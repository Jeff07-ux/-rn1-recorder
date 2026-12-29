# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T22:30Z. Minutes without a good read: 287 of 8371. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $892.88 | $891.59 | -15% | 70 | 62 | -3.6 | -8.3 to -1.3 | -2.2 | -6.1 to +1.3 |
| Main | $823.16 | $819.92 | -20% | 70 | 48 | -9.5 | -16.9 to -5.2 | -0.9 | -6.2 to +6.0 |
| Strong | $697.73 | $692.43 | -34% | 70 | 48 | -9.5 | -16.9 to -5.2 | -0.9 | -6.2 to +6.0 |
| Experiment | $849.95 | $847.04 | -17% | 84 | 63 | -4.5 | -8.7 to -2.6 | +1.8 | -2.6 to +6.7 |

## Questions

- Smart exit against 24 hours, same buys (48): -4.1 cents a share, 95% range -5.4 to -0.5.
- Extra signal alone against random buys (18): +9.6 cents a share, 95% range too few days.
- Random buys finished: 827 pairs; 24 hours -1.0, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 213 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
