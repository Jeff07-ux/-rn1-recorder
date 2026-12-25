# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-25T18:30Z. Minutes without a good read: 8 of 2368. Signals: 69.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $956.72 | $955.66 | -7% | 33 | 23 | -1.1 | too few days | -1.9 | too few days |
| Main | $966.52 | $961.67 | -7% | 33 | 9 | +10.3 | too few days | +17.7 | too few days |
| Strong | $944.76 | $935.87 | -11% | 33 | 9 | +10.3 | too few days | +17.7 | too few days |
| Experiment | $976.68 | $971.07 | -4% | 44 | 16 | +11.1 | too few days | +21.9 | too few days |

## Questions

- Smart exit against 24 hours, same buys (9): +0.0 cents a share, 95% range too few days.
- Extra signal alone against random buys (10): +26.6 cents a share, 95% range too few days.
- Random buys finished: 110 pairs; 24 hours -1.0, smart exit -1.3 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 47 | +0.7 | 24 | +0.7 | +0.1 |
| sell | 49 | +0.4 | 3 | +0.3 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
