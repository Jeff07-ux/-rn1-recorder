# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 31 Dec 2026 01:47 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 6.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1739 | 0 | 93% | 98% |
| 0.0 s after sending | 1739 | 0 | 96% | 98% |
| 0.1 s after sending | 1739 | 0 | 93% | 98% |
| 0.25 s after sending | 1739 | 0 | 93% | 98% |
| 0.5 s after sending | 1739 | 0 | 92% | 98% |
| 1.0 s after sending | 1739 | 0 | 86% | 96% |
| 2.0 s after sending | 1739 | 184 | 49% | 56% |
| 4.0 s after sending | 1739 | 102,345 | 3% | 3% |

Middle values: round trip 110 ms, order sent 20.6 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1477 windows, from a later HTTP look in 262.

Windows: cancelled 121, kept 1618.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1338 | 25 | 1311 (0) | $678.56 | $+450.40 | +66.4% | +25% to +114% |
| Main with 5 shares | 1338 | 25 | 1311 (0) | $68.05 | $+56.95 | +83.7% | +42% to +122% |
| Every window, real place in the queue | 1446 | 27 | 1413 (0) | $731.56 | $+497.40 | +68.0% | +27% to +119% |
| Every window, always first (ideal, not reachable) | 1446 | 28 | 1416 (0) | $733.68 | $+506.88 | +69.1% | +28% to +120% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
