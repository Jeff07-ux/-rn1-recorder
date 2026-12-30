# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T01:30Z. Minutes without a good read: 287 of 8546. Signals: 154.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $892.97 | $892.37 | -15% | 70 | 65 | -2.7 | -7.1 to +1.9 | -1.3 | -5.4 to +4.7 |
| Main | $822.06 | $819.33 | -20% | 70 | 50 | -8.4 | -14.6 to -2.2 | +0.3 | -5.3 to +11.1 |
| Strong | $695.89 | $690.73 | -34% | 70 | 50 | -8.4 | -14.7 to -2.2 | +0.3 | -5.4 to +11.0 |
| Experiment | $849.68 | $847.29 | -17% | 84 | 65 | -3.8 | -7.7 to +0.7 | +2.8 | -1.7 to +11.3 |

## Questions

- Smart exit against 24 hours, same buys (50): -3.9 cents a share, 95% range -5.3 to -0.4.
- Extra signal alone against random buys (19): +11.4 cents a share, 95% range +8.7 to +21.2.
- Random buys finished: 853 pairs; 24 hours -1.0, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 222 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
