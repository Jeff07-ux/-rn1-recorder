# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 01:17 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1733 | 0 | 93% | 98% |
| 0.0 s after sending | 1733 | 0 | 96% | 98% |
| 0.1 s after sending | 1733 | 0 | 93% | 98% |
| 0.25 s after sending | 1733 | 0 | 93% | 98% |
| 0.5 s after sending | 1733 | 0 | 92% | 98% |
| 1.0 s after sending | 1733 | 0 | 86% | 95% |
| 2.0 s after sending | 1733 | 184 | 49% | 55% |
| 4.0 s after sending | 1733 | 102,342 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1472 windows, from a later HTTP look in 261.

Windows: cancelled 120, kept 1613.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1333 | 25 | 1306 (0) | $676.06 | $+452.90 | +67.0% | +26% to +116% |
| Main with 5 shares | 1333 | 25 | 1306 (0) | $67.80 | $+57.20 | +84.4% | +43% to +123% |
| Every window, real place in the queue | 1440 | 27 | 1407 (0) | $728.56 | $+500.40 | +68.7% | +28% to +120% |
| Every window, always first (ideal, not reachable) | 1440 | 28 | 1410 (0) | $730.68 | $+509.88 | +69.8% | +30% to +121% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
