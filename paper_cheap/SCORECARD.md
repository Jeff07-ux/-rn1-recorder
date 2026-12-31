# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T20:30Z. Minutes without a good read: 290 of 11125. Signals: 190.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $872.45 | $870.83 | -15% | 94 | 78 | -1.2 | -5.7 to +3.5 | -2.5 | -7.5 to +3.0 |
| Main | $698.82 | $696.66 | -32% | 94 | 73 | -8.5 | -16.1 to -0.7 | -4.3 | -12.5 to +3.9 |
| Strong | $509.64 | $506.78 | -52% | 94 | 73 | -8.6 | -16.1 to -0.8 | -4.3 | -12.5 to +3.9 |
| Experiment | $726.94 | $724.78 | -28% | 108 | 87 | -5.1 | -10.3 to +0.9 | -0.6 | -8.9 to +5.4 |

## Questions

- Smart exit against 24 hours, same buys (73): -6.7 cents a share, 95% range -10.7 to -3.0.
- Extra signal alone against random buys (20): +16.0 cents a share, 95% range +7.2 to +24.0.
- Random buys finished: 1243 pairs; 24 hours -1.2, smart exit -2.1 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 114 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 295 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
