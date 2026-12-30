# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 09:32 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1544 | 0 | 93% | 98% |
| 0.0 s after sending | 1544 | 0 | 96% | 98% |
| 0.1 s after sending | 1544 | 0 | 93% | 98% |
| 0.25 s after sending | 1544 | 0 | 93% | 98% |
| 0.5 s after sending | 1544 | 0 | 92% | 98% |
| 1.0 s after sending | 1544 | 0 | 86% | 95% |
| 2.0 s after sending | 1544 | 583 | 47% | 53% |
| 4.0 s after sending | 1544 | 102,272 | 3% | 3% |

Middle values: round trip 111 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1298 windows, from a later HTTP look in 246.

Windows: cancelled 110, kept 1434.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1151 | 23 | 1126 (0) | $584.29 | $+467.09 | +79.9% | +38% to +129% |
| Main with 5 shares | 1151 | 23 | 1126 (0) | $58.60 | $+56.40 | +96.2% | +48% to +145% |
| Every window, real place in the queue | 1251 | 25 | 1220 (0) | $633.29 | $+518.09 | +81.8% | +46% to +132% |
| Every window, always first (ideal, not reachable) | 1251 | 26 | 1223 (0) | $635.40 | $+527.58 | +83.0% | +49% to +133% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
