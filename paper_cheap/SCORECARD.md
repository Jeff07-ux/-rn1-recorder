# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T03:30Z. Minutes without a good read: 290 of 11542. Signals: 193.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $869.49 | $867.51 | -16% | 96 | 89 | -2.0 | -6.1 to +1.8 | -3.0 | -7.8 to +2.1 |
| Main | $693.27 | $690.85 | -33% | 96 | 86 | -9.8 | -16.5 to -3.6 | -4.8 | -10.9 to +1.9 |
| Strong | $502.8 | $499.84 | -52% | 96 | 86 | -9.8 | -16.5 to -3.7 | -4.8 | -10.9 to +1.9 |
| Experiment | $721.39 | $718.97 | -29% | 110 | 100 | -6.6 | -11.7 to -2.1 | -1.7 | -8.0 to +3.6 |

## Questions

- Smart exit against 24 hours, same buys (86): -7.7 cents a share, 95% range -12.7 to -3.6.
- Extra signal alone against random buys (20): +15.0 cents a share, 95% range +6.3 to +21.6.
- Random buys finished: 1300 pairs; 24 hours -1.2, smart exit -2.4 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 116 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 345 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
