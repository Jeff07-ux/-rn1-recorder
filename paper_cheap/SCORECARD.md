# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2027-01-01T03:00Z. Minutes without a good read: 290 of 11511. Signals: 193.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $869.62 | $867.58 | -16% | 96 | 88 | -2.3 | -7.0 to +1.7 | -3.3 | -8.4 to +2.0 |
| Main | $692.82 | $690.33 | -33% | 96 | 85 | -10.2 | -17.2 to -4.1 | -5.2 | -11.6 to +1.8 |
| Strong | $502.16 | $499.11 | -52% | 96 | 85 | -10.2 | -17.3 to -4.1 | -5.2 | -11.6 to +1.8 |
| Experiment | $720.94 | $718.45 | -29% | 110 | 99 | -6.9 | -12.4 to -2.4 | -2.0 | -8.6 to +3.5 |

## Questions

- Smart exit against 24 hours, same buys (85): -7.8 cents a share, 95% range -12.8 to -3.7.
- Extra signal alone against random buys (20): +15.0 cents a share, 95% range +6.3 to +21.6.
- Random buys finished: 1295 pairs; 24 hours -1.1, smart exit -2.3 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 116 | +0.6 | 47 | +0.5 | +0.1 |
| sell | 341 | +0.5 | 27 | +0.1 | +0.0 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
