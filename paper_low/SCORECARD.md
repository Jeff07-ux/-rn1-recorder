# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 12:37 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1869 | 0 | 93% | 98% |
| 0.0 s after sending | 1869 | 0 | 96% | 99% |
| 0.1 s after sending | 1869 | 0 | 93% | 98% |
| 0.25 s after sending | 1869 | 0 | 93% | 98% |
| 0.5 s after sending | 1869 | 0 | 92% | 98% |
| 1.0 s after sending | 1869 | 0 | 87% | 96% |
| 2.0 s after sending | 1869 | 6 | 50% | 57% |
| 4.0 s after sending | 1869 | 102,354 | 2% | 3% |

Middle values: round trip 110 ms, order sent 20.8 s after the 5-minute mark, our clock is 7 ms behind the exchange (corrected).
Queue read from the live book in 1594 windows, from a later HTTP look in 275.

Windows: cancelled 129, kept 1740.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1462 | 27 | 1433 (0) | $741.19 | $+450.79 | +60.8% | +20% to +107% |
| Main with 5 shares | 1462 | 27 | 1433 (0) | $74.35 | $+60.65 | +81.6% | +44% to +120% |
| Every window, real place in the queue | 1576 | 29 | 1541 (0) | $797.19 | $+494.79 | +62.1% | +21% to +112% |
| Every window, always first (ideal, not reachable) | 1576 | 30 | 1544 (0) | $799.31 | $+504.27 | +63.1% | +22% to +112% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
