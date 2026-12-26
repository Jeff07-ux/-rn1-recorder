# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-26T14:30Z. Minutes without a good read: 12 of 3582. Signals: 74.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $931.83 | $929.97 | -10% | 35 | 33 | -4.1 | too few days | -4.2 | too few days |
| Main | $926.43 | $920.62 | -11% | 35 | 11 | +9.9 | too few days | +3.9 | too few days |
| Strong | $878.6 | $868.35 | -18% | 35 | 11 | +9.9 | too few days | +3.9 | too few days |
| Experiment | $938.48 | $931.92 | -8% | 46 | 21 | +10.8 | too few days | +9.6 | too few days |

## Questions

- Smart exit against 24 hours, same buys (11): +0.0 cents a share, 95% range too few days.
- Extra signal alone against random buys (13): +15.0 cents a share, 95% range too few days.
- Random buys finished: 231 pairs; 24 hours -1.0, smart exit -1.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 49 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 68 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
