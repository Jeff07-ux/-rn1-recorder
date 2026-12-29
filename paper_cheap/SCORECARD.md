# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-29T01:00Z. Minutes without a good read: 287 of 7091. Signals: 139.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $902.91 | $897.72 | -12% | 65 | 45 | -4.5 | -10.1 to -1.3 | -3.3 | -7.6 to +0.3 |
| Main | $857.79 | $848.76 | -17% | 65 | 23 | -4.3 | too few days | -1.5 | too few days |
| Strong | $757.56 | $742.67 | -28% | 65 | 23 | -4.3 | too few days | -1.5 | too few days |
| Experiment | $880.16 | $871.08 | -13% | 79 | 37 | +1.9 | too few days | +3.0 | too few days |

## Questions

- Smart exit against 24 hours, same buys (23): -1.6 cents a share, 95% range too few days.
- Extra signal alone against random buys (17): +9.3 cents a share, 95% range too few days.
- Random buys finished: 627 pairs; 24 hours -0.9, smart exit -0.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 85 | +0.6 | 33 | +0.6 | +0.1 |
| sell | 119 | +0.4 | 8 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
