# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T23:00Z. Minutes without a good read: 290 of 9850. Signals: 175.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $906.15 | $903.79 | -15% | 81 | 70 | -2.1 | -6.8 to +3.1 | +0.2 | -5.2 to +5.3 |
| Main | $761.67 | $757.79 | -26% | 81 | 60 | -8.5 | -17.0 to -2.2 | +0.0 | -6.0 to +6.9 |
| Strong | $591.47 | $585.48 | -44% | 81 | 60 | -8.6 | -17.0 to -2.3 | +0.0 | -6.0 to +6.9 |
| Experiment | $789.79 | $785.91 | -22% | 95 | 74 | -4.5 | -9.4 to -0.2 | +2.6 | -2.5 to +8.2 |

## Questions

- Smart exit against 24 hours, same buys (60): -4.1 cents a share, 95% range -6.1 to -1.1.
- Extra signal alone against random buys (20): +12.0 cents a share, 95% range +7.5 to +20.8.
- Random buys finished: 1019 pairs; 24 hours -1.1, smart exit -1.7 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 101 | +0.6 | 38 | +0.6 | +0.1 |
| sell | 256 | +0.5 | 15 | +0.1 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
