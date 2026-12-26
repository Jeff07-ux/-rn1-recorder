# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-26T05:00Z. Minutes without a good read: 10 of 2990. Signals: 73.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $936.14 | $932.97 | -9% | 35 | 24 | -0.6 | too few days | -1.2 | too few days |
| Main | $932.58 | $927.08 | -10% | 35 | 9 | +10.3 | too few days | +13.3 | too few days |
| Strong | $888.24 | $878.83 | -17% | 35 | 9 | +10.3 | too few days | +13.3 | too few days |
| Experiment | $945.02 | $938.22 | -8% | 46 | 16 | +11.1 | too few days | +17.6 | too few days |

## Questions

- Smart exit against 24 hours, same buys (9): +0.0 cents a share, 95% range too few days.
- Extra signal alone against random buys (10): +21.6 cents a share, 95% range too few days.
- Random buys finished: 165 pairs; 24 hours -0.9, smart exit -1.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 49 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 50 | +0.4 | 3 | +0.3 | +0.2 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
