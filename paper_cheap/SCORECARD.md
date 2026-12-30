# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T00:30Z. Minutes without a good read: 287 of 8486. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $893.26 | $892.34 | -15% | 70 | 64 | -3.0 | -7.4 to +0.8 | -1.5 | -5.4 to +3.7 |
| Main | $825.92 | $822.28 | -20% | 70 | 49 | -8.9 | -15.3 to -4.0 | +0.0 | -5.3 to +9.5 |
| Strong | $702.26 | $696.06 | -34% | 70 | 49 | -8.9 | -15.3 to -4.0 | +0.0 | -5.3 to +9.5 |
| Experiment | $854.21 | $850.9 | -17% | 84 | 64 | -4.1 | -7.9 to -1.0 | +2.6 | -1.7 to +10.0 |

## Questions

- Smart exit against 24 hours, same buys (49): -4.0 cents a share, 95% range -5.3 to -0.4.
- Extra signal alone against random buys (19): +11.5 cents a share, 95% range +8.7 to +21.8.
- Random buys finished: 846 pairs; 24 hours -1.0, smart exit -1.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 218 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
