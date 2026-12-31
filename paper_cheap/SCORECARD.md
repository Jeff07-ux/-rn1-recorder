# Cheap-level paper test

Four paper accounts of $1,000. No real money. Rule and decision dates are fixed in the design of 24 December 2026.

Started 24 December 2026 03:12 UTC. Last read: 2026-12-31T14:30Z. Minutes without a good read: 290 of 10769. Signals: 189.

| Account | Value (middle price) | If sold now | Worst fall | Buys | Finished | Cents per share, after costs | 95% range | Over random buys | 95% range |
|---|---|---|---|---|---|---|---|---|---|
| Control | $907.34 | $904.35 | -15% | 93 | 73 | -0.2 | -5.6 to +8.2 | -2.2 | -7.3 to +4.3 |
| Main | $743.28 | $739.82 | -28% | 93 | 66 | -6.3 | -14.1 to +4.6 | -3.3 | -10.2 to +4.7 |
| Strong | $564.16 | $559.54 | -46% | 93 | 66 | -6.3 | -14.1 to +4.6 | -3.3 | -10.2 to +4.7 |
| Experiment | $771.4 | $767.94 | -24% | 107 | 80 | -2.9 | -8.3 to +6.0 | +0.7 | -5.9 to +6.7 |

## Questions

- Smart exit against 24 hours, same buys (66): -4.6 cents a share, 95% range -5.9 to -2.1.
- Extra signal alone against random buys (20): +16.9 cents a share, 95% range +7.6 to +24.9.
- Random buys finished: 1193 pairs; 24 hours -1.2, smart exit -1.8 cents a share.

## Prices we got

Cents a share, plus means worse for us. A real trade counts when it is on the same side within one minute.

| | Trades | Worse than middle price | With a real trade | Worse than that trade | Middle price one minute later, minus before |
|---|---|---|---|---|---|
| buy | 113 | +0.6 | 47 | +0.5 | +0.2 |
| sell | 269 | +0.5 | 15 | +0.1 | +0.1 |

Seconds from reading the books to the paper buy: 0.1 (middle value).

## Decisions, fixed before the start

- 7 February 2027: drop when Main's cents per share, or its gain over random buys, is zero or less.
- 31 March 2027: pass when the whole 95% range of Main over random buys is above zero.
