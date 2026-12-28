# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-28T22:30Z. Minutes without a good read: 286 of 6946. Signals: 132.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $907.63 | $903.62 | -12% | 62 | 44 | -4.5 | too few days | -3.2 | too few days |
| Main | $866.07 | $858.58 | -17% | 62 | 23 | -4.3 | too few days | -1.1 | too few days |
| Strong | $771.45 | $758.74 | -28% | 62 | 23 | -4.3 | too few days | -1.2 | too few days |
| Experiment | $888.13 | $880.59 | -13% | 76 | 37 | +1.9 | too few days | +3.2 | too few days |

## Questions

- Smart exit against 24 hours, same buys (23): -1.6 cents a share, 95% range too few days.
- Extra signal alone against random buys (17): +9.4 cents a share, 95% range too few days.
- Random buys finished: 611 pairs; 24 hours -0.9, smart exit -0.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 81 | +0.6 | 33 | +0.6 | +0.1 |
| sell | 119 | +0.4 | 8 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
