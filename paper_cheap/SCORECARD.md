# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-30T08:30Z. Minutes without a good read: 288 of 8963. Signals: 156.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $895.31 | $895.19 | -15% | 70 | 68 | -2.5 | -6.9 to +2.1 | -0.9 | -5.3 to +4.7 |
| Main | $790.99 | $789.22 | -23% | 70 | 55 | -8.7 | -15.3 to -2.4 | +0.1 | -6.5 to +8.9 |
| Strong | $643.61 | $640.67 | -39% | 70 | 55 | -8.7 | -15.3 to -2.4 | +0.1 | -6.5 to +8.9 |
| Experiment | $819.12 | $817.34 | -19% | 84 | 69 | -4.3 | -9.0 to +0.3 | +2.6 | -3.2 to +10.0 |

## Questions

- Smart exit against 24 hours, same buys (55): -4.3 cents a share, 95% range -6.0 to -0.9.
- Extra signal alone against random buys (20): +11.1 cents a share, 95% range +7.4 to +18.6.
- Random buys finished: 916 pairs; 24 hours -1.0, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 90 | +0.6 | 34 | +0.6 | +0.1 |
| sell | 236 | +0.5 | 12 | +0.2 | +0.1 |

Seconds from reading the books to the paper buy: 0.2 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
