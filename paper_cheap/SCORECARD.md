# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T11:00Z. Minutes without a good read: 289 of 9138. Signals: 156.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $895.55 | $895.43 | -15% | 70 | 68 | -2.5 | -6.9 to +2.1 | -0.6 | -5.2 to +5.1 |
| Main | $783.67 | $782.76 | -24% | 70 | 56 | -8.7 | -15.3 to -2.7 | -0.0 | -6.2 to +7.6 |
| Strong | $631.31 | $629.81 | -40% | 70 | 56 | -8.7 | -15.3 to -2.7 | -0.0 | -6.2 to +7.6 |
| Experiment | $811.79 | $810.88 | -20% | 84 | 70 | -4.4 | -9.0 to +0.0 | +2.5 | -3.2 to +9.1 |

## Questions

- Smart exit against 24 hours, same buys (56): -4.4 cents a share, 95% range -6.0 to -1.3.
- Extra signal alone against random buys (20): +11.1 cents a share, 95% range +7.4 to +18.6.
- Random buys finished: 934 pairs; 24 hours -1.0, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 242 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
