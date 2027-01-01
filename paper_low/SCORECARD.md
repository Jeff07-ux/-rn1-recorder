# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 01 Jan 2027 03:52 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 7.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 2051 | 0 | 93% | 98% |
| 0.0 s after sending | 2051 | 0 | 96% | 99% |
| 0.1 s after sending | 2051 | 0 | 93% | 98% |
| 0.25 s after sending | 2051 | 0 | 93% | 98% |
| 0.5 s after sending | 2051 | 0 | 91% | 98% |
| 1.0 s after sending | 2051 | 0 | 86% | 96% |
| 2.0 s after sending | 2051 | 0 | 51% | 58% |
| 4.0 s after sending | 2051 | 102,202 | 2% | 2% |

Middle values: round trip 113 ms, order sent 21.2 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1751 windows, from a later HTTP look in 300.

Windows: cancelled 145, kept 1906, missed 1.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1637 | 27 | 1607 (0) | $828.19 | $+363.79 | +43.9% | -8% to +96% |
| Main with 5 shares | 1637 | 27 | 1607 (0) | $83.05 | $+51.95 | +62.6% | +14% to +106% |
| Every window, real place in the queue | 1759 | 29 | 1723 (0) | $888.19 | $+403.79 | +45.5% | -8% to +102% |
| Every window, always first (ideal, not reachable) | 1759 | 30 | 1726 (0) | $890.31 | $+413.27 | +46.4% | -7% to +103% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
