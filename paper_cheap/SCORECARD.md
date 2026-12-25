# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-25T22:30Z. Minutes without a good read: 9 of 2604. Signals: 72.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $962.73 | $959.72 | -8% | 34 | 24 | -0.6 | too few days | -1.9 | too few days |
| Main | $974.62 | $968.61 | -7% | 34 | 9 | +10.3 | too few days | +13.9 | too few days |
| Strong | $960.04 | $949.26 | -12% | 34 | 9 | +10.3 | too few days | +13.9 | too few days |
| Experiment | $982.44 | $975.55 | -5% | 45 | 16 | +11.1 | too few days | +18.2 | too few days |

## Questions

- Smart exit against 24 hours, same buys (9): +0.0 cents a share, 95% range too few days.
- Extra signal alone against random buys (10): +22.3 cents a share, 95% range too few days.
- Random buys finished: 129 pairs; 24 hours -0.7, smart exit -1.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 48 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 50 | +0.4 | 3 | +0.3 | +0.2 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
