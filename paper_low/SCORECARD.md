# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 18:41 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1366 | 0 | 92% | 98% |
| 0.0 s after sending | 1366 | 0 | 96% | 98% |
| 0.1 s after sending | 1366 | 0 | 92% | 98% |
| 0.25 s after sending | 1366 | 0 | 92% | 98% |
| 0.5 s after sending | 1366 | 0 | 91% | 97% |
| 1.0 s after sending | 1366 | 0 | 86% | 95% |
| 2.0 s after sending | 1366 | 883 | 45% | 51% |
| 4.0 s after sending | 1366 | 102,211 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1137 windows, from a later HTTP look in 229.

Windows: cancelled 106, kept 1260.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 984 | 20 | 962 (0) | $499.87 | $+460.15 | +92.1% | after 5 days |
| Main with 5 shares | 984 | 20 | 962 (0) | $50.10 | $+49.90 | +99.6% | after 5 days |
| Every window, real place in the queue | 1073 | 22 | 1045 (0) | $543.37 | $+516.65 | +95.1% | after 5 days |
| Every window, always first (ideal, not reachable) | 1073 | 23 | 1048 (0) | $545.49 | $+526.13 | +96.5% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
