# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 08:32 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1532 | 0 | 93% | 98% |
| 0.0 s after sending | 1532 | 0 | 96% | 98% |
| 0.1 s after sending | 1532 | 0 | 93% | 98% |
| 0.25 s after sending | 1532 | 0 | 93% | 98% |
| 0.5 s after sending | 1532 | 0 | 91% | 98% |
| 1.0 s after sending | 1532 | 0 | 86% | 95% |
| 2.0 s after sending | 1532 | 580 | 47% | 53% |
| 4.0 s after sending | 1532 | 102,257 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1287 windows, from a later HTTP look in 245.

Windows: cancelled 110, kept 1422.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1140 | 23 | 1115 (0) | $578.79 | $+472.59 | +81.7% | +39% to +129% |
| Main with 5 shares | 1140 | 23 | 1115 (0) | $58.05 | $+56.95 | +98.1% | +49% to +151% |
| Every window, real place in the queue | 1239 | 25 | 1208 (0) | $627.29 | $+524.09 | +83.5% | +47% to +134% |
| Every window, always first (ideal, not reachable) | 1239 | 26 | 1211 (0) | $629.40 | $+533.58 | +84.8% | +51% to +135% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
