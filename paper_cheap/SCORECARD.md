# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-28T17:00Z. Minutes without a good read: 285 of 6589. Signals: 121.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $911.01 | $906.79 | -12% | 58 | 38 | -5.1 | too few days | -4.6 | too few days |
| Main | $868.54 | $862.41 | -16% | 58 | 23 | -4.3 | too few days | -0.8 | too few days |
| Strong | $775.65 | $765.47 | -27% | 58 | 23 | -4.3 | too few days | -0.8 | too few days |
| Experiment | $890.7 | $884.52 | -12% | 72 | 37 | +1.9 | too few days | +3.9 | too few days |

## Questions

- Smart exit against 24 hours, same buys (23): -1.6 cents a share, 95% range too few days.
- Extra signal alone against random buys (17): +10.6 cents a share, 95% range too few days.
- Random buys finished: 573 pairs; 24 hours -0.8, smart exit -0.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 77 | +0.6 | 31 | +0.6 | +0.1 |
| sell | 113 | +0.4 | 7 | +0.4 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
