# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T04:00Z. Minutes without a good read: 287 of 8697. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $891.43 | $891.26 | -15% | 70 | 67 | -2.7 | -6.9 to +1.6 | -1.3 | -5.4 to +4.3 |
| Main | $834.39 | $832.19 | -21% | 70 | 52 | -8.1 | -14.4 to -2.1 | +0.5 | -5.2 to +10.1 |
| Strong | $716.65 | $712.98 | -36% | 70 | 52 | -8.1 | -14.4 to -2.1 | +0.5 | -5.3 to +10.1 |
| Experiment | $862.68 | $860.81 | -17% | 84 | 67 | -3.7 | -7.5 to +0.5 | +2.9 | -1.7 to +10.7 |

## Questions

- Smart exit against 24 hours, same buys (52): -3.8 cents a share, 95% range -5.2 to -0.4.
- Extra signal alone against random buys (19): +11.6 cents a share, 95% range +8.6 to +20.4.
- Random buys finished: 882 pairs; 24 hours -1.0, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 230 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
