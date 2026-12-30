# Low bids on both sides, Bitcoin 5-minute windows: paper test

Updated 30 Dec 2026 04:07 UTC. No real orders. 1c on Up and 1c on Down, placed when a window appears (24 hours ahead), held through settlement.
Both bids are kept only if at most 100 shares wait ahead on each side when our order arrives.

**Queue rule holds so far (93% of windows). Money: wait for 14 settled days, now 5.**

## Queue race

| Our order arrives | Windows | Worse side, middle value | Both sides at most 100 | Both sides at most 1,000 |
|---|---|---|---|---|
| **as measured (round trip + 0.05 s)** | 1479 | 0 | 93% | 98% |
| 0.0 s after sending | 1479 | 0 | 96% | 98% |
| 0.1 s after sending | 1479 | 0 | 93% | 98% |
| 0.25 s after sending | 1479 | 0 | 93% | 98% |
| 0.5 s after sending | 1479 | 0 | 91% | 98% |
| 1.0 s after sending | 1479 | 0 | 86% | 95% |
| 2.0 s after sending | 1479 | 690 | 47% | 53% |
| 4.0 s after sending | 1479 | 102,231 | 3% | 3% |

Middle values: round trip 112 ms, order sent 20.3 s after the 5-minute mark, our clock is 8 ms behind the exchange (corrected).
Queue read from the live book in 1239 windows, from a later HTTP look in 240.

Windows: cancelled 109, kept 1370.

## Money (settled windows)

| Account | Windows | Pairs | Single fills (won) | Spent | Profit | Return | 95% range |
|---|---|---|---|---|---|---|---|
| **Main: kept windows, 50 shares** | 1092 | 20 | 1070 (0) | $553.87 | $+406.15 | +73.3% | +18% to +126% |
| Main with 5 shares | 1092 | 20 | 1070 (0) | $55.50 | $+44.50 | +80.2% | +22% to +130% |
| Every window, real place in the queue | 1186 | 22 | 1158 (0) | $599.87 | $+460.15 | +76.7% | +25% to +132% |
| Every window, always first (ideal, not reachable) | 1186 | 23 | 1161 (0) | $601.99 | $+469.63 | +78.0% | +30% to +131% |

Backtest for comparison, 1c always first: September +29% (117 pairs in 30 days), 1-24 December +26% (88 pairs in 24 days).
A paper test cannot prove the place in the queue. Orders ahead of us that get cancelled are not counted in our favour.
Our own order would also change the market a little; that is not modelled.
