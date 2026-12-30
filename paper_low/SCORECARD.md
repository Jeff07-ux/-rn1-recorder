# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 09:02 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1538 | 0 | 93% | 98% |
| 0.0 s after sending | 1538 | 0 | 96% | 98% |
| 0.1 s after sending | 1538 | 0 | 93% | 98% |
| 0.25 s after sending | 1538 | 0 | 93% | 98% |
| 0.5 s after sending | 1538 | 0 | 91% | 98% |
| 1.0 s after sending | 1538 | 0 | 86% | 95% |
| 2.0 s after sending | 1538 | 587 | 47% | 53% |
| 4.0 s after sending | 1538 | 102,262 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1292 windows, from a later HTTP look in 246.

Windows: cancelled 110, kept 1428.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1146 | 23 | 1121 (0) | $581.79 | $+469.59 | +80.7% | +38% to +129% |
| Main with 5 shares | 1146 | 23 | 1121 (0) | $58.35 | $+56.65 | +97.1% | +48% to +148% |
| Every window, real place in the queue | 1245 | 25 | 1214 (0) | $630.29 | $+521.09 | +82.7% | +47% to +133% |
| Every window, always first (ideal, not reachable) | 1245 | 26 | 1217 (0) | $632.40 | $+530.58 | +83.9% | +50% to +134% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
