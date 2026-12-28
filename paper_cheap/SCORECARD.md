# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-28T19:30Z. Minutes without a good read: 285 of 6740. Signals: 122.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $906.73 | $901.15 | -12% | 58 | 40 | -5.0 | too few days | -4.0 | too few days |
| Main | $863.45 | $854.74 | -17% | 58 | 23 | -4.3 | too few days | -1.1 | too few days |
| Strong | $767.2 | $752.82 | -28% | 58 | 23 | -4.3 | too few days | -1.1 | too few days |
| Experiment | $885.52 | $876.76 | -13% | 72 | 37 | +1.9 | too few days | +3.3 | too few days |

## Questions

- Smart exit against 24 hours, same buys (23): -1.6 cents a share, 95% range too few days.
- Extra signal alone against random buys (17): +9.6 cents a share, 95% range too few days.
- Random buys finished: 589 pairs; 24 hours -0.8, smart exit -0.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 77 | +0.6 | 31 | +0.6 | +0.1 |
| sell | 115 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
