# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T16:30Z. Minutes without a good read: 290 of 10889. Signals: 190.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $872.85 | $870.84 | -15% | 94 | 76 | -0.6 | -5.6 to +5.7 | -2.6 | -7.8 to +3.3 |
| Main | $705.36 | $702.41 | -31% | 94 | 70 | -7.5 | -14.4 to +0.8 | -4.1 | -12.8 to +4.1 |
| Strong | $520.45 | $516.16 | -50% | 94 | 70 | -7.5 | -14.4 to +0.8 | -4.1 | -12.8 to +4.1 |
| Experiment | $733.48 | $730.53 | -28% | 108 | 84 | -4.1 | -9.0 to +2.5 | -0.3 | -8.5 to +6.0 |

## Questions

- Smart exit against 24 hours, same buys (70): -5.3 cents a share, 95% range -7.2 to -2.0.
- Extra signal alone against random buys (20): +16.6 cents a share, 95% range +7.4 to +24.6.
- Random buys finished: 1206 pairs; 24 hours -1.1, smart exit -1.9 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 114 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 284 | +0.5 | 20 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
