# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T05:30Z. Minutes without a good read: 291 of 11687. Signals: 193.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $868.37 | $867.81 | -16% | 96 | 92 | -2.7 | -7.4 to +1.4 | -3.6 | -8.5 to +1.8 |
| Main | $688.94 | $687.93 | -33% | 96 | 89 | -10.2 | -16.7 to -4.4 | -4.7 | -10.0 to +1.8 |
| Strong | $496.9 | $495.65 | -53% | 96 | 89 | -10.3 | -16.8 to -4.4 | -4.7 | -10.0 to +1.7 |
| Experiment | $717.06 | $716.05 | -29% | 110 | 103 | -7.1 | -12.3 to -2.6 | -1.8 | -7.4 to +3.4 |

## Questions

- Smart exit against 24 hours, same buys (89): -7.5 cents a share, 95% range -12.4 to -3.4.
- Extra signal alone against random buys (20): +14.7 cents a share, 95% range +6.1 to +21.2.
- Random buys finished: 1317 pairs; 24 hours -1.2, smart exit -2.5 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 116 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 353 | +0.4 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
