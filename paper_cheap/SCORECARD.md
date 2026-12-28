# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-28T18:30Z. Minutes without a good read: 285 of 6679. Signals: 121.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $903.45 | $899.25 | -12% | 58 | 39 | -5.8 | too few days | -4.6 | too few days |
| Main | $858.68 | $852.22 | -17% | 58 | 23 | -4.3 | too few days | -0.7 | too few days |
| Strong | $759.25 | $748.58 | -28% | 58 | 23 | -4.3 | too few days | -0.7 | too few days |
| Experiment | $880.74 | $874.24 | -13% | 72 | 37 | +1.9 | too few days | +3.9 | too few days |

## Questions

- Smart exit against 24 hours, same buys (23): -1.6 cents a share, 95% range too few days.
- Extra signal alone against random buys (17): +10.7 cents a share, 95% range too few days.
- Random buys finished: 583 pairs; 24 hours -0.9, smart exit -1.0 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 77 | +0.6 | 31 | +0.6 | +0.1 |
| sell | 114 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
