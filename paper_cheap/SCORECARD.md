# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T00:00Z. Minutes without a good read: 287 of 8456. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $896.72 | $894.98 | -15% | 70 | 62 | -3.6 | -8.3 to -1.3 | -2.2 | -6.1 to +1.4 |
| Main | $829.85 | $825.54 | -20% | 70 | 48 | -9.5 | -16.9 to -5.2 | -0.8 | -6.2 to +6.1 |
| Strong | $708.49 | $701.49 | -34% | 70 | 48 | -9.5 | -16.9 to -5.2 | -0.8 | -6.2 to +6.1 |
| Experiment | $856.82 | $853.27 | -17% | 84 | 64 | -4.1 | -7.9 to -1.0 | +2.5 | -1.7 to +9.9 |

## Questions

- Smart exit against 24 hours, same buys (48): -4.1 cents a share, 95% range -5.4 to -0.5.
- Extra signal alone against random buys (19): +11.2 cents a share, 95% range +8.7 to +21.7.
- Random buys finished: 842 pairs; 24 hours -1.0, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 214 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
