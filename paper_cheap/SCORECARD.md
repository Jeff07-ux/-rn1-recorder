# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-27T22:30Z. Minutes without a good read: 284 of 5490. Signals: 94.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $926.76 | $923.76 | -10% | 44 | 36 | -4.4 | too few days | -3.2 | too few days |
| Main | $911.22 | $905.61 | -12% | 44 | 21 | -3.7 | too few days | -1.6 | too few days |
| Strong | $854.12 | $844.25 | -20% | 44 | 21 | -3.8 | too few days | -1.6 | too few days |
| Experiment | $924.49 | $918.68 | -10% | 58 | 32 | +1.0 | too few days | +1.9 | too few days |

## Questions

- Smart exit against 24 hours, same buys (21): -1.8 cents a share, 95% range too few days.
- Extra signal alone against random buys (14): +8.0 cents a share, 95% range too few days.
- Random buys finished: 463 pairs; 24 hours -1.0, smart exit -1.0 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 61 | +0.6 | 28 | +0.7 | +0.0 |
| sell | 102 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
