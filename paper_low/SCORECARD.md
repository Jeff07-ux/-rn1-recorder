# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 29 Dec 2026 17:46 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (92% of windows). Money: wait for 14 settled days, now 4.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1355 | 0 | 92% | 98% |
| 0.0 s after sending | 1355 | 0 | 96% | 98% |
| 0.1 s after sending | 1355 | 0 | 92% | 98% |
| 0.25 s after sending | 1355 | 0 | 92% | 98% |
| 0.5 s after sending | 1355 | 0 | 91% | 97% |
| 1.0 s after sending | 1355 | 0 | 85% | 95% |
| 2.0 s after sending | 1355 | 885 | 45% | 51% |
| 4.0 s after sending | 1355 | 102,206 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1127 windows, from a later HTTP look in 228.

Windows: cancelled 105, kept 1250.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 974 | 20 | 952 (0) | $494.87 | $+465.15 | +94.0% | after 5 days |
| Main with 5 shares | 974 | 20 | 952 (0) | $49.60 | $+50.40 | +101.6% | after 5 days |
| Every window, real place in the queue | 1062 | 22 | 1034 (0) | $537.87 | $+522.15 | +97.1% | after 5 days |
| Every window, always first (ideal, not reachable) | 1062 | 23 | 1037 (0) | $539.99 | $+531.63 | +98.5% | after 5 days |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
